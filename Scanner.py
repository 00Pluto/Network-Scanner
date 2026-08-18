from scapy.all import ARP, Ether, srp #Scapy library for network packet manipulation
import ipaddress
import socket 

def scan(ip_range):
    # Create an ARP request packet
    arp = ARP(pdst=ip_range)
    # Create an Ethernet broadcast frame
    ether = Ether(dst="ff:ff:ff:ff:ff:ff") #Meant to represent the MAC address of the device which the packet is being sent to. In this case, it is a broadcast address which means that the packet will be sent to all devices on the network.
    # Stack them together
    packet = ether/arp #In Scapy, the / operater is used to stack packets together, in this case combinding the Ethernet frame and the ARP request into a single packet to be sent over the network.
    # Send the packet and capture responses 
    result = srp(packet, timeout=3, verbose=0)[0] #Time out gives the time limit for waiting for responses, and verbose=0 suppresses output to the console.
    # Build a list of devices found
    try:
        hostname = socket.gethostbyaddr(received.psrc)[0]
    except:
        hostname = "Unknown"
    devices = []
    for sent, received in result:
        devices.append({
            "ip": received.psrc,
            "mac": received.hwsrc,
            "hostname ": hostname
        })
    return devices

def scan_ports(ip, ports):
    open_ports = []

    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((ip, port))

        if result == 0:
            open_ports.append(port)

        sock.close()
    return open_ports

def display_results(devices):
    print("\nDevices found on network:")
    print("-" * 40)
    print(f"{'IP Address':<20} {'MAC Address':<20} {'Hostname'}")

    if not devices:
        print("No devices found.")
    else:
        for device in devices:
            print(f"{device['ip']:<20} {device['mac']:<20} {device['hostname']}")

    print("-" * 40)
    print(f"Total devices found: {len(devices)}")

# Common ports list 
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "RPC",
    139: "NetBios",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-Alt"
}
if __name__ == "__main__":
    ip_range = input("Enter the IP range to scan (e.g. 192.168.1.0/24): ")
    print(f"\nScanning {ip_range} for devices...")
    devices = scan(ip_range)
    display_results(devices)

    if devices:
        print("\nStarting port scan on discovered devices...")
        print("=" * 60)

        for device in devices:
            ip = device['ip']
            print(f"\nScanning ports on {ip}...")

            open_ports = scan_ports(ip, list(COMMON_PORTS.keys()))

            if open_ports:
                print(f"Open ports found:")
                for port in open_ports:
                    service = COMMON_PORTS.get(port, "Unknown")
                    print(f"Port {port:<6} {service}")
                else:
                    print(f"No common ports open")

        print("\n" + "=" * 60)
        print("Scan complete.")