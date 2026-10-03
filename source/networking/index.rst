Networking Fundamentals
=======================

.. figure:: assets/networking-fundamentals-topic-map.svg
   :alt: An encapsulated frame contains an IP packet, which contains a TCP segment, which contains
         application data. HTTP represents the application message, TCP the ordered reliable byte
         stream, IP inter-network addressing and routing, and Ethernet/Wi-Fi local-link delivery.
         DNS and proxies are application-level services, not link-layer elements.
   :align: center
   :width: 100%
   :class: topic-infographic

   Each network layer adds its own addressing or delivery information.

This section explains how web requests move from browser to server and back,
from URL parsing and DNS to transport protocols, HTTP, backend processing,
and global delivery through CDNs.

.. toctree::
   :maxdepth: 2
   :caption: Networking Topics

   how_the_internet_works
   url
   dns
   tcp_ip
   http
   load_balancing
   quick_reference
   mikrotik
   server_request_lifecycle
   cdn
   ip
