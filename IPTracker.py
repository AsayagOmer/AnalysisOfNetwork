import socket
import requests
import platform
import psutil
import json
import csv
from datetime import datetime

class IPNetworkInfo:
    def __init__(self):
        self.internal_ip = None
        self.hostname = None
        self.external_ip = None
        self.external_geo = None
        self.system_info = None
        self.network_interfaces = None
        self.timestamp = datetime.utcnow().isoformat() + "Z"

    def get_internal_ip_and_host(self):
        """Retrieve internal IPv4 and hostname."""
        try:
            self.hostname = socket.gethostname()
            self.internal_ip = socket.gethostbyname(self.hostname)
        except Exception:
            self.internal_ip = None
            self.hostname = None

    def get_external_ip(self):
        """Fetch external public IP."""
        try:
            self.external_ip = requests.get("https://api.ipify.org", timeout=5).text
        except Exception:
            self.external_ip = None

    def get_external_geo(self):
        """Retrieve geolocation data for external IP."""
        if not self.external_ip:
            self.external_geo = {"error": "No external IP found"}
            return

        try:
            response = requests.get(f"https://ipwho.is/{self.external_ip}", timeout=5)
            data = response.json()
            if not data.get("success", True):
                self.external_geo = {"error": data.get("message", "Failed to fetch geo data")}
                return
            self.external_geo = {
                "ip": data.get("ip"),
                "continent": data.get("continent"),
                "country": data.get("country"),
                "region": data.get("region"),
                "city": data.get("city"),
                "latitude": data.get("latitude"),
                "longitude": data.get("longitude"),
                "isp": data.get("connection", {}).get("org"),
                "timezone": data.get("timezone", {}).get("id"),
            }
        except Exception as e:
            self.external_geo = {"error": str(e)}

    def get_system_info(self):
        """Retrieve system info."""
        self.system_info = {
            "platform": platform.system(),
            "platform_release": platform.release(),
            "platform_version": platform.version(),
            "architecture": platform.machine(),
            "processor": platform.processor(),
            "hostname": self.hostname or socket.gethostname(),
        }

    def list_network_interfaces(self):
        """List all network interfaces with IPv4 and IPv6."""
        interfaces = []
        addrs = psutil.net_if_addrs()
        for iface_name, iface_addresses in addrs.items():
            iface_info = {"interface": iface_name, "ipv4": [], "ipv6": []}
            for addr in iface_addresses:
                if addr.family == socket.AF_INET:
                    iface_info["ipv4"].append(addr.address)
                elif addr.family == socket.AF_INET6:
                    iface_info["ipv6"].append(addr.address.split('%')[0])
            interfaces.append(iface_info)
        self.network_interfaces = interfaces

    def save_to_json(self, filename="ip_network_info.json"):
        """Save collected data to a JSON file."""
        data = self.to_dict()
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        print(f"[+] Data saved to {filename}")

    def save_to_csv(self, filename="ip_network_info.csv"):
        """Save summary data to CSV."""
        data = self.to_dict()
        with open(filename, mode='w', newline='', encoding='utf-8') as csvfile:
            fieldnames = [
                "hostname", "internal_ipv4", "external_ip",
                "external_country", "external_city", "external_isp", "external_timezone",
                "platform", "platform_release", "architecture", "processor",
                "interfaces"
            ]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()

            interfaces_summary = []
            for iface in data["network_interfaces"]:
                summary = f"{iface['interface']}("
                if iface["ipv4"]:
                    summary += "IPv4: " + ",".join(iface["ipv4"])
                if iface["ipv6"]:
                    if iface["ipv4"]:
                        summary += "; "
                    summary += "IPv6: " + ",".join(iface["ipv6"])
                summary += ")"
                interfaces_summary.append(summary)

            writer.writerow({
                "hostname": data["system_info"]["hostname"],
                "internal_ipv4": data["internal_ip"],
                "external_ip": data["external_ip"],
                "external_country": data["external_geo"].get("country", ""),
                "external_city": data["external_geo"].get("city", ""),
                "external_isp": data["external_geo"].get("isp", ""),
                "external_timezone": data["external_geo"].get("timezone", ""),
                "platform": data["system_info"]["platform"],
                "platform_release": data["system_info"]["platform_release"],
                "architecture": data["system_info"]["architecture"],
                "processor": data["system_info"]["processor"],
                "interfaces": " | ".join(interfaces_summary),
            })
        print(f"[+] Data saved to {filename}")

    def to_dict(self):
        """Return all collected data as dictionary."""
        return {
            "internal_ip": self.internal_ip,
            "hostname": self.hostname,
            "external_ip": self.external_ip,
            "external_geo": self.external_geo,
            "system_info": self.system_info,
            "network_interfaces": self.network_interfaces,
            "timestamp": self.timestamp,
        }

    def display_info(self):
        """Print gathered info to console."""
        print("\n=== Network and System Information ===\n")
        print(f"Device Name (hostname): {self.hostname}")
        print(f"Internal IP (IPv4): {self.internal_ip}")
        print(f"External IP: {self.external_ip}\n")

        print("Internal IP Context:")
        print("  - Private IPs cannot be geolocated globally.")
        if self.external_geo and "error" not in self.external_geo:
            print(f"  - Network location inferred: {self.external_geo.get('city')}, {self.external_geo.get('country')}")
        print()

        print("External IP Geolocation:")
        if self.external_geo:
            if "error" not in self.external_geo:
                for k, v in self.external_geo.items():
                    print(f"  {k.capitalize()}: {v}")
            else:
                print(f"  Error fetching external geo details: {self.external_geo.get('error')}")
        else:
            print("  No external geo data available.")

        print("\nSystem Information:")
        if self.system_info:
            for k, v in self.system_info.items():
                print(f"  {k.replace('_',' ').capitalize()}: {v}")

        print("\nNetwork Interfaces:")
        if self.network_interfaces:
            for iface in self.network_interfaces:
                print(f"  {iface['interface']}:")
                print(f"    IPv4: {iface['ipv4'] if iface['ipv4'] else 'None'}")
                print(f"    IPv6: {iface['ipv6'] if iface['ipv6'] else 'None'}")
        else:
            print("  No network interfaces found.")

    def gather_all(self):
        """Run all data collection methods."""
        self.get_internal_ip_and_host()
        self.get_external_ip()
        self.get_external_geo()
        self.get_system_info()
        self.list_network_interfaces()

def main():
    ip_info = IPNetworkInfo()
    ip_info.gather_all()
    ip_info.display_info()
    ip_info.save_to_json()
    ip_info.save_to_csv()

if __name__ == "__main__":
    main()
