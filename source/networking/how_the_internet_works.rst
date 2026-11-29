.. legacy-anchor:: how-the-internet-works

Internet Request Lifecycle
==========================

When you open a website, several systems coordinate within milliseconds.
The process is not magic, it is layered engineering.

.. figure:: assets/internet-request-flow.svg
   :alt: A browser parses a URL and queries DNS before connecting to the destination. A secure
         connection reaches a CDN edge or origin. HTTP responses return resources for browser
         rendering. TCP plus TLS is the typical HTTP/1.1 or HTTP/2 path; HTTP/3 uses QUIC instead.
   :align: center
   :width: 100%
   :class: topic-infographic

   Resolve the destination, connect, exchange HTTP, then render resources.

High-level flow
---------------

1. You enter a URL.
2. DNS resolves the domain to an IP address.
3. The browser establishes a connection: TCP plus TLS for HTTPS over
   HTTP/1.1 or HTTP/2, or QUIC over UDP for HTTP/3.
4. The browser sends an HTTP request.
5. Servers process application logic and data.
6. A CDN may serve cached assets closer to you.
7. The response is returned and rendered.

Client–Server Communication
---------------------------

The browser or mobile application is the client. It initiates a request and
renders the response. The server receives that request, applies application
logic, accesses shared data or services when needed, and sends the result back.
This client–server boundary is the basis of most web applications. See
:doc:`../system_analysis_and_design/system_design` for the design considerations behind this
model.

A mobile app action through the request path
--------------------------------------------

Consider a user opening a feed in a mobile app. The exact services and
protocols depend on the product, but a request commonly passes through these
stages:

1. **The app creates an API request.** It turns the user action into a request
   for a page of data, attaches the needed authentication state, and may update
   the interface optimistically while waiting.
2. **The client finds and connects to the service.** DNS may already be cached,
   and the app may reuse an open connection, so neither lookup nor a new
   handshake is required for every action. HTTPS over HTTP/1.1 or HTTP/2
   commonly uses TCP and TLS; HTTP/3 uses QUIC over UDP.
3. **An edge service routes the request.** A CDN can serve cached images or
   other static resources. Dynamic API traffic may pass through a gateway or
   load balancer to an application service.
4. **The application checks and handles the request.** It authenticates the
   caller, checks authorization, validates parameters such as a pagination
   cursor, and applies the product's rules.
5. **The service reads data when needed.** It may use a cache and one or more
   data stores, then returns a response containing the fields needed by the
   client. A tap does not necessarily cause a database query; caches and
   intermediate services may satisfy some work.
6. **The response returns to the app.** The client checks the response, updates
   the screen, and may request image resources separately. Each image can have
   its own cache and delivery path.

A trace across client, edge, application, and data layers helps distinguish a
slow connection from slow application or database work. For a closer look at
the server-side portion, see :doc:`server request lifecycle
<server_request_lifecycle>`; for request methods, status codes, and retry
semantics, see :doc:`HTTP <http>`.

Architectural Importance
------------------------

- Better debugging of latency, errors, and outages.
- Stronger architecture decisions around caching and scaling.
- More reliable and secure system design.

Next topics
-----------

Continue with :doc:`Types of Servers <server_types>`, :doc:`Network Protocols <protocols>`,
:doc:`OSI Model <osi_model>`, :doc:`URLs <url>`, :doc:`IP addressing <ip>`,
:doc:`TCP/IP <tcp_ip>`, :doc:`DNS <dns>`, and :doc:`HTTP <http>`. Then follow the
:doc:`server request lifecycle <server_request_lifecycle>` before studying
:doc:`load balancing <load_balancing>` and :doc:`CDNs <cdn>`.
