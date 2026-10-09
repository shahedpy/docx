=====
Nginx
=====

Nginx is a web server that can serve static files, terminate TLS, reverse
proxy requests to an application, balance requests across upstreams, and cache
selected responses. These roles can be combined, but each needs an explicit
configuration and a clear trust boundary.

.. figure:: assets/nginx-topic-map.svg
   :alt: A browser connects to Nginx. Nginx proxies a request to one selected application upstream;
         two servers show traffic distribution. A separate response path returns through Nginx to
         the client. Upstream selection and failure handling depend on the configured balancing
         policy and checks.
   :align: center
   :width: 100%
   :class: topic-infographic

   Nginx selects an upstream; the selected upstream returns the response.

Installation and service control
---------------------------------

Install Nginx from the supported package repository for the operating system.
For Ubuntu, the package-manager sequence is:

.. code-block:: console

   sudo apt update
   sudo apt install nginx
   nginx -v
   sudo systemctl enable --now nginx

Open the HTTP or HTTPS port in the host firewall and any upstream network
firewall only when the service should be reachable there. Package names,
service management, default configuration paths, and firewall tools vary by
distribution. See the project guides for :doc:`Ubuntu <ubuntu>` and
:doc:`Linux <linux/index>`.

Configuration model
-------------------

Nginx configuration is built from nested contexts. The main configuration
file commonly includes other files; the active include paths depend on the
distribution's package layout. A file placed in a directory is not necessarily
loaded unless an ``include`` directive matches it.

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
overriding server blocks. Review its output before sharing it because
configuration may contain sensitive values.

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
``index.html`` instead, because its routes are not physical files.

Location selection
------------------

Nginx first checks for an exact ``location =`` match. Otherwise it remembers
the longest matching prefix location. Unless that prefix uses ``^~``, Nginx
then checks regular-expression locations in configuration order and uses the
first matching expression; if none matches, it uses the remembered prefix.
This means file-extension rules can override a broad prefix. Keep regular
expressions narrow and test representative paths after changing locations.
See the `Nginx location documentation
<https://nginx.org/en/docs/http/ngx_http_core_module.html#location>`__ for the
full matching rules.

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

When an ``upstream`` group has multiple servers, Nginx distributes requests
among them. Round-robin is the default. Other common choices include:

.. code-block:: nginx

   upstream application_by_load {
       least_conn;
       server 127.0.0.1:8000;
       server 127.0.0.1:8001;
   }

   upstream application_by_client_ip {
       ip_hash;
       server 127.0.0.1:8000;
       server 127.0.0.1:8001;
   }

``least_conn`` selects an eligible server with fewer active connections;
``ip_hash`` provides affinity based on the client address, which can create
uneven distribution when many clients share an address. Affinity is not a
replacement for shared application state. In the open-source Nginx build,
basic failure handling is passive: Nginx observes errors while proxying and
can temporarily mark a server unavailable according to the configured
parameters. Active health checks are an NGINX Plus feature. See the
`Nginx load-balancing guide <https://nginx.org/en/docs/http/load_balancing.html>`__.

HTTPS and certificates
----------------------

HTTPS is HTTP carried over TLS. A TLS server block needs a certificate chain
and its matching private key. The paths below are placeholders; use the
certificate paths and renewal method managed for the host:

.. code-block:: nginx

   server {
       listen 443 ssl;
       server_name app.example.com;

       ssl_certificate /path/to/fullchain.pem;
       ssl_certificate_key /path/to/private-key.pem;

       location / {
           proxy_pass http://application;
       }
   }

Protect the private key with restrictive permissions and configure renewal
and reload behavior for the certificate provider. A production setup also
needs an HTTP-to-HTTPS policy, a suitable TLS configuration, and verification
that the complete certificate chain is served. Follow the
`Nginx HTTPS configuration guide
<https://nginx.org/en/docs/http/configuring_https_servers.html>`__ and the
`SSL module reference <https://nginx.org/en/docs/http/ngx_http_ssl_module.html>`__.

Security boundaries
-------------------

Expose only the listeners and routes the service needs. Keep application
upstreams private when Nginx is the intended public entry point, grant the
Nginx worker only the file access it needs, and keep Nginx and its modules
patched. Set request-size and timeout limits to match the application so a
large upload or slow client cannot consume unbounded resources. Apply
authentication and authorization at the application or a deliberately
configured gateway; merely hiding a route or a version string is not access
control. For expensive endpoints, a suitable rate limit can help protect
capacity; see :ref:`system-design-rate-limiting`.

Response caching
----------------

Nginx can cache proxied responses when a cache zone and location policy are
configured. Caching can reduce repeated upstream work and improve latency,
but cache only responses whose freshness and sharing rules are understood.
Account for cache keys, status codes, expiration, ``Cache-Control``, cookies,
authorization, and invalidation. A shared cache must not serve one user's
private response to another user. Test cache behavior with representative
authenticated and anonymous requests before enabling it for application data.

Logs and troubleshooting
------------------------

Validate before reloading, then check both the proxy and its upstream:

.. code-block:: console

   sudo nginx -t
   sudo systemctl reload nginx
   sudo systemctl status nginx
   curl -v https://app.example.com/
   sudo journalctl -u nginx --since '10 minutes ago'

Package defaults for access and error log locations vary; inspect the active
``access_log`` and ``error_log`` directives. Access logs help correlate
requests, status codes, and latency. Error logs often explain configuration,
permission, TLS, or upstream connection failures. A ``502`` usually points to
an invalid or unavailable upstream response; a ``504`` commonly indicates an
upstream timeout. Confirm the application is listening at the configured
address, then test that address locally from the Nginx host. A successful
``/health`` response from Nginx alone does not establish upstream health.

Nginx can also run in a container or serve as a controller-managed ingress
component. In those deployments, configuration and lifecycle are owned by the
container image or orchestration controller; avoid editing generated files
inside a running container. See :doc:`Docker <docker>` and
:doc:`Kubernetes <kubernetes/index>` for those deployment models.

Related Topics
--------------

- :doc:`Load balancing <../networking/load_balancing>`
- :doc:`Server health checks <server_health_checks>`
- :doc:`Troubleshoot Nginx and firewall access <troubleshoot_nginx_public_ip_firewall>`
- `Nginx Beginner's Guide <https://nginx.org/en/docs/beginners_guide.html>`__
- `Nginx proxy module <https://nginx.org/en/docs/http/ngx_http_proxy_module.html>`__
