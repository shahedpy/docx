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
Begin with how the internet works, network scope, types of servers, protocols,
addressing, transport, ports, and network performance (latency, throughput, and
bandwidth), then learn DNS, HTTP, and the server request lifecycle. Load
balancing, CDNs, secure remote shell access, network switches, diagnostic tools
(ping and curl), and router administration build on that path.

.. toctree::
   :maxdepth: 2
   :caption: Networking Topics

   how_the_internet_works
   network_types
   network_components
   server_types
   protocols
   osi_model
   application_layer
   url
   ip
   tcp_ip
   ports
   latency_throughput_bandwidth
   dns
   http
   server_request_lifecycle
   load_balancing
   cdn
   ssh
   network_switches
   ping_vs_curl
   nmap
   mikrotik
   network_automation
   network_troubleshooting_tools
   quick_reference
