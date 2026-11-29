=====
Nginx
=====

Nginx (pronounced *engine-x*) is a high-performance, open-source HTTP web server,
reverse proxy, load balancer, and content cache created by Igor Sysoev to solve the
C10K concurrency challenge—handling 10,000 or more simultaneous connections on commodity
hardware.

Instead of dedicating an operating system process or thread to every incoming connection,
Nginx uses an asynchronous, event-driven, non-blocking architecture. A single worker
process multiplexes thousands of concurrent connections with low, predictable memory
consumption.

.. figure:: assets/nginx-request-path.svg
   :alt: Visual diagram of Nginx edge routing. Client browsers connect over HTTP and HTTPS. Nginx inspects the request URI and rules: static files are streamed directly from the local document root on disk via kernel sendfile, while dynamic API calls are reverse-proxied to backend application servers.
   :align: center
   :width: 100%
   :class: topic-infographic

   Nginx acts as an edge gateway: serving static files directly from disk while proxying dynamic requests to application upstreams.

Overview and core capabilities
------------------------------

Nginx commonly fulfills five primary roles in modern web infrastructure:

1. **Static Web Server:** Streams HTML, CSS, JavaScript bundles, images, and video directly
   from disk using kernel-level zero-copy transfers (``sendfile``).
2. **Reverse Proxy:** Fronts internal application runtimes (Django, Node.js, Go, FastAPI, Ruby
   on Rails), shielding them from public exposure and buffering client traffic.
3. **TLS/SSL Terminator:** Offloads cryptographic handshake overhead and certificate management
   from backend application services.
4. **Load Balancer:** Distributes incoming traffic across redundant application instances using
   round-robin, least-connections, or hash-based scheduling.
5. **HTTP Content Cache:** Stores proxied upstream responses in local storage to eliminate redundant
   application compute.

These capabilities can be combined within a single Nginx configuration:

.. code-block:: nginx

   upstream application_cluster {
       server 127.0.0.1:8000;
       server 127.0.0.1:8001;
       keepalive 32;
   }

   server {
       listen 80;
       listen 443 ssl http2;
       server_name example.com www.example.com;

       ssl_certificate     /etc/ssl/certs/example.com.crt;
       ssl_certificate_key /etc/ssl/private/example.com.key;

       # Serve static assets directly from disk
       location /static/ {
           root /var/www/example;
           sendfile on;
           tcp_nopush on;
           expires 30d;
           add_header Cache-Control "public, no-transform";
       }

       # Route dynamic requests to upstream application workers
       location /api/ {
           proxy_pass http://application_cluster;
           proxy_http_version 1.1;
           proxy_set_header Connection "";
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;
       }
   }

Nginx vs. Apache architectural comparison
-----------------------------------------

Web servers historically relied on dedicated processes or threads for each client connection.
Understanding how Nginx differs from the Apache HTTP Server clarifies when to use each or how to
deploy them together.

.. figure:: assets/nginx-vs-apache-architecture.svg
   :alt: Architecture comparison contrasting Nginx's asynchronous event-driven worker model where one worker multiplexes thousands of connections via epoll against Apache's process-per-request or thread-per-request multi-processing modules.
   :align: center
   :width: 100%
   :class: topic-infographic

   Nginx uses an asynchronous event-driven worker model, whereas Apache allocates threads or processes per client connection.

Architectural differences:

* **Concurrency Model:** Nginx uses a fixed number of single-threaded worker processes running
  non-blocking event loops (``epoll`` on Linux, ``kqueue`` on FreeBSD/macOS). Apache uses
  Multi-Processing Modules (MPMs): ``prefork`` assigns one OS process per connection, while
  ``worker`` and ``event`` allocate dedicated threads per connection.
* **Memory Footprint:** Nginx maintains a flat, predictable memory profile (~2–5 MB per worker),
  regardless of connection volume. Apache's memory consumption scales linearly with connection
  count, risking CPU context-switching thrashing and out-of-memory swapping under high concurrency.
* **Dynamic Content:** Apache executes dynamic code directly inside its process space via embedded
  interpreters (such as ``mod_php``). Nginx does not embed language runtimes; it proxies dynamic
  requests over FastCGI, WSGI, ASGI, or HTTP to standalone application managers (such as PHP-FPM,
  Gunicorn, or Uvicorn).
* **Configuration Flexibility:** Apache reads decentralized ``.htaccess`` files from web directories
  at request runtime, allowing non-root developers to modify rewrite rules dynamically. Nginx parses
  and compiles configuration strictly into memory at startup; it does not read directory-level
  configuration files, eliminating unnecessary filesystem lookups.

.. list-table::
   :header-rows: 1
   :widths: 22 39 39

   * - Metric / Feature
     - Nginx
     - Apache HTTP Server
   * - Concurrency Model
     - Asynchronous, event-driven, non-blocking
     - Multi-processing modules (prefork, worker, event)
   * - Memory Usage Under Load
     - Low, constant, flat per-worker footprint
     - Higher; scales linearly with active connections
   * - Static File Delivery
     - Zero-copy kernel streaming (``sendfile``)
     - Fast with event MPM, but higher thread overhead
   * - Dynamic Script Handling
     - Proxied via FastCGI/uWSGI/HTTP to external runtimes
     - Native in-process modules (``mod_php``) or FastCGI
   * - Directory Configuration
     - Centralized only (compiled into memory)
     - Decentralized runtime overrides via ``.htaccess``
   * - Recommended Production Role
     - Edge reverse proxy, TLS termination, static cache
     - Dynamic application host or legacy shared hosting

.. tip::

   **The Complementary Two-Tier Architecture:** In production, Nginx and Apache are often paired:
   Nginx acts as the public-facing edge proxy (listening on ports 80/443, terminating TLS, serving
   cached static files, and absorbing slow clients) and reverse-proxies dynamic requests to an
   internal Apache instance (listening on loopback port 8080) that executes legacy modules or
   ``.htaccess`` rules.

Process architecture and event-driven I/O
-----------------------------------------

Nginx isolates supervisory responsibilities from client traffic processing through a multi-process
hierarchy.

.. figure:: assets/nginx-process-architecture.svg
   :alt: Nginx process hierarchy diagram. A master process running as root reads configuration, binds low ports 80 and 443, and supervises worker processes running as www-data. Each worker runs a single-threaded non-blocking event loop handling client connections.
   :align: center
   :width: 100%
   :class: topic-infographic

   A privileged master process supervises unprivileged worker processes, each running a non-blocking event loop.

The Master Process
~~~~~~~~~~~~~~~~~~

The master process runs as the privileged user (typically ``root``). It does not handle client
connections or process HTTP requests. Its responsibilities are:

* Reading, parsing, and validating the configuration files (``/etc/nginx/nginx.conf``).
* Reading privileged SSL/TLS private keys that cannot be readable by unprivileged accounts.
* Binding restricted network sockets (ports 80 and 443) and passing the file descriptors to workers.
* Spawning, monitoring, and managing the lifecycle of worker processes.
* Processing administrative signals from systemd or the CLI (``SIGHUP``, ``SIGQUIT``, ``SIGTERM``, ``SIGUSR1``).

Worker Processes
~~~~~~~~~~~~~~~~

Worker processes run under an unprivileged system user (such as ``www-data`` on Debian/Ubuntu or
``nginx`` on RHEL/Rocky Linux). Each worker:

* Runs an autonomous, single-threaded event loop utilizing OS multiplexing primitives (``epoll``
  on Linux, ``kqueue`` on macOS/BSD).
* Accepts incoming TCP sockets directly from the kernel listen queue.
* Negotiates TLS handshakes, parses HTTP request headers, and applies routing rules.
* Streams static files from disk or maintains asynchronous connections to upstream applications.

Capacity configuration in ``nginx.conf``:

.. code-block:: nginx

   # Automatically set worker processes equal to the number of CPU cores
   worker_processes auto;

   events {
       # Maximum concurrent connections handled by each individual worker process
       worker_connections 1024;

       # Accept as many connections as possible upon notification
       multi_accept on;

       # Use Linux epoll for high-performance I/O multiplexing
       use epoll;
   }

The theoretical simultaneous connection capacity of the instance equals:

.. math::

   \text{Max Connections} = \text{worker\_processes} \times \text{worker\_connections}

For a reverse proxy, each proxied request consumes two connections (one from the client and one to
the upstream), so the effective simultaneous client capacity is approximately half the calculated
maximum.

.. _nginx-graceful-reload:
.. _zero-downtime-graceful-reload:

Graceful Configuration Reload
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When modifying Nginx configuration, apply changes using ``systemctl reload nginx`` or ``nginx -s reload``
rather than restarting the service:

1. The administrator triggers a reload (sending ``SIGHUP`` to the master process).
2. The master process re-reads and syntax-tests the configuration files.
3. If valid, the master forks a new generation of worker processes running the updated configuration.
4. The master signals the old worker processes (``SIGQUIT``).
5. Old workers immediately stop accepting new incoming connections.
6. Old workers continue serving their active in-flight requests until complete, then terminate cleanly.

This graceful transition is intended to keep active requests working while
new workers use the updated configuration. It does not replace health checks:
failed reloads, application failures, or long-lived connections can still
affect availability.

Installation and service control
---------------------------------

Install Nginx from the official package repository for your operating system distribution:

Ubuntu and Debian
~~~~~~~~~~~~~~~~~

.. code-block:: console

   sudo apt update
   sudo apt install nginx
   sudo systemctl enable --now nginx

RHEL family (RHEL, CentOS Stream, Rocky Linux, AlmaLinux, Fedora)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: console

   sudo dnf install nginx
   sudo systemctl enable --now nginx

Service Management Operations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Manage the Nginx systemd daemon using standard operations:

.. code-block:: console

   # Check active runtime status and worker PID tree
   sudo systemctl status nginx

   # Apply configuration changes through a graceful worker reload
   sudo systemctl reload nginx

   # Restart the service; this may interrupt active connections
   sudo systemctl restart nginx

   # Stop or start the daemon
   sudo systemctl stop nginx
   sudo systemctl start nginx

.. warning::

   Prefer ``systemctl reload`` for configuration changes. Nginx starts workers with the new
   configuration and gracefully drains old workers; a service restart may interrupt active
   connections.

Verification and Diagnostics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Always validate configuration syntax before reloading, and confirm the service responds locally:

.. code-block:: console

   # Validate configuration syntax and check referenced files
   sudo nginx -t

   # Verify HTTP response status and server header locally
   curl -I http://localhost

If Nginx is reachable locally but external requests fail, verify that the host firewall allows
incoming traffic on port 80 (HTTP) and port 443 (HTTPS):

.. code-block:: console

   # Ubuntu / Debian (UFW)
   sudo ufw allow 'Nginx Full'

   # RHEL / Rocky Linux (firewalld)
   sudo firewall-cmd --permanent --add-service=http --add-service=https
   sudo firewall-cmd --reload

Filesystem directory structure and layout
-----------------------------------------

Nginx follows a standardized directory structure across Linux distributions, with minor packaging
variations between Debian and RHEL families.

.. figure:: assets/nginx-directory-structure.svg
   :alt: Directory structure taxonomy of Nginx showing /etc/nginx/nginx.conf, /etc/nginx/conf.d/, Debian sites-available and sites-enabled symlinks, default document root /var/www/html, and logs in /var/log/nginx/.
   :align: center
   :width: 100%
   :class: topic-infographic

   Standard Linux filesystem paths for Nginx configuration, modular site definitions, web assets, and logs.

1. Main Configuration File (``/etc/nginx/nginx.conf``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The central entry point loaded when Nginx starts. It defines global system directives
(``worker_processes``, ``user``, ``pid``), the ``events`` context (``worker_connections``), and the
base ``http`` block containing shared MIME types, logging formats, and include statements.

2. Modular Configuration Directories (``conf.d/`` vs. ``sites-*``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Nginx supports splitting configuration into modular virtual server files:

* **Universal Standard (``/etc/nginx/conf.d/*.conf``):** Used across RHEL, Rocky Linux, Alpine,
  and modern Debian distributions. Any file ending with ``.conf`` inside this directory is automatically
  included in the ``http`` block.
* **Debian / Ubuntu Convention (``sites-available/`` and ``sites-enabled/``):** Virtual server files
  are authored inside ``/etc/nginx/sites-available/`` and activated by creating a symbolic link into
  ``/etc/nginx/sites-enabled/``:

  .. code-block:: console

     # Author configuration
     sudo nano /etc/nginx/sites-available/example.com.conf

     # Enable site via symlink
     sudo ln -s /etc/nginx/sites-available/example.com.conf /etc/nginx/sites-enabled/

     # Test and reload
     sudo nginx -t
     sudo systemctl reload nginx

3. Web Content Root (``/var/www/html/``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The default document root directory where static assets reside. Set via the ``root`` directive:

.. code-block:: nginx

   root /var/www/html;

Ensure worker processes have read and traverse permissions (``chmod 755`` on parent directories and
``chmod 644`` on files). Never make document roots writable by the web server user unless specific
upload directories require it.

4. Logs and Diagnostic Discovery
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Nginx outputs runtime diagnostics into ``/var/log/nginx/``:

* **``access.log``:** Records every client request, status code, response time, and user agent.
* **``error.log``:** Records configuration warnings, connection timeouts, worker crashes, and SSL
  negotiation failures.

To inspect the complete active in-memory configuration (including all resolved nested ``include`` files),
use the diagnostic discovery command:

.. code-block:: console

   sudo nginx -T

.. note::

   Review ``nginx -T`` output before copying or sharing it because the expanded configuration may
   reveal private paths, internal IP addresses, or sensitive credentials.

Configuration model
-------------------

Nginx configuration is built from nested contexts. The main configuration
file commonly includes other files; the active include paths depend on the
distribution's package layout. A file placed in a directory is not necessarily
loaded unless an ``include`` directive matches it.

.. figure:: assets/nginx-http-context-hierarchy.svg
   :alt: Nginx context hierarchy showing the top-level main context, the sibling events and http contexts, upstream and server blocks inside http, and a location block inside a server block.
   :align: center
   :width: 100%
   :class: topic-infographic

   HTTP routing rules are nested under http, server, and location contexts; upstream groups are defined alongside server blocks.

The usual HTTP hierarchy is:

* The ``http`` context contains HTTP-wide settings and virtual servers.
* A ``server`` context matches a listening address and host name.
* A ``location`` context selects behavior for a request URI.

Other contexts such as ``main`` and ``events`` configure the process and
connection handling. Directives are valid only in particular contexts, so
check the directive documentation when Nginx reports an “is not allowed here”
error. Debian-based packages often provide ``sites-available`` and
``sites-enabled`` directories; other packages commonly use ``conf.d``. Keep
the example in the include path that the installed configuration actually
uses.

.. code-block:: console

   sudo nginx -t
   sudo nginx -T

``nginx -t`` checks configuration syntax and referenced files. ``nginx -T``
prints the expanded active configuration, which can help locate duplicate or
overriding server blocks.

Serve a static site
-------------------

A server block can map a host name to a document root. Place this block in an
included file inside the ``http`` context:

.. code-block:: nginx

   server {
       listen 80;
       server_name www.example.com;
       root /var/www/example;
       index index.html;

       location / {
           try_files $uri $uri/ =404;
       }
   }

Nginx must be able to traverse the parent directories and read the requested
files. Give it the minimum filesystem permissions needed; do not make a site
writable by the web-server account unless the application requires it. The
``try_files`` rule serves an existing file or directory and otherwise returns
404. A client-side single-page application may need a deliberate fallback to
``index.html`` instead, because its routes are not physical files:

.. code-block:: nginx

   location / {
       try_files $uri $uri/ /index.html;
   }

Location selection
------------------

.. figure:: assets/nginx-location-precedence.svg
   :alt: Nginx location selection flow: match an exact location first, remember the longest prefix, skip regular expressions for a caret-tilde prefix, otherwise use the first matching regular expression or fall back to the remembered prefix.
   :align: center
   :width: 100%
   :class: topic-infographic

   Nginx checks the selected virtual server's locations in a defined order.

Nginx first checks for an exact ``location =`` match. Otherwise it remembers
the longest matching prefix location. Unless that prefix uses ``^~``, Nginx
then checks regular-expression locations in configuration order and uses the
first matching expression; if none matches, it uses the remembered prefix.
This means file-extension rules can override a broad prefix. Keep regular
expressions narrow and test representative paths after changing locations.
See the `Nginx location documentation
<https://nginx.org/en/docs/http/ngx_http_core_module.html#location>`__ for the
full matching rules.
For hostname routing, proxy URI handling, and safe static-file locations,
see :doc:`Routing and Static Content <routing_and_static_content>`.

HTTP reverse proxy
------------------

A reverse proxy accepts a client request and forwards it to an application
that is not directly exposed to the client. Place this example in Nginx's
``http`` context. It assumes two local application instances listen on ports
8000 and 8001:

.. code-block:: nginx

   upstream application {
       server 127.0.0.1:8000;
       server 127.0.0.1:8001;
   }

   server {
       listen 80;
       server_name app.example.com;

       location / {
           proxy_pass http://application;
           proxy_set_header Host $host;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;
           proxy_connect_timeout 5s;
           proxy_read_timeout 30s;
       }

       location = /health {
           access_log off;
           default_type text/plain;
           return 200 "OK\n";
       }
   }

The application should listen on a private interface or loopback when only
Nginx is intended to reach it. The forwarded headers describe the original
request; configure the application to trust them only when the request came
through a known proxy. Otherwise a client could forge an address or scheme.
The health route above verifies that Nginx can respond, not that the
application or its dependencies are ready. Use a separate readiness check
when those components must be tested.

Load balancing
--------------

Nginx uses round-robin by default. ``least_conn`` and hash-based methods are
alternatives for workloads that need them. Affinity does not replace shared
application state. Open-source Nginx uses passive upstream failure
observation; active health checks are an NGINX Plus feature.

.. figure:: assets/nginx-topic-map.svg
   :alt: A browser connects to Nginx. Nginx proxies a request to one selected application upstream; two servers show traffic distribution. A separate response path returns through Nginx to the client. Upstream selection and failure handling depend on the configured balancing policy and checks.
   :align: center
   :width: 100%
   :class: topic-infographic

   Nginx selects an upstream instance based on balancing policy; the selected upstream returns the response.

The :doc:`upstream resilience guide <upstream_resilience>` compares balancing,
failure handling, retries, timeouts, and connection reuse.

HTTPS and certificates
----------------------

An HTTPS virtual server needs a certificate chain and its matching private
key. Protect the key, automate renewal, and verify the certificate served for
each hostname. The :doc:`TLS and access control guide <tls_and_access_control>`
covers rotation, proxy-to-proxy TLS, redirect loops, client identity, and
response headers.

Security boundaries
-------------------

Expose only the listeners and routes the service needs. Keep application
upstreams private when Nginx is the intended public entry point, grant the
Nginx worker only the file access it needs, and keep Nginx and its modules
patched. Apply authentication and authorization at the application or a
deliberately configured gateway; hiding a route or version string is not
access control. For request limits and worker capacity, see
:doc:`Capacity and Observability <capacity_and_observability>`.

Response caching
----------------

Nginx can cache proxied responses, but cache keys, freshness, cookies, and
authorization determine whether responses may safely be shared. The
:doc:`caching and deployment guide <caching>` shows public
response caching, cache-bypass conditions, stampede controls, and validation
before reload.

Logs and troubleshooting
------------------------

.. _nginx-response-status-troubleshooting:

.. figure:: assets/nginx-error-boundaries.svg
   :alt: Request path from a client through Nginx to a local file or an upstream application, with common 403 and 404 local causes and common 502 and 504 upstream causes.
   :align: center
   :width: 100%
   :class: topic-infographic

   Use the response code to choose which request hop to inspect first.

For an incident, compare Nginx access and error logs with upstream
application and dependency signals. A 502 or 504 is a symptom; identify which
hop failed before changing timeouts. See
:doc:`upstream resilience <upstream_resilience>` and
:doc:`capacity and observability <capacity_and_observability>`.

Start with the active configuration, build details, error log, and a request
that selects the intended virtual server:

.. code-block:: console

   sudo nginx -t
   sudo nginx -T | less
   nginx -V 2>&1
   sudo tail -f /var/log/nginx/error.log
   curl -sv -H 'Host: app.example.com' http://127.0.0.1/

Adapt the host, listener, and log path to the deployment. The expanded
configuration can contain internal addresses or credentials; review it before
sharing. A ``502`` commonly points to an upstream refusal, reset, or invalid
response; a ``504`` means an upstream operation exceeded its configured
timeout. A ``499`` records a client that closed the request before Nginx sent
its response, while ``413`` usually indicates a request body exceeded
``client_max_body_size``. Check logs to confirm which layer produced a status.

For a local file route, a 403 often points to an access rule or a file that
the worker cannot read; a 404 often points to a missing file or an incorrect
URI-to-path mapping. A proxied application can return these statuses too, so
confirm their origin in the logs. See
:doc:`file routing and 403/404 checks <routing_and_static_content>` for the
local path and permission checks.

Nginx can also run in a container or serve as a controller-managed ingress
component. In those deployments, configuration and lifecycle are owned by the
container image or orchestration controller; avoid editing generated files
inside a running container. See :doc:`Docker <../docker>` and
:doc:`Kubernetes <../kubernetes/index>` for those deployment models.

Related Topics
--------------

- :doc:`Upstream Resilience <upstream_resilience>`
- :doc:`Routing and Static Content <routing_and_static_content>`
- :doc:`TLS and Access Control <tls_and_access_control>`
- :doc:`Capacity and Observability <capacity_and_observability>`
- :doc:`Nginx caching <caching>`
- :doc:`Safe Configuration Deployment <deployment>`
- :doc:`Load balancing <../../networking/load_balancing>`
- :doc:`Server health checks <../server_health_checks>`
- :doc:`Troubleshoot Nginx and firewall access <../troubleshoot_nginx_public_ip_firewall>`
- `Nginx Beginner's Guide <https://nginx.org/en/docs/beginners_guide.html>`__
- `Nginx proxy module <https://nginx.org/en/docs/http/ngx_http_proxy_module.html>`__
