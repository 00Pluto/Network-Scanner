# Network Scanner

A Python tool that discovers devices on a local network and scans them for open ports. Built to develop my understanding of networking fundamentals and gain hands-on experience with security-relevant concepts.

---

## What It Does

The scanner runs in two phases:

**Phase 1 — ARP Sweep**
Broadcasts a message across the network asking every device "are you there?" — any device that responds gets listed along with its IP address, MAC address and hostname. This is called an ARP (Address Resolution Protocol) sweep.

**Phase 2 — Port Scan**
For each device discovered, the scanner checks a list of common ports to see which ones are open. Think of ports like different shops on a high street — each one offers a specific service. Port 80 serves web traffic, port 22 handles remote access, port 3389 handles Remote Desktop. If a port responds, it's open and listed alongside the service it runs.

---

## Why I Built It

I built this project to develop a practical understanding of how networks actually work — not just in theory but by writing code that interacts with real network traffic. It directly supports my goal of working in IT support and Cybersecurity, where understanding what's on a network and what's exposed is a core skill.

The most interesting part of building it was learning why some devices show open ports and others don't. A laptop running Remote Desktop shows open ports because services are actively waiting for incoming connections. A phone shows none because it only makes outgoing connections — nobody is home to answer the knock. That distinction between client and server behaviour was something I understood properly by building this, not by reading about it.

---

## What I Learned

- How ARP works at a packet level and why it's used for network discovery
- The difference between TCP and UDP and why TCP is used for port scanning
- What open ports mean from a security perspective — every open port is a potential entry point and reducing unnecessary open ports is called reducing the attack surface
- The Computer Misuse Act 1990 and the legal boundaries around network scanning
- How to use Scapy to craft and send raw network packets
- How socket connections work in Python

---

## Tech Stack

- **Python 3**
- **Scapy** — packet crafting and ARP sweep
- **Socket** — TCP port scanning
- **Npcap** (Windows only) — required for raw packet access

---

## Setup

### Requirements

```bash
pip install scapy
```

On Windows you also need **Npcap** installed — download it free from [npcap.com](https://npcap.com). Keep all default settings during installation.

### Run the scanner

**Must be run as administrator** (required for raw packet access):

```bash
python scanner.py
```

When prompted, enter your network's IP range. To find it, run `ipconfig` (Windows) or `ifconfig` (Mac/Linux) and look for your IPv4 address. If your IP is `192.168.1.5`, your range is:

```
192.168.1.0/24
```

The `/24` means scan all 256 addresses in that range.

---

## Example Output

```
Scanning 192.168.1.0/24 for devices...

Devices found on network:
----------------------------------------
IP Address           MAC Address          Hostname
192.168.1.165        d8:43:ae:bf:c3:4c    Unknown
192.168.1.254        a0:2d:db:85:87:c0    Unknown
----------------------------------------
Total devices found: 2

Starting port scan on discovered devices...
============================================================

Scanning ports on 192.168.1.165...
  Open ports found:
    Port 135    RPC
    Port 139    NetBIOS
    Port 445    SMB
    Port 3389   RDP

Scanning ports on 192.168.1.254...
  Open ports found:
    Port 53     DNS
    Port 80     HTTP
    Port 443    HTTPS
============================================================
Scan complete.
```

---

## Legal Notice

**Only run this tool on networks you own or have explicit written permission to scan.**

Scanning a network without authorisation is illegal under the Computer Misuse Act 1990 (UK) and equivalent legislation in other countries. This tool is built for educational purposes and personal network auditing only.

---

## Author

**Jayden Joseph**
Erith, London | [LinkedIn](https://www.linkedin.com/in/jayden-joseph-30369526a/) | [GitHub](https://github.com/00Pluto)
