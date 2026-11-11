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
