Configure Nginx Upstreams for Resilience
========================================

A running Nginx process does not prove that its application upstream is
healthy. Use upstream selection, bounded retries, connection reuse, and
timeouts to match the application's behavior. Start with the
:doc:`Nginx configuration fundamentals <index>`.

Diagnose 502 and 504 responses
------------------------------

A 502 or 504 identifies a failed request path, not necessarily a failed Nginx
process. Check the proxy and upstream independently before editing
configuration. For the relationship between these responses and local
403/404 errors, see :ref:`the Nginx response-status overview
<nginx-response-status-troubleshooting>`.

.. code-block:: console

   sudo systemctl status nginx
   sudo ss -ltnp
   curl -sv http://127.0.0.1:8080/health
   curl -sv https://app.example.com/health
   sudo tail -n 100 /var/log/nginx/error.log
   sudo journalctl -u app.service --since '10 minutes ago'

Replace the local upstream address, health path, host name, and service name
with the values from the active configuration. A direct upstream test should
come from the Nginx host and use the same protocol and path as the proxy.
Package defaults for log locations vary; inspect the active ``error_log`` and
``access_log`` directives.

Common error-log clues include connection refused, premature connection
closure, invalid upstream headers, and an upstream read timeout. Correlate
the affected request with upstream address, status, and response-time fields
in the access log. See :doc:`production access logs <capacity_and_observability>`.
If Nginx returns 502 while the application itself is unavailable, repair the
application or network path. If direct upstream checks pass but requests
through Nginx fail, inspect virtual-host selection, proxy headers, TLS, and
firewall rules.

Choose a balancing method
-------------------------

Round-robin is the default for a normal ``upstream`` group. Choose another
method only when measurements or application behavior justify it.

.. list-table:: Common Nginx upstream methods
   :header-rows: 1

   * - Method
     - Selection behavior
     - Considerations
   * - Round-robin
     - Distributes requests in sequence across eligible servers.
     - A useful default when instances have similar capacity and request cost.
   * - ``least_conn``
     - Selects an eligible server with fewer active connections.
     - Can help with uneven request duration; connection count is not a direct measure of CPU load.
   * - ``ip_hash``
     - Uses client address based affinity.
     - Shared NAT addresses can skew distribution; affinity is not shared application state.
   * - ``hash $remote_addr consistent``
     - Uses a chosen key and consistent hashing to select a server.
     - Choose a stable key deliberately; a client-controlled key can create skew.

.. figure:: assets/nginx-upstream-selection.svg
   :alt: Three panels show round-robin distributing requests in sequence, least-connections selecting the server with fewer active connections, and consistent hashing remapping only a portion of keys when one backend leaves.
   :align: center
   :width: 100%
   :class: topic-infographic

   Select a balancing signal that matches request duration, server capacity, and state ownership.

For example, use ``least_conn`` only for a workload where active connection
count is a useful selection signal:

.. code-block:: nginx

   upstream application {
       least_conn;
       server 10.0.1.10:8080;
       server 10.0.1.11:8080;
       server 10.0.1.12:8080;
   }

If client address based selection is required, configure trusted proxy
handling first. See :doc:`Preserve client identity across trusted proxies <tls_and_access_control>`.
The Nginx open-source build observes upstream failures passively; active
health checks are an NGINX Plus feature.

Use passive failure handling
----------------------------

Nginx can temporarily avoid an upstream that fails while handling real
requests. The server parameters below set the number of unsuccessful
communication attempts and the interval during which they are counted and the
server is considered unavailable.

.. code-block:: nginx

   upstream application {
       server 10.0.1.10:8080 max_fails=3 fail_timeout=30s;
       server 10.0.1.11:8080 max_fails=3 fail_timeout=30s;
   }

   server {
       location / {
           proxy_pass http://application;
       }
   }

This is passive detection, not a separate health probe. When all upstreams
are unavailable, Nginx may be unable to serve the request. Use an application
readiness check and external monitoring for health decisions. Active
upstream checks and some dynamic group-management features require NGINX
Plus.

Bound retries by request semantics
----------------------------------

Retries can reduce errors caused by a transient connection failure, but they
can repeat a request that already caused an application side effect. Keep
retries bounded and do not enable ``non_idempotent`` for payment, email, or
resource-creation operations without an application-level idempotency design.

.. code-block:: nginx

   location /read-api/ {
       proxy_pass http://application;
       proxy_next_upstream error timeout http_502 http_503 http_504;
       proxy_next_upstream_tries 2;
       proxy_next_upstream_timeout 3s;
   }

Nginx cannot retry after it has started sending the response to the client.
Whether a request can be passed to another server also depends on whether
Nginx has sent it upstream and on the retry conditions. For critical writes,
make the application idempotent and verify behavior with controlled failure
tests.

Reuse upstream connections
--------------------------

Upstream keepalive caches idle connections per worker. It does not cap the
total number of connections Nginx may open, so size it with backend capacity
in mind.

.. figure:: assets/nginx-upstream-keepalive.svg
   :alt: Comparison of backend connections that are opened and closed for every request with an HTTP/1.1 connection reused across multiple requests from an Nginx worker.
   :align: center
   :width: 100%
   :class: topic-infographic

   Connection reuse removes repeated handshakes while keeping an idle cache per worker.

.. code-block:: nginx

   upstream application {
       server 10.0.1.10:8080;
       server 10.0.1.11:8080;
       keepalive 16;
   }

   server {
       location / {
           proxy_http_version 1.1;
           proxy_set_header Connection "";
           proxy_pass http://application;
       }
   }

The explicit HTTP/1.1 and cleared ``Connection`` header are needed on older
Nginx versions; they remain clear in this example for predictable behavior
across package versions. Monitor backend connection counts and Nginx worker
limits after enabling reuse.

Set timeouts to match the failure domain
----------------------------------------

The proxy timeouts cover different intervals. They are not one end-to-end
request deadline.

.. list-table:: Proxy timeout behavior
   :header-rows: 1

   * - Directive
     - What it bounds
   * - ``proxy_connect_timeout``
     - Time to establish a connection to an upstream.
   * - ``proxy_send_timeout``
     - Time between successive writes of the request to an upstream.
   * - ``proxy_read_timeout``
     - Time between successive reads from an upstream response; it is not a limit on the full response duration.

Choose values from measured service behavior and the application's own
deadlines. Increasing a timeout can keep slow requests and connections open
longer, consuming worker, file-descriptor, and backend capacity.

.. code-block:: nginx

   location / {
       proxy_connect_timeout 3s;
       proxy_send_timeout 30s;
       proxy_read_timeout 30s;
       proxy_pass http://application;
   }

Investigate intermittent 504 responses
--------------------------------------

A 504 often means Nginx did not receive upstream data before a configured
timeout, but the cause may be application queueing, an exhausted worker pool,
database saturation, or a network problem. Review the configured timeout and
compare ``$upstream_connect_time``, ``$upstream_header_time``,
``$upstream_response_time``, and application or database latency. Mitigate the
bottleneck before raising a timeout.

For Nginx-side evidence, use the error log and connection summary:

.. code-block:: console

   sudo tail -n 100 /var/log/nginx/error.log
   sudo ss -s
   sudo systemctl status app.service

Then compare the same interval with application worker, database connection,
query latency, and system CPU or memory metrics. See
:doc:`Capacity and Observability <capacity_and_observability>` for log fields
and restricted status signals.

Related Topics
--------------

- :doc:`Routing and Static Content <routing_and_static_content>`
- :doc:`TLS and Access Control <tls_and_access_control>`
- :doc:`Nginx caching <caching>`
- :doc:`Safe Configuration Deployment <deployment>`
- `Nginx load-balancing guide <https://nginx.org/en/docs/http/load_balancing.html>`__
- `Upstream module reference <https://nginx.org/en/docs/http/ngx_http_upstream_module.html>`__
- `Proxy module reference <https://nginx.org/en/docs/http/ngx_http_proxy_module.html>`__
