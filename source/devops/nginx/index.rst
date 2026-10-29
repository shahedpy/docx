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
distribution. See the project guides for :doc:`Ubuntu <../ubuntu>` and
:doc:`Linux <../linux/index>`.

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
observation; active health checks are an NGINX Plus feature. The
:doc:`upstream resilience guide <upstream_resilience>` compares balancing,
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

For an incident, compare Nginx access and error logs with upstream
application and dependency signals. A 502 or 504 is a symptom; identify which
hop failed before changing timeouts. See
:doc:`upstream resilience <upstream_resilience>` and
:doc:`capacity and observability <capacity_and_observability>`.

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
