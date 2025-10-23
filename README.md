
---

# IP & Network Information Tool

## Overview

This Python project gathers detailed network and system information about your machine. It collects:

* **Internal (local) IP addresses** including IPv4 and IPv6 across all network interfaces
* **External (public) IP address** with geographic location and ISP details
* **Detailed system information** such as OS, processor, and architecture
* **Network interface enumeration** showing all active adapters and their IP addresses
* **Saves the results** to JSON and CSV files for easy sharing or auditing

---

## Why This Project?

Knowing your device’s network details is crucial for:

* Troubleshooting connectivity issues
* Understanding network exposure and security
* Geolocation services based on your public IP
* System auditing and inventory purposes

This tool blends local system data with external geolocation APIs to present a comprehensive profile of your network identity.

---

## Features

* **Multi-interface support:** Lists all network adapters with their IPv4 and IPv6 addresses.
* **Robust external IP lookup:** Queries `ipwho.is` API for accurate geolocation, ISP, and timezone info.
* **Cross-platform system info:** Gathers OS, architecture, processor, and hostname details.
* **Data persistence:** Saves collected data in both human-readable CSV and structured JSON formats.
* **Timestamped reports:** Each run includes UTC timestamp for record-keeping.
* **Exception-safe:** Gracefully handles network errors or missing data.

---

## How It Works

1. The tool first determines the **local IP** and hostname using the `socket` module.
2. It then fetches the **public IP** via the `ipify` service.
3. The public IP is passed to the `ipwho.is` API to retrieve geo-information including country, city, ISP, latitude/longitude, and timezone.
4. The script uses `psutil` to list all network interfaces with both IPv4 and IPv6 addresses.
5. System info is collected with Python’s built-in `platform` module.
6. All this data is printed on the console, then saved to JSON and CSV files for review.

---

## Installation

1. Clone or download this repository.
2. Install dependencies via pip:

```bash
pip install requests psutil
```

3. Run the script:

```bash
python ip_network_info.py
```

---

## Example Output

```
=== Network and System Information ===

Device Name (hostname): My-PC
Internal IP (IPv4): 192.168.1.15
External IP: 203.0.113.45

Internal IP Context:
  - Private IPs cannot be geolocated globally.
  - Network location inferred: New York, United States

External IP Geolocation:
  Ip: 203.0.113.45
  Continent: North America
  Country: United States
  Region: New York
  City: New York
  Latitude: 40.7128
  Longitude: -74.0060
  Isp: Example ISP Inc.
  Timezone: America/New_York

System Information:
  Platform: Windows
  Platform release: 10
  Architecture: AMD64
  Processor: Intel64 Family 6 Model 158 Stepping 10 GenuineIntel

Network Interfaces:
  Ethernet:
    IPv4: ['192.168.1.15']
    IPv6: ['fe80::xxxx:xxxx:xxxx:xxxx']
  Wi-Fi:
    IPv4: ['192.168.1.25']
    IPv6: []

[+] Data saved to ip_network_info.json
[+] Data saved to ip_network_info.csv
```

---

## Extending the Project

You can enhance this tool further by:

* Adding **GUI or web interface** for easier access
* Integrating **IPv6 geolocation services** (some APIs support IPv6 lookups)
* Scheduling regular scans and email reporting
* Supporting multiple external IPs (VPNs or multi-WAN setups)
* Adding deeper network diagnostics (ping, traceroute)
* Adding authentication and API key support for paid geolocation services to avoid rate limits

---

## License

This project is open-source and free to use under the MIT License.

---

## Contact

Created by **Omer Asayag** — feel free to reach out for questions or collaboration.

---

