TCP/IP Protocol Suite and Data Transmission
===========================================

The TCP/IP suite groups the protocols that carry data between applications
across interconnected networks. Use the layers to distinguish a local link
problem from an IP routing problem or a transport failure.

.. figure:: assets/tcp-ip-packet-flow.svg
   :alt: A sender divides an application stream into numbered TCP segments inside IP packets.
         Packets may arrive out of order or be lost. TCP at the receiver buffers data and uses
         acknowledgements and retransmission to deliver the original ordered byte stream. IP does
         not reorder or guarantee delivery.
   :align: center
   :width: 100%
   :class: topic-infographic

   IP forwards packets; TCP reconstructs an ordered byte stream.

Roles
-----

- **IP (Internet Protocol)** handles addressing and routing packets across networks.
- **TCP (Transmission Control Protocol)** provides reliable, ordered byte delivery between endpoints.

.. _tcp-ip-model-layers:

TCP/IP model
------------

The TCP/IP model is commonly described in four layers:

.. list-table::
   :header-rows: 1

   * - Layer
     - Responsibility
     - Examples
   * - Application
     - Application protocols and user-facing data
     - HTTP, DNS, SMTP, SSH
   * - Transport
     - End-to-end delivery between processes
     - TCP, UDP
   * - Internet
     - Addressing and routing between networks
     - IP, ICMP
   * - Network access
     - Local link delivery over physical or wireless media
     - Ethernet, Wi-Fi

See :ref:`osi-vs-tcp-ip` for the approximate mapping to the seven OSI layers.

Encapsulation and decapsulation
-------------------------------

When data is sent, each layer adds the information it needs:

1. Application data starts as the message the program wants to send.
2. TCP or UDP wraps it as a transport segment or datagram.
3. IP wraps that transport data as a packet with source and destination
   addresses.
4. The network-access layer wraps the packet as a frame for the local link.

The receiver processes those wrappers in reverse order until the original
application data reaches the receiving program.

.. _mac-addresses:

MAC and IP addresses
--------------------

A **Media Access Control (MAC) address** identifies an interface or a group
of interfaces at the data link layer. Ethernet usually writes its 48-bit MAC
addresses as six hexadecimal octets, such as ``02:1A:2B:3C:4D:5E``. Each
pair of hexadecimal digits is one 8-bit octet. An operating system can set or
randomize a locally administered address, as illustrated by the leading
``02`` in this example.

An Ethernet frame and the IP packet it carries use addresses with different
scopes.

.. list-table:: MAC and IP address roles
   :header-rows: 1
   :widths: 20 20 60

   * - Address
     - Layer
     - Role
   * - MAC address
     - Data link (Layer 2)
     - Selects the recipients of a frame on the current link.
   * - IP address
     - Network (Layer 3)
     - Identifies an interface at the network layer and lets routers forward packets across networks.

The frame's destination MAC address determines the intended recipients:

* **Unicast** identifies one interface.
* **Multicast** identifies a group of receiving interfaces.
* **Broadcast** uses ``FF:FF:FF:FF:FF:FF`` to reach the local Ethernet broadcast
  domain, such as a single VLAN.

.. figure:: assets/ethernet-mac-delivery.svg
   :alt: The example MAC address has six 8-bit hexadecimal octets. On one
         Ethernet link, unicast selects one receiver, multicast selects a
         group, and broadcast selects all receivers in the broadcast domain.
   :align: center
   :width: 100%
   :class: topic-infographic

   A destination MAC address can select one interface, a group, or the whole
   broadcast domain.

See :doc:`network_switches` for how switches learn MAC addresses and forward
frames. On Linux, use ``ip link show`` to view the active MAC address for each
Ethernet interface.

When a packet crosses a router, the router forwards the IP packet inside a
new link-layer frame for the next link. The frame's MAC addresses therefore
identify the local sender and next hop and can change at each routed hop; the
source and destination IP addresses normally remain the same unless a feature
such as NAT changes them. For an off-subnet destination, a host sends the local
frame to its default gateway's MAC address while retaining the remote
destination IP in the packet. See :ref:`ipv4-default-gateway` for a worked
routing example.

.. legacy-anchor:: tcp-behavior
.. legacy-anchor:: example-sequence

.. _tcp-vs-udp:

TCP and UDP Delivery Behavior
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: 20 40 40

   * - Property
     - TCP
     - UDP
   * - Setup
     - Connection-oriented with a handshake.
     - Connectionless at the transport layer.
   * - Data presented to the application
     - Ordered byte stream. The application defines message boundaries.
     - Separate datagrams. Each received datagram retains its boundary.
   * - Packet loss and ordering
     - TCP acknowledges received bytes, retransmits missing data, and buffers
       later bytes until gaps are filled.
     - UDP has no acknowledgments, retransmissions, or ordering guarantees.
       The application or a higher-level protocol can implement recovery.
   * - Flow and congestion control
     - Built into TCP.
     - Implemented above UDP when needed.
   * - Typical uses
     - HTTP/1.1, HTTP/2, SMTP, and SSH.
     - Many DNS queries, real-time media, and QUIC.

.. figure:: assets/tcp-udp-packet-loss.svg
   :alt: When the transmission carrying B is lost, TCP holds C until the
         retransmitted bytes arrive. UDP can deliver C as a separate datagram
         while B remains missing.
   :align: center
   :width: 100%
   :class: topic-infographic

   A missing TCP byte range delays later bytes in the same stream. A later
   UDP datagram can reach the application while the missing datagram remains lost.

A file transfer needs every byte, so an ordered transport simplifies delivery.
In a live voice call, an audio frame may be useless once its playback deadline
passes. A protocol above UDP can decide which losses to recover. For example,
HTTP/3 uses QUIC over UDP and receives reliable, ordered delivery within each
QUIC stream.

Ports and sockets
-----------------

IP addresses identify network interfaces; a **transport port** identifies a
service endpoint on a host. TCP and UDP each have their own 16-bit port
namespace. A connection endpoint is commonly written as an address, port, and
transport, for example ``192.0.2.10:443/TCP``. A TCP connection is identified
by both endpoints (source and destination IP addresses and ports), which lets
one server port serve many clients concurrently.

A **socket** is the operating system interface an application uses to send or
receive data over a transport. In the common server case, a process binds a
socket to a local address and port and listens for connections or datagrams.
Port numbers alone do not guarantee that a particular program is running;
firewalls, address bindings, and service configuration also matter.

On Linux, ``ss`` can show listening TCP sockets and the processes associated
with sockets when permissions allow:

.. code-block:: console

   ss -lnt
   sudo ss -lntup

``-l`` selects listening sockets, ``-n`` keeps addresses numeric, and ``-t``
and ``-u`` select TCP and UDP. The second command requests process details and
may require elevated privileges.

For a comprehensive guide covering IANA port ranges (0–65535), the connection
5-tuple, ephemeral port allocation, and troubleshooting port conflicts, see
:doc:`Network Ports and Sockets <ports>`.

Bandwidth and throughput
------------------------

In network performance discussions, **bandwidth** is a link's nominal data-rate
capacity, usually measured in bits per second. **Throughput** is the rate
actually achieved during a transfer and can be lower because of contention,
congestion, link quality, protocol overhead, or other bottlenecks. **Goodput**
counts only useful application data delivered, excluding protocol overhead and
retransmitted data.

For a dedicated comparative analysis, interactive animations, and diagnostic
workflows covering the differences between delay, capacity, and processing
rate, see :doc:`latency_throughput_bandwidth`.

Practical note
--------------

A single page load can involve many packets following different physical paths.
The transport protocol determines how their contents are delivered to the
application.
