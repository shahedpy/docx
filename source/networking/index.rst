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

This section explains how web requests move from browser to server and back.
Begin with URLs, addressing, and transport, then learn DNS, HTTP, and the
server request lifecycle. Load balancing, CDNs, and router administration
build on that path.

.. toctree::
   :maxdepth: 2
   :caption: Networking Topics

   how_the_internet_works
   osi_model
   url
   ip
   tcp_ip
   dns
   http
   server_request_lifecycle
   load_balancing
   cdn
   mikrotik
   network_automation
   quick_reference
