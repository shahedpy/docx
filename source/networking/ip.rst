Internet Protocol (IP)
======================

The Internet Protocol is the core network-layer protocol in the TCP/IP model.
It is connectionless and best-effort, meaning delivery is attempted without a strict guarantee.
An **IP address** is a logical identifier assigned to a network interface.
An interface can have several IP addresses. Routers use the destination address
to select a route, and private networks can reuse the same address ranges.
For link-layer addressing, see :ref:`mac-addresses`.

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

- **Addressing** associates IP addresses with interfaces.
- **Routing support**: enabling packet forwarding across interconnected networks.
- **Fragmentation (IPv4)**: splitting packets to fit path MTU constraints.

IP versions: IPv4 and IPv6
--------------------------

.. list-table::
   :header-rows: 1

   * - Feature
     - IPv4
     - IPv6
   * - Address length
     - 32 bits
     - 128 bits
   * - Written format
     - Four decimal octets separated by dots
     - Eight hexadecimal groups separated by colons before compression
   * - Example
     - ``192.0.2.10``
     - ``2001:db8::10``
   * - Theoretical address space
     - :math:`2^{32} \approx 4.29\text{ billion}`
     - :math:`2^{128} \approx 3.4 \times 10^{38}`

IPv4 octets range from 0 to 255. The :ref:`ipv4-fundamentals` section shows
their binary representation. In IPv6, leading zeros within a group can be
omitted and ``::`` can compress one run of all-zero groups. The full form of
``2001:db8::10`` is ``2001:0db8:0000:0000:0000:0000:0000:0010``.
Both address spaces include blocks reserved for special uses.

Public and Private Addressing
-----------------------------

**Public IPv4 addresses** can be routed on the internet. **Private IPv4
addresses** from RFC 1918 can be reused within private networks. Special-use
addresses, such as loopback and link-local, have their own rules.

.. figure:: assets/rfc1918-private-vs-public-addressing.svg
   :alt: Architectural comparison of RFC 1918 non-routable private IP address ranges (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16), NAT gateway translation, public Internet routing, and loopback/APIPA reservations.
   :align: center
   :width: 100%
   :class: topic-infographic

   A gateway commonly uses NAT when private IPv4 hosts access the public internet.

* **Public IP Addresses**: Globally unique numeric identifiers registered with
  and allocated by the Internet Assigned Numbers Authority (IANA) and regional
  internet registries (RIRs such as ARIN, RIPE, APNIC). An ISP or cloud provider
  can assign a public address to a customer. A public address can be reachable
  when a route exists and firewalls permit the traffic. Examples include:

  * ``8.8.8.8`` and ``8.8.4.4`` (Google Public DNS)
  * ``1.1.1.1`` and ``1.0.0.1`` (Cloudflare DNS)
  * ``208.67.222.222`` (OpenDNS)

* **Private IP Addresses (RFC 1918)**: Reusable for internal networks and
  routable between private subnets, including over private links and VPNs.
  Administrators can configure them manually or assign them through
  :ref:`dhcpv4`. These ranges have no global internet routes:

  .. list-table::
     :widths: 20 30 25 25
     :header-rows: 1

     * - CIDR Block
       - Address Range
       - Network Capacity
       - Typical Use
     * - ``10.0.0.0/8``
       - ``10.0.0.0 – 10.255.255.255``
       - 16,777,216 total addresses
       - Large enterprises, clouds, data centers
     * - ``172.16.0.0/12``
       - ``172.16.0.0 – 172.31.255.255``
       - 1,048,576 total addresses
       - Mid-sized corporate LANs, Docker subnets
     * - ``192.168.0.0/16``
       - ``192.168.0.0 – 192.168.255.255``
       - 65,536 total addresses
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

The four octets describe how an IPv4 address is written. The subnet prefix
describes how that address is divided for routing.

1. IPv4 Structure (32 Bits / 4 Octets)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Each decimal number in an address represents one 8-bit octet. In
``192.168.1.10``, the last octet is ``00001010`` in binary because
:math:`10 = 8 + 2`. The dots separate octets in the written address.
A subnet prefix can end in the middle of an octet.

.. legacy-anchor:: network-portion-which-network

2. Network Portion
~~~~~~~~~~~~~~~~~~

The leading bits form the **network prefix**. Interfaces in the same IP
subnet share that prefix. An Ethernet link can carry more than one IP subnet.
Routers compare the destination IP address with prefixes in the routing table.

.. legacy-anchor:: host-portion-which-device

3. Host Portion
~~~~~~~~~~~~~~~

The remaining bits identify an interface within the subnet. In an ordinary
broadcast subnet, all-zero host bits identify the network address and all-one
host bits identify the subnet broadcast address. A subnet with :math:`h` host
bits therefore has :math:`2^h - 2` usable host addresses under those rules.
See :ref:`cidr-notation` for the special-purpose ``/31`` and ``/32`` prefixes.

.. _ipv4-subnet-mask:

4. Subnet Mask and CIDR Notation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An IPv4 **subnet mask** is a 32-bit value. Leading ones mark the network bits
and trailing zeros mark the host bits. The CIDR prefix length counts the
leading ones. A bitwise AND between the address and mask gives the network
address.

.. figure:: assets/ipv4-fundamentals-and-subnetting.svg
   :alt: Four octets show 192.168.1.10 and the 255.255.255.0 subnet mask in decimal
         and binary. The first 24 bits form the network prefix and the final 8
         bits form the host portion.
   :align: center
   :width: 100%
   :class: topic-infographic

   The first three mask octets are all ones, so ``/24`` preserves the first
   three address octets when calculating the network address.

.. legacy-anchor:: default-gateway-exit-to-other-networks

.. _ipv4-default-gateway:

Default Gateway
~~~~~~~~~~~~~~~

A **default gateway** is the next-hop router used by a default route.
In IPv4, the default route is ``0.0.0.0/0``. The host uses this route when
no more specific route matches the destination. A VPN or a second router
can provide a more specific route to an off-link destination. On a typical
Ethernet LAN, the gateway's interface has a reachable local IP address.

.. legacy-anchor:: quick-memory-matrix

IPv4 Configuration Example
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Setting
     - Example
   * - Host address and prefix
     - ``192.168.1.10/24``
   * - Subnet mask
     - ``255.255.255.0``
   * - Network address
     - ``192.168.1.0``
   * - Subnet broadcast address
     - ``192.168.1.255``
   * - Usable host addresses
     - ``192.168.1.1`` through ``192.168.1.254`` (254 addresses)
   * - Configured default gateway
     - ``192.168.1.1``

.. legacy-anchor:: interview-question-how-does-a-host-decide-to-use-the-default-gateway

Local Delivery and Default Gateway Selection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For the example above, assume the host has a connected ``192.168.1.0/24``
route and a default route via ``192.168.1.1``.

.. figure:: assets/default-gateway-route-selection.svg
   :alt: A laptop at 192.168.1.10/24 sends a frame directly to the printer at
         192.168.1.50 when the connected route matches. For remote IP
         203.0.113.20, the first frame goes to gateway 192.168.1.1, which
         forwards the packet toward the remote network.
   :align: center
   :width: 100%
   :class: topic-infographic

   The destination IP identifies the endpoint. The first Ethernet frame
   uses the MAC address of whichever device receives it on the local link.

* **On-link destination.** For ``192.168.1.50``, the connected ``/24`` is
  the longest match. The host uses ARP to find the printer's MAC address
  if it is absent from the neighbor cache, then sends the frame to the printer.
* **Default route.** For ``203.0.113.20``, only ``/0`` matches in this
  example. The host resolves the gateway's MAC address using ARP and sends
  the frame to the gateway with ``203.0.113.20`` as the destination IP.
  The gateway makes its own route lookup and wraps the packet in a new
  frame for the next link. See :ref:`mac-addresses` for the distinction.

DHCP and default routes
-----------------------

:ref:`dhcpv4` can supply the address, subnet mask, default gateway, and DNS
resolvers. Those settings can also be configured manually.

On Linux, inspect your interface configuration and ask the kernel which route
it would use for a destination. These example lookups use the routing table
without sending packets. Substitute addresses for your own network when
comparing an on-link destination with a remote destination.

.. code-block:: bash

   ip -4 address show
   ip -4 route show
   ip -4 route get 192.168.1.50
   ip -4 route get 203.0.113.20

In the example, the printer's route names the output interface directly.
The remote route shows ``via 192.168.1.1`` as well as the output interface.
On a machine with multiple interfaces or routing policies, inspect the
lookup for the destination you are troubleshooting.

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
