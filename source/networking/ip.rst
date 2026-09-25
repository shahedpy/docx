Internet Protocol (IP)
======================

The Internet Protocol is the core network-layer protocol in the TCP/IP model.
It is connectionless and best-effort, meaning delivery is attempted without a strict guarantee.

.. figure:: assets/ip-addressing-routing-map.svg
   :alt: IP addressing and routing map showing private host addresses, a router with a public address, Internet routing, and destination delivery
   :align: center
   :width: 100%
   :class: topic-infographic

   How IP addresses identify interfaces while routers move packets across networks.

Main tasks
----------

- **Addressing**: assigning unique addresses to interfaces.
- **Routing support**: enabling packet forwarding across interconnected networks.
- **Fragmentation (IPv4)**: splitting packets to fit path MTU constraints.

IP versions
-----------

- **IPv4**: 32-bit addresses (for example, ``192.168.1.1``)
- **IPv6**: 128-bit addresses (for example, ``2001:db8::1``)

Public and private addressing
-----------------------------

- **Public** addresses are globally routable.
- **Private (RFC 1918)** addresses are used internally and are not
  Internet-routable:

  - ``10.0.0.0/8``
  - ``172.16.0.0/12``
  - ``192.168.0.0/16``

Addresses such as ``192.168.1.1`` are private LAN addresses, not public
Internet addresses. A home or office router usually translates private client
addresses to a public address through NAT.

Static and dynamic addressing
-----------------------------

- **Static** addresses are assigned deliberately and remain stable until an
  administrator changes them. Servers, routers, printers, and other important
  infrastructure often use static addressing or DHCP reservations.
- **Dynamic** addresses are assigned automatically, usually by DHCP, and may
  change over time. Laptops, phones, and other client devices commonly use
  dynamic addressing.

Legacy address classes
----------------------

Classful addressing is mostly historical, but still useful for foundational learning:

.. list-table::
   :header-rows: 1

   * - Class
     - Range
     - Private IP Address
   * - Class A
     - 0 - 127
     - 10.0.0.0 - 10.255.255.255
   * - Class B
     - 128 - 191
     - 172.16.0.0 - 172.31.255.255
   * - Class C
     - 192 - 223
     - 192.168.0.0 - 192.168.255.255
   * - Class D
     - 224 - 239
     - Multicast
   * - Class E
     - 240 - 255
     - Experimental

CIDR
----

CIDR (Classless Inter-Domain Routing) replaced fixed classes with prefix-based notation,
such as ``192.168.1.0/24``. This enables more efficient address allocation and route aggregation.
