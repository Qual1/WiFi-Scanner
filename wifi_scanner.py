#!/usr/bin/env python3

import argparse
import scapy.all as scapy
import os
import sys


def get_arguments():
    parser = argparse.ArgumentParser(description="Scan for nearby WiFi access points")
    parser.add_argument("-i", "--interface", dest="interface", required=True,
                        help="Wireless interface in monitor mode (e.g. wlan0mon)")
    parser.add_argument("-t", "--timeout", dest="timeout", type=int, default=10,
                        help="Scan duration in seconds (default: 10)")
    return parser.parse_args()


# Store discovered networks: { bssid: { ssid, channel, signal, encryption } }
networks = {}


def process_packet(packet):
    # 802.11 Beacon frames advertise access points
    if packet.haslayer(scapy.Dot11Beacon):
        bssid = packet[scapy.Dot11].addr2

        if bssid not in networks:
            ssid = packet[scapy.Dot11Elt].info.decode(errors="ignore").strip() or "<Hidden>"

            # Extract channel from Dot11Elt tags
            channel = "?"
            elt = packet[scapy.Dot11Elt]
            while isinstance(elt, scapy.Dot11Elt):
                if elt.ID == 3:  # DS Parameter Set = channel
                    channel = int.from_bytes(elt.info, "big")
                    break
                elt = elt.payload

            # Signal strength (dBm) if RadioTap header present
            signal = "N/A"
            if packet.haslayer(scapy.RadioTap):
                try:
                    signal = f"{packet[scapy.RadioTap].dBm_AntSignal} dBm"
                except AttributeError:
                    pass

            # Encryption type
            encryption = get_encryption(packet)

            networks[bssid] = {
                "ssid": ssid,
                "channel": channel,
                "signal": signal,
                "encryption": encryption,
            }

            print_table()


def get_encryption(packet):
    """Determine encryption type from beacon capabilities and RSN/WPA IEs."""
    cap = packet.sprintf("{Dot11Beacon:%Dot11Beacon.cap%}")

    if packet.haslayer(scapy.Dot11EltRSN):
        # RSN element = WPA2 or WPA3
        rsn = packet[scapy.Dot11EltRSN]
        if hasattr(rsn, "akm_suites") and rsn.akm_suites:
            akm = rsn.akm_suites[0].suite
            if akm == 8 or akm == 9:
                return "WPA3"
        return "WPA2"

    # Check for WPA vendor-specific IE (OUI 00:50:f2, type 1)
    elt = packet[scapy.Dot11Elt]
    while isinstance(elt, scapy.Dot11Elt):
        if elt.ID == 221 and elt.info[:4] == b"\x00\x50\xf2\x01":
            return "WPA"
        elt = elt.payload

    if "privacy" in cap:
        return "WEP"

    return "Open"


def print_table():
    os.system("cls" if os.name == "nt" else "clear")
    print(f"{'BSSID':<20} {'SSID':<30} {'Channel':<10} {'Signal':<12} {'Encryption'}")
    print("-" * 85)
    for bssid, info in sorted(networks.items(), key=lambda x: x[1]["ssid"].lower()):
        print(f"{bssid:<20} {info['ssid']:<30} {str(info['channel']):<10} {info['signal']:<12} {info['encryption']}")


if __name__ == "__main__":
    if os.geteuid() != 0:
        print("[-] This script must be run as root.")
        sys.exit(1)

    options = get_arguments()

    print(f"[+] Scanning on {options.interface} for {options.timeout} seconds...\n")
    print("[*] Tip: Put your interface in monitor mode first:")
    print("    airmon-ng start wlan0\n")

    scapy.sniff(iface=options.interface, prn=process_packet, timeout=options.timeout)

    print(f"\n[+] Scan complete. Found {len(networks)} network(s).")
