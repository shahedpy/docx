
REST API Design Patterns
========================

.. figure:: assets/rest-api-design-patterns-topic-map.svg
   :alt: A request contains a resource URL, method, parameters, headers, and body. The API applies
         validation, pagination, rate limits, and idempotency where appropriate. A response contains
         a meaningful status and consistent representation or error shape.
   :align: center
   :width: 100%
   :class: topic-infographic

   Resource names, methods, and results form one predictable HTTP contract.

Good API design is about making things predictable, scalable, secure, and easy for developers to use.

.. _ten-rest-api-best-practices:

10 Essential REST API Best Practices
------------------------------------

.. figure:: assets/rest-api-10-best-practices.svg
   :alt: Four REST patterns for versioning, naming, semantic status codes, and discoverable next actions.
   :align: center
   :width: 100%
   :class: topic-infographic
   :figclass: infographic-narrow

   Use stable resource names, version breaking changes, and communicate outcomes and available actions to clients.

.. figure:: assets/rest-api-request-volume-and-retries.svg
   :alt: Four REST patterns for pagination, filtering and sorting, rate limiting, and idempotency.
   :align: center
   :width: 100%
   :class: topic-infographic
   :figclass: infographic-narrow

   Limit response size and request bursts, and use idempotency keys for retried writes.

.. figure:: assets/rest-api-credentials-and-errors.svg
   :alt: Two REST patterns for passing credentials in authorization headers and returning structured error responses.
   :align: center
   :width: 100%
   :class: topic-infographic
   :figclass: infographic-narrow

   Send bearer credentials over HTTPS and include a request ID in structured error responses.

Building production-ready REST APIs requires more than returning JSON over HTTP.
Ten foundational best practices separate basic endpoints from resilient,
developer-friendly services:

.. list-table::
   :widths: 16 22 31 31
   :header-rows: 1

   * - Practice
     - Core Principle
     - Common Anti-Pattern (Fragile)
     - Production Standard (Resilient)
   * - **1. Versioning**
     - Contract stability
     - Modifying published schemas in place, breaking live consumers
     - URL versioning (``/v1/users``) running concurrently with ``/v2/users``
   * - **2. Pagination**
     - Scalability & memory
     - Dumping entire 1,000,000-row database tables in one payload
     - ``?limit=20&cursor=xyz`` with pagination and total count metadata
   * - **3. Rate Limiting**
     - Fair use & DDoS defense
     - Unbounded endpoints allowing a rogue client script to exhaust resources
     - ``429 Too Many Requests`` with ``Retry-After`` headers
   * - **4. Idempotency**
     - Transaction safety
     - Transient network retry double-charging or re-submitting orders
     - ``Idempotency-Key`` header returning identical cached result
   * - **5. HATEOAS**
     - Workflow discovery
     - Clients hardcoding downstream business workflow URLs
     - Returning ``_links`` object detailing available next actions
   * - **6. Status Codes**
     - Semantic truth
     - Returning ``200 OK`` with an error buried in the JSON body
     - HTTP status code strictly reflects operation reality (``201, 204, 422``)
   * - **7. Filtering & Sorting**
     - Query precision
     - Returning a massive firehose for client-side filtering
     - Declarative query params: ``?status=active&sort=-created_at``
   * - **8. Resource Naming**
     - Predictability
     - Mixing RPC verbs: ``/getUser``, ``/createPost``, ``/delete_item``
     - Consistent plural nouns: ``/users``, ``/posts``, ``/items/{id}``
   * - **9. Header Auth**
     - Credential protection
     - Passing secrets in URLs: ``?token=secret``
     - ``Authorization: Bearer <token>`` transmitted over HTTPS
   * - **10. Error Envelopes**
     - Client parseability
     - Returning bare strings or raw stack traces: ``"Server Error"``
     - Uniform schema with ``code``, ``message``, ``fields``, and ``requestId``

1. Use Nouns, Not Verbs
-----------------------

Your endpoint paths should describe resources, not actions. HTTP methods already define the action.

**Bad:**

.. code-block:: text

   /getUsers
   /createPost

**Good:**

.. code-block:: text

   /users
   /posts

Best Practices:

* Use plural nouns consistently (``/users`` instead of ``/user`` for collections).
* Nest resources logically (``/users/{id}/posts``).
* Let HTTP methods act as the verbs.

2. Plan API Compatibility and Versioning
----------------------------------------

Define compatibility and deprecation rules before clients depend on the API.
Choose a versioning mechanism when incompatible changes need to coexist.

Example:

.. code-block:: text

   /v1/users

Best Practices:

* Use URL-based versioning when possible.
* Never modify a published endpoint in a breaking way.
* Introduce a new version instead.
* Deprecate older versions before removing them.

.. _api-backward-compatible-evolution:

Backward-Compatible API Evolution
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Most API changes should evolve existing versions safely without forcing all
consumers to migrate immediately:

* **Non-Breaking (Safe) Changes:**

  * Adding new endpoints or optional query parameters.
  * Adding new optional fields to response payloads (assuming clients ignore
    unknown fields, following the *Tolerant Reader* pattern).
  * Adding new optional request fields with backward-compatible defaults.

* **Breaking Changes (Require a New Version or Expand-and-Contract Migration):**

  * Removing or renaming fields, endpoints, or HTTP methods.
  * Changing a field's data type, format, or semantic meaning (e.g., string ID to
    integer, or cents to dollars).
  * Tightening validation rules (making an optional request field required) or
    changing error codes clients switch on.
  * Removing enum values from responses or adding unexpected enum values that strict
    client deserializers reject without testing.

To rename or restructure a field without breaking active clients, apply the
**expand-and-contract** pattern: add the new field alongside the old one,
migrate consumers while monitoring usage, and remove the legacy field only in
the next major version. Automate compatibility checks in CI by diffing OpenAPI
specifications (for example, using ``oasdiff``).

.. _api-deprecation-and-retirement:

API Deprecation and Version Retirement
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Retiring an API version requires explicit communication, observability, and
controlled cutover rather than abruptly shutting down endpoints:

1. **Signal Deprecation in Headers:** Return standard ``Deprecation`` and
   ``Sunset`` (`RFC 8594 <https://www.rfc-editor.org/rfc/rfc8594.html>`__)
   headers alongside a migration link on legacy version responses:

   .. code-block:: text

      Deprecation: @1767225600
      Sunset: Wed, 01 Jul 2027 00:00:00 GMT
      Link: <https://api.example.com/docs/migrations/v1-to-v2>; rel="sunset"

2. **Measure Legacy Consumer Traffic:** Instrument gateway logs and metrics by
   API key, client ID, and endpoint version so you know which specific callers
   still depend on the deprecated contract and can notify them proactively.
3. **Publish Clear Migration Guides:** Document field mappings, behavioral
   differences, and executable request/response examples between versions.
4. **Run Scheduled Brownouts:** Before permanent removal, schedule announced,
   short-duration brownout windows (for example, returning ``410 Gone`` or
   ``503 Service Unavailable`` for 15 minutes during low-traffic windows) so
   unmonitored integrations surface before final cutover.
5. **Retire Cleanly:** Once legacy traffic reaches zero (or the sunset date passes),
   return ``410 Gone`` with a JSON pointer to the replacement version rather than
   leaving ambiguous ``404 Not Found`` or stale unpatched behavior.

3. Use HTTP Methods Correctly
-----------------------------

Each HTTP method has a specific purpose.

+---------+----------------------------------+
| Method  | Purpose                          |
+=========+==================================+
| GET     | Retrieve data                    |
+---------+----------------------------------+
| POST    | Create a new resource            |
+---------+----------------------------------+
| PUT     | Replace an entire resource       |
+---------+----------------------------------+
| PATCH   | Update specific fields           |
+---------+----------------------------------+
| DELETE  | Remove a resource                |
+---------+----------------------------------+

Guidelines:

* GET must be safe: it must not request a state-changing action. Incidental
  logging and metrics are compatible with safe methods.
* Return ``201 Created`` when POST creates a resource; other operations may
  use ``200``, ``202``, or ``204`` as appropriate.
* PATCH updates partial fields. For a complete full-stack implementation covering
  field-level interaction, optimistic locking, and scoped backend updates, see
  :doc:`django/inline_editing`.
* PUT replaces the full resource.

4. Consistent Error Responses
-----------------------------

Every error response should follow the same structure.

Custom Envelope Example:

.. code-block:: json

   {
     "status": "error",
     "code": "USER_NOT_FOUND",
     "message": "User not found",
     "requestId": "abc123"
   }

.. _api-problem-details-rfc9457:

Standardized Error Contracts: Problem Details (RFC 9457 / RFC 7807)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Rather than inventing an ad-hoc error envelope per service, many HTTP APIs
standardize on **Problem Details for HTTP APIs** (`RFC 9457 <https://www.rfc-editor.org/rfc/rfc9457.html>`__,
updating `RFC 7807 <https://www.rfc-editor.org/rfc/rfc7807.html>`__), served with
``Content-Type: application/problem+json``:

.. code-block:: http

   HTTP/1.1 422 Unprocessable Content
   Content-Type: application/problem+json

   {
     "type": "https://api.example.com/errors/validation-failed",
     "title": "Your request parameters did not validate.",
     "status": 422,
     "detail": "Two fields failed schema validation.",
     "instance": "/v1/orders",
     "traceId": "01J9XK2M8P4Q7R9T1V3W5Y7Z9A",
     "errors": [
       { "field": "quantity", "reason": "Must be at least 1." },
       { "field": "currency", "reason": "Must be a valid ISO-4217 code." }
     ]
   }

Core standard members include ``type`` (stable URI identifying the problem
category), ``title`` (short human-readable summary), ``status`` (matching HTTP
status code), ``detail`` (occurrence-specific explanation), and ``instance``
(URI reference for the specific occurrence), alongside domain extension members
such as ``traceId`` and ``errors``.

Best Practices:

* Always include a machine-readable error code or ``type`` URI, status, and safe
  human-readable message.
* Include a ``requestId`` or ``traceId`` for log correlation without exposing
  stack traces, SQL statements, or internal file paths.
* Never return ``200 OK`` when an operation failed.

5. Paginate Every List Endpoint
-------------------------------

Returning unlimited records does not scale.

Recommended Response:

.. code-block:: json

   {
     "data": [
       {
         "id": 1,
         "name": "Example"
       }
     ],
     "totalCount": 500,
     "nextCursor": "xyz",
     "hasMore": true
   }

Best Practices:

* Prefer cursor-based pagination for large datasets.
* Return pagination metadata.
* Enforce maximum page sizes.
* Default page size should typically be between 20 and 50 items.

6. Design for Idempotency
-------------------------

Idempotency means repeating a request has the same intended server-side
effect as making it once; response codes and bodies can differ.

Naturally Idempotent Methods:

* GET
* PUT
* DELETE

Methods without a general idempotency guarantee:

* POST
* PATCH

Best Practices:

* Use idempotency keys for payments and order creation.
* Store results for a limited duration.
* Return cached responses for duplicate retries.

For the detailed payment flow, storage fields, and concurrency safeguards, see
:ref:`backend-idempotency`.

7. Set Appropriate Rate Limits
--------------------------------

Protect public APIs from abuse and excessive traffic.

Best Practices:

* Return ``429 Too Many Requests`` when limits are exceeded.
* Include ``Retry-After`` headers.
* Expose rate limit information through headers.
* Apply limits per endpoint according to computational cost.
* Implement rate limiting at the gateway level when possible.

8. Use Status Codes Properly
----------------------------

HTTP status codes are a shared language between APIs and consumers.

Common Status Codes:

+------+------------------------------------------+
| Code | Meaning                                  |
+======+==========================================+
| 200  | Successful request                       |
+------+------------------------------------------+
| 201  | Resource created                         |
+------+------------------------------------------+
| 204  | No content returned                      |
+------+------------------------------------------+
| 401  | Authentication required                  |
+------+------------------------------------------+
| 403  | Access forbidden                         |
+------+------------------------------------------+
| 422  | Validation error                         |
+------+------------------------------------------+
| 429  | Too many requests                        |
+------+------------------------------------------+

Guidelines:

* Use ``201 Created`` after successful resource creation.
* Use ``204 No Content`` after successful deletion when no body is returned.
* Use ``401`` for missing or invalid authentication.
* Use ``403`` when the server refuses access; this does not always imply
  successful authentication.
* Use ``400`` or ``422`` for validation failures according to the API contract.

9. Authentication vs Authorization
----------------------------------

Authentication answers:

   Who are you?

Authorization answers:

   What are you allowed to do?

Best Practices:

* Protect endpoints with JWTs, session tokens, or API keys passed via headers.
* Use role-based access control (RBAC).
* Always verify authorization after authentication.
* Prevent users from accessing resources they do not own (object-level access control).

Pass Authentication in Headers (Never in URLs)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Never pass access tokens, API secrets, or passwords inside URL query strings:

.. code-block:: text

   # Bad (Vulnerable): Query parameter credential exposure
   GET /api/v1/orders?token=eyJhbGciOiJIUzI1Ni...

   # Good (Secure): Standardized HTTP header over TLS
   GET /api/v1/orders HTTP/1.1
   Host: api.example.com
   Authorization: Bearer eyJhbGciOiJIUzI1Ni...

* **Access Log Exposure**: Reverse proxies (Nginx, Traefik), cloud load balancers,
  and CDN edge caches log complete request URLs by default, exposing private
  tokens to log aggregation platforms and operations teams.
* **Browser History & Referrer Leakage**: Browsers persist query strings in
  navigation history. If the user navigates to an external link, the token may
  be forwarded in the ``Referer`` header.
* **Screenshots and Accidental Leaks**: URLs are frequently shared in chat apps,
  tickets, and screenshots during debugging.

10. Validate All Input at the API Boundary
-------------------------------------------

Never trust values received from a client. Validate input before applying
business logic or writing to a database.

Validate at least:

* Required fields.
* Data types and allowed values.
* Email, URL, phone-number, and other format constraints.
* Minimum and maximum lengths or numeric ranges.
* Business rules, such as whether a requested transition is allowed.

Return a structured client error that identifies the invalid fields without
revealing internal implementation details.

.. code-block:: json

   {
     "status": "error",
     "code": "VALIDATION_ERROR",
     "message": "The request contains invalid fields.",
     "fields": {
       "email": "Enter a valid email address.",
       "age": "Age must be greater than 0."
     }
   }

11. Secure the API
------------------

Protect data in transit and limit access to sensitive operations.

* Use HTTPS for every environment that handles real data.
* Choose an authentication scheme appropriate to the client, such as API
  keys, bearer tokens, OAuth 2.0, or OpenID Connect.
* Apply authorization checks after authentication, including object-level
  access checks.
* Rate-limit public and high-cost endpoints.
* Avoid returning secrets or unnecessary internal fields in responses.

12. Choose a Consistent Response Shape
--------------------------------------

An envelope is one useful convention when metadata must accompany data; it is
not a REST requirement. Follow the client contract and omit a body for ``204``.

Example:

.. code-block:: json

   {
     "success": true,
     "data": {
       "id": 1
     },
     "metadata": {
       "requestId": "abc123"
     }
   }

Benefits:

* Predictable responses.
* Easier frontend integration.
* Cleaner pagination and metadata handling.
* Reduced debugging effort.

13. Hypermedia Controls (HATEOAS)
---------------------------------

HATEOAS (Hypermedia As The Engine Of Application State) is an architectural
constraint of REST where the server includes discoverable hypermedia links
(typically inside a ``_links`` object) within the resource representation.
These links guide the client regarding which actions can be performed next
based on the resource's current lifecycle state.

Example HATEOAS Representation:

.. code-block:: json

   {
     "id": "ord_98765",
     "status": "pending_payment",
     "total": 149.50,
     "currency": "USD",
     "_links": {
       "self": {
         "href": "/v1/orders/ord_98765",
         "method": "GET"
       },
       "payment": {
         "href": "/v1/orders/ord_98765/payments",
         "method": "POST"
       },
       "cancel": {
         "href": "/v1/orders/ord_98765/cancellation",
         "method": "POST"
       }
     }
   }

Benefits:

* **Decoupled Workflow Routing**: The frontend does not hardcode business transition
  URLs. User interface buttons (e.g., "Pay Now", "Cancel Order") are rendered
  dynamically based on whether the corresponding link relationship exists.
* **State Transition Safety**: When an order transitions to ``paid``, the server
  dynamically omits the ``payment`` and ``cancel`` links and returns a
  ``tracking`` link instead, preventing illegal state transitions.

HATEOAS Trade-Offs and Practical Adoption
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Full HATEOAS maturity is not free, and most modern REST APIs adopt hypermedia
selectively rather than dogmatically:

* **When HATEOAS Adds Value:** Complex state-machine workflows (payments, multi-step
  approvals, order fulfillment), pagination navigation links (``next``, ``prev``),
  and long-running job polling (``status``, ``cancel``) where valid next actions
  depend dynamically on server state.
* **Practical Costs:** Increases payload size, adds serialization complexity, and
  still requires clients to understand link relation semantics (e.g., what
  ``payment`` expects in its body). When teams already generate typed SDKs from
  OpenAPI schemas, full hypermedia links across simple CRUD endpoints add little
  practical decoupling.

14. Provide Clear API Documentation
-----------------------------------

Document each endpoint so consumers can understand and test the API without
reading its implementation. Include:

* The endpoint and supported HTTP methods.
* Authentication requirements.
* Parameters, request-body fields, and validation rules.
* Successful and failed response examples.
* Status codes and pagination or rate-limit behavior.

OpenAPI/Swagger specifications can generate interactive documentation,
client libraries, and contract tests from the same API description. For
Django REST Framework projects, see
:doc:`OpenAPI 3 with drf-spectacular <django/rest_framework/drf_spectacular>`.


Related Operational Patterns
----------------------------

Follow these principles to build APIs that are:

* Consistent
* Predictable
* Scalable
* Secure
* Well documented
* Easy to maintain

Well-designed APIs reduce integration friction and provide a better developer experience for everyone.

Filtering, Sorting, and Partial Responses
------------------------------------------

Collection endpoints should let callers narrow results on the server rather than
downloading large datasets for client-side filtering.

* **Filtering:** Use explicit query parameters and documented range operators:

  .. code-block:: text

     GET /v1/orders?status=paid&currency=USD
     GET /v1/orders?created_at[gte]=2026-01-01T00:00:00Z&total_cents[lte]=50000

* **Multi-Field Sorting:** Prefix descending fields with ``-`` and separate
  multiple fields with commas. Include a deterministic tie-breaker (such as
  ``id``) so paginated results stay stable:

  .. code-block:: text

     GET /v1/cars?color=red&sort=-manufacturer,model,id

* **Partial Responses (Sparse Fieldsets):** Allow clients (especially mobile apps
  on constrained bandwidth) to request only required fields via ``fields``:

  .. code-block:: text

     GET /v1/users/42?fields=id,name,avatar_url

* **Safety and Performance Guardrails:**

  * Validate filter, sort, and ``fields`` names against an explicit **server-side
    allowlist**; never interpolate client-supplied field names directly into SQL
    ``ORDER BY`` or ``SELECT`` clauses.
  * Restrict sorting and range filters to **indexed columns** so arbitrary client
    queries cannot trigger full-table scans.
  * Return ``400 Bad Request`` or ``422 Unprocessable Content`` for unrecognized
    filter keys or unsupported sort fields rather than silently ignoring them.

Versioning Strategy
-------------------

Use one documented versioning scheme consistently.

.. list-table::
     :header-rows: 1
     :widths: 28 32 20 20

     * - Strategy
       - Example
       - Pros
       - Cons
     * - URI Versioning
       - ``/api/v1/products``
       - Simple and explicit
       - URL can become noisy over time
     * - Query Parameter Versioning
       - ``/api/products?version=1``
       - Easy to implement
       - Less common in public APIs
     * - Header Versioning
       - ``X-API-Version: 1``
       - Clean URLs
       - Harder to test manually
     * - Content-Negotiation Versioning
       - ``Accept: application/vnd.company.v2+json``
       - Flexible for enterprise systems
       - More complex to implement

Common example:

.. code-block:: text
     :linenos:

     /api/v1/products
     /api/v2/products

Pagination Request Examples
---------------------------

Avoid returning very large result sets in one response.

Offset-based pagination:

.. code-block:: text
     :linenos:

     GET /products?page=1&limit=20

Cursor-based pagination (preferred for large datasets):

.. code-block:: text
     :linenos:

     GET /products?cursor=abc123&limit=20

Success and Error Envelope Examples
-----------------------------------

Keep response structure consistent across success and error cases.

Success example:

.. code-block:: json
     :linenos:

     {
         "status": "success",
         "data": {
             "id": 1,
             "name": "Product Name",
             "price": 19.99
         },
         "message": null
     }

Error example:

.. code-block:: json
     :linenos:

     {
         "status": "error",
         "data": null,
         "message": "Product not found"
     }

Streaming and Server-Sent Events
--------------------------------

Use streaming when clients need incremental updates instead of polling.

- Use Server-Sent Events (SSE) for one-way server-to-client updates.
- Use reactive streams when the backend emits data over time.
- Keep backpressure in mind so slow clients do not overwhelm the service.
- Prefer streaming for live feeds, AI responses, and dashboard updates.

API State Management
--------------------

Stateful workflows need protection against duplicates and partial failure.

- Make write operations idempotent where possible.
- Use idempotency keys for payment, order, and webhook endpoints.
- Use the saga pattern for multi-step distributed workflows.
- Store enough state to resume or compensate after a failure.

API Monitoring
--------------

If you cannot measure an API, you cannot operate it reliably.

- Track latency, error rate, and request throughput.
- Expose metrics with Micrometer or a similar instrumentation library.
- Scrape metrics into Prometheus and visualize them in Grafana.
- Add distributed tracing with OpenTelemetry and Jaeger when requests cross services.

Related Guides
--------------

- :doc:`API fundamentals and reading a contract <api>`
- :doc:`Server-Driven UI (SDUI) component contracts <../frontend/server_driven_ui>`
- :doc:`HTTP methods and status codes <../networking/http>`
- :doc:`Authentication, tokens, OAuth, and authorization <../authentication/index>`
- :doc:`Caching and invalidation <../system_analysis_and_design/caching>`
- :doc:`Rate limiting <../system_analysis_and_design/system_design>`
- :ref:`backend-idempotency`
- `HTTP semantics <https://www.rfc-editor.org/rfc/rfc9110.html>`__
