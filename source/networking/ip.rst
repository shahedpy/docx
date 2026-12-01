Internet Protocol (IP)
======================

The Internet Protocol is the core network-layer protocol in the TCP/IP model.
It is connectionless and best-effort, meaning delivery is attempted without a strict guarantee.

.. figure:: assets/ip-addressing-routing-map.svg
   :alt: A private IPv4 host sends packets through a LAN router performing NAT to a public address.
         Internet routers forward based on destination prefixes toward a destination interface. The
         sample 203.0.113.0/24 and 198.51.100.0/24 addresses are documentation-only ranges.
   :align: center
   :width: 100%
   :class: topic-infographic

   Addresses identify interfaces; routers forward toward destination prefixes.

Main tasks
----------

- **Addressing**: assigning unique addresses to interfaces.
- **Routing support**: enabling packet forwarding across interconnected networks.
- **Fragmentation (IPv4)**: splitting packets to fit path MTU constraints.

IP versions: IPv4 and IPv6
--------------------------

Every device connecting to an IP network requires a unique IP address to
communicate. Two versions exist in production today:

* **IPv4 (Internet Protocol version 4)**:
  A **32-bit numeric address** expressed in **dotted-decimal notation** as four decimal
  numbers (octets) separated by dots (e.g., ``123.89.46.72``). Each octet represents
  exactly 8 bits (1 byte), yielding a total address length of 4 bytes (32 bits).
  With 32 bits, IPv4 supports a theoretical maximum of :math:`2^{32} \approx 4.29\text{ billion}`
  unique addresses.

  .. code-block:: text

     IPv4 Address:       123    .    89    .    46    .    72
     Binary Breakdown: 01111011 . 01011001 . 00101110 . 01001000
     Byte Structure:    1 Byte     1 Byte     1 Byte     1 Byte  = 4 Bytes (32 Bits)

* **IPv6 (Internet Protocol version 6)**:
  A **128-bit hexadecimal address** written as eight groups of four hexadecimal digits
  separated by colons (e.g., ``2001:0db8:85a3:0000:0000:8a2e:0370:7334``). Developed to
  replace IPv4 following global address exhaustion, IPv6 supports :math:`2^{128} \approx 3.4 \times 10^{38}`
  unique addresses—an effectively inexhaustible pool.

Public and Private Addressing
-----------------------------

IPv4 address space is categorized into globally routable **Public** addresses
and reserved **Private** addresses governed by RFC 1918:

.. figure:: assets/rfc1918-private-vs-public-addressing.svg
   :alt: Architectural comparison of RFC 1918 non-routable private IP address ranges (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16), NAT gateway translation, public Internet routing, and loopback/APIPA reservations.
   :align: center
   :width: 100%
   :class: topic-infographic

   RFC 1918 private IP ranges isolate internal networks from public routing, requiring Network Address Translation (NAT) to access Internet destinations.

* **Public IP Addresses**: Globally unique numeric identifiers registered with
  and allocated by the Internet Assigned Numbers Authority (IANA) and regional
  internet registries (RIRs such as ARIN, RIPE, APNIC). Public addresses are
  directly routable across internet backbones. Examples include:

  * ``8.8.8.8`` and ``8.8.4.4`` (Google Public DNS)
  * ``1.1.1.1`` and ``1.0.0.1`` (Cloudflare DNS)
  * ``208.67.222.222`` (OpenDNS)

* **Private IP Addresses (RFC 1918)**: Reserved address blocks allocated for
  internal local area networks (LANs). Internet core routers drop packets with
  private source or destination addresses. They cannot be routed across the
  public internet without Network Address Translation (NAT):

  .. list-table::
     :widths: 20 30 25 25
     :header-rows: 1

     * - CIDR Block
       - Address Range
       - Network Capacity
       - Typical Use
     * - ``10.0.0.0/8``
       - ``10.0.0.0 – 10.255.255.255``
       - 1 Class A net (16,777,216 hosts)
       - Large enterprises, clouds, data centers
     * - ``172.16.0.0/12``
       - ``172.16.0.0 – 172.31.255.255``
       - 16 Class B nets (1,048,576 hosts)
       - Mid-sized corporate LANs, Docker subnets
     * - ``192.168.0.0/16``
       - ``192.168.0.0 – 192.168.255.255``
       - 256 Class C nets (65,536 hosts)
       - Home Wi-Fi routers, small branch offices

  * **Memory Anchor**: Remember the private ranges as:
    ``10`` (single ``/8`` block) | ``172.16–31`` (16 contiguous blocks) | ``192.168`` (home/office LANs).

Special and Reserved Addresses
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Beyond RFC 1918 private spaces, two reserved IPv4 ranges frequently appear in
network troubleshooting and diagnostic workflows:

* **Loopback (``127.0.0.0/8``)**: Directs network traffic back to the local
  originating host without placing packets on any physical wire. The most
  common address is ``127.0.0.1`` (``localhost``). Any packet sent to
  ``127.0.0.0/8`` remains purely within the local operating system network stack.
* **APIPA (Automatic Private IP Addressing, ``169.254.0.0/16``)**: If a client
  is configured to receive an IP address automatically via DHCP but fails to
  reach a DHCP server, the operating system self-assigns a link-local address
  in the ``169.254.x.x`` range. Seeing an APIPA address indicates a local DHCP
  failure or connectivity issue.

Static and Dynamic Addressing
-----------------------------

* **Static** addresses are assigned deliberately and remain stable until an
  administrator changes them. Servers, routers, printers, and other important
  infrastructure often use static addressing or DHCP reservations.
* **Dynamic** addresses are assigned automatically, usually by DHCP, and may
  change over time. Laptops, phones, and other client devices commonly use
  dynamic addressing.

.. _ipv4-address-classes:

IPv4 Address Classes and Network Ranges
---------------------------------------

.. figure:: assets/ipv4-address-classes-and-ranges.svg
   :alt: Architectural diagram of IPv4 Address Classes A through E, 32-bit address space allocation bar, default subnet masks, leading bit boundaries, network capacity, and CIDR modernization.
   :align: center
   :width: 100%
   :class: topic-infographic

   Classful architecture partitioned the 32-bit IPv4 space into Classes A through E based on leading bits, establishing historical network scales and default subnet masks.

Historical IPv4 architecture divided the 32-bit address space into five distinct
categories known as **Classes A through E**. Although Classless Inter-Domain
Routing (CIDR) replaced rigid class boundaries in 1993, classful concepts remain
foundational for understanding default subnet masks, legacy networking equipment, and
IP address allocation history.

Address Classes Overview
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :widths: 10 24 16 12 10 20 24
   :header-rows: 1

   * - Class
     - Address Range
     - Default Mask
     - First Octet
     - Leading Bits
     - Usable Capacity
     - Primary Purpose
   * - **Class A**
     - ``1.0.0.0 – 126.255.255.255``
     - ``/8`` (``255.0.0.0``)
     - 1 – 126
     - ``0``
     - 16,777,214 hosts (126 nets)
     - Very large networks (~16.7M hosts/net)
   * - **Class B**
     - ``128.0.0.0 – 191.255.255.255``
     - ``/16`` (``255.255.0.0``)
     - 128 – 191
     - ``10``
     - 65,534 hosts (16,384 nets)
     - Medium-sized networks (65,534 hosts/net)
   * - **Class C**
     - ``192.0.0.0 – 223.255.255.255``
     - ``/24`` (``255.255.255.0``)
     - 192 – 223
     - ``110``
     - 254 hosts (2,097,152 nets)
     - Small networks (254 hosts/net)
   * - **Class D**
     - ``224.0.0.0 – 239.255.255.255``
     - None (no host bits)
     - 224 – 239
     - ``1110``
     - Dynamic Multicast Groups
     - Multicast group streaming & protocols
   * - **Class E**
     - ``240.0.0.0 – 255.255.255.255``
     - Reserved / Undefined
     - 240 – 255
     - ``1111``
     - Experimental Space
     - Experimental and research space

Key Architectural Details
~~~~~~~~~~~~~~~~~~~~~~~~~

* **Class A**: With an 8-bit network prefix (where the first bit is always ``0``),
  only 126 Class A network numbers exist (``1.0.0.0`` through ``126.0.0.0``).
  Each network accommodates :math:`2^{24} - 2 = 16,777,214` usable host addresses.
  Address block ``127.0.0.0/8`` is strictly reserved for host loopback.
* **Class B**: With a 16-bit network prefix (leading bits ``10``), 16,384 Class B
  networks exist. Each accommodates :math:`2^{16} - 2 = 65,534` usable hosts.
  Originally allocated to regional telecommunications carriers and large
  universities.
* **Class C**: With a 24-bit network prefix (leading bits ``110``), over 2 million
  Class C networks exist. Each accommodates :math:`2^8 - 2 = 254` usable hosts.
  Forms the baseline design for small business LANs and home routers.
* **Class D (Multicast)**: Packets addressed to a Class D IP are transmitted to
  dynamic groups of receivers rather than an individual node. Examples include
  routing protocol updates (OSPF on ``224.0.0.5``, RIPv2 on ``224.0.0.9``) and
  video streaming multicast trees. Class D addresses do not use subnet masks.
* **Class E (Experimental)**: Designated for experimental and future development
  by IETF RFC 1112. Commercial internet routers drop Class E traffic by default.
  The highest address, ``255.255.255.255``, is reserved as the local link
  broadcast address.

Quick Memory Trick
~~~~~~~~~~~~~~~~~~

.. list-table::
   :widths: 15 20 65
   :header-rows: 1

   * - Class
     - 1st Octet
     - Mental Model / Memory Anchor
   * - **A**
     - ``1 – 126``
     - **Large Networks** (Default ``/8`` mask)
   * - **B**
     - ``128 – 191``
     - **Medium Networks** (Default ``/16`` mask)
   * - **C**
     - ``192 – 223``
     - **Small Networks** (Default ``/24`` mask)
   * - **D**
     - ``224 – 239``
     - **Multicast Groups** (One-to-many delivery)
   * - **E**
     - ``240 – 255``
     - **Experimental** (Research & link broadcast)

Binary Derivation of Class Boundaries
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The numerical ranges of IPv4 address classes are not arbitrary; they are derived
directly from the **leading bits** of the first octet. Every octet consists of 8 bits
with positional binary weights corresponding to powers of 2:

.. code-block:: text

   Bit Position:   2^7    2^6    2^5    2^4    2^3    2^2    2^1    2^0
   Decimal Value: (128)  (64)   (32)   (16)    (8)    (4)    (2)    (1)

* **Class A (Leading bit: ``0``)**:
  First octet binary spans ``00000000`` to ``01111111`` (:math:`0` to :math:`127`).
  Excluding reserved network ``0.0.0.0`` (unspecified address) and ``127.0.0.0/8``
  (loopback), the usable range is **1 – 126**.
* **Class B (Leading bits: ``10``)**:
  First octet binary spans ``10000000`` to ``10111111`` (:math:`128` to :math:`128 + 63 = 191`).
  The range is **128 – 191**.
* **Class C (Leading bits: ``110``)**:
  First octet binary spans ``11000000`` to ``11011111`` (:math:`192` to :math:`192 + 31 = 223`).
  The range is **192 – 223**.
* **Class D (Leading bits: ``1110``)**:
  First octet binary spans ``11100000`` to ``11101111`` (:math:`224` to :math:`224 + 15 = 239`).
  The range is **224 – 239** (Multicast).
* **Class E (Leading bits: ``1111``)**:
  First octet binary spans ``11110000`` to ``11111111`` (:math:`240` to :math:`240 + 15 = 255`).
  The range is **240 – 255** (Experimental/Research).

Special IP Addresses: Loopback and Default Route
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **``0.0.0.0`` (Default Route / Unspecified)**: In routing tables, ``0.0.0.0/0`` denotes
  the default route (matching all destination networks). When used as a service binding
  (``0.0.0.0``), it instructs a daemon to listen across all network interfaces.
* **``127.0.0.0/8`` (Loopback / localhost)**: Any packet sent to ``127.x.x.x`` (most
  commonly ``127.0.0.1``) loops back directly into the local operating system network stack
  without ever being transmitted onto a physical wire. This allows software developers to test
  network applications locally without needing an external network connection or active router.

Network ID vs. Host ID: The Routing Rule
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every IPv4 address contains two distinct logical parts: a **Network ID** and a **Host ID**.
The relationship between Network IDs dictates how devices communicate physically:

1. **Direct Connection (Same Network ID)**:
   Devices configured with the **same Network ID** reside on the same broadcast domain.
   They can communicate **directly via a Layer 2 switch** using ARP frame delivery
   without ever invoking a router.
2. **Router Requirement (Different Network IDs)**:
   Devices configured with **different Network IDs** reside on separate logical networks.
   They **cannot communicate directly** through a switch; all packets between them must be
   transmitted to a **Layer 3 router (Default Gateway)** to be routed.

.. legacy-anchor:: interview-tip-why-classful-addressing-matters-in-the-cidr-era

Classful Addressing in the CIDR Era
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Classful addressing provides historical context for subnetting, private address
blocks, and legacy routing protocols. Modern routing uses CIDR prefixes.

1. **Subnetting Math and Default Masks**: Subnet calculations frequently start
   from a classful reference. Subnetting a historical Class C
   network into four equal subnets starts with a ``/24`` prefix
   (yielding four ``/26`` subnets with 62 usable hosts each).
2. **RFC 1918 Private Block Structure**: The three private IP ranges mirror
   the original classes: one Class A network (``10.0.0.0/8``), 16 Class B
   networks (``172.16.0.0/12``), and 256 Class C networks (``192.168.0.0/16``).
3. **Legacy Equipment and Routing Protocols**: Early distance-vector routing
   protocols (such as RIPv1 and original IGRP) were **classful**: they did not
   transmit subnet mask information within route advertisements and inferred
   the mask strictly from the first octet.
4. **Boundary Recognition**: Identifying loopback (``127.0.0.1``), APIPA
   (``169.254.x.x``), and multicast (``224.x.x.x``) at a glance is an essential
   diagnostic skill during live incident triage.

.. _cidr-notation:

CIDR (Classless Inter-Domain Routing) and Prefix Notation
---------------------------------------------------------

.. figure:: assets/cidr-notation-fundamentals.svg
   :alt: Guide to CIDR notation, prefix lengths, subnet masks, small office LAN topology, and practical network sizing.
   :align: center
   :width: 100%
   :class: topic-infographic

   CIDR notation appends a slash and prefix length to an IP address, defining the exact network-to-host boundary without requiring a separate subnet mask.

Classless Inter-Domain Routing (CIDR, introduced in RFC 1519 and updated in RFC
4632) replaced fixed address classes with flexible, prefix-based subnetting. In
CIDR notation, an IP address is appended with a forward slash (``/``) followed by
a decimal number specifying the **prefix length**—the count of contiguous leading
binary 1s in the subnet mask.

.. legacy-anchor:: how-to-read-cidr-notation

CIDR Notation
~~~~~~~~~~~~~

Instead of writing an IP address and its subnet mask separately, CIDR combines
both into a single, compact expression:

.. code-block:: text

   Notation:        192.168.1.10  /  24
                    \__________/     \/
                     IP Address    CIDR Prefix (Network Bits)

* **IP Address**: The 32-bit address assigned to the host network interface.
* **Prefix Length (``/24``)**: Indicates that the first **24 bits** belong to the
  network portion, leaving the remaining **8 bits** (:math:`32 - 24 = 8`) for host
  addressing.
* **Corresponding Mask**: A prefix of ``/24`` translates in binary to 24 ones
  followed by 8 zeros: ``11111111.11111111.11111111.00000000``, which equals
  the dotted-decimal mask ``255.255.255.0``.

.. legacy-anchor:: what-does-the-slash-number-mean

Prefix Length and the Network Boundary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every IPv4 address contains exactly 32 bits. The slash number defines the
division between network and host:

.. math::

   \text{Host Bits } (h) = 32 - \text{Prefix Length}

The usable host capacity for any CIDR subnet is calculated by:

.. math::

   \text{Usable Hosts} = 2^h - 2

Two addresses are always reserved and cannot be assigned to individual hosts: the
**Network ID** (all host bits equal ``0``) and the **Broadcast Address** (all
host bits equal ``1``).

Key examples of prefix lengths in production:

* **``/24`` (Standard LAN Subnet)**: 24 network bits, 8 host bits. Yields
  :math:`2^8 - 2 = 254` usable host addresses.
* **``/30`` (Point-to-Point Router Links)**: 30 network bits, 2 host bits.
  Yields :math:`2^2 - 2 = 2` usable addresses, ideal for connecting two router
  interfaces without wasting address space.
* **``/32`` (Host Route / Loopback Interface)**: 32 network bits, 0 host bits.
  Specifies one single, exact IP address with no subnet space. Used in routing
  tables for loopback interfaces and direct host routes.

Common CIDR Prefixes and Subnet Masks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :widths: 12 24 14 14 16 20
   :header-rows: 1

   * - CIDR Prefix
     - Subnet Mask
     - Network Bits
     - Host Bits
     - Usable Hosts
     - Standard Deployment
   * - **``/8``**
     - ``255.0.0.0``
     - 8
     - 24
     - 16,777,214
     - Large cloud VPCs, major ISPs
   * - **``/16``**
     - ``255.255.0.0``
     - 16
     - 16
     - 65,534
     - Enterprise campus networks
   * - **``/24``**
     - ``255.255.255.0``
     - 24
     - 8
     - 254
     - Small office / home LANs
   * - **``/27``**
     - ``255.255.255.224``
     - 27
     - 5
     - 30
     - Branch office subnets, DMZs
   * - **``/28``**
     - ``255.255.255.240``
     - 28
     - 4
     - 14
     - Small server farm racks
   * - **``/29``**
     - ``255.255.255.248``
     - 29
     - 3
     - 6
     - Public static IP blocks from ISPs
   * - **``/30``**
     - ``255.255.255.252``
     - 30
     - 2
     - 2
     - Point-to-point router links
   * - **``/32``**
     - ``255.255.255.255``
     - 32
     - 0
     - 1
     - Single host route / Loopback IP

Practical Architecture: Small Office Network Walkthrough
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Consider a small office deploying a single local area network using the CIDR block
``192.168.10.0/24``:

.. list-table::
   :widths: 30 70
   :header-rows: 1

   * - Network Parameter
     - Configured Value
   * - **CIDR Subnet**
     - ``192.168.10.0/24``
   * - **Subnet Mask**
     - ``255.255.255.0``
   * - **Network Address (ID)**
     - ``192.168.10.0`` (All 8 host bits = ``0``)
   * - **Broadcast Address**
     - ``192.168.10.255`` (All 8 host bits = ``1``)
   * - **Usable Host Range**
     - ``192.168.10.1`` through ``192.168.10.254``
   * - **Total Usable Capacity**
     - :math:`2^8 - 2 = 254` host devices

Device Addressing and Local Switching
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Default Gateway (Router Interface)**: ``192.168.10.1/24``
* **Workstation 1 (Sales)**: ``192.168.10.10/24``
* **Workstation 2 (Accounts)**: ``192.168.10.11/24``
* **Workstation 3 (HR)**: ``192.168.10.12/24``
* **Workstation 4 (Admin)**: ``192.168.10.13/24``

Because all four workstations and the router share the identical network prefix
(``192.168.10.0/24``), their bitwise logical ``AND`` evaluations match. When
Workstation 1 transmits data to Workstation 2, traffic flows directly across the
local Layer 2 switch using ARP resolution—the router is never invoked. The router
interface (``192.168.10.1``) is only contacted when a host needs to exit the subnet
to reach the external internet.

Practical Subnetting Walkthrough: Partitioning 192.168.1.0/24 into 4 Subnets
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **subnet** (subnetwork) is a smaller, logically segmented network created inside
a larger network block. Subnetting improves routing efficiency, enhances security
by isolating departmental broadcast domains, and prevents broadcast storm degradation.

.. figure:: assets/ipv4-subnetting-practical-partition.svg
   :alt: Visual guide to partitioning 192.168.1.0/24 into four /26 subnets of 64 addresses each, showing network IDs, usable host ranges, broadcast addresses, and departmental assignments.
   :align: center
   :width: 100%
   :class: topic-infographic

   Partitioning a /24 address block into four /26 subnets borrows 2 bits from the host portion, yielding 62 usable addresses per department.

Walkthrough Scenario
^^^^^^^^^^^^^^^^^^^^

Assume an organization possesses the single Class C network block ``192.168.1.0/24``
(yielding 256 total IP addresses spanning ``192.168.1.0`` through ``192.168.1.255``).
The goal is to divide this single network into **4 equal subnets** to isolate departmental
traffic for printers, staff computers, Wi-Fi endpoints, and internal servers.

Step 1: Calculate the Borrowed Subnet Bits
""""""""""""""""""""""""""""""""""""""""""""""""""

To create 4 subnets, find the power of 2 that satisfies :math:`2^s \ge 4`:

.. math::

   2^2 = 4 \implies s = 2 \text{ bits borrowed}

Borrowing 2 bits from the 8-bit host portion increases the prefix length from ``/24`` to ``/26``
(:math:`24 + 2 = 26`). The new subnet mask is:

.. code-block:: text

   Binary Mask:  11111111 . 11111111 . 11111111 . 11000000
   Decimal Mask:    255   .    255   .    255   .   192   (CIDR: /26)

With 2 bits borrowed, :math:`32 - 26 = 6` host bits remain. Each subnet has:

* **Total IP Addresses**: :math:`2^6 = 64` addresses per subnet.
* **Usable Host Capacity**: :math:`2^6 - 2 = 62` usable host devices per subnet.
* **Block Size (Magic Number)**: :math:`256 - 192 = 64`. Network IDs increment by 64.

Step 2: Define Subnet Boundaries and Assignments
""""""""""""""""""""""""""""""""""""""""""""""""

.. list-table:: Departmental Subnet Allocations
   :header-rows: 1
   :widths: 15 22 26 15 22

   * - Subnet
     - CIDR Prefix
     - Usable Host Range
     - Broadcast IP
     - Department Assignment
   * - **Subnet 1**
     - ``192.168.1.0/26``
     - ``192.168.1.1 – 192.168.1.62``
     - ``192.168.1.63``
     - Office Printers
   * - **Subnet 2**
     - ``192.168.1.64/26``
     - ``192.168.1.65 – 192.168.1.126``
     - ``192.168.1.127``
     - Staff Workstations
   * - **Subnet 3**
     - ``192.168.1.128/26``
     - ``192.168.1.129 – 192.168.1.190``
     - ``192.168.1.191``
     - Wi-Fi Access Endpoints
   * - **Subnet 4**
     - ``192.168.1.192/26``
     - ``192.168.1.193 – 192.168.1.254``
     - ``192.168.1.255``
     - Internal Servers

CIDR Prefix and Class Relationship Reference
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table:: CIDR Prefixes, Netmasks, and Historical Class Relations
   :header-rows: 1
   :widths: 14 26 18 20 22

   * - CIDR Prefix
     - Netmask
     - Total Addresses
     - Relation to Class
     - Architectural Note
   * - ``/32``
     - ``255.255.255.255``
     - 1
     - Class C / 256
     - Single host in a network / loopback
   * - ``/26``
     - ``255.255.255.192``
     - 64
     - Class C / 4
     - Departmental subnet (62 usable hosts)
   * - ``/25``
     - ``255.255.255.128``
     - 128
     - Class C / 2
     - Half Class C network (126 usable hosts)
   * - ``/24``
     - ``255.255.255.0``
     - 256
     - Class C
     - Standard LAN (254 usable hosts)
   * - ``/23``
     - ``255.255.254.0``
     - 512
     - Class C * 2
     - Dual aggregated Class C networks
   * - ``/16``
     - ``255.255.0.0``
     - 65,536
     - Class B
     - Enterprise campus network
   * - ``/8``
     - ``255.0.0.0``
     - 16,777,216
     - Class A
     - Cloud provider VPC / carrier block

Real-World Value: Why CIDR Matters
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Instant Subnet Sizing**: Systems administrators can evaluate network scope
   immediately without converting dotted-decimal masks to binary on paper. For
   example, encountering ``10.1.1.5/16`` reveals in seconds that the network
   boundary is ``10.1.0.0`` with mask ``255.255.0.0`` and capacity for 65,534
   hosts.
2. **Route Summarization (Supernetting)**: Before CIDR, internet routers had to
   maintain individual routing table entries for every single Class C network.
   With CIDR, upstream internet service providers summarize multiple contiguous
   subnets into a single route advertisement (for instance, aggregating four
   ``/24`` blocks into one ``/22`` advertisement), dramatically slowing the
   growth of global BGP routing tables.
3. **Elimination of Address Exhaustion**: Instead of granting a company an entire
   Class B network (65,534 addresses) when they only need 500, a network
   engineer assigns a ``/23`` block (510 usable hosts), conserving precious
   IPv4 address space.

Key Takeaways
~~~~~~~~~~~~~

* CIDR notation appends a slash (``/``) and a decimal prefix length to an IP address.
* The prefix length specifies the number of leading network bits in the subnet mask.
* Remaining host bits equal :math:`32 - \text{Prefix}`.
* Usable capacity equals :math:`2^{\text{host bits}} - 2`.
* CIDR makes IP planning concise, flexible, and efficient across both cloud VPCs
  and physical enterprise LANs.

.. _ipv4-fundamentals:

IPv4 Fundamentals: Addressing, Subnetting, and Default Gateways
---------------------------------------------------------------

.. figure:: assets/ipv4-fundamentals-and-subnetting.svg
   :alt: Visual guide to IPv4 structure, 32-bit dotted-decimal octets, network portion vs host portion, subnet mask binary boundary, default gateway routing, and local versus remote subnet packet forwarding logic.
   :align: center
   :width: 100%
   :class: topic-infographic

   IPv4 partitions 32 bits into a network prefix and host identifier, using the subnet mask to determine whether to deliver locally or route via the default gateway.

Understanding IPv4 addressing and packet delivery is a core requirement for IT
support specialists, systems administrators, and network engineers. Five
fundamental concepts govern how devices are addressed and how packets travel
across local networks and the internet:

1. IPv4 Structure (32 Bits / 4 Octets)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An IPv4 address is a 32-bit numeric identifier assigned to a network interface.
For human readability, it is expressed in **dotted-decimal notation**: four 8-bit
segments (octets or bytes) separated by decimal points:

.. code-block:: text

   Dotted Decimal:    192    .    168    .     1     .    10
   Binary Octets:   11000000 . 10101000 . 00000001 . 00001010
   Bit Length:       8 bits     8 bits     8 bits     8 bits   (Total = 32 bits)

Because each octet contains 8 bits, its value ranges from ``0`` (``00000000``)
to ``255`` (``11111111``). The total theoretical address space comprises
:math:`2^{32} \approx 4,294,967,296` unique addresses (spanning ``0.0.0.0``
through ``255.255.255.255``).

.. legacy-anchor:: network-portion-which-network

2. Network Portion
~~~~~~~~~~~~~~~~~~

The **Network Portion** consists of the leading contiguous bits that identify
the specific logical network or broadcast domain where the device is located.

* **Purpose**: Analogous to a street name in a physical postal mailing address.
* **Shared Prefix**: All devices connected to the same physical or virtual LAN
  must share the exact same network portion.
* **Routing**: Routers inspect only the network portion of an IP address to make
  forwarding decisions across the internet.

.. legacy-anchor:: host-portion-which-device

3. Host Portion
~~~~~~~~~~~~~~~

The **Host Portion** consists of the remaining bits that identify a specific
device or interface on that subnet.

* **Purpose**: Analogous to the specific house or apartment number on that street.
* **Uniqueness**: Must be strictly unique among all peers on that local network
  to prevent IP conflicts.
* **Reserved Addresses**:

  * **Network ID (All Host Bits = 0)**: Represents the entire subnet (e.g.,
    ``192.168.1.0/24``). Cannot be assigned to any individual host.
  * **Broadcast Address (All Host Bits = 1)**: Transmits packets to all devices
    on that subnet simultaneously (e.g., ``192.168.1.255/24``). Cannot be
    assigned to an individual host.
  * **Usable Host Capacity**: For a subnet with :math:`h` host bits, the usable
    capacity is :math:`2^h - 2` (subtracting the Network ID and Broadcast).

4. Subnet Mask and CIDR Notation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Subnet Mask** defines the precise boundary separating the network portion
from the host portion within the 32-bit address.

* **Binary Representation**: A contiguous sequence of binary 1s (denoting
  network bits) followed by a contiguous sequence of binary 0s (denoting
  host bits).
* **CIDR Suffix**: The number after the slash (e.g., ``/24``) indicates the count
  of leading 1s in the mask:

.. code-block:: text

   IP Address:     192.168.1.10
   Subnet Mask:    255.255.255.0  (CIDR: /24)
   Mask Binary:    11111111.11111111.11111111 . 00000000
                   <---- Network: 24 bits ----> <Host: 8b>

For ``/24``, the host portion has 8 bits, yielding :math:`2^8 - 2 = 254` usable
host addresses (``192.168.1.1`` through ``192.168.1.254``).

5. Default Gateway ("Exit to Other Networks")
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Default Gateway** is the local router or Layer 3 switch interface on the
subnet that forwards traffic destined for outside networks.

* **Role**: Hosts on a local LAN can only deliver frames directly to neighbors
  sharing their subnet. To communicate with any remote host (e.g., on another
  corporate subnet or on the public Internet), the host transmits the packet to
  its default gateway.
* **Typical Assignment**: On a ``192.168.1.0/24`` LAN, the router typically uses
  the first usable address (``192.168.1.1``) or last usable address
  (``192.168.1.254``) as the default gateway.

Quick Memory Matrix
~~~~~~~~~~~~~~~~~~~

.. list-table::
   :widths: 22 78
   :header-rows: 1

   * - Concept
     - Mental Model / Memory Anchor
   * - **IPv4**
     - **32 Bits / 4 Octets** (Dotted decimal, 0–255 per octet).
   * - **Network Portion**
     - *"Which Network?"* (Identifies the subnet/broadcast domain).
   * - **Host Portion**
     - *"Which Device?"* (Identifies the specific interface on that subnet).
   * - **Subnet Mask**
     - **The Boundary Line** (Separates network 1s from host 0s).
   * - **Default Gateway**
     - **Exit Door** (The local router interface leading to outside networks).

.. legacy-anchor:: interview-question-how-does-a-host-decide-to-use-the-default-gateway

Local Delivery and Default Gateway Selection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The host does not blindly send every packet to the router. Instead, it evaluates
a mathematical decision algorithm:

**Step 1: Bitwise AND Evaluation**
  The originating host takes the **Destination IP Address** and applies a
  bitwise logical ``AND`` operation with its own configured **Subnet Mask**:

  .. code-block:: text

     Destination Subnet = (Destination IP) AND (Local Subnet Mask)

**Step 2: Comparison with Local Network ID**
  The host compares the resulting subnet with its own configured Network ID:

  **Case A: Match (Same Subnet / Local Delivery)**
    If the resulting subnet matches the host's own local network (e.g., both
    evaluate to ``192.168.1.0``):

    * The target is on the **local LAN**.
    * The host inspects its local **ARP Cache** for the target's MAC address.
    * If unmapped, it broadcasts an **ARP Request** (``Who has 192.168.1.50? Tell 192.168.1.10``).
    * It encapsulates the packet in an Ethernet frame with the **Target's MAC**
      as the destination MAC and sends it directly via the local Layer 2 switch.

  **Case B: Mismatch (Remote Subnet / Routed Delivery)**
    If the resulting subnet differs (e.g., destination ``10.0.0.5`` or ``8.8.8.8``
    evaluates to a foreign subnet):

    * The target is **off-subnet**. Direct Layer 2 delivery is impossible.
    * The host encapsulates the packet using a split addressing approach:
      Layer 3 destination IP remains the remote target IP (``10.0.0.5``), while
      Layer 2 destination MAC is set to the default gateway's MAC address
      (resolved via ARP for ``192.168.1.1``).
    * The frame travels to the default gateway router, which strips the Layer 2
      frame, inspects the Layer 3 destination IP, consults its routing table,
      and forwards the packet across the next hop.

DHCP and default routes
-----------------------

The Dynamic Host Configuration Protocol (DHCP) can provide a host with an IP
address, subnet prefix, lease duration, default gateway, and DNS resolver
addresses. A lease is time-limited and renewed by the client. DHCP simplifies
address management, while reservations can keep selected devices at stable
addresses without manually configuring every client.

On a typical IPv4 LAN, the DHCP exchange is often summarized as Discover,
Offer, Request, and Acknowledgment (DORA). The exact exchange may vary when a
relay or an existing lease is involved. A DHCP server and the default gateway
may be separate devices.

Inspect address and route configuration on Linux with:

.. code-block:: console

   ip address
   ip route

The default route is commonly displayed as ``default via <gateway> dev
<interface>``. A host may have multiple routes or policy rules, so the route
for a particular destination is more informative than assuming all traffic
uses one interface.

NAT
---

Network Address Translation (NAT) rewrites address information as traffic
crosses a device. Home routers commonly use many-to-one source NAT, also
called NAPT or PAT, to let private IPv4 hosts share a public address by
tracking transport ports. NAT is not itself a firewall or a substitute for
access-control rules. It is also not required for IPv6 communication in
general.

Check the Public IPv4 Address
-----------------------------

To see the IPv4 address an external service observes for outbound requests:

.. code-block:: console

   curl -4 https://checkip.amazonaws.com

The result is the public egress address seen by that service. It may belong to
a router, VPN, proxy, or carrier-grade NAT gateway rather than directly to the
local host.
