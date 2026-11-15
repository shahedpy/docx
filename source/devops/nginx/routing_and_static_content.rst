Route Nginx Requests and Serve Static Content
=============================================

Virtual-host selection, URI handling, and file mapping determine where a
request goes. Test representative host names and paths after changing any of
these rules. This guide extends the
:doc:`Nginx configuration fundamentals <index>`.

Route host names to the intended application
--------------------------------------------

Nginx selects a server block using the listening address and port, then the
request's ``Host`` name. Define an explicit ``server_name`` for each
application and a safe default for unmatched names on that listener.

.. code-block:: nginx

   server {
       listen 80;
       server_name app1.example.com;

       location / {
           proxy_pass http://app1_backend;
       }
   }

   server {
       listen 80;
       server_name app2.example.com;

       location / {
           proxy_pass http://app2_backend;
       }
   }

   server {
       listen 80 default_server;
       server_name _;
       return 404;
   }

Only one default server can be selected for a given address and port.
``server_name _`` is a conventional non-matching name; the
``default_server`` parameter makes this block the fallback. Configure
equivalent listeners for IPv6 if the host accepts IPv6 traffic.

Test a virtual host without changing DNS:

.. code-block:: console

   curl --resolve app1.example.com:80:SERVER_IP http://app1.example.com/
   curl --resolve app2.example.com:80:SERVER_IP http://app2.example.com/
   curl --resolve unknown.example.com:80:SERVER_IP http://unknown.example.com/

Confirm each host reaches the intended application and that the unmatched
host receives the expected rejection. Keep private applications inaccessible
through any default or wildcard host.

Apply location matching deliberately
------------------------------------

Nginx checks an exact location first, remembers the longest prefix, and then
checks regular-expression locations in order unless the longest prefix uses
``^~``. A regular expression can therefore override an ordinary prefix.

.. code-block:: nginx

   server {
       listen 80;
       server_name app.example.com;

       location = /health {
           access_log off;
           return 200 "OK\n";
       }

       location ^~ /api/ {
           proxy_pass http://api_backend;
       }

       location ~* \.(?:css|js|png|jpg|svg)$ {
           root /var/www/app;
           expires 1h;
       }

       location / {
           proxy_pass http://web_backend;
       }
   }

Use ``^~`` when a prefix such as ``/api/`` must not be captured by a later
regular-expression location. Keep administrative and authentication paths
explicit, and test both matching and near-matching paths such as ``/api``,
``/api/``, and ``/api/login``.

Preserve or replace the URI intentionally
-----------------------------------------

The trailing slash in ``proxy_pass`` changes prefix handling for a prefix
location. Without a URI component, Nginx passes the request URI through. With
a URI component, it replaces the part that matched the location.

.. code-block:: nginx

   location /api/ {
       # /api/users reaches the upstream as /api/users
       proxy_pass http://api_backend;
   }

   location /service/ {
       # /service/users reaches the upstream as /users
       proxy_pass http://service_backend/;
   }

Compare the upstream application's request logs with the client path after
changing this behavior. Avoid adding a second rewrite unless it is needed;
rewrites, redirects, and ``proxy_pass`` URI replacement solve different
problems.

Use an internal rewrite only when the request should stay on the same host:

.. code-block:: nginx

   location /legacy/ {
       rewrite ^/legacy/(.*)$ /v2/$1 permanent;
   }

For a single fixed redirect, ``return`` is simpler:

.. code-block:: nginx

   location = /old-docs {
       return 308 /docs/;
   }

Serve only intended public files
--------------------------------

``root`` appends the full request URI to its path. ``alias`` replaces the
matching location prefix with its path.

.. code-block:: nginx

   location /static/ {
       root /var/www/app;
       try_files $uri =404;
   }

   location /assets/ {
       alias /var/www/public-assets/;
   }

With the first block, ``/static/css/site.css`` maps to
``/var/www/app/static/css/site.css``. With the second,
``/assets/logo.svg`` maps to ``/var/www/public-assets/logo.svg``. Keep
trailing slashes aligned in ``alias`` locations and paths.

Place only publishable files below a web root. Keep application source,
environment files, repository metadata, backups, and credentials outside
public directories; filesystem permissions are an additional boundary, not a
substitute for the correct document root. Test expected files and sensitive
paths from a client after deployment.

Diagnose 403 and 404 responses
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For a 404, confirm the request reached the intended server block and
location, then compare the URI with the path produced by ``root`` or
``alias``. Check that the file exists and that any ``try_files`` fallback is
intentional.

For a 403, check ``allow`` and ``deny`` rules and confirm the Nginx worker can
traverse each parent directory and read the file. Do not make the web root
world-writable to work around a permission problem.

.. code-block:: console

   curl -i --resolve app.example.com:80:SERVER_IP http://app.example.com/static/site.css
   sudo namei -l /var/www/app/static/site.css
   sudo tail -n 100 /var/log/nginx/error.log

Replace the host, server address, and file path with values from the
deployment. Package defaults for the error log path can differ; inspect the
active ``error_log`` directive if this path is absent.

Related Topics
--------------

- :doc:`Configure Nginx Upstreams for Resilience <upstream_resilience>`
- :doc:`TLS and Access Control <tls_and_access_control>`
- :doc:`Nginx caching <caching>`
- :doc:`Safe Configuration Deployment <deployment>`
- `Nginx core module reference <https://nginx.org/en/docs/http/ngx_http_core_module.html>`__
- `Nginx proxy module reference <https://nginx.org/en/docs/http/ngx_http_proxy_module.html>`__
