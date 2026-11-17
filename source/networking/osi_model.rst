.. _osi-model:

OSI Model and Network Communication
===================================

.. figure:: assets/osi-model-layer-stack.svg
   :alt: The OSI model shown as a seven-layer vertical stack from Application at the top to Physical at the bottom, alongside an encapsulation breakdown showing data payload wrapped in segment, packet, and frame headers.
   :align: center
   :width: 100%
   :class: topic-infographic

   Data flows down the OSI stack on transmission (encapsulation) and up during reception (decapsulation).

The **Open Systems Interconnection (OSI)** model is a conceptual 7-layer framework
established by the International Organization for Standardization (ISO). It explains
how diverse computing systems, operating systems, and network hardware communicate
across physical and logical boundaries.

While modern networks run on the pragmatic TCP/IP protocol suite rather than a pure
seven-layer implementation, the OSI model provides a universal technical vocabulary
and diagnostic framework for isolating network outages to specific functional layers.

The Seven OSI Layers: Functions, Protocols, and Ports
-----------------------------------------------------

.. list-table:: Comprehensive 7-Layer Functional Breakdown
   :header-rows: 1
   :widths: 10 18 36 36

   * - Layer
     - Layer Name
     - Primary Architectural Responsibility
     - Associated Protocols and Default Ports
   * - **7**
     - **Application**
     - Direct interface to end-user applications; provides standard protocols
       for web browsing, email delivery, file transfer, and name resolution.
     - HTTP (80), HTTPS (443), SMTP (25), DNS (53), FTP (20/21), POP3 (110),
       IMAP (143), SSH (22), DHCP (67/68).
   * - **6**
     - **Presentation**
     - Translates, serializes, compresses, and encrypts data to guarantee that
       information sent by one application is readable by another.
     - SSL / TLS encryption (port 443), MIME multipart email encoding,
       character sets (UTF-8, ASCII), JPEG / PNG media formatting.
   * - **5**
     - **Session**
     - Establishes, synchronizes, manages, and terminates conversational dialogues
       and persistent sessions between distributed applications.
     - PPTP (port 1723), NetBIOS Session Service (ports 137, 138, 139),
       RPC (Remote Procedure Call) session coordination.
   * - **4**
     - **Transport**
     - Delivers end-to-end data transfer between specific processes, manages
       port multiplexing, packet sequencing, flow control, and error recovery.
     - **TCP** (Reliable, connection-oriented, acknowledgments),
       **UDP** (Lightweight, connectionless, zero handshake),
       **SCTP** (Stream Control Transmission Protocol).
   * - **3**
     - **Network**
     - Manages logical addressing (IP addresses), path determination, packet
       forwarding, and routing across interconnected networks.
     - **IPv4** (32-bit), **IPv6** (128-bit), **ICMP** (Ping echo diagnostics),
       IGMP, IPsec, routing protocols (OSPF, BGP, RIP).
   * - **2**
     - **Data Link**
     - Transfers frames between directly connected adjacent network nodes on the
       same link; enforces hardware MAC addressing and detects physical errors.
     - **Ethernet** (IEEE 802.3), **Wi-Fi** (IEEE 802.11), **ARP** (Resolves IP
       to MAC), PPP, HDLC, VLAN tagging (802.1Q).
   * - **1**
     - **Physical**
     - Transmits raw, unstructured bit streams (0s and 1s) over physical cabling,
       optical fibers, or wireless radio frequency channels.
     - Copper twisted pair (Cat6a electrical voltages), Optical fiber (infrared
       laser light pulses), Wi-Fi radio frequencies, USB, RJ45 transceivers.

Protocol Data Units (PDU) Across the Stack
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

As application data travels down the stack, each layer wraps it in its own header,
producing a distinct **Protocol Data Unit (PDU)**:

1. **Application / Presentation / Session (Layers 7–5)**: Produces raw **Data** / Message payloads.
2. **Transport (Layer 4)**: Adds TCP/UDP headers containing source and destination ports, creating a **Segment** (TCP) or **Datagram** (UDP).
3. **Network (Layer 3)**: Adds IP headers containing source and destination IP addresses, creating a **Packet**.
4. **Data Link (Layer 2)**: Adds Ethernet headers containing source and destination MAC addresses and a Frame Check Sequence (FCS) trailer, creating a **Frame**.
5. **Physical (Layer 1)**: Converts frames into individual electrical, optical, or radio **Bits** transmitted across physical media.

.. _osi-vs-tcp-ip:

OSI Model vs. TCP/IP Model Mapping
----------------------------------

While the theoretical OSI model specifies seven strictly segregated tiers, the
practical **TCP/IP model** (also known as the Internet Protocol Suite) consolidates
these functions into **four operational layers**:

.. figure:: assets/osi-vs-tcp-ip-models.svg
   :alt: Architectural comparison and functional mapping between the 7 layers of the OSI model and the 4 practical layers of the TCP/IP protocol suite, showing protocols, ports, and data units.
   :align: center
   :width: 100%
   :class: topic-infographic

   The practical TCP/IP suite consolidates OSI Layers 7, 6, and 5 into a single Application Layer, and combines Layers 2 and 1 into Network Access.

.. list-table:: Architectural Layer Mapping
   :header-rows: 1
   :widths: 25 25 50

   * - OSI 7-Layer Model
     - TCP/IP 4-Layer Model
     - Real-World Functionality & Protocols
   * - **Application (Layer 7)**
     - \
     - In modern software, protocols like HTTP/2, HTTPS, and SSH handle their
   * - **Presentation (Layer 6)**
     - **Application Layer**
     - own data serialization (JSON/UTF-8), TLS encryption, and session cookies
   * - **Session (Layer 5)**
     - \
     - directly at the application level.
   * - **Transport (Layer 4)**
     - **Transport Layer**
     - Maps 1-to-1: Manages end-to-end socket communication, TCP handshakes,
       and UDP datagrams.
   * - **Network (Layer 3)**
     - **Internet Layer**
     - Maps 1-to-1: Governs logical IP addressing (IPv4/IPv6), packet routing,
       and ICMP diagnostics.
   * - **Data Link (Layer 2)**
     - \
     - Governs local link transmission, MAC addressing, hardware switches,
   * - **Physical (Layer 1)**
     - **Network Access Layer**
     - Ethernet cables (Cat6a), optical fiber (ONT), and Wi-Fi transceivers.

Troubleshoot from the Lowest Useful Boundary
--------------------------------------------

When diagnosing an outage, work systematically up from the lowest physical boundary
to avoid wasting hours debugging application code when a cable or route is down:

1. **Check Layer 1 & 2 (Link and MAC)**: Verify interface link state, carrier signal,
   and MAC addresses using ``ip link show`` or ``sudo ethtool <interface>``.
2. **Check Layer 3 (IP and Gateway)**: Verify IP address assignment, subnet mask,
   and default gateway routing using ``ip address show`` and ``ip route show``.
   Test basic ICMP reachability to the gateway using ``ping <gateway-ip>``.
3. **Check Layer 4 (Transport and Ports)**: Verify whether the remote port is listening
   and open using ``ss -ltnp`` locally or ``telnet <host> <port>`` / ``nc -zv <host> <port>``
   across the network.
4. **Check Layer 7 (Application and TLS)**: Inspect DNS resolution with ``dig <domain>``
   and validate application HTTP/HTTPS response codes and headers with ``curl -Iv https://<domain>``.

Related Topics
--------------

* :doc:`The Application Layer (Layer 7) <application_layer>`
* :doc:`TCP/IP Protocol Suite and Data Transmission <tcp_ip>`
* :doc:`Network Components and Infrastructure Devices <network_components>`
* :doc:`Network Ports and Sockets <ports>`
* :doc:`Difference Between Ping and Curl in Linux Networking <ping_vs_curl>`
* :doc:`Essential Network Troubleshooting Tools <network_troubleshooting_tools>`
