=====
Nginx
=====

.. figure:: assets/nginx-topic-map.svg
   :alt: A browser connects to Nginx. Nginx proxies a request to one selected application upstream;
         two servers show traffic distribution. A separate response path returns through Nginx to
         the client. Upstream selection and failure handling depend on the configured balancing
         policy and checks.
   :align: center
   :width: 100%
   :class: topic-infographic

   Nginx selects an upstream; the selected upstream returns the response.

Load Balancer
--------------

Nginx can reverse-proxy HTTP requests and distribute them across upstream
application instances. For the architectural distinction, see
:doc:`../networking/load_balancing`.

HTTP Reverse Proxy
------------------

Place this configuration inside Nginx's ``http`` context, such as a file in
``/etc/nginx/conf.d/`` on hosts that include that directory. It assumes two
local application instances listen on ports 8000 and 8001:

.. code-block:: nginx

   upstream application {
       server 127.0.0.1:8000;
       server 127.0.0.1:8001;
   }

   server {
       listen 80;
       server_name example.com;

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

The health route verifies Nginx availability only. Use an application endpoint
for readiness checks that need to assess the application or its dependencies.
Tune timeouts for the actual request budget. Configure HTTPS before serving
credentials or private data, and trust forwarded headers only from controlled
proxies.

Verification
------------

.. code-block:: bash

   sudo nginx -t
   sudo systemctl reload nginx
   curl -f -H 'Host: example.com' http://127.0.0.1/health
   curl -I -H 'Host: example.com' http://127.0.0.1/

Check the error log for upstream connection failures. A successful static
health response does not establish that the upstream application works.

References
----------

- `Nginx proxy module <https://nginx.org/en/docs/http/ngx_http_proxy_module.html>`__
- :doc:`server_health_checks`
- :doc:`troubleshoot-nginx-public-ip-firewall`
