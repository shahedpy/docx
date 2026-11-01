TCP/IP Protocol Suite and Data Transmission
===========================================

After DNS resolution, communication happens over TCP/IP.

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

MAC and IP addresses
--------------------

An Ethernet frame and the IP packet inside it use different addresses for
different parts of delivery:

.. list-table:: MAC and IP address roles
   :header-rows: 1
   :widths: 20 20 60

   * - Address
     - Layer
     - Role
   * - MAC address
     - Data link (Layer 2)
     - Delivers a frame across the current local link. Ethernet commonly uses a 48-bit address (EUI-48), written as six hexadecimal octets such as ``00:1A:2B:3C:4D:5E``.
   * - IP address
     - Network (Layer 3)
     - A logical address for an interface that lets routers forward packets between networks. IPv4 addresses are 32 bits; IPv6 addresses are 128 bits.

A MAC address is often called a hardware address, but an operating system or
network can override or randomize it. It should not be treated as a permanent
identity for a person or device. For switching behavior, see
:doc:`network_switches`; for IP assignment and subnet prefixes, see
:doc:`ip`.

When a packet crosses a router, the router forwards the IP packet inside a
new link-layer frame for the next link. The frame's MAC addresses therefore
identify the local sender and next hop and can change at each routed hop; the
source and destination IP addresses normally remain the same unless a feature
such as NAT changes them. For an off-subnet destination, a host sends the local
frame to its default gateway's MAC address while retaining the remote
destination IP in the packet.

TCP behavior
------------

- Splits data into segments.
- Numbers segments for ordering.
- Uses acknowledgments and retransmission for loss recovery.
- Applies flow and congestion control.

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

A single page load can involve many packets following different physical paths,
then being reassembled correctly at the destination.

Example sequence
----------------

.. code-block:: text

   Packet 1: delivered
   Packet 2: delivered
   Packet 3: lost -> retransmit
   Reassembled stream: complete
