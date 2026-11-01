OSI Model and Network Communication
===================================

.. figure:: assets/osi-model-layer-stack.svg
   :alt: The OSI model shown as a seven-layer vertical stack from Application at the top to Physical at the bottom, alongside an encapsulation breakdown showing data payload wrapped in segment, packet, and frame headers.
   :align: center
   :width: 100%
   :class: topic-infographic

   Data flows down the OSI stack on transmission and up during reception.

The Open Systems Interconnection (OSI) model is a seven-layer framework for
discussing how network functions fit together and where a failure may occur.
Real protocols do not always map neatly to exactly one layer. Use the model
as a troubleshooting vocabulary, not as a claim that every network follows
seven separate implementations.

.. list-table:: OSI layers from application to physical media
   :header-rows: 1
   :widths: 12 24 39 25

   * - Layer
     - Name
     - Responsibility
     - Examples
   * - 7
     - Application
     - Protocols and messages used by applications. For a dedicated breakdown of Layer 7 services, ports, and protocols, see :doc:`application_layer`.
     - HTTP, DNS, DHCP, FTP, SMTP, SSH
   * - 6
     - Presentation
     - Data representation, serialization, and encryption functions.
     - TLS is commonly discussed here conceptually; JSON and UTF-8 are data formats.
   * - 5
     - Session
     - Coordination of conversations and dialog state.
     - Session behavior is often implemented by application protocols or libraries.
   * - 4
     - Transport
     - End-to-end process delivery, ports, and transport behavior.
     - TCP, UDP, QUIC
   * - 3
     - Network
     - Logical addressing and routing between networks.
     - IPv4, IPv6, ICMP
   * - 2
     - Data link
     - Local-link frames and delivery on one network segment.
     - Ethernet, Wi-Fi, VLAN tags
   * - 1
     - Physical
     - Signals and media that carry bits.
     - Copper, fiber, radio

OSI and TCP/IP
--------------

The Internet's TCP/IP suite is commonly described with four or five layers.
The mapping is approximate: application protocols cover functions described
by OSI layers 5 through 7, TCP and UDP operate at transport, IP routes at the
Internet layer, and Ethernet or Wi-Fi provide local-link delivery.

When a browser loads an HTTPS page, the application creates an HTTP request,
TLS protects the connection, TCP or QUIC carries transport data, IP routes
packets, and the local link moves frames to the next hop. At the receiving
host, each relevant layer processes its part of the data.

Troubleshoot from the Lowest Useful Boundary
--------------------------------------------

Work from the local interface outward and collect evidence before changing
configuration:

1. Check link, address, and route with ``ip link``, ``ip address``, and
   ``ip route``.
2. Check local DNS resolution with ``getent hosts HOSTNAME``.
3. Check whether the expected service port is reachable with ``ss`` or a
   connection test such as ``curl``.
4. Check application response, TLS, and HTTP status separately.
5. Compare the result from another client or network to narrow the boundary.

See :doc:`The Application Layer <application_layer>` for Layer 7 architecture
and core protocols, :doc:`TCP/IP: How Data Travels <tcp_ip>` for encapsulation,
and :doc:`Networking Quick Reference <quick_reference>` for common ports,
protocols, and network roles.
