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
