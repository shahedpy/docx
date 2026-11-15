.. _ping-vs-curl:

Difference Between Ping and Curl in Linux Networking
====================================================

.. figure:: assets/ping-vs-curl.svg
   :alt: Visual comparison between ping and curl in Linux networking, detailing OSI Layer 3 ICMP host reachability versus Layer 7 HTTP/HTTPS application health, diagnostic workflows, and troubleshooting scenarios.
   :align: center
   :width: 100%
   :class: topic-infographic

   ``ping`` checks whether a host is alive at the network layer; ``curl`` verifies whether an application service is functioning at the application layer.

Overview
--------

In Linux networking, system administration, and DevOps, **``ping``** and
**``curl``** are two of the most frequently used diagnostic tools. While beginners
often use both to "check if a website is up," they operate at fundamentally
different levels of the network stack, inspect different protocols, and provide
distinct diagnostic signals.

* **``ping`` operates at OSI Layer 3 (Network Layer)**: It tests raw IP-level
  reachability between two hosts using the **Internet Control Message Protocol (ICMP)**.
  It measures packet loss and round-trip latency, but has **zero awareness of ports,
  web servers, or application status**.
* **``curl`` operates at OSI Layer 7 (Application Layer)**: It transfers data to and
  from a server using application protocols such as **HTTP, HTTPS, FTP, and SFTP**.
  It initiates a full TCP three-way handshake, completes TLS certificate validation,
  and inspects HTTP status codes and response headers.

Understanding the distinction is vital for troubleshooting outages, configuring
firewalls, designing health checks, and diagnosing connectivity failures.

Deep Dive: Ping (Layer 3)
-------------------------

.. legacy-anchor:: what-is-ping

Ping Overview
~~~~~~~~~~~~~

``ping`` (Packet Internet Groper) is an administrative utility that tests whether a
remote host is active and reachable across an IP network.

.. legacy-anchor:: how-it-works

ICMP Echo Request and Reply
~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. The client sends an **ICMP Echo Request** packet (ICMP Type 8) directed to the
   target host's IP address.
2. The packet travels across routers and intermediate gateways using standard IP
   routing.
3. If the remote host is powered on, connected, and has not configured a firewall to
   drop ICMP traffic, it responds with an **ICMP Echo Reply** packet (ICMP Type 0).
4. ``ping`` calculates the elapsed time between sending the request and receiving the
   reply, reporting the **Round-Trip Time (RTT)** in milliseconds.

.. legacy-anchor:: sample-command-and-output

Ping Command and Output
~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: console

   $ ping -c 4 8.8.8.8
   PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.
   64 bytes from 8.8.8.8: icmp_seq=1 ttl=118 time=12.4 ms
   64 bytes from 8.8.8.8: icmp_seq=2 ttl=118 time=11.8 ms
   64 bytes from 8.8.8.8: icmp_seq=3 ttl=118 time=12.1 ms
   64 bytes from 8.8.8.8: icmp_seq=4 ttl=118 time=11.9 ms

   --- 8.8.8.8 ping statistics ---
   4 packets transmitted, 4 received, 0% packet loss, time 3004ms
   rtt min/avg/max/mdev = 11.812/12.054/12.401/0.224 ms

Key Metrics Provided by Ping
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Packet Loss Percentage**: Identifies network congestion, unstable physical links,
  or intermittent routing drops.
* **Round-Trip Time (RTT)**: Displays ``min``, ``avg``, ``max``, and ``mdev``
  (mean deviation) latency.
* **Time-to-Live (TTL)**: Indicates how many router hops the response traversed before
  reaching the client, helping identify routing loops or OS types (e.g., Linux default
  TTL is 64; Windows is 128).

Common Ping Flags in Linux
~~~~~~~~~~~~~~~~~~~~~~~~~~

* ``-c <count>``: Stop after sending a specific number of ECHO_REQUEST packets
  (in Linux, ``ping`` runs indefinitely unless constrained).
* ``-i <interval>``: Set the delay in seconds between sending each packet.
* ``-W <timeout>``: Time to wait for a response, in seconds.
* ``-s <packetsize>``: Specify the number of data bytes to send (useful for detecting
  MTU and fragmentation limits).

Limitations of Ping
~~~~~~~~~~~~~~~~~~~

* **No Port Awareness**: ``ping`` cannot target a port (e.g., you cannot run
  ``ping example.com:443``). It operates on IP and ICMP, which exist below TCP and UDP.
* **Frequently Blocked by Firewalls**: Many network administrators and cloud providers
  (AWS Security Groups, Cloudflare, enterprise edge firewalls) drop ICMP Echo Requests
  by default to prevent reconnaissance scanning and ICMP flood (DDoS) attacks.
* **Blind to Application Crashes**: If an Nginx or Apache web server crashes, but the
  underlying Linux kernel remains running, ``ping`` will still report 100% success.

Deep Dive: Curl (Layer 7)
-------------------------

.. legacy-anchor:: what-is-curl

Curl Overview
~~~~~~~~~~~~~

``curl`` (Client URL) is a versatile command-line tool and library (``libcurl``)
used for transferring data with URLs. It supports over 25 protocols, but is primarily
utilized for HTTP and HTTPS testing in DevOps and software engineering.

.. legacy-anchor:: id1

HTTP Request Lifecycle
~~~~~~~~~~~~~~~~~~~~~~

When you execute ``curl -I https://example.com``:

1. **DNS Resolution**: Resolves the hostname ``example.com`` to an IP address.
2. **TCP 3-Way Handshake**: Establishes a stateful TCP connection to port 443
   (SYN $\rightarrow$ SYN-ACK $\rightarrow$ ACK).
3. **TLS Cryptographic Handshake**: Negotiates TLS cipher suites, exchanges keys,
   and validates the server's SSL/TLS certificate chain.
4. **HTTP Request / Response**: Sends an HTTP request (such as ``HEAD`` or ``GET``)
   and processes the server's HTTP status code, response headers, and payload.

.. legacy-anchor:: id2

Curl Command and Output
~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: console

   $ curl -I https://example.com
   HTTP/2 200
   content-type: text/html; charset=UTF-8
   date: Tue, 20 Oct 2026 00:45:00 GMT
   server: ECS (dcb/7F82)
   content-length: 1256

Key Metrics Provided by Curl
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **HTTP Status Codes**: Verifies whether the request succeeded (``200 OK``), was
  redirected (``301/302``), had a client fault (``400/403/404``), or crashed on the
  backend (``500/502/503``).
* **Response Headers**: Inspects caching headers (``Cache-Control``, ``ETag``),
  security policies (``Content-Security-Policy``, ``Strict-Transport-Security``), and
  cookie headers (``Set-Cookie``).
* **SSL/TLS Certificate Validity**: Flags expired certificates, hostname mismatches,
  or untrusted Certificate Authorities (CAs).
* **Detailed Timing Breakdowns**: Using ``-w``, ``curl`` can output exact millisecond
  timings for DNS lookup, TCP connect, TLS handshake, time-to-first-byte (TTFB),
  and total transfer duration.

Common Curl Flags in Linux
~~~~~~~~~~~~~~~~~~~~~~~~~~

* ``-I`` (or ``--head``): Fetch HTTP response headers only using a ``HEAD`` request.
* ``-v`` (or ``--verbose``): Output the entire communication sequence, including IP
  addresses, TLS negotiation steps, and headers sent/received.
* ``-L`` (or ``--location``): Automatically follow HTTP redirects (e.g., following a
  ``301 Moved Permanently`` from HTTP to HTTPS).
* ``-k`` (or ``--insecure``): Allow connections to SSL sites with self-signed or invalid
  certificates (for testing only).
* ``-s`` (or ``--silent``): Suppress progress meter and error messages.
* ``-H "Header: Value"``: Pass custom request headers (e.g., ``-H "Authorization: Bearer <token>"``).
* ``-d "data"``: Send a POST request with the specified body payload.
* ``--resolve host:port:ip``: Force a specific IP address for a hostname, bypassing
  public DNS (ideal for pre-production or CDN origin testing).

Head-to-Head Comparison
-----------------------

.. list-table::
   :widths: 20 40 40
   :header-rows: 1

   * - Feature / Criterion
     - ``ping``
     - ``curl``
   * - **Primary Purpose**
     - Check network-layer host reachability and latency.
     - Transfer data and validate application service health.
   * - **OSI Layer**
     - **Layer 3 (Network Layer)**
     - **Layer 7 (Application Layer)**
   * - **Underlying Protocol**
     - ICMP (Internet Control Message Protocol)
     - HTTP, HTTPS, FTP, SFTP, SMTP, etc.
   * - **Port Awareness**
     - **None.** Does not know or test ports.
     - **Full.** Targets specific TCP/UDP ports (e.g., 80, 443).
   * - **Transport Protocol**
     - Operates directly on IP (Protocol 1). No TCP or UDP.
     - Uses TCP (or UDP with HTTP/3 QUIC).
   * - **Firewall Sensitivity**
     - Frequently blocked (ICMP dropped by firewalls).
     - Usually allowed (ports 80 and 443 are standard web ports).
   * - **Response Data**
     - Packet count, RTT latency, packet loss %.
     - HTTP status codes, headers, response body, SSL certs.
   * - **Failure Meaning**
     - Host is offline, IP is unrouted, or ICMP is blocked.
     - Web server down, TLS invalid, DNS failure, or HTTP error.

Practical Troubleshooting Workflow
----------------------------------

When diagnosing an unreachable website or failing API, follow this systematic
escalation ladder:

.. code-block:: text

   1. Check Local & Gateway IP Reachability:
      $ ping -c 2 8.8.8.8
      ├── FAILS  --> Local NIC is disconnected, default gateway is down, or ISP is offline.
      └── PASSES --> Network layer routing to the internet is working properly.

   2. Check DNS Resolution:
      $ ping -c 2 example.com
      ├── FAILS  --> DNS resolution error (hostname cannot be resolved to an IP).
      └── PASSES --> DNS is working and remote host answers ICMP.

   3. Check Application Service Health:
      $ curl -Iv https://example.com
      ├── Connection Refused --> Port 443 closed or Nginx/Apache service crashed.
      ├── SSL Certificate Error --> Cert expired, mismatched domain, or self-signed.
      ├── HTTP 502 / 504 --> Reverse proxy cannot reach upstream application server.
      └── HTTP 200 OK --> Web application is fully operational!

.. legacy-anchor:: top-interview-scenarios-questions

Common Troubleshooting Scenarios
--------------------------------

.. legacy-anchor:: scenario-1-ping-succeeds-but-curl-fails

Ping Succeeds but Curl Fails
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Symptom**: Running ``ping example.com`` returns 0% packet loss, but
  ``curl -I https://example.com`` hangs, times out, or returns ``Connection refused``.
* **Root Causes**:

  * The host machine is online and responding to ICMP, but the web server daemon
    (e.g., Nginx, Apache, Node.js) has crashed or is not listening on port 80/443.
  * A local firewall (``iptables``, ``ufw``, ``firewalld``) or Cloud Security Group
    permits ICMP traffic but blocks inbound TCP traffic on port 80 or 443.
  * The reverse proxy is returning an HTTP error (such as a 502 Bad Gateway) due to
    an upstream backend crash.

.. legacy-anchor:: scenario-2-curl-succeeds-but-ping-fails

Curl Succeeds but Ping Fails
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Symptom**: Running ``curl -I https://example.com`` returns ``HTTP/2 200 OK``, but
  ``ping example.com`` reports ``100% packet loss`` or ``Request timed out``.
* **Root Causes**:

  * The network administrator or cloud security perimeter (e.g., Cloudflare CDN or
    AWS Security Group) explicitly drops incoming ICMP packets to prevent network
    mapping and DDoS attacks, while permitting standard HTTPS traffic on port 443.
  * The server's OS kernel is configured to ignore broadcast or echo requests
    (``net.ipv4.icmp_echo_ignore_all = 1`` in ``/etc/sysctl.conf``).

.. legacy-anchor:: scenario-3-which-command-should-you-use-in-an-automated-health-check

HTTP Application Health Checks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``curl`` or an equivalent HTTP client to check an HTTP application
endpoint. A successful ``ping`` response establishes ICMP reachability; it
does not establish web server, database, or API health.

Complementary Diagnostic Tools
------------------------------

When neither ``ping`` nor ``curl`` alone provides the full picture, use these
complementary tools:

* **``traceroute`` / ``mtr``**: Identifies the exact router hop where packet loss or
  latency spikes occur between source and destination.
* **``nc -zv <host> <port>`` (Netcat)**: Tests raw Layer 4 TCP/UDP port reachability
  without executing a full HTTP or TLS handshake.
* **``dig <domain>`` / ``nslookup <domain>``**: Inspects DNS records (A, AAAA, CNAME)
  directly to isolate name resolution defects.

Related Topics
--------------

- :doc:`quick_reference`
- :doc:`protocols`
- :doc:`osi_model`
- :doc:`tcp_ip`
- :doc:`http`
- :doc:`dns`
- :doc:`../devops/linux/commands`
