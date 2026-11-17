.. _network-troubleshooting-tools:

Network Troubleshooting Tools and Command Reference
===================================================

.. figure:: assets/network-troubleshooting-tools-matrix.svg
   :alt: Systematic layer-by-layer network diagnostic toolkit showing Layer 3 reachability with ping and traceroute, Layer 4 transport sockets with ss, netstat, telnet, and nc, and Layer 7 services with curl, dig, ssh, and scp.
   :align: center
   :width: 100%
   :class: topic-infographic

   Effective network troubleshooting isolates failures by ascending the OSI stack from Layer 3 IP reachability to Layer 7 application endpoints.

Overview
--------

When a user reports that "the website is down" or an automated alert triggers in
production, inexperienced engineers often guess randomly—restarting web servers,
modifying application code, or cycling database connections. 

A disciplined Site Reliability Engineer or DevOps professional diagnoses network
outages systematically using the **bottom-up OSI troubleshooting methodology**:

1. **Verify Physical & Data Link (Layer 1–2)**: Is the network interface up? Is an Ethernet link carrier detected?
2. **Verify Network Reachability (Layer 3)**: Can IP packets reach the default gateway and destination host via ICMP (``ping``, ``traceroute``)?
3. **Verify Transport Sockets (Layer 4)**: Is the target TCP/UDP port open, listening, and completing the 3-way handshake (``ss``, ``nc``, ``telnet``)?
4. **Verify Application & Resolution (Layer 7)**: Does DNS resolve the domain name accurately (``dig``)? Does the application daemon return expected HTTP status codes, headers, and payloads (``curl``)?

Layer 3: Host Reachability and Routing Diagnostics
--------------------------------------------------

1. ``ping`` (ICMP Echo Request / Reply)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``ping`` is the foundational tool to verify whether a remote host is powered on,
connected to the IP network, and reachable:

.. code-block:: console

   # Send 4 ICMP echo probes to a destination
   ping -c 4 192.168.1.1

Key Output Signals:

* **0% packet loss**: Host is reachable, link is healthy.
* **100% packet loss**: Host is powered off, disconnected, unrouted, or an intermediate firewall is dropping ICMP.
* **High / Spiking RTT (Round-Trip Time)**: Network congestion, saturated upstream links, or packet bufferbloat.

.. note::

   Many enterprise firewalls, AWS Security Groups, and Cloudflare CDN edges drop incoming
   ICMP echo requests by default. A failed ``ping`` does not necessarily prove an application is down.
   For a detailed architectural comparison, see :doc:`ping_vs_curl`.

2. ``traceroute`` (Hop-by-Hop Path Discovery)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``traceroute`` maps the intermediate router hops between your host and a remote destination:

.. code-block:: console

   # Trace the route to an external IP using numeric IP output
   traceroute -n 8.8.8.8

How it Works:

1. Sends packets with an initial **IP Time to Live (TTL)** of ``1``.
2. The first router decrements the TTL to ``0``, discards the packet, and sends back an
   **ICMP Time Exceeded** packet, revealing its IP address.
3. ``traceroute`` increments TTL to ``2``, ``3``, and so forth, mapping each sequential
   hop until reaching the destination.
4. If a router outputs ``* * *``, it means that intermediate router is configured not to
   generate ICMP time-exceeded replies or a firewall blocked the probe.

3. ``ip`` and ``arp`` (Local Interface & Neighbor Inspection)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Before troubleshooting wide-area networks, inspect local host networking:

.. code-block:: console

   # Check local interface IP addresses and link state (UP/DOWN)
   ip address show

   # Check the default gateway and routing table
   ip route show

   # Check cached Layer 2 IP-to-MAC neighbor mappings
   ip neigh show

Layer 4: Transport Ports and Socket Diagnostics
-----------------------------------------------

1. ``ss`` (Socket Statistics)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``ss`` is the modern Linux replacement for legacy ``netstat``, dumping socket information
directly from the Linux kernel:

.. code-block:: console

   # List all listening TCP sockets with process names and PIDs
   sudo ss -ltnp

   # Filter specifically for port 8080 or port 5432
   sudo ss -ltnp '( sport = :8080 or sport = :5432 )'

Key Output Signals:

* ``0.0.0.0:8080``: Listening on **all interfaces** (publicly accessible).
* ``127.0.0.1:5432``: Listening strictly on **loopback** (secure internal access only).
* Missing line: The background daemon is dead, crashed, or failed to start.

2. ``nc`` (Netcat) and ``telnet`` (Raw TCP Handshake Test)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To determine whether an application port is accepting connections without triggering full
application logic:

.. code-block:: console

   # Test TCP handshake on remote port 5432 with a 3-second timeout
   nc -zv -w 3 192.168.1.50 5432

   # Alternative raw connection via telnet
   telnet 192.168.1.50 5432

Key Output Signals:

* **Connection to 192.168.1.50 5432 port [tcp/*] succeeded!**: Firewall allows traffic and daemon completed the 3-way handshake.
* **Connection refused**: Packets reached the host, but no process is listening on that port.
* **Connection timed out**: Packets were silently dropped by a network firewall or security group.

3. ``nmap`` (Network Port Scanner & Service Discovery)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``nmap`` audits open ports and discovers running service versions across target hosts:

.. code-block:: console

   # Scan common ports and detect service versions
   nmap -sV -p 22,80,443,3306,5432,8080 192.168.1.50

   # Fast ping sweep across a local /24 subnet to discover active hosts
   nmap -sn 192.168.1.0/24

For in-depth scanning strategies and port states, see :doc:`nmap`.

Layer 7: Application Services and DNS Diagnostics
-------------------------------------------------

1. ``curl`` (HTTP / API Endpoint Health Check)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``curl`` tests Layer 7 web services, TLS certificates, headers, and HTTP status codes:

.. code-block:: console

   # Inspect HTTP response headers and status codes only
   curl -I https://api.example.com/health

   # Verbose mode to debug TLS certificate negotiation and IP connection
   curl -Iv https://api.example.com

   # Measure detailed connection timing breakdown
   curl -w "DNS: %{time_namelookup}s | Connect: %{time_connect}s | TLS: %{time_appconnect}s | FirstByte: %{time_starttransfer}s | Total: %{time_total}s\n" -o /dev/null -s https://api.example.com

Key Output Signals:

* ``HTTP/2 200``: Application is healthy and responding.
* ``HTTP/1.1 502 Bad Gateway``: Reverse proxy (Nginx) is alive, but upstream app server (Gunicorn/Node) is dead.
* ``SSL certificate problem``: TLS certificate is expired, self-signed, or hostname mismatched.

2. ``dig`` and ``nslookup`` (DNS Query Inspection)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When a hostname fails to load, verify whether the issue is DNS resolution or host availability:

.. code-block:: console

   # Query the A record for a domain using system resolvers
   dig api.example.com A

   # Bypass local cache and query a public DNS resolver directly
   dig @1.1.1.1 api.example.com A +short

   # Check mail routing records (MX)
   dig example.com MX +short

Key Output Signals:

* ``status: NOERROR`` with answers: DNS is functioning correctly.
* ``status: NXDOMAIN``: The domain or subdomain does not exist.
* ``status: SERVFAIL``: Authoritative nameservers are unreachable or DNSSEC validation failed.

3. ``ssh`` and ``scp`` (Secure Remote Administration & Transfer)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``ssh`` and ``scp`` operate at Layer 7 over an encrypted SSH transport:

.. code-block:: console

   # Connect with verbose output to isolate authentication or key negotiation failures
   ssh -vvv deploy@192.168.1.50

   # Securely copy a local configuration file to a remote server
   scp nginx.conf deploy@192.168.1.50:/etc/nginx/nginx.conf

   # Create a local port forwarding tunnel (forward local port 8080 to remote port 80)
   ssh -L 8080:localhost:80 deploy@192.168.1.50

For advanced SSH keys, config profiles, and bastion jump hosts, see :doc:`ssh`.

Systematic Troubleshooting Escalation Runbook
---------------------------------------------

Follow this standardized 5-step runbook whenever an outage is reported:

.. list-table:: 5-Step Diagnostic Escalation
   :header-rows: 1
   :widths: 10 22 28 40

   * - Step
     - Diagnostic Focus
     - Primary Command
     - What It Proves
   * - **1**
     - **DNS Resolution**
     - ``dig @1.1.1.1 domain.com A``
     - Confirms domain name maps to correct, current destination IP.
   * - **2**
     - **Host Reachability**
     - ``ping -c 4 <Destination-IP>``
     - Verifies network connectivity and link latency to the target host.
   * - **3**
     - **Path Verification**
     - ``traceroute -n <Destination-IP>``
     - Identifies which gateway router or hop is dropping traffic.
   * - **4**
     - **Port Availability**
     - ``nc -zv -w 3 <IP> <Port>``
     - Verifies firewall rules allow the port and OS daemon completes 3-way handshake.
   * - **5**
     - **Service Health**
     - ``curl -Iv https://domain.com``
     - Tests TLS validity, HTTP response codes, and application business logic.

Related Topics
--------------

* :doc:`network_types`
* :doc:`network_components`
* :doc:`osi_model`
* :doc:`ip`
* :doc:`ports`
* :doc:`dns`
* :doc:`ping_vs_curl`
* :doc:`nmap`
* :doc:`ssh`
* :doc:`quick_reference`
