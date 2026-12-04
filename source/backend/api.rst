.. _api-roadmap:

API Fundamentals and Integration
================================

.. figure:: assets/api-engineering-roadmap.svg
   :alt: An 8-stage comprehensive engineering roadmap outlining Intro to APIs, API Architectures, Security, Design Best Practices, Documentation, Testing, Management, and Implementation Frameworks.
   :align: center
   :width: 100%
   :class: topic-infographic

   An 8-stage architectural progression from foundational concepts to production lifecycle management.

.. _api-what-is-an-api:

.. _what-is-an-api:

Stage 1: Intro to APIs and Core Concepts
----------------------------------------

Application Programming Interfaces
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An **Application Programming Interface (API)** is a formal contract and communication
boundary that lets software applications exchange data, trigger business logic,
and reuse functionality without exposing internal source code or database schemas.

For a concise architectural reference, see :doc:`API Architecture Reference:
Fundamentals and HTTP Semantics <api_architecture>`.

After the fundamentals, compare :ref:`api-protocols` and review
:ref:`api-security-controls` before choosing a third-party API.

Real-Life Mental Model
^^^^^^^^^^^^^^^^^^^^^^

Consider a restaurant service model:

- **Client:** The patron sitting at the table requesting food.
- **API contract:** The menu lists available dishes and options. A single dish on the menu is like an operation exposed by the API.
- **Request:** The order tells the kitchen which dish to prepare and supplies options, such as a side or portion size.
- **Server:** The kitchen preparing the requested dish according to business logic.
- **Response:** The waiter delivering the finalized dish or returning an error if ingredients are unavailable.

The waiter illustrates the exchange. In software the API is the contract,
and the server or its framework can implement that contract directly.

.. legacy-anchor:: how-it-works

Request Processing Workflow
^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. figure:: assets/api-topic-map.svg
   :alt: A client sends a method, URL, headers, and optional body to an API. The API validates input, executes logic, and accesses a database or service when needed. A status and structured response return to the client.
   :align: center
   :width: 100%
   :class: topic-infographic

   An API validates incoming requests, coordinates domain logic and data stores, and returns structured responses.

A production HTTP API may handle a request in five stages:

1. **Client Dispatch:** The client issues an HTTP request containing a method, resource URI, metadata headers, and an optional serialized payload.
2. **Ingress and Routing:** The server or an optional gateway receives the request. Depending on the deployment, a gateway can terminate TLS, verify credentials, enforce rate limits, and route traffic.
3. **Validation and Domain Logic:** The backend framework deserializes the request body, validates input schemas against domain rules, and invokes application services.
4. **Data Persistence and Downstream Calls:** The application queries databases, reads caches, or dispatches events to message brokers.
5. **Response Serialization:** The server packages the outcome into an HTTP status code (such as ``200 OK`` or ``422 Unprocessable Content``), attaches response headers, serializes the response body (typically JSON), and transmits it to the client.

.. legacy-anchor:: why-apis-matter

API Benefits in Modern Architecture
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- **System Decoupling:** Decouples user interfaces (web, mobile, CLI) from underlying persistence schemas and business rules.
- **Data Governance and Security:** Enforces centralized access control, input sanitization, and audit logging at the application boundary.
- **Development Velocity:** Enables cross-functional engineering teams to develop, test, and deploy services independently against agreed interface contracts.
- **Ecosystem Extensibility:** Powers public partner integrations, third-party marketplaces, and composite service aggregations.

Characteristics of Well-Designed APIs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A well-designed API reduces integration errors and survives long-term product evolution:

- **Predictable Contracts:** Consistent resource naming, casing, timestamps (ISO-8601 UTC), pagination envelopes, and structured error schemas (such as RFC 9457 Problem Details).
- **Clear Semantics:** Accurate HTTP methods and status codes (``201``, ``202``, ``204``, ``400``/``422``, ``401``, ``403``, ``404``, ``409``, ``429``) instead of tunneling errors inside ``200 OK`` responses.
- **Safe Defaults and Bounded Payloads:** Mandatory pagination, explicit rate limits, idempotency support for retries, and strict schema validation at the boundary.
- **Backward Compatibility:** Additive evolution, explicit versioning, and documented deprecation timelines via ``Deprecation`` and ``Sunset`` headers.
- **Security and Observability by Default:** TLS everywhere, least-privilege authorization, redacted logs, and correlated ``X-Request-ID`` / OpenTelemetry trace headers.

For the core status code reference (including ``200``, ``201``, ``202``, ``204``, ``304``, ``400``, ``401``, ``403``, ``404``, ``409``, ``422``, ``429``, and ``5xx``), see :doc:`HTTP Protocol Semantics <../networking/http>`.

Characteristics of Well-Designed APIs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A reliable API functions as a long-lived product contract rather than an accidental reflection of internal database tables:

- **Predictability and Consistency:** Uniform resource naming, consistent casing, standardized timestamps (ISO-8601 UTC), and a single error envelope across every endpoint.
- **Clear Contract and Documentation:** Explicit schemas, validation bounds, authentication requirements, and runnable examples.
- **Backward Compatibility:** Additive evolution and explicit versioning so existing callers do not break on routine deployments.
- **Safety Under Retries and Scale:** Bounded list responses (pagination), rate limiting, and idempotent mutation semantics.
- **Security by Default:** Strict TLS, least-privilege scopes, object-level authorization checks, and redacted logs.

Characteristics of Well-Designed APIs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A reliable production API shares six defining engineering traits:

- **Predictability and Consistency:** Uniform resource naming, consistent JSON field casing, standardized pagination envelopes, and predictable error contracts reduce integration bugs.
- **Clear, Enforceable Contracts:** Explicit OpenAPI or Protobuf schemas specify types, nullability, required fields, status codes, and constraints before clients integrate.
- **Backward Compatibility:** Additive evolution, explicit versioning, and documented deprecation windows prevent silently breaking downstream consumers.
- **Safety and Resilience:** Idempotent mutations, bounded collection queries (pagination), rate limits, and explicit timeouts protect both callers and backend data stores.
- **Security by Default:** Transport encryption (TLS), header-based bearer credentials, least-privilege authorization, and strict input validation operate at the API boundary.
- **Observability:** Correlated request/trace IDs, semantic status codes, and latency/error metrics make production debugging straightforward.

Essential HTTP Status Codes for APIs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

APIs communicate outcomes through semantic HTTP status codes rather than returning ``200 OK`` with embedded error flags:

- ``200 OK`` / ``201 Created`` / ``202 Accepted`` / ``204 No Content``: Synchronous success, new resource creation (with ``Location`` header), asynchronous job acceptance, and empty-body success (e.g., ``DELETE``).
- ``304 Not Modified``: Cached representation remains valid for conditional ``ETag`` / ``If-None-Match`` requests.
- ``400 Bad Request`` / ``401 Unauthorized`` / ``403 Forbidden`` / ``404 Not Found`` / ``409 Conflict`` / ``422 Unprocessable Content`` / ``429 Too Many Requests``: Client syntax errors, missing/invalid authentication, denied permissions, missing resources, state/version conflicts, semantic field validation failures, and rate-limit exhaustion (with ``Retry-After``).
- ``500 Internal Server Error`` / ``502 Bad Gateway`` / ``503 Service Unavailable`` / ``504 Gateway Timeout``: Unexpected server failures, invalid upstream responses, overload/shedding, and upstream deadline expirations.

For the complete HTTP status code reference and caching headers, see :doc:`HTTP Protocol Semantics <../networking/http>`.

.. _essential-api-types:

Core Architectural API Types
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

APIs are classified by their intended access scope, consumption boundaries, and operational orchestration models:

.. list-table:: Core Architectural API Types
   :header-rows: 1
   :widths: 18 22 35 25

   * - API Type
     - Primary Audience
     - Security & Access Model
     - Architectural Best Fit
   * - **Public (Open)**
     - External third-party developers
     - API keys, OAuth 2.0 public client flows, strict rate limiting, developer portal sign-up
     - Developer platforms, payment processors (Stripe), mapping services, generative AI APIs
   * - **Private (Internal)**
     - Internal microservices and engineering teams
     - Mutual TLS (mTLS), private VPC networking, service mesh tokens, IAM role bindings
     - Internal domain microservices, order processing pipelines, reporting services
   * - **Partner**
     - Strategic B2B business partners
     - Scoped OAuth 2.0 credentials, IP allowlisting, mutual contracts, customized SLA agreements
     - Supply chain EDI, financial credit reporting, enterprise SaaS integrations
   * - **Composite**
     - Multi-step client applications
     - Aggregated session credentials, edge gateway orchestration, payload projection
     - Mobile checkout flows, complex analytics dashboards, batch bulk mutation endpoints

Public (Open) APIs
^^^^^^^^^^^^^^^^^^

Public APIs are publicly accessible to external software developers. While open to the
public, production implementations enforce authentication (via developer API keys or
OAuth 2.0 tokens), publish interactive documentation (OpenAPI/Swagger), and enforce
strict rate limits to safeguard infrastructure against resource exhaustion.

Private (Internal) APIs
^^^^^^^^^^^^^^^^^^^^^^^

Private or internal APIs operate within an organization's internal perimeter (such as an
isolated Virtual Private Cloud or Kubernetes cluster). They facilitate inter-service
communication between bounded contexts and are hidden from the public internet.

Partner APIs
^^^^^^^^^^^^

Partner APIs are shared with approved commercial partners and integration vendors. They
typically require contractual onboarding, specific security reviews, and dedicated
SLA guarantees.

Composite APIs
^^^^^^^^^^^^^^

Composite APIs aggregate multiple underlying service or data calls into a single client-facing
request. In microservice architectures, fetching an order status might require calling
the User Service, Order Service, Payment Gateway, and Logistics Service. A composite
API endpoint executes these requests in parallel or sequence on the server side, returning
a consolidated JSON document and avoiding high-latency round trips over cellular mobile networks.

.. _essential-api-terms:

.. _api-terms-every-developer-should-know:

.. _core-api-concepts:

Essential API Concepts and Architecture
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/essential-api-terms-and-anatomy.svg
   :alt: Architectural breakdown of the five foundational API concepts showing how Endpoint, HTTP Method, Headers, REST principles, and JSON payloads integrate across a client-server transaction.
   :align: center
   :width: 100%
   :class: topic-infographic

   The five core pillars of modern APIs: Endpoint, HTTP Method, Headers, REST Architecture, and JSON Payloads.

Every web API relies on five foundational building blocks:

1. :ref:`api-term-endpoint`: The network address and URI path where requests are received.
2. :ref:`api-term-http-methods`: The operational verbs defining the intent of the action.
3. :ref:`api-term-headers`: The transport and protocol metadata controlling authentication, content negotiation, caching, and rate limits.
4. :ref:`api-term-rest`: The architectural style establishing statelessness, uniform interfaces, and resource-based design.
5. :ref:`api-term-json`: The lightweight serialization format used to exchange structured data between clients and servers.

.. _api-term-endpoint:

Endpoint: Resource Addressing and Structure
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

An **Endpoint** is a specific URI (Uniform Resource Identifier) path where an API exposes
resources or operational capabilities. In RESTful systems, endpoints represent noun-based
resources rather than procedural verbs:

.. figure:: assets/api-endpoint-anatomy.svg
   :alt: Deconstruction of an API URL showing Scheme, Host, API Version prefix, Resource Collection, Identifier parameter, and Query Parameters.
   :align: center
   :width: 100%
   :class: topic-infographic

   Anatomy of an API endpoint: URL components, hierarchical paths, identifier scoping, and non-destructive query parameters.

- **Protocol / Scheme (``https://``):** Enforces TLS encryption across public and private networks.
- **Host / Authority (``api.example.com``):** Directs traffic via DNS to an API gateway or load balancer.
- **API Version Prefix (``/v1``):** Isolates breaking schema revisions from active production consumers.
- **Resource Collection (``/customers``):** Plural noun declaring the entity collection.
- **Path Parameter (``/{customer_id}``):** Unique identifier (UUID, integer ID, or slug) that scopes operations to a single resource.
- **Sub-Resource Path (``/orders``):** Hierarchical path declaring entities owned by the parent resource.
- **Query Parameters (``?status=shipped&limit=20``):** Values in the URL commonly used for filtering, sorting, projection, and pagination.

For example, ``GET /v1/current?city=Dhaka&units=metric`` can ask a weather
service for current conditions. ``Accept: application/json`` requests a JSON
response. A successful response has a status such as ``200 OK``, a header such
as ``Content-Type: application/json``, and a body such as
``{"city": "Dhaka", "temperature_c": 28}``. In a write operation, a request
such as ``POST /users`` can carry JSON input in its own body, described by the
request's ``Content-Type`` header. These are illustrative URLs and values.

.. _api-term-http-methods:

HTTP Methods: Semantic Action Verbs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

HTTP methods define what operation the client intends to perform on the target resource:

.. list-table:: Core HTTP Methods Matrix
   :header-rows: 1
   :widths: 14 26 15 15 30

   * - Method
     - Primary Semantic Action
     - Safe (Read-Only)
     - Idempotent
     - Typical Response Status
   * - ``GET``
     - Retrieve representation of resource
     - Yes
     - Yes
     - ``200 OK``, ``304 Not Modified``
   * - ``POST``
     - Submit data for processing, often to create a resource or enqueue work
     - No
     - No
     - ``201 Created``, ``202 Accepted``
   * - ``PUT``
     - Create or replace the target resource at the supplied URI
     - No
     - Yes
     - ``200 OK``, ``204 No Content``
   * - ``PATCH``
     - Apply partial changes described by a patch document
     - No
     - Conditional
     - ``200 OK``, ``204 No Content``
   * - ``DELETE``
     - Request removal of the target resource
     - No
     - Yes
     - ``204 No Content``, ``200 OK``
   * - ``HEAD``
     - Retrieve headers only (no response body)
     - Yes
     - Yes
     - ``200 OK``, ``404 Not Found``
   * - ``OPTIONS``
     - Discover allowed methods & CORS preflight
     - Yes
     - Yes
     - ``204 No Content``, ``200 OK``

- **Safety:** A safe method is defined to be read-only in its intended effect. Incidental effects such as access logging are allowed.
- **Idempotency:** Repeating an identical request has the same intended effect on the server as sending it once. ``PUT``, ``DELETE``, and safe methods are idempotent. Retry a state-changing ``POST`` or ``PATCH`` only when the operation's contract makes repetition safe, for example through a supported idempotency key.

With a users API, ``GET /users`` lists users, ``POST /users`` can register a
user, and ``PUT /users/101`` can replace the writable representation for user
101. ``PATCH /users/101`` can change only the email if the API supports that
patch format. ``DELETE /users/101`` requests removal of that user resource.

Essential HTTP Status Codes for APIs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

APIs communicate outcomes through semantic HTTP status codes rather than overloading ``200 OK`` for failures:

- **Success (``2xx``):** ``200 OK`` (standard read/update), ``201 Created`` (new resource with ``Location`` header), ``202 Accepted`` (queued asynchronous operation), ``204 No Content`` (successful delete or update with no body).
- **Redirection and Caching (``3xx``):** ``301 Moved Permanently`` / ``302 Found`` (URL redirects), ``304 Not Modified`` (conditional ``ETag`` / ``If-None-Match`` cache hit).
- **Client Errors (``4xx``):** ``400 Bad Request`` (malformed syntax), ``401 Unauthorized`` (missing/invalid authentication), ``403 Forbidden`` (insufficient permissions), ``404 Not Found`` (unknown resource), ``409 Conflict`` (state or uniqueness conflict), ``422 Unprocessable Content`` (semantic validation error), ``429 Too Many Requests`` (rate limit exceeded with ``Retry-After``).
- **Server Errors (``5xx``):** ``500 Internal Server Error`` (unhandled failure), ``502 Bad Gateway`` (invalid upstream response), ``503 Service Unavailable`` (overload or maintenance), ``504 Gateway Timeout`` (upstream deadline exceeded).

For the complete HTTP status code and caching reference, see :doc:`HTTP Protocol Semantics <../networking/http>`.

.. _api-term-headers:

Headers: Protocol and Context Metadata
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

**HTTP Headers** transmit operational metadata separated from the request and response body:

.. figure:: assets/api-headers-request-response.svg
   :alt: Categorized breakdown of HTTP request and response headers across Authentication, Content Negotiation, Caching, Rate Limiting, and Observability.
   :align: center
   :width: 100%
   :class: topic-infographic

   HTTP Request and Response Headers: Transport metadata governing security, content formats, caching lifetimes, and rate limits.

- **Request Headers (Client to Server):**
  - ``Authorization: Bearer <token>``: Carries cryptographic authentication credentials (JWT, OAuth 2.0 token).
  - ``Accept: application/json``: Declares the MIME types the client can process.
  - ``Content-Type: application/json; charset=utf-8``: Declares the serialization format of the request payload.
  - ``If-None-Match: "w/38f9b"``: Conditional caching validator saving upstream bandwidth.
  - ``X-Request-ID: req_01HX87``: Distributed trace identifier correlated across upstream gateways and microservices.
- **Response Headers (Server to Client):**
  - ``Content-Type: application/json; charset=utf-8``: Instructs client deserializers how to parse incoming bytes.
  - ``Location: /v1/orders/8492``: URI of a newly created entity returned on ``201 Created``.
  - ``Cache-Control: public, max-age=3600``: Caching directives for browser and edge CDN proxies.
  - ``RateLimit-Remaining: 73``: Remaining request quota before hitting HTTP ``429 Too Many Requests``.
  - ``Strict-Transport-Security: max-age=63072000; includeSubDomains``: Enforces HTTPS communication (HSTS).

.. _api-term-rest:

REST: Architectural Style and Constraints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

**REST** (Representational State Transfer) is an architectural style designed by Roy Fielding
for distributed hypermedia systems. REST defines six architectural constraints:

1. **Client-Server Separation:** User interface and client concerns are separated from server data storage and business logic.
2. **Statelessness:** Every request contains all contextual metadata needed to understand and process the action. The server stores no client session context between requests.
3. **Cacheability:** Responses declare whether they can be reused by clients or intermediate proxies (via ``Cache-Control`` and ``ETag``).
4. **Uniform Interface:** Predictable contract based on resource identification, manipulation through representations, self-descriptive messages, and hypermedia controls (HATEOAS).
5. **Layered System:** Clients cannot determine whether they are connected directly to the end server or an intermediate proxy, cache, or gateway.
6. **Code-on-Demand (Optional):** Servers can temporarily extend client functionality by transmitting executable code (e.g. JavaScript).

.. _api-term-json:

.. legacy-anchor:: json-data-serialization-and-payloads

JSON and XML Payloads
^^^^^^^^^^^^^^^^^^^^^

**JSON** (JavaScript Object Notation, `RFC 8259 <https://www.rfc-editor.org/rfc/rfc8259.html>`__)
is the text-based data format used to serialize structured data between web applications:

.. figure:: assets/json-data-shape-and-serialization.svg
   :alt: A client application value is serialized to JSON text and parsed into a server application value. The JSON example shows an object with string, array, boolean, number, nested object, and null values.
   :align: center
   :width: 100%
   :class: topic-infographic

   JSON transforms structured application memory into cross-platform text payloads.

JSON has six value types:

- **Object:** Key-value pairs enclosed in braces (``{"id": "usr_102"}``).
- **Array:** Ordered list of values enclosed in brackets (``["admin", "billing"]``).
- **String:** Unicode text enclosed in double quotes (``"Amina"``).
- **Number:** Numeric values written without quotes (``42``, ``3.14``).
- **Boolean:** Lowercase literals ``true`` and ``false``.
- **Null:** Lowercase literal ``null`` indicating an explicit null value. A missing field is a separate case.

**XML** (Extensible Markup Language) represents structured data with nested
elements and can also store values in attributes. The API's schema defines
conventions such as how lists repeat and which values are interpreted as numbers.
Use the media type required by the operation's contract, commonly
``application/json`` or ``application/xml`` for these two formats. SOAP uses
an XML envelope around its message content. See the
`XML specification <https://www.w3.org/TR/xml/>`__ and
`HTTP Semantics <https://www.rfc-editor.org/rfc/rfc9110.html#name-content-type>`__.

.. figure:: assets/api-payload-json-xml.svg
   :alt: A user ID and two skills shown as JSON object members with an array and as XML child elements with repeated skill tags.
   :align: center
   :width: 100%
   :class: topic-infographic

   The same user record can be represented by a JSON array or repeated XML elements, following each API's schema.

---

.. _api-protocols:

Stage 2: API Architectures and Protocols
----------------------------------------

Choose based on the interaction the application needs. REST describes an
architectural style, GraphQL defines a query language and execution model,
and WebSocket provides a bidirectional protocol. These choices can coexist.
For example, a storefront can read products through a REST API, subscribe
to live inventory over WebSocket, and receive payment events via webhooks.

.. list-table:: API Architecture Comparison Matrix
   :header-rows: 1
   :widths: 14 16 18 24 28

   * - Architecture
     - Protocol / Transport
     - Message Serialization
     - Communication Model
     - Primary Engineering Best Fit
   * - **REST**
     - HTTP/1.1, HTTP/2
     - Any supported representation, often JSON
     - Stateless Request-Response
     - CRUD web APIs, public platforms, mobile backends
   * - **GraphQL**
     - HTTP/1.1, HTTP/2
     - JSON
     - Client-Driven Request-Response
     - Complex frontends, aggregator gateways, mobile apps
   * - **SOAP**
     - HTTP or another protocol binding
     - XML
     - Envelope-based messaging
     - Enterprise banking, legacy systems, strict contracts
   * - **gRPC**
     - Typically HTTP/2
     - Typically Protocol Buffers
     - Multiplexed RPC & Streaming
     - Low-latency internal microservices, real-time pipelines
   * - **WebSockets**
     - HTTP/1.1 Upgrade or extended CONNECT in supported stacks
     - Text (JSON) / Binary
     - Full-Duplex Bidirectional
     - Real-time chat, gaming, financial market feeds
   * - **Webhooks**
     - Usually HTTPS POST
     - Provider-defined, commonly JSON
     - Asynchronous Event Push
     - Third-party event notifications, payment callbacks

.. _api-patterns-order-tracking:

Worked Example: Order Tracking Across API Styles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An order tracking system needs to answer four practical questions. How does
an app fetch the current order? How does an internal service look it up? How
does a browser receive live updates? How does a payment provider notify the
store? Each boundary can use a different interface while sharing the same
order ID, ``ord_42``.

**Reading the order.** A REST client sends ``GET /orders/ord_42`` and receives
a resource representation, commonly JSON. A repeat read can send
``If-None-Match`` with an earlier ETag and receive ``304 Not Modified`` if the
representation is unchanged. A GraphQL client instead requests fields such as
``order(id: "ord_42") { status totalCents }``. The returned ``data`` follows
that selection, while a response may also contain errors or extensions. An
HTTP success status alone does not establish that all requested fields resolved.
Both interfaces can serve the same order data, and a GraphQL edge can call
other services to resolve it.

.. figure:: assets/api-order-rest-graphql.svg
   :name: api-order-rest-graphql
   :alt: A REST client reads an order resource and receives a representation. A GraphQL client selects status and totalCents and receives those fields under data.
   :align: center
   :width: 100%
   :class: topic-infographic

   Read the same order by resource URI or by selecting fields from the schema.

**Calling a service with a contract.** A partner that already exposes SOAP
might accept an XML ``Envelope`` with a ``GetOrderStatus`` operation in its
``Body``. The optional ``Header`` carries metadata defined by the integration.
A SOAP ``Fault`` appears inside the body when the service reports a SOAP error.
An internal fulfillment service can instead call ``OrderService.GetOrder``
through a generated gRPC client. Its ``.proto`` contract defines the request
and response types. Give the call a deadline and handle the final gRPC status.
SOAP and gRPC can coexist with the storefront API. Measure actual payload and
latency before choosing a transport for performance alone.

.. figure:: assets/api-order-soap-grpc.svg
   :name: api-order-soap-grpc
   :alt: The SOAP partner reads a GetOrderStatus operation inside an XML envelope body. The gRPC caller uses a typed client to invoke OrderService GetOrder and reads the final RPC status.
   :align: center
   :width: 100%
   :class: topic-infographic

   SOAP defines the message envelope. A gRPC service contract defines typed methods and messages.

**Receiving live updates and payment events.** The browser opens a WebSocket
session, subscribes to ``ord_42``, and receives status messages. It can also
send messages on the same open connection. After a disconnect, fetch a fresh
snapshot or resume from a cursor if the server supports replay. For updates
that only travel from server to browser, consider
:ref:`Server-Sent Events <api-realtime-streaming-comparison>`.

A payment provider uses a separate HTTPS request to notify a registered
receiver after payment succeeds. That callback can arrive with the browser
closed. The receiver verifies the event and durably accepts it before returning
the provider's required success status. A worker reconciles the payment to
``ord_42``. A live status update can then reach connected browsers. Treat
retries as possible duplicates, and keep a reconciliation path for missed or
out-of-order deliveries.

.. figure:: assets/api-order-live-delivery.svg
   :name: api-order-live-delivery
   :alt: A browser and storefront exchange messages on an open WebSocket. A separate payment provider initiates a webhook POST to a store receiver, which acknowledges after durable acceptance.
   :align: center
   :width: 100%
   :class: topic-infographic

   A WebSocket serves a connected browser. A webhook delivers an event to a server endpoint.

For specification details, see `Fielding's REST dissertation
<https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm>`__, the
`GraphQL specification <https://spec.graphql.org/>`__,
`SOAP 1.2 <https://www.w3.org/TR/soap12-part1/>`__,
`gRPC core concepts <https://grpc.io/docs/what-is-grpc/core-concepts/>`__,
`RFC 6455 <https://www.rfc-editor.org/info/rfc6455/>`__, and
`Stripe's webhook delivery guidance <https://docs.stripe.com/webhooks>`__.

REST (Representational State Transfer)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

REST organizes application state around distinct resources accessed via predictable URI
hierarchies and standard HTTP methods.

Key characteristics:

- Stateless requests carry the information needed to handle them. This helps
  requests move between replicas. Shared data and capacity still need design.
- Extensive native caching support via HTTP headers (``Cache-Control``, ``ETag``, ``Last-Modified``).
- Universal client compatibility across web browsers, mobile SDKs, and command-line tools.

.. _api-graphql:

GraphQL
~~~~~~~

GraphQL defines a query language and execution model for a typed schema. An
HTTP deployment commonly serves operations at a shared path such as
``/graphql``, with POST widely used and GET available for queries in stacks
that support it.

Key characteristics:

- **Field selection:** The client selects which fields to return. This can
  reduce excess response data and separate requests for related data.
  The server may still do additional work to resolve those fields.
- **Strong Typing:** The schema functions as an enforceable type contract shared between frontend and backend teams.
- **Operations:** Queries read data, mutations can change state, and
  subscriptions produce a stream of results. Subscription transport is a
  separate choice, such as WebSocket or an HTTP event stream.

Example GraphQL Query:

.. code-block:: graphql

   query GetUserProfile {
     user(id: "usr_942") {
       name
       email
       orders(limit: 3) {
         id
         totalAmount
         status
       }
     }
   }

GraphQL Production Pitfalls: N+1 Queries, Query Cost, and Caching
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

While GraphQL solves client over-fetching and under-fetching, flexible nested queries shift execution complexity onto the server:

- **The N+1 Resolver Problem (Fixed with DataLoader):** Because GraphQL executes field resolvers independently per item in a list (for example, fetching ``author`` for 50 ``posts``), naive resolvers fire ``1 + 50`` separate database queries. Use **DataLoader** to batch all IDs requested within a single event-loop tick into one ``WHERE id IN (...)`` query and cache results strictly for the lifetime of that request.
- **Query Cost, Depth, and Introspection:** Malicious or poorly written clients can submit deeply nested cyclic queries (``user { friends { friends { ... } } }``) that exhaust CPU and database pools. Enforce maximum query depth limits, assign cost weights to list/connection fields (rejecting queries exceeding a complexity budget), require pagination arguments on lists, use **Persisted Queries** (allowlisted query hashes) in production, and disable schema introspection publicly when not needed.
- **HTTP Caching Limitations:** Because GraphQL typically routes every operation through ``POST /graphql``, standard URL-based browser and CDN HTTP caches cannot cache responses automatically. Mitigate this with **Automatic Persisted Queries over ``GET``** (allowing CDN edge caching by query hash), normalized client-side caches (Apollo/Relay), and application-level Redis caching inside resolvers.

REST vs. GraphQL vs. gRPC Selection Criteria
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- **Choose REST** for public developer APIs, CRUD resource lifecycles, webhook receivers, and workloads that benefit directly from standard HTTP caching (``Cache-Control``, ``ETag``, CDNs) and universal curl/browser tooling.
- **Choose GraphQL** when diverse frontend clients (web, iOS, Android) render deeply nested or rapidly evolving views over shared domain graphs and need exact field selection from one BFF-style endpoint.
- **Choose gRPC** for low-latency internal service-to-service communication, polyglot microservice meshes, and high-throughput streaming pipelines where strict ``.proto`` contracts and compact binary serialization matter.

.. _soap-simple-object-access-protocol:

SOAP Messaging
~~~~~~~~~~~~~~

SOAP 1.2 defines a message with an XML Envelope, an optional Header, and a
required Body. A SOAP Fault is carried inside the Body. HTTP is one possible
protocol binding.

Key characteristics:

- **Interface description:** A service commonly publishes WSDL to describe its
  operations, messages, and bindings.
- **Optional specifications:** WS-Security, WS-ReliableMessaging, and
  WS-AtomicTransaction are separate specifications supported and configured
  by the participants as needed.
- **Ecosystem:** Heavily utilized in banking, telecommunications, and legacy government enterprise integrations where transactional guarantees outweigh wire brevity.

.. _grpc-google-remote-procedure-call:

gRPC Service Calls
~~~~~~~~~~~~~~~~~~

gRPC is an open-source, high-performance RPC framework leveraging HTTP/2 for transport
and Protocol Buffers (Protobuf) for compact binary serialization.

Key characteristics:

- **Binary encoding:** Protobuf often reduces payload size. Compare payload
  size and serialization cost on real messages.
- **Multiplexing over HTTP/2:** Concurrent RPCs can share a connection as
  separate streams. TCP packet loss can still stall streams on that connection.
- **Contract-First Stubs and Deadlines:** Interface definitions live in ``.proto`` files; ``protoc`` generates typed client and server stubs across Go, Java, Python, C++, and Node.js, while callers propagate request deadlines and metadata natively.
- **Browser Limitation:** Web browsers cannot invoke raw HTTP/2 gRPC frames directly from JavaScript; browser clients require a translation proxy such as **gRPC-Web** or an API Gateway / BFF bridging HTTP/JSON to internal gRPC services.

Example ``.proto`` Service Contract:

.. code-block:: protobuf

   syntax = "proto3";
   package orders.v1;

   service OrderService {
     rpc GetOrder (GetOrderRequest) returns (Order);                     // Unary
     rpc WatchOrderStatus (GetOrderRequest) returns (stream OrderEvent); // Server streaming
   }

   message GetOrderRequest {
     string order_id = 1;
   }

   message Order {
     string order_id = 1;
     string status = 2;
     int64 total_cents = 3;
   }

   message OrderEvent {
     string order_id = 1;
     string status = 2;
   }

gRPC Streaming Modes:

.. list-table:: Four gRPC communication modes
   :header-rows: 1
   :widths: 22 36 42

   * - Mode
     - Message Flow
     - Production Use Cases
   * - **Unary RPC**
     - Single request followed by a single response.
     - Standard internal service lookups and mutations (``GetUser``, ``ReserveInventory``).
   * - **Server Streaming**
     - Single request followed by a stream of responses from the server.
     - Live order/ticker updates, paginated bulk exports, LLM token streams.
   * - **Client Streaming**
     - Client streams multiple messages; server returns one summary response.
     - Telemetry/log batch ingestion, chunked IoT sensor uploads.
   * - **Bidirectional Streaming**
     - Client and server exchange independent message streams concurrently over one HTTP/2 stream.
     - Real-time chat relays, collaborative editing, live audio/transcription streams.

.. _api-realtime-streaming-comparison:

Real-Time Communication: Polling, SSE, and WebSockets
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When applications need timely updates from a server, choose the simplest transport model matching directionality and scale constraints:

.. list-table:: Short Polling vs. Long Polling vs. Server-Sent Events vs. WebSockets
   :header-rows: 1
   :widths: 18 18 22 20 22

   * - Mechanism
     - Transport & Direction
     - Connection Lifecycle
     - Strengths
     - Trade-Offs / Best Fit
   * - **Short Polling**
     - HTTP ``GET`` (client-initiated)
     - Client sends periodic requests (e.g., every 5s); server replies immediately.
     - Trivial, stateless, works through any proxy/CDN.
     - High wasted request overhead and update delay; suitable for low-frequency status checks.
   * - **Long Polling**
     - HTTP ``GET`` (server-held)
     - Server holds the request open until new data arrives or timeout, then client reconnects.
     - Lower latency than short polling over plain HTTP.
     - Ties up server connections/workers during waits; reconnection gaps require sequence IDs.
   * - **Server-Sent Events (SSE)**
     - HTTP stream (``text/event-stream``), **server → client**
     - Persistent HTTP response streaming UTF-8 events with automatic browser reconnect and ``Last-Event-ID``.
     - Native browser ``EventSource``, HTTP/2 multiplexing, proxy-friendly, automatic resume.
     - Unidirectional only (client sends mutations via normal ``POST``); ideal for AI token streaming, notifications, and live feeds.
   * - **WebSockets**
     - Established WebSocket connection, **full-duplex**
     - Persistent bidirectional socket exchanging text or binary frames.
     - Either peer can send messages during the session.
     - Long-lived connections complicate routing and reconnects. Multiple
       replicas may share events through a broker or shared service.

.. _api-websocket:

WebSocket APIs
~~~~~~~~~~~~~~

The WebSocket protocol (`RFC 6455 <https://www.rfc-editor.org/rfc/rfc6455.html>`__) provides
a persistent, full-duplex, bidirectional communication channel over a single TCP connection.

Key characteristics:

- **Protocol handshake:** The HTTP/1.1 handshake uses ``Upgrade: websocket``
  and ``101 Switching Protocols``. Supporting HTTP/2 stacks use extended
  CONNECT as described in `RFC 8441 <https://www.rfc-editor.org/rfc/rfc8441.html>`__.
- **Message framing:** Once connected, either peer can send text or binary
  messages without a new HTTP request for each message.
- **Best Fit:** Real-time collaborative documents, financial tickers, live auction bidding, multiplayer games, and chat messaging.

.. _api-webhooks:

Webhooks (Event-Driven Reverse APIs)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Webhooks are automated, asynchronous HTTP push notifications sent by a provider to a consumer's
designated URL whenever a specific business event occurs.

.. figure:: assets/payment-webhook-fulfillment-lifecycle.svg
   :alt: Payment webhook fulfillment lifecycle showing event generation, delivery with HMAC signatures, verification, and asynchronous processing.
   :align: center
   :width: 100%
   :class: topic-infographic

   Asynchronous webhook delivery: HMAC signature verification, idempotency checking, and queue-backed fulfillment.

Production webhook engineering standards:

- **Cryptographic Signature Verification:** Providers sign the payload using an HMAC-SHA256 signature transmitted in a header (e.g. ``X-Hub-Signature-256``). The consumer re-computes the hash using a shared secret to prevent spoofing.
- **Prompt acknowledgment:** Verify the event and durably store or enqueue
  it before responding with the provider's expected success status. Process
  longer work in a background worker.
- **Idempotent handling:** A provider may retry and deliver events more than
  once. Use stable event IDs and idempotent business operations to prevent
  duplicate effects, such as double-crediting an account.

For the producer-side architecture covering transactional outbox ingestion, per-subscriber queue partitioning, backoff with circuit breaking, and SSRF hardening, see :doc:`Production API Design Case Studies <api_design_case_studies>`.

---

.. _api-security-controls:

Stage 3: API Security Architecture
----------------------------------

Securing APIs requires defense-in-depth across authentication, granular authorization,
traffic rate limiting, and end-to-end encryption.

Authentication establishes who is calling. Authorization checks whether that
caller may perform the requested operation on the specific resource. For API
keys, Basic authentication, OAuth 2.0, and bearer credentials, see
:doc:`../authentication/index`.

Authentication Mechanisms
~~~~~~~~~~~~~~~~~~~~~~~~~

Authentication verifies the identity of the client presenting the request.

Basic Authentication (RFC 7617)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The client sends credentials as a base64-encoded string combining username and password:

.. code-block:: text

   Authorization: Basic YWxhZGRpbjpvcGVuc2VzYW1l

Base64 is an encoding format, not encryption. Basic authentication must never be transmitted
over unencrypted HTTP. It is primarily reserved for server-to-server legacy scripts or
internal test setups.

OAuth 2.0 and OAuth 2.1 Framework
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

OAuth 2.0 is an industry-standard delegated authorization framework enabling third-party
applications to obtain scoped access to HTTP resources without sharing user credentials.

Key production grant types:

- **Authorization Code Grant with PKCE:** Standard for browser single-page apps (SPAs), native mobile apps, and confidential server-rendered web applications. Proof Key for Code Exchange (PKCE) mitigates authorization code interception attacks.
- **Client Credentials Grant:** Standard for autonomous machine-to-machine (M2M) server communications where no end user is involved.
- **Refresh Token Rotation:** Issuing single-use refresh tokens ensures that stolen tokens are immediately invalidated upon detection of reuse.

JSON Web Tokens (JWT, RFC 7519)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

JWT is an open standard defining a compact, URL-safe container format for securely transmitting
cryptographic claims between parties. A JWT comprises three dot-separated Base64URL-encoded segments:
``Header.Payload.Signature``.

.. code-block:: text

   eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ1c3JfOTE4MiIsIm5hbWUiOiJBbWluYSIsImlhdCI6MTcwMDAwMDAwMCwiZXhwIjoxNzAwMDAzNjAwfQ.d7sF...

JWT Validation Checklist:

1. Verify signature using the provider's public key (RS256/ES256) or shared secret (HS256).

2. Validate standard registered claims:

   - ``exp`` (Expiration Time): Reject expired tokens.
   - ``nbf`` (Not Before): Ensure token is currently valid.
   - ``iss`` (Issuer): Match expected identity authority.
   - ``aud`` (Audience): Ensure token was issued specifically for this target API.

3. Reject tokens utilizing ``alg: "none"``.

Authorization Models
~~~~~~~~~~~~~~~~~~~~

Authorization determines what an authenticated caller is permitted to execute.

- **Role-Based Access Control (RBAC):** Permissions are grouped into static roles (e.g. ``Viewer``, ``Editor``, ``Admin``). Simple to implement, but can lead to role explosion in complex enterprise domains.
- **Attribute-Based Access Control (ABAC):** Evaluates dynamic runtime policies combining user attributes, resource attributes, action verbs, and environmental context (e.g. *"Allow user to edit document IF user department == document department AND time is within business hours"*).
- **Scope Enforcement:** OAuth scopes (e.g. ``read:orders``, ``write:payments``) restrict what operations an external application can perform on behalf of a user.

Rate Limiting and Traffic Throttling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Rate limiting caps the volume of requests a client can transmit within a rolling window,
protecting backend services from Denial of Service (DoS) attacks, brute-force credential stuffing,
and cascading database exhaustion.

Core Rate Limiting Algorithms:

- **Token Bucket:** Tokens replenish at a constant rate up to a burst capacity. Each request consumes a token. Accommodates brief traffic bursts gracefully.
- **Leaky Bucket:** Requests enter a FIFO queue and leak out at a constant execution rate, smoothing erratic traffic spikes into a predictable stream.
- **Sliding Window Counter:** Divides time into rolling intervals, preventing burst abuse at window boundary edges common in fixed window counters.

Standard Rate Limit Response Headers:

.. code-block:: text

   HTTP/1.1 429 Too Many Requests
   Content-Type: application/json
   Retry-After: 30
   RateLimit-Limit: 1000
   RateLimit-Remaining: 0
   RateLimit-Reset: 1700000030

   {
     "error": {
       "code": "RATE_LIMIT_EXCEEDED",
       "message": "Quota limit reached. Retry after 30 seconds."
     }
   }

Transport Security and Payload Encryption
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Transport Layer Security (TLS 1.3):** All production APIs must enforce exclusive HTTPS communication. Legacy protocols (SSLv3, TLS 1.0, TLS 1.1) must be disabled.
- **HTTP Strict Transport Security (HSTS):** Send ``Strict-Transport-Security: max-age=63072000; includeSubDomains; preload`` to instruct browsers to never connect over unencrypted HTTP.
- **Field-Level Encryption:** For sensitive fields such as credit card PANs or personal tax IDs, encrypt values at the application layer prior to database persistence using JSON Web Encryption (JWE) or AES-256-GCM.

---

Stage 4: API Design Best Practices
----------------------------------

Consistent API design improves developer experience, prevents breaking changes,
and ensures predictable scalability.

For detailed implementation patterns and error envelopes, see the canonical
:doc:`REST API Design Patterns <rest_api_design_patterns>`.

RESTful Resource Naming Conventions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Use Plural Nouns for Collections:** Use ``/v1/customers`` instead of ``/v1/customer`` or ``/v1/getCustomers``.
2. **Model Nested Resources Hierarchically:** Express ownership relationships through nested paths: ``/v1/customers/{customer_id}/orders``. Avoid nesting deeper than two levels (e.g. prefer ``/v1/orders/{order_id}/items`` over three-level nesting).
3. **Use Standard HTTP Verbs for State Transitions:** Let HTTP verbs express actions instead of embedding verbs in URLs:

   - ``POST /v1/orders`` (Create order)
   - ``GET /v1/orders/{id}`` (Retrieve order)
   - ``PUT /v1/orders/{id}`` (Full replacement)
   - ``PATCH /v1/orders/{id}`` (Partial update)
   - ``DELETE /v1/orders/{id}`` (Remove association)

API Versioning Strategies
~~~~~~~~~~~~~~~~~~~~~~~~~

APIs must evolve without breaking existing client integrations. Four versioning strategies
are common in production:

.. list-table:: API Versioning Strategies Comparison
   :header-rows: 1
   :widths: 22 28 25 25

   * - Strategy
     - Example
     - Advantages
     - Disadvantages
   * - **URI Path Versioning**
     - ``https://api.example.com/v1/users``
     - Explicit, easy routing, cache-friendly, most popular
     - Clutters URI namespace across major versions
   * - **Query Parameter**
     - ``https://api.example.com/users?version=1``
     - Simple to default if omitted
     - Query parameters typically reserved for resource filtering
   * - **Custom Header**
     - ``X-API-Version: 2026-11-01``
     - Clean URLs; supports Stripe-style date versioning
     - Requires custom proxy routing; less transparent in browsers
   * - **Content Negotiation**
     - ``Accept: application/vnd.company.v1+json``
     - Strictly aligns with REST hypermedia theory
     - Harder to test via cURL/browser; complex edge caching

Deprecation Standards:
When deprecating an endpoint, signal upcoming retirement using the standard ``Sunset`` header
(`RFC 8594 <https://www.rfc-editor.org/rfc/rfc8594.html>`__):

.. code-block:: text

   Sunset: Wed, 11 Nov 2026 00:00:00 GMT
   Link: <https://api.example.com/docs/deprecations/v1>; rel="sunset"

Pagination Models
~~~~~~~~~~~~~~~~~

APIs must never return unbounded database collections. Production APIs employ three
pagination patterns:

1. **Offset/Limit Pagination (``?offset=40&limit=20``):**
   Simple to implement in SQL (``LIMIT 20 OFFSET 40``); supports direct page navigation (jump to page 5). However, it suffers from $O(N)$ query degradation on deep offsets and page-drift anomalies when records are inserted or deleted during iteration.
2. **Keyset Pagination (``?since_id=usr_942&limit=20``):**
   Uses indexed columns (``WHERE id > last_seen_id ORDER BY id ASC LIMIT 20``), maintaining constant $O(1)$ database execution time. However, it cannot jump directly to arbitrary page numbers and requires a strictly indexed, sequential column.
3. **Cursor-Based Pagination (``?cursor=ZXhwXzEwMjg=&limit=20``):**
   Returns an opaque encoded token representing the exact pointer position in the dataset. It is completely resilient to concurrent record insertions/deletions and ideal for infinite scrolling feeds, though clients cannot jump to arbitrary pages.

HATEOAS and Hypermedia Controls
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**HATEOAS** (Hypermedia As The Engine Of Application State) is the final constraint of Fielding's
REST model. A HATEOAS response includes navigable links (``_links``) informing the client what
state transitions are valid from the current resource state:

.. code-block:: json

   {
     "id": "ord_84920",
     "status": "pending_payment",
     "total_cents": 4900,
     "_links": {
       "self": { "href": "/v1/orders/ord_84920" },
       "pay": { "href": "/v1/orders/ord_84920/payments", "method": "POST" },
       "cancel": { "href": "/v1/orders/ord_84920/cancellation", "method": "POST" }
     }
   }

Decoupling Advantage: If the order status transitions to ``shipped``, the server omits the
``pay`` and ``cancel`` links, preventing clients from invoking invalid business actions without
requiring hardcoded client-side state machine logic.

---

Stage 5: API Documentation and Developer Experience
---------------------------------------------------

High-quality API documentation bridges the gap between machine code and human developers.
It functions as the primary user interface for technical API adoption.

OpenAPI Specification (OAS 3.0 / 3.1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **OpenAPI Specification** (formerly Swagger) is the vendor-neutral, machine-readable standard
for describing HTTP APIs. Written in YAML or JSON, an OpenAPI contract formally defines:

- All available paths, operations, parameters, and headers.
- Request body and response schemas utilizing JSON Schema.
- Authentication mechanisms (Bearer tokens, API keys, OAuth flows).
- Example payloads and standardized error envelopes.

An OpenAPI document serves as the **single source of truth** across the API lifecycle, powering
automated documentation generators, mock servers, client SDK compilation, and automated contract tests.

API-First vs. Code-First Workflows
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- **API-First (Contract-First):** Teams author and review the OpenAPI YAML specification *before* writing server handlers. Frontend, mobile, and QA teams build immediately against generated mock servers (such as Prism) and typed SDKs in parallel, while CI linters (Spectral) and diff checks (``oasdiff``) enforce naming standards and catch breaking changes early.
- **Code-First:** Developers write framework annotations or typed models (such as FastAPI Pydantic schemas or Django REST Framework ``drf-spectacular``) and generate the OpenAPI document from source code. Faster for single-team iteration, but requires disciplined code review so internal model edits do not accidentally alter the public contract.

API Documentation Tooling Landscape
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: API Documentation Tools Comparison
   :header-rows: 1
   :widths: 18 24 30 28

   * - Tool
     - Underlying Input
     - Rendering Style & UX
     - Primary Engineering Fit
   * - **Swagger UI**
     - OpenAPI (YAML/JSON)
     - Single-column interactive accordion with "Try It Out" console
     - Internal API testing, default framework integration (FastAPI, Spring)
   * - **Postman**
     - Postman Collections / OAS
     - Executable request suites with shared environments & mock servers
     - Team collaboration, interactive exploratory testing, onboarding
   * - **Redoc**
     - OpenAPI (YAML/JSON)
     - Responsive 3-panel layout: navigation, descriptions, code samples
     - Public developer references, complex nested schemas, enterprise docs
   * - **DapperDox**
     - OpenAPI + Markdown
     - Combined API specification with narrative markdown guides and diagrams
     - Deep architectural guides requiring conceptual tutorials beside specs
   * - **Slate**
     - Markdown
     - Stripe-inspired 3-column static site with multi-language code tabs
     - Highly polished, custom static developer portals
   * - **ReadMe**
     - OpenAPI / Interactive Hub
     - Hosted developer portal with interactive API explorers, telemetry, changelogs
     - Commercial SaaS platforms, customer API monetization & developer hubs

.. _read-api-documentation:

.. legacy-anchor:: how-to-read-api-documentation

API Documentation Structure and Consumption Flow
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/api-documentation-reading-flow.svg
   :alt: A documentation page anchors six checks: operation and authentication, request construction, response contract, rate and retry rules, and pagination and versioning.
   :align: center
   :width: 100%
   :class: topic-infographic

   Systematic 6-step method for analyzing and consuming external API documentation.

When integrating with an unfamiliar API, follow this systematic six-step engineering workflow:

1. **Identify Operation and Method:** Confirm both the HTTP verb and the URI path (e.g. ``POST /v1/payments``).
2. **Confirm Authentication Scheme:** Identify header names, token types (e.g. ``Bearer <token>``), and required OAuth scopes.
3. **Validate Request Payload:** Review required fields, data types, and boundary constraints before issuing requests.
4. **Inspect Response Contracts:** Confirm success status codes (``200``, ``201``, ``204``) and parse error schemas.
5. **Check Rate Limits and Retries:** Note rate limits, burst quotas, and implement exponential backoff with jitter on ``429`` responses.
6. **Follow Pagination and Versioning:** Implement cursor or keyset navigation loops until complete data collections are retrieved.

---

Stage 6: API Testing Strategies and Automation
----------------------------------------------

API testing validates that a service strictly adheres to its published contract, performs
reliably under concurrent load, and fails gracefully when presented with invalid input.

For the comprehensive API testing curriculum, see the canonical
:doc:`API Testing Guide <../software_testing/api_testing/index>`.

The API Testing Pyramid
~~~~~~~~~~~~~~~~~~~~~~~

1. **Unit & Controller Tests:** Validate individual route handlers, input serialization, and business validations using in-memory mocks.
2. **Contract Testing:** Verifies that consumer expectations and provider contracts remain aligned without requiring end-to-end service deployments.
3. **Integration & Functional Tests:** Exercise end-to-end workflows across live databases, caches, and dependent microservices.
4. **Security & Vulnerability Scans:** Validate input sanitization, broken object-level authorization (BOLA/IDOR), authentication bypass, and rate limits.
5. **Performance & Stress Tests:** Measure p95/p99 latency, maximum requests per second (RPS), and recovery behavior under heavy traffic spikes.

.. _api-consumer-driven-contract-testing:

Consumer-Driven Contract Testing (CDCT)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In microservice ecosystems, maintaining a shared end-to-end staging environment where every service runs simultaneously is slow and brittle. **Consumer-Driven Contract Testing** (implemented with tools like **Pact** or Spring Cloud Contract) verifies integration safety independently in CI:

1. **Consumer Expectation Test:** Each consumer service writes isolated unit tests against a local mock provider declaring the exact requests it sends and the minimum response fields and status codes it requires.
2. **Contract Publication:** Passing consumer tests emit a JSON contract file (a *pact*) uploaded to a central **Contract Broker**.
3. **Provider Verification:** The provider service's CI pipeline downloads all registered consumer contracts, replays each expected request against the real provider application (with stubbed downstream state), and confirms none of the consumers' expectations are broken.
4. **Deployment Gate (``can-i-deploy``):** Before deploying either service to production, CI queries the broker matrix to confirm the candidate consumer and provider versions have a verified compatible contract.
5. **OpenAPI Schema Testing:** When third-party external clients cannot publish Pact contracts, providers validate responses against their published OpenAPI specification instead.

API Testing Tools Landscape
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: API Testing Tools Comparison
   :header-rows: 1
   :widths: 18 26 28 28

   * - Tool
     - Testing Paradigm
     - Key Capabilities
     - Primary Best Fit
   * - **Postman & Newman**
     - Functional, Collection-based
     - JavaScript test assertions, environment variables, Newman CLI for CI/CD
     - Exploratory manual testing and CI/CD collection automation
   * - **Insomnia**
     - Functional, Lightweight GUI
     - Fast GraphQL/REST client, environment chaining, lightweight unit tests
     - Developer-centric local API debugging and lightweight workflows
   * - **SoapUI**
     - Enterprise, Protocol-driven
     - WSDL/XML schema validation, WS-Security testing, service mocking
     - Enterprise SOAP services, government legacy APIs, complex WSDLs
   * - **Rest-Assured**
     - Code-driven Java DSL
     - Fluent BDD syntax (``given().when().then()``), native JUnit/TestNG integration
     - Java/JVM microservices, automated regression test suites
   * - **Pact**
     - Consumer-Driven Contracts
     - Consumer defines expected requests/responses; generates contract verified in CI
     - Microservices preventing breaking contract changes before deployment
   * - **Apache JMeter**
     - Performance & Load Testing
     - Thread groups, high-concurrency HTTP/SOAP load generation, latency percentiles
     - High-throughput capacity planning, stress testing, SLA benchmarking
   * - **Katalon Studio**
     - Unified Multi-Tier QA
     - Low-code/scripted automation unifying API, Web, and Mobile test suites
     - Enterprise QA teams managing multi-tier cross-platform regression suites

Automated Assertion Example (Postman Script)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: javascript

   pm.test("Status code is 201 Created", function () {
     pm.response.to.have.status(201);
   });

   pm.test("Response adheres to customer schema", function () {
     const data = pm.response.json();
     pm.expect(data).to.be.an("object");
     pm.expect(data.id).to.match(/^usr_[a-zA-Z0-9]+$/);
     pm.expect(data.email).to.eql("amina@example.com");
     pm.expect(pm.response.headers.get("Content-Type")).to.include("application/json");
   });

---

Stage 7: API Management and Platform Operations
-----------------------------------------------

**API Management (APIM)** encompasses the end-to-end governance, deployment, securing,
monitoring, and monetization of APIs across an organization.

API Gateways
~~~~~~~~~~~~

An **API Gateway** acts as the single reverse-proxy entry point sitting between external
clients and internal microservices:

.. list-table:: API Gateway Solutions Comparison
   :header-rows: 1
   :widths: 18 22 30 30

   * - Solution
     - Architecture Model
     - Key Strengths
     - Primary Deployment Fit
   * - **Kong**
     - Open source (Nginx/Lua or Go)
     - High throughput, extensive plugin ecosystem, Kubernetes ingress controller
     - Cloud-native microservices, hybrid Kubernetes clusters
   * - **Tyk**
     - Open source (Go)
     - Lightweight, zero third-party dependencies, built-in developer portal
     - High-performance Go microservice environments, edge deployments
   * - **NGINX**
     - High-performance reverse proxy
     - Ultra-low latency, battle-tested connection handling, lightweight routing
     - Edge reverse proxies, static caching, foundational load balancing
   * - **AWS API Gateway**
     - Fully managed cloud serverless
     - Native AWS IAM integration, automatic scaling, direct Lambda/DynamoDB proxying
     - Serverless architectures, AWS-native application stacks
   * - **Azure APIM**
     - Fully managed cloud enterprise
     - Hybrid gateway deployment, native Azure Active Directory (Entra ID), developer portal
     - Enterprise Microsoft Azure environments, hybrid on-premise gateways
   * - **Google Apigee**
     - Enterprise API platform
     - Advanced API productization, analytics, monetization, security policy engines
     - Large-scale enterprise digital transformation, public API monetization
   * - **MuleSoft Anypoint**
     - Enterprise Integration Platform
     - Comprehensive ESB connectors, legacy enterprise data integration, iPaaS
     - Large enterprises connecting legacy mainframes, SAP, and Salesforce

Lifecycle Management
~~~~~~~~~~~~~~~~~~~~

A production API undergoes seven distinct lifecycle phases:

1. **Design & Modeling:** Developers collaborate on an OpenAPI specification prior to writing application code (API-first design).
2. **Mocking & Prototyping:** Deploying mock servers against the spec allows frontend and client teams to build in parallel.
3. **Implementation & Testing:** Writing business logic, data models, and automated test suites.
4. **Publishing & Gateway Policies:** Configuring routing rules, rate limit tiers, and token validation on the API gateway.
5. **Developer Adoption:** Publishing interactive documentation on developer hubs and sharing Postman collections.
6. **Observability & Analytics:** Monitoring traffic spikes, error budgets, p99 latency distributions, and active consumers.
7. **Versioning & Retirement:** Signaling deprecated endpoints via ``Sunset`` headers before decommissioning legacy versions.

Lifecycle Governance Platforms:

- **Postman Collections & Workspaces:** Facilitate collaborative API design, shared team mocking, and automated governance linting.
- **RapidAPI Hub:** Enterprise and public API discovery catalog supporting API monetization, subscription billing, and multi-tenant keys.
- **Akana:** Enterprise-grade API governance platform managing lifecycle compliance, policy enforcement, and audit controls.

API Analytics and Observability
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Maintaining production API reliability requires continuous instrumentation across the four golden signals:

- **Error Rates (HTTP 4xx vs 5xx):** Distinguish client authentication/validation mistakes (4xx) from critical server-side crashes (5xx).
- **Latency Percentiles (p50, p95, p99):** Track tail latency; average latency masks severe degradation experienced by high-value customers.
- **Throughput (Requests Per Second - RPS):** Profile seasonal traffic volume and baseline demand trends.
- **Saturation and Quotas:** Track database connection pool saturation, gateway CPU utilization, and customer quota limits.

Observability Tooling Stack:

- **Moesif:** API-specific analytics platform tracking user journeys, calculating per-customer billing metrics, and alerting on payload anomalies.
- **Datadog:** Distributed APM tracing correlating incoming HTTP request trace IDs with database queries and downstream microservice spans.
- **ELK Stack (Elasticsearch, Logstash, Kibana) / OpenSearch:** Centralized log aggregation parsing HTTP access logs, enabling real-time error auditing and security forensics.

---

Stage 8: Implementation Frameworks
----------------------------------

Modern backend engineering utilizes specialized web frameworks tailored to specific
language ecosystems and concurrency runtimes.

Framework Comparison Matrix
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Implementation Frameworks Comparison
   :header-rows: 1
   :widths: 16 16 16 26 26

   * - Framework
     - Language & Runtime
     - Concurrency Model
     - Ecosystem Highlights
     - Best Fit
   * - **FastAPI**
     - Python 3.8+ (ASGI)
     - Asynchronous (asyncio/uvloop)
     - Native Pydantic data validation, automatic OpenAPI/Swagger generation
     - High-performance Python APIs, AI/ML inference serving, microservices
   * - **Django REST**
     - Python (WSGI/ASGI)
     - Synchronous / Async support
     - Full-featured ORM, model serializers, generic viewsets, admin interface
     - Content-heavy apps, enterprise data models, rapid MVP development
   * - **Flask**
     - Python (WSGI)
     - Synchronous / Threaded
     - Minimalist microframework, unopinionated routing, flexible extensions
     - Simple utility microservices, lightweight webhooks, prototypes
   * - **Express.js**
     - Node.js (V8)
     - Single-threaded Event Loop
     - Ubiquitous JavaScript standard, unopinionated middleware architecture
     - Real-time Node.js APIs, full-stack JavaScript applications
   * - **Spring Boot**
     - Java / JVM
     - Multi-threaded / WebFlux reactive
     - Enterprise dependency injection, Spring Data JPA, Actuator telemetry
     - Mission-critical enterprise backends, high-throughput financial systems

FastAPI (Python)
~~~~~~~~~~~~~~~~

FastAPI is a modern, high-performance web framework for building APIs with Python based on
standard Python type hints and asynchronous execution:

.. code-block:: python

   from fastapi import FastAPI, HTTPException, status
   from pydantic import BaseModel, EmailStr

   app = FastAPI(title="Customer API", version="1.0.0")

   class CustomerCreate(BaseModel):
       name: str
       email: EmailStr

   class CustomerResponse(CustomerCreate):
       id: str
       active: bool

   @app.post(
       "/v1/customers",
       response_model=CustomerResponse,
       status_code=status.HTTP_201_CREATED,
   )
   async def create_customer(payload: CustomerCreate):
       # Asynchronous validation, database insertion, and serialization
       return {
           "id": "usr_1028",
           "name": payload.name,
           "email": payload.email,
           "active": True,
       }

Django REST Framework (Python)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Django REST Framework (DRF) is a powerful, flexible toolkit for building web APIs on top
of Django's Object-Relational Mapper (ORM):

.. code-block:: python

   from rest_framework import serializers, viewsets
   from .models import Customer

   class CustomerSerializer(serializers.ModelSerializer):
       class Meta:
           model = Customer
           fields = ["id", "name", "email", "created_at"]
           read_only_fields = ["id", "created_at"]

   class CustomerViewSet(viewsets.ModelViewSet):
       queryset = Customer.objects.filter(is_active=True)
       serializer_class = CustomerSerializer
       # Automatically provides .list(), .create(), .retrieve(), .update(), .destroy()

.. _api-flask:

Flask (Python)
~~~~~~~~~~~~~~

Flask is a lightweight WSGI microframework providing foundational routing and HTTP handling
with complete architectural flexibility:

.. code-block:: python

   from flask import Flask, jsonify, request

   app = Flask(__name__)

   @app.route("/v1/customers", methods=["POST"])
   def create_customer():
       data = request.get_json()
       if not data or "email" not in data:
           return jsonify({"error": "Email is required"}), 400
       
       customer = {"id": "usr_402", "name": data.get("name"), "email": data["email"]}
       return jsonify(customer), 201

Express.js (Node.js)
~~~~~~~~~~~~~~~~~~~~

Express is the minimalist, unopinionated web framework for Node.js utilizing a linear
middleware execution pipeline:

.. code-block:: javascript

   const express = require("express");
   const app = express();

   app.use(express.json());

   app.post("/v1/customers", (req, res) => {
     const { name, email } = req.body;
     if (!email) {
       return res.status(400).json({ error: "Email is required" });
     }

     const newCustomer = { id: "usr_592", name, email, active: true };
     res.status(201).json(newCustomer);
   });

   app.listen(3000, () => console.log("API listening on port 3000"));

Spring Boot (Java)
~~~~~~~~~~~~~~~~~~

Spring Boot is the enterprise Java standard offering automated dependency injection,
robust data persistence, and production-grade operational monitoring:

.. code-block:: java

   package com.example.demo.controller;

   import org.springframework.http.HttpStatus;
   import org.springframework.http.ResponseEntity;
   import org.springframework.web.bind.annotation.*;
   import jakarta.validation.Valid;

   @RestController
   @RequestMapping("/v1/customers")
   public class CustomerController {

       @PostMapping
       public ResponseEntity<CustomerResponse> createCustomer(@Valid @RequestBody CustomerRequest request) {
           CustomerResponse response = new CustomerResponse("usr_849", request.getName(), request.getEmail());
           return new ResponseEntity<>(response, HttpStatus.CREATED);
       }
   }

---

Related Topics
--------------

- :doc:`REST API Design Patterns <rest_api_design_patterns>` — Naming, versioning, pagination, filtering, sparse fieldsets, RFC 9457 Problem Details, idempotency, and deprecation.
- :doc:`API Performance, Large Payloads, and Asynchronous Operations <api_performance_and_async_workflows>` — Tail latency (p99), N+1 elimination, pre-signed/multipart uploads, ``202 Accepted`` job workflows, and slow endpoint triage.
- :doc:`Production API Design Case Studies <api_design_case_studies>` — End-to-end designs for an e-commerce orders API, idempotent payments API, and scalable webhook delivery system.
- :doc:`API Architecture Reference: Fundamentals and HTTP Semantics <api_architecture>` — Concise structural reference.
- :doc:`API Testing and Automation <../software_testing/api_testing/index>` — Canonical guide for test design, collections, and tools.
- :doc:`Authentication and Credential Management <../authentication/index>` — API keys vs. OAuth 2.0 vs. JWT, OAuth grant selection, and service-to-service auth.
- :doc:`Third-party API integrations <third_party_api_examples>` — Maps, payments, weather, communications, and other provider APIs.
- :ref:`api-data-ingestion` and :ref:`ai-api-integration` — Practical workflows for API consumers.
- :doc:`Backend Security Threats and Defense <web_security_threats>` — OWASP API Security Top 10, CORS, BOLA, SSRF, SQL injection, and mass assignment mitigations.
- :doc:`HTTP Protocol Semantics <../networking/http>` — HTTP/1.1 vs. HTTP/2 vs. HTTP/3, HTTP caching (``Cache-Control``, ``ETag``), verbs, and status codes.
- :doc:`Rate Limiting Architecture <../system_analysis_and_design/rate_limiting>` and :doc:`Architecture Patterns <../system_analysis_and_design/architecture_patterns>` — Rate-limiting algorithms, BFF pattern, circuit breakers, bulkheads, and overload shedding.
- :doc:`FastAPI Guide <fastapi/index>` — Asynchronous API implementation in Python.
- :doc:`Django REST Framework Guide <django/index>` — Batteries-included API development.
- :doc:`Spring Boot Architecture <spring_boot/index>` — Enterprise JVM backend development.
