.. _network-components:

Network Components and Infrastructure Devices
=============================================

.. figure:: assets/network-components-and-devices.svg
   :alt: Architectural overview of computer network components showing external WAN connection through Modem, Router, and Firewall into a Core/Distribution Ethernet Switch, distributing traffic to Wireless Access Points, wired endpoints with NICs, and Load-Balanced server clusters.
   :align: center
   :width: 100%
   :class: topic-infographic

   Network components work collaboratively across physical, data-link, network, and application layers to establish end-to-end communication and enforce perimeter security.

Overview
--------

A modern computer network relies on a coordinated ecosystem of specialized
hardware devices, transmission media, and software daemons. While an end-user
simply clicks a link in a browser, the underlying request traverses physical
transceivers, modulation hardware, frame-forwarding switches, security filters,
and layer-3 packet routers before reaching clustered application servers.

Understanding the specific role, layer of operation, and functional boundaries
of each network component is essential for diagnosing connectivity failures,
designing fault-tolerant infrastructure, and securing corporate perimeters.

Core Hardware Components and Devices
------------------------------------

1. Router: The Layer 3 Traffic Controller
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **router** operates at **OSI Layer 3 (Network Layer)**. Its primary responsibility
is interconnecting two or more distinct logical networks (such as bridging a private
home or office LAN with the public Internet WAN) and directing packets between them:

* **Routing Table Evaluation**: Maintains a dynamic routing table (populated via
  static routes or dynamic routing protocols like OSPF and BGP). For every incoming
  IP packet, the router inspects the **Destination IP Address**, determines the
  longest matching network prefix, and forwards the packet toward the next-hop gateway.
* **Default Gateway**: In a local area network, the router interface serves as the
  **default gateway**—the exit door used by all local hosts whenever transmitting
  traffic destined for external IP subnets.
* **Network Address Translation (NAT)**: Translates non-routable private IPv4
  addresses (RFC 1918) into globally routable public IP addresses so that hundreds of
  internal devices can share a single public IP.

2. Switch: The Layer 2 Postal Sorting Center
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **network switch** operates at **OSI Layer 2 (Data Link Layer)**. It connects
multiple physical devices (workstations, printers, servers, access points) within
the **same local network**:

* **MAC Address Learning & Forwarding**: Inspects the **Source MAC Address** of
  incoming Ethernet frames to populate its hardware **Content Addressable Memory
  (CAM) table**. When forwarding a frame, it checks the **Destination MAC Address**
  and transmits the frame *only* out of the specific physical port where the target
  device resides, preventing network collisions.
* **Micro-Segmentation**: Unlike legacy network hubs that blindly broadcasted every
  packet to every port, a switch provides dedicated full-duplex bandwidth to each
  connected port.
* **VLAN Segmentation**: Managed switches support IEEE 802.1Q Virtual Local Area
  Networks (VLANs), logically partitioning a single physical switch into isolated
  broadcast domains.

.. list-table:: Routing vs. Switching: Core Architectural Differences
   :header-rows: 1
   :widths: 20 40 40

   * - Architectural Dimension
     - Router (Layer 3)
     - Switch (Layer 2)
   * - **Primary Purpose**
     - Connects **different networks** together.
     - Connects devices **within the same network**.
   * - **Addressing Protocol**
     - Inspects **IP Addresses** (IPv4 / IPv6).
     - Inspects **MAC Addresses** (Hardware EUI-48).
   * - **Decision Mechanism**
     - Routing Table (Longest Prefix Match).
     - CAM Table (Exact MAC-to-Port lookup).
   * - **Broadcast Domain**
     - Terminates and blocks broadcast domains.
     - Forwards broadcast frames (FF:FF:FF:FF:FF:FF) across the VLAN.
   * - **Typical Analogy**
     - **Air Traffic Controller** guiding international transit.
     - **Postal Sorting Facility** sorting letters within a city.

3. Modem: The Physical Signal Translator
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **modem** (short for **MOdulator / DEModulator**) operates at **OSI Layer 1
(Physical Layer)**. It acts as the physical translator between an Internet Service
Provider's transmission medium and a local network's digital Ethernet:

* **Modulation & Demodulation**: Converts digital binary pulses (0s and 1s) from a
  computer into high-frequency analog or radio carrier signals for transmission over
  copper telephone lines (DSL) or coaxial cable (DOCSIS), and demodulates incoming
  carrier waves back into digital data.
* **Fiber ONT (Optical Network Terminal)**: On modern Fiber-to-the-Home (FTTH) links,
  the traditional analog modem is replaced by an **Optical Network Terminal (ONT)**.
  The ONT converts incoming pulses of infrared laser light traveling over single-mode
  optical glass fibers into standard Gigabit Ethernet electrical signals.

4. Network Cabling (Transmission Media)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cables provide the physical pathways across which network signals travel:

* **Unshielded Twisted Pair (UTP) Ethernet**: The standard copper wiring standard
  (Cat5e, Cat6, Cat6a) terminating in 8-pin **RJ45 connectors**. Pairs of copper
  wires are tightly twisted together to minimize electromagnetic interference (EMI)
  and cross-talk. Cat6a supports speeds up to 10 Gbps over 100-meter distances.
* **Optical Fiber Cables**: Transmit modulated data as pulses of light through thin
  strands of glass or plastic core. Immune to electromagnetic interference and
  lightning surges:
  
  * **Single-Mode Fiber (SMF)**: Uses a narrow core (~9 µm) and laser diodes for
    long-distance campus and WAN transmission spanning tens of kilometers.
  * **Multi-Mode Fiber (MMF)**: Uses a wider core (~50 µm) and LEDs for high-bandwidth
    short-reach links within data centers (up to ~500 meters).

5. Wireless Access Point (WAP)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **Wireless Access Point (WAP)** is a networking device that connects to a wired
Ethernet switch and broadcasts radio frequencies (operating under IEEE 802.11
Wi-Fi standards such as Wi-Fi 6 / 802.11ax and Wi-Fi 7 / 802.11be):

* **Bridging Wireless to Wired**: Acts as a Layer 2 bridge between wireless radio
  channels and physical Ethernet cables.
* **Coverage Extension**: Multiple WAPs configured with a central wireless LAN
  controller (WLC) allow mobile laptops and smartphones to roam seamlessly across an
  entire campus without dropping active connections.

6. Network Interface Card (NIC)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **Network Interface Card (NIC)** (also known as a network adapter) is the physical
hardware controller that grants a device its ticket to connect to a network:

* **MAC Address Identifier**: Every NIC possesses a globally unique hardware address
  known as the **Media Access Control (MAC) address** burned into its read-only memory
  (e.g., ``00:1A:2B:3C:4D:5E``). The first 3 octets represent the Organizationally
  Unique Identifier (OUI) assigned to the manufacturer.
* **Layer 1 & Layer 2 Controller**: The NIC handles physical signaling (encoding
  bits into electrical voltages, optical pulses, or radio waves) and frame assembly/parsing
  (adding and checking frame CRC checksums). Today, NICs are integrated directly into
  computer motherboards, system-on-chips (SoCs), or PCIe expansion cards.

7. Server: The Resource and Service Provider
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **server** is a high-performance computing system dedicated to storing data, running
applications, and providing resources to client machines over a network:

* **Service Specialization**: Servers fulfill dedicated infrastructure and business
  roles, including **Web Servers** (Nginx, Apache), **Database Servers** (PostgreSQL,
  MySQL, MongoDB), **Authentication Servers** (LDAP, Active Directory), **File Servers**
  (NFS, SMB), and **Mail Servers** (Postfix, Dovecot).
* **Hardware Architecture**: Servers feature redundant power supplies, ECC memory,
  hardware RAID arrays, and multi-gigabit bonded network interface cards to guarantee
  24/7 continuous uptime.

Perimeter and Network Infrastructure Services
---------------------------------------------

8. Firewall: The Perimeter Security Gatekeeper
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **firewall** monitors and controls incoming and outgoing network traffic based on
predetermined security rules. It establishes a secure perimeter between a trusted
internal network and untrusted external networks (such as the Internet):

* **Packet Filtering**: Inspects source IP, destination IP, protocol, and destination
  port against Access Control Lists (ACLs).
* **Stateful Packet Inspection (SPI)**: Tracks the operating state of active TCP
  connections. Packets claiming to be replies are permitted only if an outbound request
  was legitimately initiated from within the trusted network.
* **Next-Generation Firewalls (NGFW)**: Incorporate deep packet inspection (DPI),
  intrusion prevention systems (IPS), SSL/TLS decryption, and application-layer
  threat detection.

9. Load Balancer: The Traffic Distributor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **load balancer** acts as a reverse proxy sitting in front of a pool of backend
servers, distributing client requests evenly across the cluster:

* **High Availability**: Continuously monitors backend server health. If an
  application server crashes, the load balancer automatically reroutes traffic to healthy
  nodes with zero user disruption.
* **Layer 4 vs. Layer 7 Balancing**: Distributes connections based on raw TCP/UDP
  sockets (Layer 4) or deep HTTP request attributes such as URL paths, cookies, and
  headers (Layer 7).

10. Virtual Private Network (VPN) Gateway
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **Virtual Private Network (VPN)** provides a secure, encrypted communication tunnel
between a remote client or branch office and a corporate private network over an
untrusted public network:

* **Encryption & Integrity**: Encapsulates private IP packets inside encrypted public
  transport packets using cryptographic protocols (such as IPsec, WireGuard, or OpenVPN).
* **Remote Access**: Allows telecommuting employees to securely access internal file
  shares, databases, and intranets as if their workstation was physically plugged into the
  headquarters office switch.

11. DHCP Server: Automated Configuration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Dynamic Host Configuration Protocol (DHCP)** daemon automates network host
onboarding. Rather than requiring administrators to manually configure every device:

* **DORA Lifecycle**: Hosts join the network by broadcasting a **Discover** packet,
  receiving an **Offer** from the DHCP server, sending a **Request** for the lease,
  and receiving an **Acknowledgment (ACK)**.
* **Provisioned Parameters**: Automatically assigns a unique IP address, subnet mask,
  default gateway router, and primary/secondary DNS resolvers.

Verification and Diagnostic Commands
------------------------------------

Inspect local network hardware, physical links, and default gateways on Linux:

.. code-block:: console

   # 1. Inspect physical link state, MAC addresses, and interface names
   ip link show

   # 2. Inspect configured IPv4 and IPv6 addresses on all NICs
   ip address show

   # 3. Verify the configured default gateway router (Layer 3 exit door)
   ip route show

   # 4. View the local ARP neighbor table (IP-to-MAC resolution on local switch)
   ip neighbor show

   # 5. Check physical Ethernet link speed, duplex mode, and cable detection
   sudo ethtool eth0

Related Topics
--------------

* :doc:`Network Types by Geographic Scope <network_types>`
* :doc:`Network Switch Types: Unmanaged to Layer 3 <network_switches>`
* :doc:`IP Addressing and Subnetting <ip>`
* :doc:`Network Ports and Sockets <ports>`
* :doc:`Domain Name System (DNS) <dns>`
* :doc:`Essential Network Troubleshooting Tools <network_troubleshooting_tools>`
