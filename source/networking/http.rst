HTTP: Requests, responses, and status codes
===========================================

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

- **HTTP** sends data in plaintext.
- **HTTPS** is HTTP over TLS, encrypting data in transit.

Minimal example
---------------

.. code-block:: http

   GET /index.html HTTP/1.1
   Host: example.com

   HTTP/1.1 200 OK
   Content-Type: text/html
