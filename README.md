# 📶 WiFi Scanner

A **Python 3** wireless reconnaissance tool that scans for nearby WiFi access points and displays their **SSID**, **BSSID**, **channel**, **signal strength**, and **encryption type**.

## ✨ What It Does

* **Access Point Discovery:** Captures beacon/probe frames on a monitor-mode interface to list nearby wireless networks.

* **Signal & Channel Telemetry:** Displays each network's channel number and signal strength in dBm.

* **Encryption Identification:** Reports security protocols (such as `WPA2`, `WPA3`, or open/hidden networks).

* **Configurable Scan Window:** Lets you control scan duration (`-t` / `--timeout`) to catch slower beacons.

## 🛠️ Requirements

* **🐍 Python:** Python 3

* **🐧 Operating System:** Linux with a wireless adapter supporting monitor mode

* **🔐 Permissions:** Root / `sudo` privileges

* **📦 Dependencies:** Install required packages from `requirements.txt`

```bash
pip install -r requirements.txt
```

## ⚙️ Setup

Put your wireless interface into monitor mode before scanning:

```bash
airmon-ng start wlan0
```

This creates a monitor-mode interface (usually `wlan0mon`).

## 🚀 Usage

Run the scanner with `sudo` against your monitor-mode interface:

```bash
sudo python3 wifi_scanner.py -i wlan0mon
sudo python3 wifi_scanner.py -i wlan0mon -t 30
```

| Flag | Option | Description |
| :--- | :--- | :--- |
| 📡 `-i` | `--interface` | Wireless interface in monitor mode (for example, `wlan0mon`) |
| ⏱️ `-t` | `--timeout` | Scan duration in seconds (default: `10`) |

## 🖥️ Example Output

```text
BSSID                SSID                           Channel    Signal       Encryption
-------------------------------------------------------------------------------------
aa:bb:cc:dd:ee:ff    HomeNetwork                    6          -65 dBm      WPA2
11:22:33:44:55:66    OfficeWiFi                     11         -72 dBm      WPA3
ff:ee:dd:cc:bb:aa    <Hidden>                       1          -80 dBm      WPA2
```

## 📝 Notes

* ⚠️ **Root Required:** Must be executed with `sudo` / root privileges.

* 🖥️ **Linux Only:** Relies on Linux wireless tooling and monitor-mode interfaces.

* 📶 **Hardware Support:** Requires a wireless card/driver that supports monitor mode (enable via `airmon-ng` or `iw`).

* 🔒 **Authorized Testing Only:** Only scan wireless networks you own or have explicit permission to audit.