.. _quick-reference:

Networking Quick Reference
==========================

A consolidated reference for HTTP request methods, response status classes, core protocols, default ports, network devices, and command-line diagnostic tools.

HTTP Request Methods and Intent
-------------------------------

Methods describe the client's request intent; status categories describe the server's response.

.. list-table:: Core HTTP Request Methods
   :header-rows: 1
   :widths: 15 25 60

   * - Method
     - Primary Intent
     - Description
   * - ``GET``
     - Read representation
     - Retrieve a representation of the target resource without modifying server state (safe and idempotent).
   * - ``POST``
     - Create / trigger work
     - Send data to create a subordinate resource or trigger server-side processing (neither safe nor idempotent).
   * - ``PUT``
     - Replace representation
     - Create or completely replace the target resource state with the request payload (idempotent).
   * - ``PATCH``
     - Modify partially
     - Apply partial modifications or delta updates to an existing resource.
   * - ``DELETE``
     - Remove resource
     - Delete the specified resource on the server (idempotent).
   * - ``HEAD``
     - Header inspection
     - Retrieve headers identical to a ``GET`` request without the response body.
   * - ``OPTIONS``
     - Capability inquiry
     - Return supported HTTP methods and communication options for the target URL (CORS preflight).
   * - ``TRACE``
     - Diagnostic loopback
     - Echo the received request back to the client for end-to-end diagnostics and path inspection.
   * - ``CONNECT``
     - Tunnel establishment
     - Establish a two-way TCP tunnel (commonly used for SSL/TLS traffic through forward proxies).

Extended and WebDAV Methods
~~~~~~~~~~~~~~~~~~~~~~~~~~~

- ``PURGE``: Invalidate a cached resource (used by some caches and CDNs).
- ``LOCK``: Lock a resource for exclusive client use (WebDAV, RFC 4918).
- ``UNLOCK``: Release an exclusive resource lock (WebDAV).
- ``MKCOL``: Create a new collection or directory resource (WebDAV).
- ``COPY``: Copy the resource identified by the Request-URI to a destination URI (WebDAV).

HTTP Status Code Categories
---------------------------

HTTP response status codes are 3-digit integers categorized by their first digit:

.. list-table:: HTTP Status Code Categories
   :header-rows: 1
   :widths: 15 25 60

   * - Status Class
     - Category Meaning
     - Description and Common Usage
   * - ``1xx``
     - Informational
     - Request received, continuing process (e.g., protocol switching, interim progress).
   * - ``2xx``
     - Success
     - Action successfully received, understood, and accepted (e.g., ``200 OK``, ``201 Created``, ``204 No Content``).
   * - ``3xx``
     - Redirect / conditional
     - Further action needed to complete request (e.g., ``301 Moved Permanently``, ``302 Found``, ``304 Not Modified``).
   * - ``4xx``
     - Client-side problem
     - Request contains syntax errors or cannot be fulfilled (e.g., ``400 Bad Request``, ``401 Unauthorized``, ``403 Forbidden``, ``404 Not Found``).
   * - ``5xx``
     - Server-side failure
     - Server failed to fulfill an apparently valid request (e.g., ``500 Internal Server Error``, ``502 Bad Gateway``, ``503 Service Unavailable``).

.. note::

   A status code and response body work together: distinguish transport failures from application errors. For specific status code descriptions, see :doc:`http`.

Common Protocols and Ports
--------------------------

.. list-table::
   :header-rows: 1

   * - Protocol
     - Default Port
     - Purpose
   * - FTP
     - ``21`` (control) / ``20`` (data)
     - Legacy file transfer (see :doc:`application_layer`)
   * - SSH
     - ``22``
     - Secure remote shell and device management (see :doc:`ssh`)
   * - Telnet
     - ``23``
     - Legacy plaintext remote login; avoid on modern networks (see :doc:`ssh`)
   * - SMTP
     - ``25`` / ``587``
     - Mail transfer and submission (see :doc:`application_layer`)
   * - DNS
     - ``53``
     - Domain name resolution (see :doc:`dns` and :doc:`application_layer`)
   * - DHCP
     - ``67`` (server) / ``68`` (client)
     - Dynamic host IP configuration (see :doc:`application_layer`)
   * - HTTP
     - ``80``
     - Plaintext web traffic (see :doc:`http` and :doc:`application_layer`)
   * - POP3
     - ``110``
     - Mail retrieval from a single client
   * - IMAP
     - ``143`` / ``993`` (SSL)
     - Mailbox synchronization across multiple devices
   * - HTTPS
     - ``443``
     - Encrypted web traffic over TLS (see :doc:`http` and :doc:`application_layer`)

TCP provides reliable ordered delivery. UDP sends datagrams without the same
connection and retransmission guarantees, which makes it useful for protocols
that handle loss or timing differently.

Network Devices
---------------

- **Router** - Connects different networks and forwards packets toward the
  next hop.
- **Switch** - Connects devices inside the same local network and forwards
  frames using MAC addresses. For an architectural breakdown of unmanaged,
  smart, managed, PoE, and Layer 3 models, see :doc:`network_switches`.
- **Hub** - Broadcasts incoming frames to all ports; mostly historical.
- **Access point** - Provides wireless access to a LAN.
- **Firewall** - Filters traffic according to security rules.
- **Modem** - Converts the ISP link into a network connection the local router
  can use.
- **Gateway** - Connects or forwards traffic between networks or protocols. A
  **default gateway** is the next hop a host uses for destinations outside its
  directly connected network.
- **Proxy server** - Makes requests on behalf of clients and can apply
  filtering, caching, or logging.
- **Load balancer** - Distributes traffic across multiple backend servers.

Routing vs Switching
--------------------

.. list-table::
   :header-rows: 1

   * - Routing
     - Switching
   * - Connects different networks
     - Connects devices within the same network
   * - Uses IP addresses and routing tables
     - Uses MAC addresses and switching tables
   * - Commonly performed by routers or layer 3 switches (see :doc:`network_switches`)
     - Commonly performed by switches
   * - Chooses a path between networks
     - Forwards frames inside a LAN

Network Scope and Segmentation
------------------------------

- Area-based types from PAN through WAN are summarized in
  :doc:`Network Types by Geographic Scope <network_types>`.
- **VLAN** splits one physical switching environment into separate logical
  networks.
- **Trunking** carries traffic for multiple VLANs over one link, commonly with
  ``802.1Q`` tagging.
- **EtherChannel** bundles multiple physical links into one logical link.
- **STP** prevents switching loops by blocking redundant paths when needed.
- **ACL** filters traffic by source, destination, port, protocol, or other
  match rules depending on the device.

Common Server Roles
-------------------

- **Web server** serves HTTP/HTTPS content.
- **Application server** runs business logic.
- **Database server** stores and queries application data.
- **DNS server** resolves names to addresses.
- **Mail server** sends, receives, or stores email.
- **Proxy server** mediates client requests to other services.
- **File server** stores shared files.
- **Print server** manages shared printers.
- **Game server** coordinates a multiplayer game session, such as player state
  and game events.

These names describe software roles. One physical host can run several roles,
and a role can be distributed across many machines.

Network Diagnostic Toolkit
--------------------------

Start with a reachability check, then test the application protocol or port
that matters:

.. code-block:: console

   ping -c 4 example.com
   curl -I https://example.com

``ping`` uses ICMP echo messages. A reply shows that the target or an
intermediate system answered those messages; no reply does not prove the host
is down because ICMP can be filtered. It also does not establish that a web
service or a particular TCP port is reachable. For an in-depth comparison of
Layer 3 host reachability versus Layer 7 service validation, command flags, and
troubleshooting escalations, see :doc:`ping_vs_curl`.
On Windows, use ``ping -n 4 example.com`` to send a bounded number of probes;
Linux and macOS use ``-c`` for the count.

Nmap can discover hosts or probe selected services on networks you own or have
permission to assess:

.. code-block:: console

   nmap -sn 192.168.1.0/24
   nmap -sV -p 22,80,443 example.com

``-sn`` performs host discovery without a port scan. Discovery methods depend
on the network and filtering, so silent hosts may be missed. ``-sV`` sends
service-detection probes to the selected ports; results are observations, not
a guarantee that the service is secure or correctly configured. See the
`Nmap host discovery guide <https://nmap.org/book/man-host-discovery.html>`__
and `service detection guide
<https://nmap.org/book/man-version-detection.html>`__.

Other useful commands
~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Common network and host inspection commands
   :header-rows: 1
   :widths: 22 43 35

   * - Tool
     - What it shows
     - Example
   * - ``arp -a`` / ``ip neigh``
     - Cached IP-to-MAC neighbor entries on the local link. The table can be incomplete or stale; it is not a scan of every device.
     - Windows/macOS: ``arp -a``; Linux: ``ip neigh``
   * - ``tcpdump`` / Wireshark
     - Capture and inspect packets. ``tcpdump`` is a command-line tool; Wireshark provides a graphical analyzer.
     - Linux: ``sudo tcpdump -ni any 'host 192.0.2.10 and port 443'``
   * - ``nslookup``
     - Query DNS to check name resolution and selected record types. See :doc:`dns` for DNS lookup examples and record details.
     - ``nslookup example.com``
   * - ``whoami`` / ``hostname`` / ``systeminfo``
     - Identify the current account and computer; ``systeminfo`` prints detailed Windows host and operating-system information.
     - ``whoami``; ``hostname``; Windows: ``systeminfo``
   * - ``net view`` / ``net use``
     - Windows commands to list shared resources on a host and connect a drive to an SMB share.
     - ``net view \\SERVER``; ``net use Z: \\SERVER\SHARE``
   * - ``ipconfig`` / ``ip address`` / ``ifconfig``
     - Inspect local interface addresses and configuration. Prefer ``ip address`` on Linux; ``ifconfig`` is common on macOS/Unix and older Linux installations.
     - Windows: ``ipconfig /all``; Linux: ``ip address``; macOS: ``ifconfig``
   * - ``traceroute`` / ``tracert``
     - Show responding hops along a route. Routers may filter probes, so missing hops do not necessarily indicate a broken path.
     - Linux/macOS: ``traceroute example.com``; Windows: ``tracert -d example.com``
   * - ``netstat`` / ``ss``
     - Inspect active connections and listening sockets. ``ss`` is the modern Linux alternative to ``netstat``.
     - Windows: ``netstat -ano``; Linux: ``ss -tuna``; see :doc:`tcp_ip` for socket examples.

Use packet capture only on networks and traffic you are authorized to inspect;
captures can contain credentials, personal data, or other sensitive content.

Quick tips
----------

- Use appropriate verbs: `GET` for safe reads, `POST`/`PUT`/`PATCH` for writes.
- Return meaningful status codes: `200`/`201` for success, `400` for bad request, `401`/`403` for auth, `404` for not found, `500` for server errors.

Acknowledgement
---------------
Based on the API quick reference cheat sheet.
