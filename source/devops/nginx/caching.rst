Configure Nginx Caching Safely
==============================

Use proxy caching only when response sharing and freshness are explicit.
Review the cache key, bypass conditions, and stale policy before enabling it.
For base setup, see :doc:`Nginx configuration fundamentals <index>`.

A reverse proxy cache stores eligible HTTP responses in front of backend
servers. It can serve public assets or API responses from the proxy itself,
reducing upstream work even when the client has no local copy. A
:ref:`CDN edge cache <cdn-delivery-lifecycle>` applies the same shared-cache
idea at geographically distributed locations.

.. figure:: assets/nginx-cache-hit-miss.svg
   :alt: Nginx looks up a request key, serves a cache hit from disk, or fetches a miss from the application and stores an eligible response. Requests with authorization or a session cookie bypass a shared cache.
   :align: center
   :width: 100%
   :class: topic-infographic

   Cache lookup, origin fetch, and bypass policy form one response-sharing decision.

Cache public responses without sharing private data
---------------------------------------------------

A proxy cache can reduce repeated upstream work, but a cache key and bypass
policy must reflect every input that changes the response. The example below
is for a public, read-only catalog endpoint; adapt it only after confirming
that responses do not contain user-specific data.

.. code-block:: nginx

   http {
       map $http_authorization $skip_authorization_cache {
           default 1;
           "" 0;
       }

       map $cookie_session $skip_session_cache {
           default 1;
           "" 0;
       }

       proxy_cache_path /var/cache/nginx/catalog
           levels=1:2
           keys_zone=public_catalog:100m
           max_size=10g
           inactive=60m
           use_temp_path=off;

       upstream catalog_backend {
           server 10.0.2.10:8080;
           server 10.0.2.11:8080;
       }

       server {
           listen 80;
           server_name catalog.example.com;

           location /catalog/ {
               proxy_cache public_catalog;
               proxy_cache_key "$scheme$proxy_host$request_uri";
               proxy_cache_methods GET HEAD;
               proxy_cache_valid 200 10m;

               proxy_cache_bypass $skip_authorization_cache $skip_session_cache;
               proxy_no_cache $skip_authorization_cache $skip_session_cache;

               add_header X-Cache-Status $upstream_cache_status always;
               proxy_pass http://catalog_backend;
           }
       }
   }

``proxy_cache_bypass`` skips reading a cached response when a condition is
present; ``proxy_no_cache`` prevents storing the response. Check every
application input that affects personalization, including authorization,
session cookies, headers, query parameters, and response cookies. Nginx also
honors upstream cache-control and related response headers by default.
Do not disable those protections casually.

Verify cache behavior with repeated requests and distinct test users:

.. code-block:: console

   curl -sSI https://catalog.example.com/catalog/item
   curl -sSI https://catalog.example.com/catalog/item
   curl -sSI -H 'Cookie: session=TEST_SESSION' https://catalog.example.com/catalog/item

The first anonymous request should populate an eligible entry; a repeat may
return ``HIT``. A request carrying a session should bypass and not populate
the shared cache in this example. Use test accounts and non-sensitive data.
Confirm personalized endpoints never return another user's response.

Reduce cache stampedes during recovery
--------------------------------------

When many requests miss or an entry expires at once, a cache lock can limit
concurrent requests that populate the same key. Stale serving can protect an
upstream during a temporary failure, but it trades freshness for
availability. Add these directives to the cache-enabled location above:

.. code-block:: nginx

   proxy_cache_lock on;
   proxy_cache_lock_timeout 5s;
   proxy_cache_use_stale error timeout updating http_500 http_502 http_503 http_504;
   proxy_cache_background_update on;

Set stale conditions only when the product can tolerate serving older data.
Choose TTLs from the data's freshness requirements, and monitor cache hit
ratio, origin request volume, and stale responses after enabling the policy.

Related Topics
--------------

- :doc:`Nginx configuration fundamentals <index>`
- :doc:`Deploy Nginx Configuration Safely <deployment>`
- :doc:`Capacity and Observability <capacity_and_observability>`
- :doc:`TLS and Access Control <tls_and_access_control>`
- `Proxy module reference <https://nginx.org/en/docs/http/ngx_http_proxy_module.html>`__
- `Upstream module reference <https://nginx.org/en/docs/http/ngx_http_upstream_module.html>`__
