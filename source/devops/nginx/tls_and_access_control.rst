Configure Nginx TLS and Access Control
=======================================

TLS termination, forwarded identity, and route restrictions are trust-boundary
decisions. Use the patterns here with the
:doc:`Nginx configuration fundamentals <index>`; replace example names,
paths, and proxy ranges with values from the deployment.

.. figure:: assets/nginx-proxy-trust-boundary.svg
   :alt: A client sends untrusted forwarded headers to an optional trusted edge proxy, then to Nginx and a private application. The edge sanitizes client metadata, Nginx trusts only configured proxy CIDRs, and the application trusts metadata from Nginx.
   :align: center
   :width: 100%
   :class: topic-infographic

   Forwarded client identity and scheme are trustworthy only across configured proxy hops.

.. figure:: assets/nginx-tls-termination.svg
   :alt: A client connects to Nginx over TLS. Nginx selects a certificate using SNI and decrypts the connection before proxying to a private application over HTTP in this example.
   :align: center
   :width: 100%
   :class: topic-infographic

   TLS termination moves public connection encryption to Nginx; encrypt the backend hop when the network requires it.

Preserve client identity behind trusted proxies
------------------------------------------------

When a CDN or load balancer connects to Nginx, the socket peer is that proxy.
Only accept forwarded client addresses from known proxy networks. The
real-IP module is optional in some Nginx builds.

.. code-block:: nginx

   http {
       # Replace these example ranges with the actual proxy CIDRs.
       set_real_ip_from 198.51.100.0/24;
       set_real_ip_from 10.20.0.0/16;
       real_ip_header X-Forwarded-For;
       real_ip_recursive on;
   }

   server {
       location / {
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_pass http://application;
       }
   }

The edge proxy must overwrite or sanitize client-supplied forwarding
headers, and direct access to this Nginx listener should be blocked if it
bypasses that proxy. Trust every proxy hop that may appear in the chain; do
not trust all sources or the public internet. Verify the resulting address
in access logs before using it for rate limits or allow lists.

Prevent HTTPS redirect loops after TLS termination
--------------------------------------------------

A redirect loop often occurs when a load balancer terminates HTTPS, forwards
plain HTTP to Nginx, and the application believes the original request was
HTTP. Choose one layer to own redirects. If the load balancer owns the HTTPS
redirect, do not add another HTTP-to-HTTPS redirect at Nginx.

When the application needs the original scheme, have the trusted load
balancer overwrite ``X-Forwarded-Proto`` with the external scheme. Restrict
the Nginx listener to that load balancer, then pass the sanitized value:

.. code-block:: nginx

   location / {
       proxy_set_header Host $host;
       proxy_set_header X-Forwarded-Proto $http_x_forwarded_proto;
       proxy_pass http://application;
   }

Do not pass a client-controlled scheme header through an internet-facing
listener. If Nginx itself terminates TLS, use ``$scheme`` for the forwarded
scheme and configure redirects at that boundary.

Install and rotate a complete certificate chain
------------------------------------------------

The certificate file should contain the leaf certificate followed by the
intermediate certificates required by clients. The private key must match
the certificate and remain readable only by the Nginx master process and
authorized administrators.

.. code-block:: nginx

   server {
       listen 443 ssl;
       server_name app.example.com;

       ssl_certificate /etc/nginx/tls/app.example.com/fullchain.pem;
       ssl_certificate_key /etc/nginx/tls/app.example.com/privkey.pem;
       ssl_protocols TLSv1.2 TLSv1.3;

       location / {
           proxy_pass http://application;
       }
   }

Before reloading after renewal, confirm that the configured files exist and
that Nginx accepts the new certificate and key:

.. code-block:: console

   sudo nginx -t
   sudo systemctl reload nginx
   openssl s_client -connect app.example.com:443 -servername app.example.com -verify_return_error </dev/null

Check every served hostname because Server Name Indication selects a
certificate during the TLS handshake. Monitor certificate expiry and verify
renewal hooks reload Nginx only after a successful configuration check. The
certificate paths and renewal command depend on the certificate provider.

Verify TLS to HTTPS upstreams
-----------------------------

HTTPS from Nginx to a backend encrypts transport. Enable certificate
verification and send the backend's expected Server Name Indication (SNI)
name; encryption without verification does not authenticate the backend.

.. code-block:: nginx

   upstream secure_api {
       server api.internal.example.com:443;
   }

   server {
       location /api/ {
           proxy_pass https://secure_api;
           proxy_ssl_server_name on;
           proxy_ssl_name api.internal.example.com;
           proxy_ssl_verify on;
           proxy_ssl_trusted_certificate /etc/ssl/certs/ca-certificates.crt;
           proxy_set_header Host api.internal.example.com;
       }
   }

Use the CA bundle path provided by the operating system or the private CA
that issued the backend certificate. If the certificate name, trust chain,
or SNI value does not match, fix the identity configuration rather than
disabling verification.

Add security headers with application compatibility checks
-----------------------------------------------------------

Headers can strengthen browser policy, but a restrictive Content Security
Policy can block scripts, styles, fonts, or APIs the application needs. Start
with a policy that matches the application and test browser behavior before
enforcement. Deploy HSTS only on HTTPS responses; add ``includeSubDomains``
only after every covered subdomain supports HTTPS.

.. code-block:: nginx

   server {
       listen 443 ssl;
       server_name app.example.com;

       add_header Strict-Transport-Security "max-age=31536000" always;
       add_header X-Content-Type-Options "nosniff" always;
       add_header Referrer-Policy "strict-origin-when-cross-origin" always;
       add_header Content-Security-Policy "default-src 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'self'" always;
   }

Nginx normally inherits ``add_header`` directives from a parent context only
when the child context defines none of its own. A location-level header can
therefore suppress headers defined on the server. Keep header policy in one
deliberate context or repeat the full set where needed, then inspect both
successful and error responses.

Restrict sensitive routes without trusting request headers
-----------------------------------------------------------

An IP allow list can add a network boundary, but it is not application
authentication. Use the real client address only after configuring trusted
proxy handling. Do not authorize a request based on a client-controlled
``X-Forwarded-For`` or similar header.

.. code-block:: nginx

   location /admin/ {
       allow 10.20.0.0/16;
       deny all;
       proxy_pass http://admin_backend;
   }

Combine network restrictions with application authentication or mutual TLS
for sensitive operations. Test from both allowed and denied networks, and
confirm that internal routes are not available through another virtual host
or location.

Related Topics
--------------

- :doc:`Configure Nginx Upstreams for Resilience <upstream_resilience>`
- :doc:`Route Nginx Requests and Serve Static Content <routing_and_static_content>`
- `Nginx HTTPS configuration guide <https://nginx.org/en/docs/http/configuring_https_servers.html>`__
- `SSL module reference <https://nginx.org/en/docs/http/ngx_http_ssl_module.html>`__
- `Real-IP module reference <https://nginx.org/en/docs/http/ngx_http_realip_module.html>`__
- `Headers module reference <https://nginx.org/en/docs/http/ngx_http_headers_module.html>`__
