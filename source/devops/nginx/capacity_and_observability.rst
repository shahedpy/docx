Tune Nginx Capacity and Observability
======================================

Capacity tuning starts with request and system evidence. Raising limits without
checking worker, file-descriptor, upstream, and application capacity can move
the bottleneck or increase resource use. See
:doc:`Nginx configuration fundamentals <index>`.

Protect the server from slow clients
------------------------------------

Set request limits according to expected client behavior and application
requirements. These values are examples, not universal defaults.

.. code-block:: nginx

   http {
       client_header_timeout 10s;
       client_body_timeout 30s;
       send_timeout 30s;
       client_max_body_size 20m;
   }

``client_header_timeout`` limits the time to receive a complete request
header. ``client_body_timeout`` and ``send_timeout`` apply between successive
read or write operations; they are not total upload or download deadlines.
Choose a body limit and timeouts that preserve legitimate uploads, then
monitor rejected requests and slow-client patterns.

Measure connection and file-descriptor capacity
-----------------------------------------------

``worker_connections`` limits simultaneous connections handled by each
worker. A proxied request may use a client connection and an upstream
connection, so the directive is not a count of requests per worker. The
effective capacity is also bounded by the operating system and service
file-descriptor limits.

.. code-block:: nginx

   worker_processes auto;

   events {
       worker_connections 4096;
   }

Check the active configuration and the service limits before raising values:

.. code-block:: console

   sudo nginx -T | grep -E 'worker_processes|worker_connections|worker_rlimit_nofile'
   sudo systemctl show nginx --property=LimitNOFILE
   sudo ps -o pid,cmd -C nginx
   sudo ss -s

Inspect ``/proc/NGINX_WORKER_PID/limits`` for the worker's open-file limit,
substituting a worker PID from the process list. If the service limit is too
low, update the service manager configuration and verify the effective limit
after restarting or reloading as appropriate. Budget Nginx client and
upstream sockets, log files, cache files, and other descriptors together.

Limit request rate and concurrent requests
------------------------------------------

Use ``limit_req`` for request rate and ``limit_conn`` for concurrent
connections counted after the complete request header has been read. They
solve different problems. These examples use the binary client address as
the key; configure trusted real-client-IP handling first when Nginx sits
behind a proxy.

.. figure:: assets/nginx-request-rate-limiting.svg
   :alt: Eight simultaneous requests are grouped into one processed within the current rate, a temporary burst allowed at the configured rate, and requests beyond the burst rejected.
   :align: center
   :width: 100%
   :class: topic-infographic

   The rate controls steady processing, while burst absorbs a limited temporary spike.

.. code-block:: nginx

   http {
       limit_req_zone $binary_remote_addr zone=api_rate:10m rate=10r/s;
       limit_conn_zone $binary_remote_addr zone=api_connections:10m;

       server {
           location /api/ {
               limit_req zone=api_rate burst=20 nodelay;
               limit_req_status 429;
               limit_conn api_connections 10;
               proxy_pass http://api_backend;
           }
       }
   }

Tune rate, burst, and connection values from application capacity and
legitimate traffic patterns. A strict per-address limit can affect many
users behind a shared NAT, CDN, or corporate proxy. Test normal bursts and
over-limit behavior before enforcing a new policy.

Log upstream timing for root-cause analysis
-------------------------------------------

A structured access log can correlate Nginx status with the selected upstream
and time spent connecting and waiting for response data. This example omits
query strings and request headers, which can contain credentials or personal
data.

.. code-block:: nginx

   http {
       log_format main_json escape=json
           '{"time":"$time_iso8601",'
           '"remote_addr":"$remote_addr",'
           '"method":"$request_method",'
           '"uri":"$uri",'
           '"status":"$status",'
           '"request_time":"$request_time",'
           '"upstream_addr":"$upstream_addr",'
           '"upstream_status":"$upstream_status",'
           '"upstream_connect_time":"$upstream_connect_time",'
           '"upstream_header_time":"$upstream_header_time",'
           '"upstream_response_time":"$upstream_response_time"}';

       access_log /var/log/nginx/access.json main_json;
       error_log /var/log/nginx/error.log warn;
   }

Inspect the active log paths and format before using this example. Review
whether URI paths can contain sensitive values in your application, and
avoid recording authorization headers, cookies, or secret query parameters.
Correlate Nginx timestamps with application logs and traces. A client-facing
200 does not always mean every upstream attempt succeeded; compare both
``$status`` and ``$upstream_status``.

Expose basic Nginx status privately
-----------------------------------

The optional ``stub_status`` module reports basic connection and request
counters. The module is not built into every Nginx package. If available,
restrict the endpoint to a local monitor or trusted network.

.. code-block:: nginx

   server {
       listen 127.0.0.1:8080;

       location = /nginx_status {
           stub_status;
       }
   }

A loopback-only listener keeps this example local to the host. If remote
monitoring is required, bind an appropriate private interface and add
network access controls. These counters describe Nginx connections; they do
not establish application or database health.

Investigate 504s across service boundaries
------------------------------------------

Compare upstream timing from access logs with application queue time, worker
pool usage, database connections, slow queries, CPU, memory, and network
signals. Use the evidence to identify whether the delay is in Nginx,
application processing, or a dependency. Raising ``proxy_read_timeout``
alone can hold resources open longer and does not make a slow dependency
respond faster. See :doc:`Configure Nginx Upstreams for Resilience <upstream_resilience>`.

Related Topics
--------------

- :doc:`TLS and Access Control <tls_and_access_control>`
- :doc:`Nginx caching <caching>`
- :doc:`Safe Configuration Deployment <deployment>`
- `Nginx core module reference <https://nginx.org/en/docs/http/ngx_http_core_module.html>`__
- `Limit request module reference <https://nginx.org/en/docs/http/ngx_http_limit_req_module.html>`__
- `Limit connections module reference <https://nginx.org/en/docs/http/ngx_http_limit_conn_module.html>`__
- `Access log module reference <https://nginx.org/en/docs/http/ngx_http_log_module.html>`__
- `Stub status module reference <https://nginx.org/en/docs/http/ngx_http_stub_status_module.html>`__
