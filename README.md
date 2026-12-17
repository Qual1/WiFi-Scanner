# WiFi Scanner

A Python 3 tool that scans for nearby WiFi access points and displays their SSID, BSSID, channel, signal strength, and encryption type.

## Requirements

```bash
pip install -r requirements.txt
```

## Setup

Put your wireless interface into monitor mode first:

```bash
airmon-ng start wlan0
```

This creates a monitor mode interface (usually `wlan0mon`).

## Usage

```bash
sudo python3 wifi_scanner.py -i wlan0mon
sudo python3 wifi_scanner.py -i wlan0mon -t 30
```

| Argument | Description |
|---|---|
| `-i`, `--interface` | Wireless interface in monitor mode (e.g. `wlan0mon`) |
| `-t`, `--timeout` | Scan duration in seconds (default: 10) |

## Example output

```
BSSID                SSID                           Channel    Signal       Encryption
-------------------------------------------------------------------------------------
aa:bb:cc:dd:ee:ff    HomeNetwork                    6          -65 dBm      WPA2
11:22:33:44:55:66    OfficeWiFi                     11         -72 dBm      WPA3
ff:ee:dd:cc:bb:aa    <Hidden>                       1          -80 dBm      WPA2
```

## Notes

- Must be run as root (`sudo`)
- Linux only
- Requires a wireless card that supports monitor mode
- Use `airmon-ng` or `iw` to enable monitor mode
