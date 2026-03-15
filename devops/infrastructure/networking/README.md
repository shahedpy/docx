# DevOps Networking Basics

## Core Networking Concepts

### CIDR Notation

CIDR (Classless Inter-Domain Routing) is a shorthand way to write IP address ranges.

**Example:**
- `10.0.0.0/16` - Represents a range of IP addresses from 10.0.0.0 to 10.0.255.255

**Format:** `IP_ADDRESS/PREFIX_LENGTH`
- The number after the slash (/) indicates how many bits are used for the network portion
- `/16` means the first 16 bits are the network portion, leaving 16 bits for hosts

### Public vs Private IPs

Understanding the difference between public and private IP addresses is crucial for network configuration.

**Public IPs:**
- Can be accessed from the internet
- Routable on the internet
- Must be unique globally
- Example: `203.0.2.1`

**Private IPs:**
- Stay inside a network
- Not routable on the internet
- Can be reused in different networks
- Common private IP ranges:
  - `192.168.1.5`
  - `10.0.0.0/8`
  - `172.16.0.0/12`

### IPv4 vs IPv6

Two versions of internet addresses with different characteristics.

**IPv4:**
- Traditional format: `192.0.2.1`
- 32-bit addresses
- Approximately 4.3 billion unique addresses
- Most commonly used format

**IPv6:**
- Newer format: `2001:db8::1`
- 128-bit addresses
- Virtually unlimited addresses
- Better security and routing features
- Gradually replacing IPv4

### OSI Model Layers (L2, L3, L4, L7)

The OSI (Open Systems Interconnection) model defines the steps in how data travels from one device to another.

**Key Layers:**

- **Layer 7 (Application):** HTTP, HTTPS, FTP, DNS - Where applications interact
- **Layer 4 (Transport):** TCP, UDP - End-to-end connections and port numbers
- **Layer 3 (Network):** IP - Routing and IP addressing
- **Layer 2 (Data Link):** MAC addresses, switches - Local network communication

**Why it matters:**
- Helps troubleshoot network issues by identifying which layer has the problem
- Essential for understanding firewalls, load balancers, and routing

### SSL/TLS (incl. mutual TLS)

Encryption protocols that keep data safe during transfer over networks.

**SSL/TLS:**
- Encrypts data between client and server
- Prevents eavesdropping and tampering
- Used in HTTPS connections
- Example: `https://example.com`

**Mutual TLS (mTLS):**
- Both client and server authenticate each other
- Enhanced security for service-to-service communication
- Common in microservices architectures

**Key Features:**
- Certificate-based authentication
- End-to-end encryption
- Trust verification

### DNS (Domain Name System)

The "phonebook of the internet" that turns domain names into IP addresses.

**How it works:**
```
example.com  →  DNS Server  →  93.184.216.34
```

**Key Concepts:**
- Translates human-readable names to IP addresses
- Hierarchical and distributed system
- Records types: A, AAAA, CNAME, MX, TXT, etc.

**Example:**
- You type: `www.google.com`
- DNS returns: `142.250.185.46`
- Your browser connects to that IP

**Common DNS commands:**
```bash
# Query DNS records
nslookup example.com
dig example.com

# Check DNS propagation
host example.com
```

### IPVS, IPTables & NFTables

Tools to control and route network traffic in Linux systems.

**IPTables:**
- Traditional Linux firewall tool
- Controls packet filtering and NAT
- Rule-based traffic management

**NFTables:**
- Modern replacement for iptables
- More efficient and flexible
- Simplified syntax

**IPVS (IP Virtual Server):**
- Load balancing at the transport layer
- High-performance traffic distribution
- Used in Kubernetes and container orchestration

**Use Cases:**
- Firewall configuration
- Port forwarding
- Network address translation (NAT)
- Load balancing
- Traffic routing and filtering

**Basic iptables example:**
```bash
# List rules
sudo iptables -L

# Allow SSH
sudo iptables -A INPUT -p tcp --dport 22 -j ACCEPT

# Block an IP
sudo iptables -A INPUT -s 192.168.1.100 -j DROP
```

## Firewall Configuration

Enable `80` and `443` ports
```bash
sudo firewall-cmd --state
sudo firewall-cmd --zone=public --add-port=80/tcp --permanent
sudo firewall-cmd --zone=public --add-port=443/tcp --permanent
sudo firewall-cmd --reload
sudo firewall-cmd --list-all
```

Enable `8080` port
```bash
ss -tulpn | grep 8080
sudo firewall-cmd --permanent --add-port=8080/tcp
sudo firewall-cmd --reload
sudo firewall-cmd --list-ports
```
