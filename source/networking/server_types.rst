.. _types-of-servers:

Types of Servers: Roles, Protocols, and Architectures in Modern Infrastructure
==============================================================================

.. figure:: assets/server-types-architecture.svg
   :alt: Architectural overview comparing the six foundational server types: Web Server, Database Server, Proxy Server, Mail Server, File Server, and Game Server, detailing their core protocols, default ports, operational mechanics, and workload profiles.
   :align: center
   :width: 100%
   :class: topic-infographic

   The six core server archetypes in distributed networks: how web, database, proxy, mail, file, and game servers deliver specialized computing workloads across the client–server boundary.

Overview
--------

In computer networking and system architecture, a **server** is both a physical or
virtual computing host and a dedicated software program (a background daemon or service)
that listens on a network interface for incoming client connections, processes tasks,
and returns resources, data, or state updates.

The **Client–Server Model** forms the backbone of distributed computing. Rather than
requiring every user endpoint to run local databases, store enterprise file systems, or
orchestrate multiplayer game physics, tasks are delegated to specialized server
systems optimized for specific computational workloads:

* **Hardware vs. Software Distinction**: A server machine is a physical or virtual host
  configured with high availability (redundant power supplies, ECC memory, high-speed
  network interface cards). A server daemon (such as ``nginx``, ``postgres``, or
  ``postfix``) is the specific operating system process bound to a network socket
  (IP address and port) that speaks a defined application protocol.
* **Workload Specialization**: No single server daemon architecture can serve all needs.
  A web server optimizes for high-concurrency event-driven network I/O, a database server
  optimizes for low-latency disk transactions and cache buffer pools, and a game server
  optimizes for single-core CPU frequency and sub-30ms UDP packet synchronization.

The Six Core Server Archetypes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Proxy Server**: An intermediary gateway positioned between clients and destination
   networks to provide privacy, egress filtering, ingress protection, and caching.
2. **Web Server**: Delivers web documents (HTML, CSS, JavaScript) and media assets over
   HTTP/HTTPS and routes dynamic API requests to application runtimes.
3. **Database Server**: Manages persistent structured and semi-structured data, guaranteeing
   transactional integrity, query execution, indexing, and crash recovery.
4. **Mail Server**: Orchestrates asynchronous store-and-forward message delivery, routing
   emails across domains via DNS MX records and serving mailboxes to clients.
5. **File Server**: Provides centralized network storage, directory shares, file locking,
   and role-based access control across local or wide-area networks.
6. **Game Server**: Runs an authoritative real-time physics and game-state simulation loop,
   synchronizing multiplayer inputs over low-latency UDP datagrams.

Prerequisites
-------------

To understand how these servers operate in production environments, review the following
foundations:

* :doc:`how_the_internet_works` and :doc:`network_types`: Client–server communication and network scope.
* :doc:`osi_model` and :doc:`tcp_ip`: Network encapsulation and transport protocols (TCP vs. UDP).
* :doc:`ports`: Sockets, IANA port numbers, and multiplexing.
* :doc:`protocols` and :doc:`application_layer`: Layer 7 application protocols (HTTP, SMTP, SMB, DNS).

.. _server-architecture-comparison:

Foundational Architecture Comparison
------------------------------------

Each server type uses distinct transport protocols, state management models, and
resource allocations:

.. list-table:: Core Server Types Comparison Matrix
   :header-rows: 1
   :widths: 14 22 14 16 16 18

   * - Server Type
     - Primary Function
     - Transport
     - Default Ports
     - State Model
     - Common Implementations
   * - **Proxy Server**
     - Gateway routing, privacy, egress/ingress control
     - TCP
     - ``8080``, ``3128``, ``1080``
     - Stateless (per connection)
     - Squid, Envoy, HAProxy, Nginx, Traefik
   * - **Web Server**
     - Delivers hypermedia documents and API ingress
     - TCP (QUIC on UDP)
     - ``80`` (HTTP), ``443`` (HTTPS)
     - Stateless protocol (session cookies/JWT)
     - Nginx, Apache HTTP Server, Caddy, IIS
   * - **Database Server**
     - Persistent data storage, queries, ACID guarantees
     - TCP
     - ``5432`` (PG), ``3306`` (MySQL)
     - Highly stateful (buffer pool, disk WAL)
     - PostgreSQL, MySQL, MongoDB, Redis, Oracle
   * - **Mail Server**
     - Asynchronous message routing and mailbox access
     - TCP
     - ``25``, ``587`` (SMTP), ``993`` (IMAP)
     - Stateful spool & mailbox storage
     - Postfix, Exim, Microsoft Exchange, Dovecot
   * - **File Server**
     - Centralized remote filesystem and file sharing
     - TCP / UDP
     - ``445`` (SMB), ``2049`` (NFS), ``22`` (SFTP)
     - Stateful (active file locks, mounts)
     - Samba, TrueNAS, Windows Server, Nextcloud
   * - **Game Server**
     - Real-time authoritative simulation and state sync
     - UDP (Custom / QUIC)
     - Custom (e.g., ``27015``, ``7777``)
     - Highly stateful (in-memory tick state)
     - Unreal Engine Dedicated Server, Agones, Nakama

.. _core-server-types-detailed:

Core Server Types Detailed Analysis
-----------------------------------

1. Proxy Server (Forward and Reverse)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **Proxy Server** acts as an intermediary bridge between a client application and an origin
server. Rather than a client communicating directly with a target host, the client routes
packets to the proxy, which evaluates, transforms, and forwards the traffic.

.. code-block:: text

   Forward Proxy:   [ Corporate Client ] ──> [ Forward Proxy ] ──> [ Public Internet ]
                                                (IP Masking, Egress Filter, Cache)

   Reverse Proxy:   [ Public Internet ]  ──> [ Reverse Proxy ] ──> [ Backend Web Cluster ]
                                                (TLS Offload, DDoS, Load Balancer)

* **Forward Proxy**:
  Positioned in front of client devices inside a private network or enterprise LAN.
  When an internal user visits an external website, the forward proxy masks the client's
  private IP address, enforces corporate acceptable-use policies, inspects outbound
  packets for Data Loss Prevention (DLP), and caches frequent static downloads to conserve
  expensive WAN bandwidth.
* **Reverse Proxy**:
  Positioned in front of internal backend web servers. To public internet users, the
  reverse proxy appears as the origin server. It handles TLS/SSL certificate termination,
  absorbs DDoS attacks, performs Web Application Firewall (WAF) rule inspection, compresses
  responses (gzip/brotli), and balances load across multiple application instances.
* **Key Software**: Envoy, HAProxy, Squid, Nginx, Traefik, Privoxy.
* **Key Ports**: ``8080`` (HTTP alternate proxy), ``3128`` (Squid default), ``1080`` (SOCKS5),
  ``80``/``443`` (Reverse proxy ingress).

2. Web Server
~~~~~~~~~~~~~

A **Web Server** processes incoming HTTP/HTTPS requests from clients (browsers, mobile
applications, command-line tools) and serves hypermedia resources (HTML, CSS, JavaScript,
images, videos) or routes dynamic requests to application runtimes.

* **Event-Driven Non-Blocking Architecture**:
  Modern web servers (like Nginx) use an asynchronous event-loop architecture (using
  kernel notification systems like Linux ``epoll`` or BSD/macOS ``kqueue``). A single worker
  process can maintain tens of thousands of concurrent connections (the C10K problem)
  with minimal memory overhead, unlike legacy thread-per-connection models.
* **Zero-Copy Static Serving**:
  For static media files, web servers invoke the Linux ``sendfile()`` system call to
  transfer data directly from disk buffer cache to the network interface socket buffer,
  completely bypassing user-space memory copies and maximizing bandwidth.
* **Dynamic Gateway Integration**:
  Web servers do not execute application business logic directly. Instead, they act as
  process gateways or reverse proxies, communicating with application runtimes via defined
  interfaces:
  
  * **WSGI / ASGI** (Python / Django / FastAPI) via Gunicorn or Uvicorn.
  * **PHP-FPM** (FastCGI Process Manager) via Unix domain sockets.
  * **Reverse Proxy HTTP** to Node.js, Go, or Java Spring Boot services.
* **Key Software**: Nginx, Apache HTTP Server, Caddy, Microsoft IIS, LiteSpeed.
* **Key Ports**: ``80`` (HTTP plaintext), ``443`` (HTTPS TLS), ``443``/UDP (HTTP/3 QUIC).

3. Database Server
~~~~~~~~~~~~~~~~~~

A **Database Server** provides structured, durable, and indexed storage for business
information. Backend applications execute queries against the database server over long-lived
TCP connections rather than writing raw unstructured files to disk.

* **Relational (RDBMS) vs. Non-Relational (NoSQL)**:
  
  * **RDBMS** (PostgreSQL, MySQL, MariaDB, Oracle): Employs structured tabular schemas,
    SQL query interfaces, foreign key constraints, and strict **ACID** (Atomicity,
    Consistency, Isolation, Durability) guarantees via write-ahead logging (WAL).
  * **NoSQL / Document / Key-Value** (MongoDB, Redis, Cassandra): Sacrifices rigid schema
    enforcement or multi-record transactions for horizontal partitioning (sharding),
    dynamic JSON structures, or in-memory sub-millisecond lookups.
* **Resource Profile**:
  Database servers are strictly **I/O- and memory-bound**. They allocate large shared
  memory areas (e.g., PostgreSQL ``shared_buffers``, MySQL InnoDB Buffer Pool) to keep
  frequently accessed table pages and B-Tree indexes in RAM, deferring disk writes until
  checkpoint flushes.
* **Key Software**: PostgreSQL, MySQL, MariaDB, MongoDB, Redis, Cassandra, SQLite (embedded).
* **Key Ports**: ``5432`` (PostgreSQL), ``3306`` (MySQL), ``27017`` (MongoDB), ``6379`` (Redis),
  ``1433`` (Microsoft SQL Server).

4. Mail Server
~~~~~~~~~~~~~~

A **Mail Server** operates an asynchronous store-and-forward message routing and retrieval
system. Unlike web servers where client and server must both be connected simultaneously,
email infrastructure guarantees message persistence even when destination servers or user
devices are temporarily offline.

* **The Three Mail Roles**:
  
  1. **Mail User Agent (MUA)**: The client application (Thunderbird, Apple Mail, Outlook).
  2. **Mail Transfer Agent (MTA)**: The server daemon (Postfix, Exim, Sendmail) that routes
     emails between mail servers over SMTP. It queries DNS **MX (Mail Exchanger)** records
     to locate destination hosts.
  3. **Mail Delivery Agent (MDA)**: The component (Dovecot, Cyrus) that places received
     emails into user mailbox storage (Maildir or mbox) and allows clients to read them
     over IMAP or POP3.
* **Email Protocols**:
  
  * **SMTP (Simple Mail Transfer Protocol)**: Dispatches and relays messages (Ports ``25`` for
    server-to-server relay; ``587`` with STARTTLS for authenticated client submission).
  * **IMAP (Internet Message Access Protocol)**: Retains messages on the server while syncing
    folders, read states, and flags across multiple devices (Port ``993`` with SSL/TLS).
  * **POP3 (Post Office Protocol 3)**: Downloads messages to the local client and typically
    deletes them from the server (Port ``995`` with SSL/TLS).
* **Security & Authentication Frameworks**:
  To prevent spam and spoofing, mail servers enforce DNS-backed authentication:
  
  * **SPF (Sender Policy Framework)**: Declares which IP addresses are permitted to send mail
    on behalf of a domain.
  * **DKIM (DomainKeys Identified Mail)**: Cryptographically signs outgoing emails with a private
    key; the receiving server verifies the signature against the public key published in DNS.
  * **DMARC**: Specifies policy actions (quarantine, reject) if SPF or DKIM checks fail.
* **Key Software**: Postfix, Exim, Sendmail, Microsoft Exchange, Dovecot.

5. File Server
~~~~~~~~~~~~~~

A **File Server** provides centralized storage, management, and network sharing of files
and directories across workstations in a local area network (LAN) or private cloud.

* **Network Sharing Protocols**:
  
  * **SMB / CIFS (Server Message Block)**: The primary file sharing protocol for Windows,
    supported on Linux via **Samba**. It provides opportunistic file locking (oplocks),
    user authentication, and native integration with Active Directory domain controllers.
  * **NFS (Network File System)**: The standard distributed file system protocol for Unix
    and Linux environments. It mounts remote directories directly into the client's local
    directory tree with low network overhead.
  * **SFTP (SSH File Transfer Protocol)**: Secure, encrypted file transfer operating over
    SSH (port ``22``), offering robust access control and firewall friendliness.
* **Enterprise Features**:
  File servers enforce **POSIX ACLs** (Access Control Lists) or Windows NTFS permissions,
  implement disk quotas per user, perform continuous background data scrubbing, and create
  point-in-time snapshots (using filesystems like ZFS or Btrfs) to protect against accidental
  file deletion or ransomware.
* **Key Software**: Samba, TrueNAS, OpenMediaVault, Windows Server File and Storage Services,
  Nextcloud.
* **Key Ports**: ``445`` (SMB over TCP), ``2049`` (NFS), ``22`` (SFTP / SSH), ``20``/``21`` (FTP legacy).

6. Game Server
~~~~~~~~~~~~~~

A **Game Server** runs a dedicated, authoritative simulation loop that coordinates real-time
multiplayer gameplay, physics calculations, collision detection, and player interactions.

* **The Authoritative Server Architecture**:
  In competitive online gaming, the client cannot be trusted. If a client calculated its own
  position or bullet trajectory, malicious players could modify memory to teleport or aimbot.
  Instead, the client transmits only raw inputs (keystrokes, mouse deltas) to the server.
  The server executes physics simulations, validates rules, updates the world state, and
  broadcasts canonical updates back to all connected players.
* **The Simulation Tick Rate**:
  Game servers execute at a fixed frequency called the **Tick Rate** (commonly 64 Hz or 128 Hz;
  meaning 64 or 128 complete simulation steps per second). Every tick, the server:
  
  1. Consumes and validates player input packets.
  2. Runs physics and world collision updates.
  3. Reconciles player positions.
  4. Serializes state deltas and broadcasts them via UDP.
* **Why UDP Dominates Over TCP in Gaming**:
  TCP enforces strict in-order delivery and automatic packet retransmission. If a single packet
  is dropped in TCP, all subsequent packets must wait in the buffer (known as
  **Head-of-Line Blocking**), causing a sudden 200–500ms lag spike.
  In fast-paced multiplayer games, a delayed position update from 100ms ago is completely
  worthless. Game servers use connectionless **UDP** datagrams: if a state packet is lost,
  it is simply ignored because the next incoming packet (arriving 10ms later) contains the
  latest real-time world state.
* **Network Smoothing Techniques**:
  
  * **Client-Side Prediction**: The client renders player movement immediately without
    waiting for server round-trip confirmation, preventing visible input lag.
  * **Server Reconciliation**: If the server's authoritative tick diverges from the client's
    predicted state, the client snaps or interpolates back to the authoritative position.
  * **Lag Compensation**: The server rewinds world physics to the exact moment an action
    was initiated on the client to evaluate hit detection fairly across varying latencies.
* **Key Software**: Dedicated game server binaries (Unreal Engine Dedicated Server, Unity
  Multiplayer, Valve Dedicated Server / SRCDS), Agones (Kubernetes game server orchestrator),
  Nakama, Photon Server.
* **Key Ports**: Custom UDP port ranges (e.g., ``27015`` for Source Engine, ``7777`` for Unreal Engine).

.. _server-communication-paradigms:

Server Communication Paradigms
------------------------------

The reason these six server types differ so fundamentally in software design stems from
their underlying communication models:

.. figure:: assets/server-communication-models.svg
   :alt: Architectural comparison of three core server communication paradigms: Request-Response for Web and Database servers, Store-and-Forward for Mail and File servers, and Authoritative Tick Loop Streaming for Game servers.
   :align: center
   :width: 100%
   :class: topic-infographic

   Comparing the three fundamental server communication paradigms: synchronous client pull, asynchronous store-and-forward relay, and authoritative real-time push streaming.

1. **Request–Response (Pull Architecture)**:
   Employed by Web and Database servers. The client opens a TCP connection, submits a discrete
   request, and waits for a structured response. Connections are either closed immediately or
   kept alive in an idle pool. Latencies of 50ms–300ms are acceptable.
2. **Store-and-Forward (Asynchronous Spooling)**:
   Employed by Mail servers and batch file synchronizers. Senders submit messages to a local
   spool on disk. The server attempts delivery to the destination host, automatically retrying
   for hours or days if the remote server is unreachable. Latencies of seconds to minutes are
   standard.
3. **Authoritative Continuous Stream (Push Architecture)**:
   Employed by Game servers. The server continuously pushes world state updates at 64–128 Hz
   over lightweight UDP packets. Missing packets are dropped in favor of newer updates.
   Latencies above 50ms visibly degrade user experience; latencies above 100ms cause severe
   desynchronization.

Verification and Diagnostics
----------------------------

Use standard command-line utilities to inspect, test, and verify listening server daemons
and network endpoints.

1. Verify Web Server Connectivity
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Check whether a web server daemon is actively listening and inspect HTTP response headers:

.. code-block:: bash

   # Inspect local listening sockets for HTTP (80) and HTTPS (443)
   ss -tulpn | grep -E ':(80|443)\b'

   # Test local HTTP response code and headers
   curl -I http://localhost:80

   # Verify TLS certificate details and handshake negotiation
   curl -Iv https://localhost:443

2. Verify Database Server Port Binding
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Verify whether database daemons accept connections:

.. code-block:: bash

   # Check PostgreSQL daemon readiness on port 5432
   pg_isready -h localhost -p 5432

   # Test raw TCP port connectivity to MySQL without credentials
   nc -zv localhost 3306

3. Verify Proxy Server Forwarding
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Test outbound connectivity through a proxy gateway:

.. code-block:: bash

   # Make an HTTP request through an explicit forward proxy gateway on port 8080
   curl -x http://proxy.example.com:8080 -I https://httpbin.org/ip

   # Verify environment proxy configuration
   env | grep -i proxy

4. Verify Mail Server DNS and Submission Ports
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Diagnose mail exchanger resolution and test SMTP banner response:

.. code-block:: bash

   # Query DNS MX records for the target email domain
   dig MX example.com +short

   # Connect to SMTP submission port with STARTTLS negotiation
   openssl s_client -connect mail.example.com:587 -starttls smtp -crlf

5. Verify File Server Shares and Mounts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Inspect remote SMB or NFS network shares:

.. code-block:: bash

   # List available SMB shares on a Samba or Windows file server
   smbclient -L //192.168.1.50 -U guest -N

   # Probe available NFS exports on an NFS server
   showmount -e 192.168.1.50

6. Verify Game Server UDP Port Responsiveness
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Test UDP socket accessibility and measure packet jitter:

.. code-block:: bash

   # Probe whether a game server's UDP port is reachable
   nc -zvu game.example.com 27015

   # Measure continuous packet loss and network jitter to game server host
   mtr --report --report-cycles=10 game.example.com

Troubleshooting Common Server Failures
--------------------------------------

Port Conflicts (``Address already in use`` / ``EADDRINUSE``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Symptom**: A server daemon fails to start with errors such as
  ``bind() to 0.0.0.0:80 failed (98: Address already in use)``.
* **Cause**: Another daemon (e.g., Apache running when trying to start Nginx, or an old
  orphaned process) is already bound to that socket.
* **Resolution**: Identify the conflicting PID using ``ss`` or ``lsof`` and terminate or
  reconfigure it:

  .. code-block:: bash

     sudo ss -tulpn | grep ':80\b'
     sudo systemctl stop apache2
     sudo systemctl start nginx

Connection Refused vs. Connection Timed Out
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Connection Refused (``ECONNREFUSED``)**:
  Packets reached the destination host, but no server daemon was actively listening on that
  target port. The operating system kernel immediately returned a TCP ``RST`` (Reset) packet.
  *Fix*: Verify that the server service is running (``sudo systemctl status <service>``) and
  bound to ``0.0.0.0`` rather than ``127.0.0.1`` if external access is needed.
* **Connection Timed Out (``ETIMEDOUT``)**:
  Packets were silently dropped along the network path or blocked by a firewall (iptables,
  nftables, UFW, or cloud security groups). No response was returned before the client timeout.
  *Fix*: Inspect firewall rules on the host and intermediate network gateways:

  .. code-block:: bash

     sudo ufw status
     sudo iptables -L -n -v

Reverse Proxy ``502 Bad Gateway`` and ``504 Gateway Timeout``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **``502 Bad Gateway``**:
  The reverse proxy (Nginx, Envoy) received a request successfully, but the upstream
  application server (Gunicorn, Node.js, PHP-FPM) crashed, refused the connection, or closed
  the socket prematurely.
* **``504 Gateway Timeout``**:
  The upstream application server accepted the connection but took longer to process the
  request than the proxy's configured read timeout (e.g., ``proxy_read_timeout 60s;``).

Mail Delivery Failures and MX Misconfigurations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Symptom**: Outgoing emails bounce with ``550 5.7.1 Service unavailable`` or land in spam folders.
* **Cause**: Missing or misaligned SPF TXT records, broken DKIM cryptographic signatures, or
  PTR reverse DNS records that do not match the mail server's Fully Qualified Domain Name (FQDN).
* **Resolution**: Verify reverse DNS PTR lookup and validate SPF records:

  .. code-block:: bash

     dig -x <SERVER_PUBLIC_IP> +short
     dig TXT example.com +short

Game Server Desynchronization and Tick Lag
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Symptom**: Players experience "rubberbanding" (teleporting backward) and unresponsive hits.
* **Cause**: The game server host's CPU is overloaded, causing the simulation tick rate to drop
  below the target frequency (e.g., dropping from 128 Hz to 35 Hz), or network buffer bloat is
  introducing excessive packet jitter.
* **Resolution**: Pin game server threads to dedicated CPU cores, disable CPU frequency scaling
  powersave modes, and ensure network QoS prioritizes UDP game traffic.

Related Topics
--------------

* :doc:`how_the_internet_works`: The end-to-end internet request lifecycle.
* :doc:`network_types`: Understanding PAN, LAN, CAN, MAN, and WAN network scopes.
* :doc:`ports`: Comprehensive guide to socket addressing and port multiplexing.
* :doc:`protocols` and :doc:`application_layer`: Core protocols governing server communication.
* :doc:`server_request_lifecycle`: Deep dive into how requests traverse edge, web, app, and data layers.
* :doc:`load_balancing`: Distributing client traffic across pools of redundant web servers.
* :doc:`../devops/nginx/index`: Production Nginx web serving, reverse proxying, and caching.
* :doc:`../postgres/index`: Administering, optimizing, and backing up PostgreSQL database servers.
