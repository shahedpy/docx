.. _networking-ports:

Network Ports and Sockets: Concepts, Port Ranges, and Linux Diagnostics
=======================================================================

.. figure:: assets/network-ports-and-sockets.svg
   :alt: Architectural diagram of network ports and sockets showing IP host addressing vs port service delivery, OS kernel socket table dispatching to listening daemons, IANA port ranges from 0 to 65535, Linux ss command diagnostics, and the socket 5-tuple.
   :align: center
   :width: 100%
   :class: topic-infographic

   IP addresses route packets to a host; transport port numbers direct data to the specific application service bound to that socket.

Overview
--------

In computer networking, communication between two machines requires two levels of
addressing:

1. **Host Identification (Network Layer - Layer 3)**: An **IP address** identifies
   a specific network interface on a machine within an IP network.
2. **Process / Service Identification (Transport Layer - Layer 4)**: A **port
   number** is a 16-bit logical identifier that distinguishes which specific
   application or background service on that machine should receive the transmitted data.

Without port numbers, a server receiving a packet could route it to the host, but the
operating system would have no way of knowing whether the incoming payload was
intended for the web server (Nginx), an SSH remote login session (OpenSSH), or a
database engine (MySQL/PostgreSQL).

.. container:: note

   **The Core Mnemonic for Networking and Interviews:**

   * **IP Address** answers: *"Which host?"*
   * **Port Number** answers: *"Which service on that host?"*

How Ports Work: Multiplexing and Sockets
----------------------------------------

Transport protocols such as **TCP (Transmission Control Protocol)** and **UDP (User
Datagram Protocol)** use port numbers to achieve **multiplexing**—allowing multiple
concurrent network applications to share a single physical network interface and a
single IP address simultaneously.

The IP + Port Notation
~~~~~~~~~~~~~~~~~~~~~~

A network destination is commonly specified by appending a colon and the port number
to the IP address or hostname:

.. code-block:: text

   192.168.1.10:8080
   └── IP (Host) ┘ └── Port (Service) ┘

When a client sends a packet to ``192.168.1.10:8080``:

1. Routers across the network inspect the destination IP (``192.168.1.10``) to
   deliver the packet to the server's network interface card (NIC).
2. The operating system kernel receives the frame, removes the Layer 2 (Ethernet)
   and Layer 3 (IP) headers, and inspects the Layer 4 (TCP/UDP) header.
3. The kernel reads the **Destination Port** (``8080``), searches its active
   **socket table**, and places the payload into the receive buffer of the process
   bound to port 8080 (such as a Node.js or Python application).

What Is a Socket?
~~~~~~~~~~~~~~~~~

A **socket** is the operating system endpoint abstraction through which an
application process sends and receives network data. In the BSD socket API used across
Unix, Linux, macOS, and Windows:

* A server application creates a socket, binds it to a local IP address and port
  number via ``bind()``, marks it as listening via ``listen()``, and waits for incoming
  connections via ``accept()``.
* An active, established TCP connection is uniquely defined by a **5-tuple**:

.. code-block:: text

   { Protocol, Source IP, Source Port, Destination IP, Destination Port }

Why Multiple Clients Can Access Port 443 Concurrently
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A common interview question asks: *“If a web server listens on only one port (such as
port 443), how can tens of thousands of users browse the website at the exact same
time without packets colliding?”*

The answer lies in the **5-tuple**. While the server's destination IP (e.g.,
``203.0.113.10``) and destination port (``443``) remain identical for all clients,
each client connects from a distinct client IP and a unique, dynamically chosen
**ephemeral source port** (e.g., ``198.51.100.50:52134``). Because every client
connection has a distinct 5-tuple, the operating system kernel routes packets to the
exact matching connection socket without ambiguity.

Port Number Ranges (IANA Standards)
-----------------------------------

Port numbers are 16-bit unsigned integers, ranging from **0 to 65,535** (:math:`2^{16} = 65,536`
total possibilities). The Internet Assigned Numbers Authority (IANA) divides this
address space into three standardized categories:

.. list-table:: IANA Port Number Classifications
   :header-rows: 1
   :widths: 20 25 55

   * - Range
     - Classification
     - Usage & Permissions
   * - **0 – 1023**
     - **Well-Known / System Ports**
     - Reserved for core operating system and foundational internet services. On
       Unix and Linux, binding to ports below 1024 requires **root privileges** or
       the ``CAP_NET_BIND_SERVICE`` Linux kernel capability.
   * - **1024 – 49151**
     - **Registered Ports**
     - Assigned by IANA upon request for specific commercial, database, or open-source
       applications. Non-privileged regular users can bind to these ports without root.
   * - **49152 – 65535**
     - **Dynamic / Ephemeral / Private Ports**
     - Allocated automatically on-demand by client operating systems as temporary
       outbound source ports. Not assigned to any permanent server service.

Essential Well-Known Ports (0 – 1023)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

These ports form the backbone of everyday infrastructure administration:

.. list-table:: Standard Well-Known Services
   :header-rows: 1
   :widths: 12 14 18 56

   * - Port
     - Protocol
     - Service
     - Purpose
   * - ``20 / 21``
     - TCP
     - FTP
     - File Transfer Protocol (20 for data transfer, 21 for control commands).
   * - ``22``
     - TCP
     - SSH / SFTP
     - Secure Shell remote terminal login and secure file transfers.
   * - ``23``
     - TCP
     - Telnet
     - Legacy unencrypted remote text terminal (insecure; replaced by SSH).
   * - ``25``
     - TCP
     - SMTP
     - Simple Mail Transfer Protocol (server-to-server email relay).
   * - ``53``
     - UDP / TCP
     - DNS
     - Domain Name System. Standard queries use lightweight UDP; zone transfers
       (AXFR) and responses exceeding 512 bytes use TCP.
   * - ``67 / 68``
     - UDP
     - DHCP
     - Dynamic Host Configuration Protocol (67 server, 68 client broadcast).
   * - ``69``
     - UDP
     - TFTP
     - Trivial File Transfer Protocol used for PXE network booting.
   * - ``80``
     - TCP
     - HTTP
     - Hypertext Transfer Protocol for plaintext web browsing.
   * - ``110``
     - TCP
     - POP3
     - Post Office Protocol version 3 for email retrieval.
   * - ``123``
     - UDP
     - NTP
     - Network Time Protocol for clock synchronization.
   * - ``143``
     - TCP
     - IMAP
     - Internet Message Access Protocol for synced mailbox management.
   * - ``161 / 162``
     - UDP
     - SNMP
     - Simple Network Management Protocol (161 polling, 162 trap alerts).
   * - ``389``
     - TCP
     - LDAP
     - Lightweight Directory Access Protocol for user directory lookups.
   * - ``443``
     - TCP
     - HTTPS
     - HTTP over TLS/SSL encryption for secure web transactions and APIs.
   * - ``445``
     - TCP
     - SMB
     - Server Message Block for Windows network file and printer sharing.
   * - ``636``
     - TCP
     - LDAPS
     - Secure LDAP encrypted over TLS/SSL.

Common Registered Application Ports (1024 – 49151)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Backend services, microservices, databases, and caches typically bind within this range:

.. list-table:: Common Registered Application and Database Ports
   :header-rows: 1
   :widths: 14 14 18 54

   * - Port
     - Protocol
     - Service
     - Purpose
   * - ``1433``
     - TCP
     - MSSQL
     - Microsoft SQL Server database listener.
   * - ``1521``
     - TCP
     - Oracle DB
     - Oracle Database listener.
   * - ``3306``
     - TCP
     - MySQL / MariaDB
     - Relational database management system.
   * - ``5432``
     - TCP
     - PostgreSQL
     - Advanced open-source object-relational database.
   * - ``6379``
     - TCP
     - Redis
     - In-memory key-value data store and cache.
   * - ``8000``
     - TCP
     - Dev Servers
     - Default port for Django (``runserver``), FastAPI, and Python HTTP modules.
   * - ``8080``
     - TCP
     - Alternative HTTP
     - Apache Tomcat, Spring Boot, reverse proxies, and custom web applications.
   * - ``8443``
     - TCP
     - Alternative HTTPS
     - Secondary SSL/TLS listener when port 443 is already occupied.
   * - ``9090``
     - TCP
     - Prometheus
     - Monitoring and alerting metrics collection server.
   * - ``9200``
     - TCP
     - Elasticsearch
     - Search and analytics distributed engine REST API.
   * - ``27017``
     - TCP
     - MongoDB
     - Document-oriented NoSQL database.

Dynamic / Ephemeral Ports (49152 – 65535)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When your web browser connects to ``https://example.com``:

1. The destination port is fixed: ``443``.
2. Your operating system's IP stack automatically assigns a temporary **ephemeral port**
   from this range (e.g., port ``54321``) as the packet's source port.
3. The remote web server addresses its HTTP response packets back to your IP on port
   ``54321``.
4. When the browser closes the tab, the connection terminates, and after a brief timeout
   (the TCP ``TIME_WAIT`` state), the operating system returns port ``54321`` to the pool
   for future reuse.

In Linux, the exact ephemeral port range allocated by the kernel can be checked and
tuned via ``sysctl``:

.. code-block:: console

   $ cat /proc/sys/net/ipv4/ip_local_port_range
   32768   60999

Linux Listening Port Diagnostics
--------------------------------

Site Reliability Engineers and DevOps engineers frequently diagnose port conflicts,
verify whether background services started correctly, and ensure services are not
inadvertently exposed to public networks.

The Modern Diagnostic Standard: ``ss``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``ss`` (Socket Statistics) command from the ``iproute2`` package directly queries
kernel socket tables and is dramatically faster and more capable than the legacy
``netstat`` tool:

.. code-block:: console

   # Inspect all listening TCP sockets with process names and PIDs
   sudo ss -ltnp

Flag breakdown:

* ``-l`` (**listening**): Displays only listening sockets waiting for connections.
* ``-t`` (**tcp**): Filters for TCP sockets.
* ``-u`` (**udp**): Filters for UDP sockets.
* ``-n`` (**numeric**): Displays numerical IP addresses and port numbers (e.g.,
  ``:80``) instead of resolving hostnames and service names (e.g., ``:http``).
* ``-p`` (**processes**): Displays the executable process name and PID owning the
  socket (requires ``sudo`` or root privileges).

Filtering for Specific Ports
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To check whether a specific port (such as ``8080``) is already in use:

.. code-block:: console

   # Method 1: Pipeline through grep
   sudo ss -ltnp | grep :8080

   # Method 2: Native ss filtering syntax (faster and cleaner)
   sudo ss -ltnp '( sport = :8080 )'

Example output:

.. code-block:: text

   State   Recv-Q  Send-Q  Local Address:Port   Peer Address:Port  Process
   LISTEN  0       128           0.0.0.0:8080        0.0.0.0:*      users:(("node",pid=2435,fd=18))

Inspecting Address Bindings (0.0.0.0 vs 127.0.0.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When examining the ``Local Address:Port`` column in ``ss``:

* ``0.0.0.0:8080`` (or ``[::]:8080``): The service is bound to **all network
  interfaces**. It is accessible locally, over private LANs, and over the public internet
  if firewall rules permit.
* ``127.0.0.1:8080`` (or ``[::1]:8080``): The service is bound strictly to the **loopback
  interface (localhost)**. It is only accessible to processes running on the exact same
  physical machine. This is a critical security best practice for internal databases and
  upstream application workers behind Nginx.

Alternative Diagnostic Tools
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **``lsof`` (List Open Files)**:
   In Unix, sockets are file descriptors. ``lsof`` can identify what process is binding
   a port:

   .. code-block:: console

      sudo lsof -i :8080
      # COMMAND   PID   USER   FD   TYPE DEVICE SIZE/OFF NODE NAME
      # node     2435 deploy   18u  IPv4  89234      0t0  TCP *:8080 (LISTEN)

2. **``fuser`` (File User)**:
   Quickly identifies or kills the process holding a socket:

   .. code-block:: console

      # Identify the PID holding TCP port 8080
      fuser 8080/tcp

      # Kill the offending process holding TCP port 8080
      fuser -k 8080/tcp

Troubleshooting Port Conflicts (EADDRINUSE)
-------------------------------------------

One of the most frequent errors encountered during application deployment is:

.. code-block:: text

   Error: listen EADDRINUSE: address already in use 0.0.0.0:8080

Step-by-Step Resolution Runbook:
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Identify the offending process**:
   Run ``sudo ss -ltnp '( sport = :8080 )'`` or ``sudo lsof -i :8080`` to get the PID.
2. **Inspect the process details**:

   .. code-block:: console

      ps -fp <PID>

   Verify whether the process is an orphaned background worker, a rogue Docker
   container, or a duplicate service instance.
3. **Terminate gracefully**:

   .. code-block:: console

      sudo kill -15 <PID>

   If the process fails to terminate within 10 seconds, issue a forceful kill:

   .. code-block:: console

      sudo kill -9 <PID>

4. **Verify release**:
   Confirm that ``sudo ss -ltnp '( sport = :8080 )'`` returns zero lines before
   re-launching your service.

Port Security and Firewall Management
-------------------------------------

To protect listening ports from unauthorized external access, Linux distributions use
host-level firewalls backed by the Linux kernel's **Netfilter** framework.

Managing Ports with UFW (Ubuntu / Debian)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: console

   # Allow incoming SSH and HTTPS
   sudo ufw allow 22/tcp
   sudo ufw allow 443/tcp

   # Allow application port from a specific private subnet only
   sudo ufw allow from 192.168.1.0/24 to any port 8080 proto tcp

   # Deny incoming database traffic from the outside world
   sudo ufw deny 3306

   # Check active firewall rules
   sudo ufw status verbose

Managing Ports with Firewalld (RHEL / CentOS / Rocky)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: console

   # Open port 8080 permanently
   sudo firewall-cmd --permanent --add-port=8080/tcp

   # Reload firewall to apply changes
   sudo firewall-cmd --reload

   # List open ports
   sudo firewall-cmd --list-ports

Interview Q&A and Challenge
---------------------------

**Challenge Question: Which port is standard for HTTPS?**
  *Answer:* **Port 443**. Standard plaintext HTTP uses port **80**.

**Q1: What is the difference between a port and an IP address?**
  *Answer:* An IP address operates at the Network Layer (Layer 3) to uniquely identify
  a physical or virtual machine interface on a network. A port operates at the
  Transport Layer (Layer 4) to identify a specific application service or process
  listening on that machine.

**Q2: What is the maximum possible port number and why?**
  *Answer:* The maximum port number is **65,535**. Both TCP and UDP packet headers
  allocate exactly **16 bits** for the Source Port and Destination Port fields.
  :math:`2^{16} - 1 = 65,535` (with port 0 reserved).

**Q3: Why can regular (non-root) users not bind to port 80?**
  *Answer:* Ports 0 through 1023 are classified as **Well-Known / Privileged System
  Ports**. Unix and Linux require root privileges or the ``CAP_NET_BIND_SERVICE``
  capability to prevent unprivileged users or malicious scripts from impersonating
  standard system services (such as SSH, DNS, or HTTP).

**Q4: Can TCP and UDP use the same port number simultaneously?**
  *Answer:* **Yes.** TCP and UDP maintain entirely separate port namespaces in the
  kernel. For example, a DNS server routinely listens on both ``53/UDP`` (for standard
  queries) and ``53/TCP`` (for large responses and zone transfers) at the exact same
  time without conflict.

Related Topics
--------------

* :doc:`how_the_internet_works`
* :doc:`osi_model`
* :doc:`ip`
* :doc:`tcp_ip`
* :doc:`dns`
* :doc:`http`
* :doc:`ssh`
* :doc:`ping_vs_curl`
* :doc:`quick_reference`
