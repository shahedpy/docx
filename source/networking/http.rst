Hypertext Transfer Protocol (HTTP)
==================================

HTTP is the application-layer protocol used by browsers and servers to exchange resources.

.. figure:: assets/http-request-response-cycle.svg
   :alt: A browser sends an HTTP request with method, path, headers, and optional body. An origin
         server returns a response with status, headers, and body. HTTPS protects this exchange with
         TLS; the displayed request and response lines are HTTP/1.1 examples.
   :align: center
   :width: 100%
   :class: topic-infographic

   Request and response messages travel in opposite directions.

Request-response model
----------------------

1. Client sends an HTTP request.
2. Server processes request and generates response.
3. Client receives status, headers, and body.

Common HTTP methods
-------------------

Standard HTTP methods define request semantics, whether the server state can change
(**safe**), and whether repeating an identical request leaves the server in the same
state (**idempotent**):

.. list-table::
   :header-rows: 1
   :widths: 12 30 14 14 30

   * - Method
     - Purpose
     - Idempotent
     - Safe
     - Example
   * - ``GET``
     - Retrieve a resource without modifying state
     - Yes
     - Yes
     - ``GET /api/users``
   * - ``POST``
     - Create a new resource or trigger a non-idempotent action
     - No
     - No
     - ``POST /api/users``
   * - ``PUT``
     - Replace an entire target resource
     - Yes
     - No
     - ``PUT /api/users/1``
   * - ``PATCH``
     - Apply a partial update to an existing resource
     - Conditionally (depends on patch payload)
     - No
     - ``PATCH /api/users/1``
   * - ``DELETE``
     - Remove the target resource
     - Yes
     - No
     - ``DELETE /api/users/1``

Status code classes
-------------------

HTTP status codes are grouped by their leading digit:

- ``1xx`` (**Informational**): Request received; processing continues (e.g., ``100 Continue``).
- ``2xx`` (**Success**): Action succeeded (e.g., ``200 OK``, ``201 Created``, ``204 No Content``).
- ``3xx`` (**Redirection**): Further client action or URL location needed (e.g., ``301``, ``302``).
- ``4xx`` (**Client Error**): Invalid request syntax, authentication failure, or missing resource (e.g., ``400``, ``401``, ``403``, ``404``).
- ``5xx`` (**Server Error**): Server failed while handling an otherwise valid request (e.g., ``500``, ``502``, ``503``).

Common status codes
-------------------

.. list-table::
   :header-rows: 1

   * - Code
     - Meaning
     - Common Use
   * - ``200 OK``
     - Request succeeded
     - Return a normal response body
   * - ``201 Created``
     - Resource was created
     - Return after successful ``POST``
   * - ``202 Accepted``
     - Request accepted for asynchronous processing
     - Return when a long-running job or background task is queued
   * - ``204 No Content``
     - Request succeeded without a body
     - Return after delete or update operations that do not need a body
   * - ``301 Moved Permanently``
     - Permanent redirect
     - Tell clients and search engines to use a new URL
   * - ``302 Found``
     - Temporary redirect
     - Redirect without declaring the move permanent
   * - ``304 Not Modified``
     - Cached copy is still valid
     - Save bandwidth for conditional requests
   * - ``400 Bad Request``
     - Invalid request
     - Return for malformed input or missing required fields
   * - ``401 Unauthorized``
     - Authentication is required or invalid
     - Return when the caller must log in or provide a valid token
   * - ``403 Forbidden``
     - Server refuses access
     - Return when authorization or another access policy denies the request;
       successful authentication is not implied
   * - ``404 Not Found``
     - Resource does not exist
     - Return when the selected path or resource ID is unknown
   * - ``409 Conflict``
     - Request conflicts with current state
     - Return for duplicate writes, stale versions, or state transitions that
       cannot be applied
   * - ``422 Unprocessable Content``
     - Syntax is valid but semantic validation failed
     - Return for field-level validation errors when your framework uses this
       convention
   * - ``429 Too Many Requests``
     - Rate limit exceeded
     - Ask clients to slow down, often with a ``Retry-After`` header
   * - ``500 Internal Server Error``
     - Unexpected server failure
     - Return for unhandled server-side errors
   * - ``502 Bad Gateway``
     - Invalid upstream response
     - Return when a proxy cannot use the upstream response
   * - ``503 Service Unavailable``
     - Service cannot handle the request now
     - Return during overload, maintenance, or temporary dependency failure

HTTP vs HTTPS
-------------

- **HTTP without TLS** does not protect message contents in transit.
- **HTTPS** is HTTP carried over TLS. TLS encrypts traffic, protects its
  integrity, and lets a client authenticate the server using its certificate.

Headers and representations
---------------------------

Headers carry metadata about a request or response. Header field names are
case-insensitive, and each field has its own syntax and meaning. Common
examples include:

.. list-table:: Frequently used HTTP headers
   :header-rows: 1

   * - Header
     - Direction
     - Purpose
   * - ``Host``
     - Request
     - Selects the target authority for HTTP/1.1 requests.
   * - ``Accept``
     - Request
     - Lists response media types the client can process.
   * - ``Content-Type``
     - Request or response
     - Describes the media type of the message body, such as
       ``application/json``.
   * - ``Authorization``
     - Request
     - Carries credentials or a token according to the authentication scheme.
   * - ``Cache-Control``
     - Request or response
     - Communicates caching directives.
   * - ``Set-Cookie``
     - Response
     - Asks a user agent to store a cookie with the supplied attributes.
   * - ``User-Agent``
     - Request
     - Identifies the calling client application, runtime, or browser.
   * - ``Content-Length``
     - Both
     - Declares the size of the message body in bytes for framing.
   * - ``Cookie``
     - Request
     - Sends previously stored cookie name-value pairs back to the server.

An HTTP client can request JSON with ``Accept: application/json``; a server
that sends a JSON body should identify it with ``Content-Type:
application/json``. These headers describe the representation but do not
validate its contents. Treat credentials and cookie values as secrets; do not
paste them into public logs or support requests.

.. _http-caching-and-conditional-requests:

HTTP Caching and Conditional Requests
-------------------------------------

HTTP includes built-in caching semantics so browsers, CDNs, and reverse proxies
can reuse safe responses (primarily ``GET`` and ``HEAD``) without repeating full
origin computation or network transfers.

Cache-Control Directives
~~~~~~~~~~~~~~~~~~~~~~~~

The ``Cache-Control`` header governs who may store a response, for how long,
and whether revalidation is required:

.. list-table:: Common Cache-Control directives
   :header-rows: 1
   :widths: 28 72

   * - Directive
     - Behavior
   * - ``public``
     - Response may be cached by shared caches (CDNs, proxies) as well as browsers.
   * - ``private``
     - Response is user-specific; only the end client's browser cache may store it.
   * - ``no-store``
     - Prohibits caching anywhere; required for sensitive credentials, tokens, or PII.
   * - ``no-cache``
     - Allows storing the response, but requires revalidation with the origin before reuse.
   * - ``max-age=<seconds>``
     - Maximum duration a response is considered fresh by browsers and shared caches.
   * - ``s-maxage=<seconds>``
     - Overrides ``max-age`` specifically for shared caches such as CDNs.
   * - ``stale-while-revalidate=<seconds>``
     - Permits serving a slightly stale response immediately while fetching a fresh copy asynchronously.
   * - ``must-revalidate``
     - Prohibits serving stale responses once ``max-age`` expires without origin confirmation.

Conditional Requests with ETag and Last-Modified
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When a cached response becomes stale (or uses ``Cache-Control: no-cache``), the
client sends a **conditional request** to verify whether its copy is still valid:

1. **Initial Response:** The server attaches an ``ETag`` (an opaque hash or version
   identifier for the representation) and/or ``Last-Modified`` timestamp:

   .. code-block:: http

      HTTP/1.1 200 OK
      Cache-Control: private, max-age=60
      ETag: "v42-9f8a2c"

2. **Revalidation Request:** After 60 seconds, the client sends the validator back
   using ``If-None-Match`` (for ``ETag``) or ``If-Modified-Since``:

   .. code-block:: http

      GET /v1/products/42 HTTP/1.1
      If-None-Match: "v42-9f8a2c"

3. **Validation Outcome:** If the resource has not changed, the server returns
   ``304 Not Modified`` with an empty body, saving bandwidth and serialization cost.
   If the resource changed, the server returns ``200 OK`` with the updated body
   and a new ``ETag``.

   * **Strong vs. Weak ETags:** A strong ETag (``"9f8a2c"``) guarantees byte-for-byte
     identity. A weak ETag (``W/"9f8a2c"``) indicates semantic equivalence (ignoring
     minor metadata or gzip differences).
   * **Vary Header:** Use ``Vary`` to identify request headers that select a
     representation, such as ``Accept-Encoding``. Use ``private`` or
     ``no-store`` to control storage of user-specific responses.

.. _http-browser-cache:

Browser Cache
~~~~~~~~~~~~~

Browsers store eligible HTTP responses in memory or on disk. On a normal
repeat load, an eligible fresh copy of a stylesheet, script, image, font, or
HTML response can satisfy the request locally. If a stored response needs
validation and has an ``ETag``, the browser can send ``If-None-Match``. A
``304 Not Modified`` saves the response body transfer but still takes a
network round trip. A cache miss fetches the resource.

.. figure:: assets/browser-cache-freshness.svg
   :alt: A fresh browser cache hit uses the local body. Revalidation can reuse
         the local body after an HTTP 304, or replace it after an HTTP 200.
   :align: center
   :width: 100%
   :class: topic-infographic

   A fresh hit avoids the network. A successful revalidation avoids downloading the body again.

Give public, content-hashed assets such as ``app.9f8a2c.js`` a long freshness
lifetime with ``Cache-Control: public, max-age=31536000, immutable``. Publish
changed bytes under a new filename, and keep the HTML that points to it on a
short freshness lifetime or set ``Cache-Control: no-cache`` to require
revalidation. Use ``private`` to restrict cache storage to a private cache or
``no-store`` when the response should not be stored at all.

To verify the behavior, leave **Disable cache** unchecked in the browser's
Network panel and navigate to the page twice. Inspect transfer size and
response headers. A memory or disk cache entry indicates local reuse. A
``304`` indicates a conditional network request. Compare the asset URL and
headers again after a deployment.

See `RFC 9111 <https://www.rfc-editor.org/rfc/rfc9111.html>`__ and
`RFC 8246 <https://www.rfc-editor.org/rfc/rfc8246.html>`__ for HTTP cache
semantics.

.. _http-versions-comparison:

HTTP Protocol Versions: HTTP/1.1, HTTP/2, and HTTP/3
----------------------------------------------------

Although HTTP semantics (methods, status codes, headers) remain consistent across
versions, the underlying wire framing and transport behavior differ substantially:

.. list-table:: Comparison of HTTP/1.1, HTTP/2, and HTTP/3
   :header-rows: 1
   :widths: 18 27 27 28

   * - Dimension
     - HTTP/1.1
     - HTTP/2
     - HTTP/3
   * - **Transport Protocol**
     - TCP (+ optional TLS)
     - TCP + TLS 1.2/1.3 (ALPN)
     - QUIC over UDP (built-in TLS 1.3)
   * - **Wire Format**
     - Plaintext ASCII messages
     - Binary framing layer
     - Binary QUIC frames
   * - **Concurrency**
     - One active request/response at a time per TCP connection (pipelining rarely used)
     - Multiplexed streams over a single TCP connection
     - Independent multiplexed streams over one QUIC connection
   * - **Head-of-Line (HOL) Blocking**
     - Both HTTP-level and TCP-level HOL blocking; browsers open ~6 TCP connections per origin
     - Eliminates HTTP-level HOL blocking, but **TCP-level HOL blocking** stalls all streams on packet loss
     - Eliminates both HTTP and TCP HOL blocking (packet loss affects only the affected stream)
   * - **Header Compression**
     - Uncompressed text headers repeated on every request
     - HPACK stateful header compression
     - QPACK compression designed for out-of-order QUIC streams
   * - **Connection Setup & Mobility**
     - TCP 3-way handshake + TLS handshake; breaks when switching Wi-Fi to cellular
     - TCP + TLS handshake (1-RTT TLS 1.3); IP change breaks connection
     - Combined transport + TLS 1.3 setup (1-RTT, or 0-RTT on resume); QUIC Connection IDs survive IP changes

**Architectural Implications:**

* **Use HTTP/2** for internal service-to-service communication (required by gRPC) and
  standard web APIs behind TLS load balancers to eliminate multi-connection TCP overhead.
* **Use HTTP/3** at the public CDN or edge layer when serving mobile or high-packet-loss
  networks, where eliminating TCP head-of-line blocking and preserving connections
  across Wi-Fi/cellular handoffs measurably reduces tail latency.

Inspect response headers with ``curl``:

.. code-block:: console

   curl -sS -D - -o /dev/null https://example.com

This makes a GET request, prints response headers, and discards the body. A
server header such as ``Server`` or ``X-Powered-By`` is optional and may be
hidden or rewritten; it is not reliable proof of the software or version
behind a service.

Minimal example
---------------

.. code-block:: http

   GET /index.html HTTP/1.1
   Host: example.com

   HTTP/1.1 200 OK
   Content-Type: text/html
