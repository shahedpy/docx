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

The suffix is the number of leading address bits in the network prefix. For
IPv4, ``192.168.1.10/24`` has the subnet mask ``255.255.255.0`` and belongs to
the network ``192.168.1.0/24``. With this common LAN prefix, addresses in
``192.168.1.1`` through ``192.168.1.254`` are usually available for hosts;
``.0`` identifies the subnet and ``.255`` is its broadcast address. This
usable-host rule has exceptions for special prefixes such as ``/31`` and
``/32`` and should not be generalized to every network.

For example, a host at ``192.168.1.10/24`` treats ``192.168.1.50`` as local
and can send directly on the LAN. For a destination such as ``203.0.113.8``,
it sends the packet to its **default gateway** (usually the LAN router), which
forwards it toward another network. The host's routing table selects the next
hop; the destination IP remains the remote host's address.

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
