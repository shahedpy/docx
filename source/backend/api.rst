===
API
===

.. figure:: assets/api-topic-map.svg
   :alt: API Request and Response showing Client, HTTP request, API logic, Data or service, HTTP response
   :align: center
   :width: 100%
   :class: topic-infographic

   REST uses resource URLs and HTTP methods to express the requested operation.

What Is an API?
---------------

API stands for **Application Programming Interface**. It allows two applications to communicate with each other.

Real-Life Example
-----------------

Think of a restaurant:

- You are the client asking for food.
- The waiter acts like the REST API and carries your request to the kitchen.
- The kitchen is the server that prepares the dish.
- The waiter brings the response back to you.

In this example, the waiter is the bridge between the client and the server.

How it Works
------------
- User makes a request
- API receives the request
- Server processed it
- Database is queried
- Response is sent back

Why APIs Matter
---------------
- Connect applications
- Share data securely
- Save development time
- Power modern apps

Almost every app uses API

Core API Concepts at a Glance
-----------------------------

Use these concepts as a quick checklist when designing or reading an API:

- **Endpoint** - The URL path that identifies a resource or operation.
- **HTTP method** - The action intent, such as ``GET``, ``POST``, ``PUT``,
  ``PATCH``, or ``DELETE``.
- **Request and response** - The request carries method, URL, headers, query
  parameters, and optional body; the response carries a status code, headers,
  and optional body.
- **Status code** - The numeric result category and outcome detail.
- **Authentication** - Proves who the caller is.
- **Authorization** - Decides what the caller can access.
- **Access token** - A credential presented with a request, commonly as a
  bearer token.
- **OAuth 2.0** - Delegated authorization for third-party or identity-provider
  flows.
- **Rate limiting and throttling** - Protect capacity by restricting request
  volume or smoothing bursts.
- **Pagination** - Splits large collections into pages or cursors.
- **Caching** - Reuses safe responses or expensive computed data.
- **Idempotency** - Makes repeated identical writes safe where duplicate
  effects would be harmful.
- **Webhook** - Lets a provider send an event notification to your system.
- **API versioning** - Keeps old clients working while the contract evolves.
- **OpenAPI** - Describes HTTP APIs in a machine-readable format.
- **REST vs GraphQL** - REST exposes resource URLs; GraphQL exposes a typed
  query schema.
- **API gateway** - Central entry point for routing, authentication,
  throttling, logging, or policy enforcement.
- **Microservices** - Smaller independently deployed services that communicate
  over APIs or events.
- **Error handling** - Uses consistent status codes and response bodies so
  clients can recover predictably.

What Is a REST API?
-------------------

REST API stands for Representational State Transfer Application Programming
Interface.

A REST API lets two computer systems talk over the internet using HTTP. It is
used to request, create, update, or delete data on a server in a structured
way.

How REST Works
--------------

REST APIs use HTTP methods to work with resources:

- ``GET`` to retrieve data
- ``POST`` to create new data
- ``PUT`` to replace or update data
- ``PATCH`` to update part of the data
- ``DELETE`` to remove data

They usually exchange data in JSON format and use resource-oriented URLs such
as ``/users`` or ``/users/1``.


Code Example
~~~~~~~~~~~~

Fetching data from a REST API:

.. code-block:: javascript
   :linenos:

   fetch("https://api.example.com/users/1")
     .then(response => response.json())
     .then(data => console.log(data));

This code fetches user data from an API and logs the response to the console.


REST Methods
~~~~~~~~~~~~

- ``GET``: Retrieve data. Example: Get all users → ``/users``
- ``POST``: Create new data. Example: Add a new user → ``/users``
- ``PUT``: Update entire data. Example: Update user → ``/users/1``
- ``PATCH``: Update partial data. Example: Edit email only → ``/users/1``
- ``DELETE``: Delete data. Example: Remove user → ``/users/1``

Additional HTTP methods:

- ``HEAD``: Retrieve response headers without the response body.
- ``OPTIONS``: Discover communication options supported by the server.
- ``CONNECT``: Establish a tunnel, commonly used through proxies.
- ``TRACE``: Echo the received request for diagnostics; usually disabled in production.


Now You Know
~~~~~~~~~~~~

REST APIs are the bridge between frontend and backend.

They help applications talk to servers in a clean, efficient, and scalable
way.


Types of APIs
-------------

Open APIs
~~~~~~~~~

Also called public APIs. These APIs are publicly available and can be accessed
with minimal restrictions.

Partner APIs
~~~~~~~~~~~~

These APIs are shared with specific business partners and usually require
authorization, contracts, or licensing.

Internal APIs
~~~~~~~~~~~~~

Also called private APIs. Organizations build these for internal systems and
teams to improve reuse, integration, and productivity.

Composite APIs
~~~~~~~~~~~~~~

Composite APIs combine multiple service or data calls into a single request to
reduce round trips and improve performance.


Web Service API Styles
----------------------

SOAP
~~~~

Uses XML-based messaging with strict standards and contracts (commonly WSDL).

REST
~~~~

Uses HTTP methods such as GET, POST, PUT, PATCH, and DELETE to work with
resources.

JSON-RPC
~~~~~~~~

A lightweight remote procedure call protocol that uses JSON for request and
response payloads.

XML-RPC
~~~~~~~

A remote procedure call protocol that uses XML for payload formatting and is
typically transported over HTTP.

GraphQL
~~~~~~~

Lets clients request exactly the fields they need through a typed schema and a
single query endpoint.

gRPC
~~~~

Uses Protocol Buffers and HTTP/2 for efficient service-to-service
communication.

WebSocket APIs
~~~~~~~~~~~~~~

Keep a persistent two-way connection open for real-time communication.

Webhooks
~~~~~~~~

Automatically send data from one system to another when an event occurs.
Webhooks are commonly used for payment confirmations, repository events,
delivery updates, and notifications from third-party services.

OpenAPI
~~~~~~~

Describes HTTP APIs in a machine-readable format that can generate
documentation, clients, servers, and tests.


Examples of Popular APIs
------------------------

Common external APIs include payment APIs, map APIs, messaging APIs, AI APIs,
video APIs, weather APIs, and developer-platform APIs.

For a focused reference based on frequently used product integrations, see
:ref:`third-party-api-examples`.


API Testing Tools
-----------------

Postman
~~~~~~~

Postman is one of the most widely used tools for manual and automated API
testing. It supports request collections, environments, scripting, and API
documentation.

Ping API
~~~~~~~~

Ping API is an API testing platform that supports request validation and
automated test scripts.

vREST
~~~~~

vREST is an online API testing and mocking tool for REST/HTTP APIs. It can be
used for automated testing, recording, and specification workflows.

Common testing types:

- Unit testing
- Integration testing
- Contract testing
- Security testing
- Performance testing
- Load testing
- Mocking and stubbing


API Documentation Formats
-------------------------

- OpenAPI / Swagger
- API Blueprint
- RAML
- Postman Collections
- AsyncAPI

.. _read-api-documentation:

How to Read API Documentation
-----------------------------

.. figure:: assets/api-documentation-reading-flow.svg
   :alt: Six-step flow for reading API documentation from operation and authentication through request, response, limits, and pagination or versioning
   :align: center
   :width: 100%
   :class: topic-infographic

   Read the contract in a fixed order before writing integration code.

Start with the API reference rather than guessing from an SDK example. A useful
reference page should tell you what to call, how to authenticate, what to send,
what can come back, and how the service constrains repeated requests.

1. Identify the Operation
~~~~~~~~~~~~~~~~~~~~~~~~~

Record both the HTTP method and the endpoint path. The same path can support
different operations depending on the method.

.. code-block:: text

   GET  /v1/messages       # list messages
   POST /v1/messages       # create a message
   GET  /v1/messages/{id}  # retrieve one message

Next, separate the URL into its documented components:

- The **base URL** identifies the API host, such as
  ``https://api.example.com``.
- A **path parameter** selects a resource and replaces a placeholder such as
  ``{message_id}``.
- A **query parameter** modifies a request, commonly for filtering, sorting,
  pagination, or optional behavior.

For example, in
``https://api.example.com/v1/messages/123?include=author``, ``123`` is a path
parameter and ``include=author`` is a query parameter.

2. Confirm Authentication
~~~~~~~~~~~~~~~~~~~~~~~~~

Find the exact credential type, header name, token prefix, and required scope.
Common mechanisms include API keys and OAuth 2.0 access tokens. ``Bearer`` is
an HTTP authorization scheme used to carry a token; OAuth 2.0 is one way that
such a token may be issued.

Never copy a real credential into source code or documentation. Load secrets
from an environment variable or a managed secret store.

3. Build the Request
~~~~~~~~~~~~~~~~~~~~

Keep request metadata in headers and the operation's input in the body. Match
the documented field names, nesting, required fields, types, and content type.

The Python ``requests`` library sets ``Content-Type: application/json`` when
the ``json`` argument is used, so it does not need to be added manually in this
example:

.. code-block:: python

   import os

   import requests

   response = requests.post(
       "https://api.example.com/v1/messages",
       headers={"Authorization": f"Bearer {os.environ['API_ACCESS_TOKEN']}"},
       json={"message": "Hello"},
       timeout=30,
   )

4. Inspect the Response Contract
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Read all three parts of a documented response:

- The **status code** identifies the outcome category.
- The **headers** carry metadata such as content type, request identifiers,
  caching instructions, and sometimes rate-limit information.
- The **body** contains the documented representation or error details.

Treat every ``2xx`` response as a possible successful outcome rather than
assuming that success always means ``200``. Before parsing JSON, confirm that a
body is expected and that its content type is JSON. A ``204 No Content``
response, for example, has no response body.

.. code-block:: python

   content_type = response.headers.get("Content-Type", "")

   if 200 <= response.status_code < 300:
       data = response.json() if "application/json" in content_type else None
   else:
       request_id = response.headers.get("X-Request-ID", "not provided")
       raise RuntimeError(
           f"API request failed with {response.status_code}; request ID: {request_id}"
       )

When troubleshooting, classify the status code first:

- ``4xx`` usually means the request, credentials, permissions, or selected
  resource needs attention.
- ``429 Too Many Requests`` means the caller must slow down.
- ``5xx`` means the provider could not complete an otherwise valid request.

5. Check Limits and Retry Rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Look for quotas, burst limits, request-size limits, timeouts, and retry rules.
Rate-limit header names such as ``X-RateLimit-Remaining`` are conventions, not
universal standards, so follow the provider's reference. When a response
includes ``Retry-After``, use it to decide when to retry.

Retry only transient failures, use exponential backoff with random jitter, cap
the number of attempts, and set a timeout for every request. Do not retry
validation errors or authentication failures without changing the request.

6. Follow Pagination and Versioning
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Collection endpoints rarely return every record in one response. Check the
documented default and maximum page sizes, then follow the advertised next-page
link or cursor until it is absent. Offset pagination is simple, while cursor
pagination is usually more stable when records can be inserted during
iteration.

API versions may appear in the URL path, a query parameter, a custom header, or
a versioned media type. When the provider supports explicit version selection,
pin the intended version and plan for its deprecation policy.

Final Checklist
~~~~~~~~~~~~~~~

Before implementing an endpoint, confirm:

- Method, base URL, path, and parameters
- Authentication scheme, credential location, and scopes
- Required headers and exact request-body schema
- Success and error status codes and response schemas
- Rate limits, timeout guidance, and retry behavior
- Pagination fields and termination condition
- API version and deprecation policy


Key Features of APIs
--------------------

- Provide access to valuable data, services, or business functionality.
- Support product and platform business models.
- Are flexible and can be adopted quickly by developers.
- Can be managed and measured with monitoring and analytics.
- Offer strong developer support through docs, SDKs, and tooling.


API Design Best Practices
-------------------------

Resource-Based Endpoints
~~~~~~~~~~~~~~~~~~~~~~~~

Prefer resources over action-oriented naming.

Bad:

.. code-block:: text
     :linenos:

     GET /getUsers
     POST /createUser
     GET /getUser/{id}
     PUT /updateUser/{id}
     DELETE /deleteUser/{id}

Good:

.. code-block:: text
     :linenos:

     GET /users
     POST /users
     GET /users/{id}
     PUT /users/{id}
     DELETE /users/{id}

Use Proper HTTP Methods
~~~~~~~~~~~~~~~~~~~~~~~

================ =====================================================
Method           Purpose
================ =====================================================
GET              Retrieve data
POST             Create a new resource
PUT              Replace or update an existing resource
PATCH            Partially update an existing resource
DELETE           Remove a resource
================ =====================================================

Use Correct Status Codes
~~~~~~~~~~~~~~~~~~~~~~~~

Do not always return ``200``. Choose a status code that matches the outcome.

========================= ================================================
Status Code               Meaning
========================= ================================================
200 OK                    Request was successful
201 Created               Resource was created successfully
204 No Content            Request was successful, no response body
400 Bad Request           Request is invalid or cannot be processed
401 Unauthorized          Authentication is required
403 Forbidden             Authenticated, but not allowed
404 Not Found             Requested resource does not exist
500 Internal Server Error Unexpected server-side failure
========================= ================================================

Consistent Naming and URL Structure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use predictable naming for endpoints, parameters, and payloads.

Good:

.. code-block:: text
     :linenos:

     /users
     /users/{id}
     /users/{id}/posts
     /users/{id}/comments

Bad:

.. code-block:: text
     :linenos:

     /getUserData
     /createNewUser
     /updateUserInfo
     /deleteUserAccount
     /fetchCommentsForPost

URL hierarchy should reflect resource relationships.

Filtering and Sorting
~~~~~~~~~~~~~~~~~~~~~

Use query parameters for filtering and sorting collection endpoints.

.. code-block:: text
     :linenos:

     GET /cars?color=red
     GET /cars?sort=-manufacturer,+model

The first example filters cars by color. The second sorts by manufacturer in
descending order and model in ascending order.

Versioning Strategy
~~~~~~~~~~~~~~~~~~~

Version APIs from the beginning.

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
       - ``Accept: application/vnd.company.v1+json``
       - Clean URLs
       - Harder to test manually
     * - Content-Negotiation Versioning
       - ``Content-Type: application/vnd.company.v2+json``
       - Flexible for enterprise systems
       - More complex to implement

Common example:

.. code-block:: text
     :linenos:

     /api/v1/products
     /api/v2/products

Pagination
~~~~~~~~~~

Avoid returning very large result sets in one response.

Offset-based pagination:

.. code-block:: text
     :linenos:

     GET /products?page=1&limit=20

Cursor-based pagination (preferred for large datasets):

.. code-block:: text
     :linenos:

     GET /products?cursor=abc123&limit=20

Standard Response Format
~~~~~~~~~~~~~~~~~~~~~~~~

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

Authentication and Security
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Minimum baseline:

- Use HTTPS to protect data in transit.
- Support appropriate authentication schemes such as API keys, Basic
  Authentication, Bearer tokens, OAuth 2.0, OpenID Connect, or HMAC signatures.
- Use JWT for stateless authentication where appropriate.
- Use OAuth 2.0 for third-party integrations.
- Apply rate limiting to prevent abuse.
- Apply throttling for burst control and quota management.
- Use access control with roles and permissions.
- Restrict high-risk APIs with allowlists when appropriate.
- Protect browser-facing state-changing endpoints from CSRF.
- Validate and sanitize input to reduce injection and parsing risks.

JWT
^^^

JSON Web Token is an open standard for sharing security claims between a client
and a server. A JWT contains encoded JSON claims and is often used for stateless
authentication.


API Caching
~~~~~~~~~~~

Caching reduces database pressure and improves response times for hot paths.

- Use the cache-aside pattern with Redis or an equivalent cache store.
- Keep short TTLs for user-specific or frequently changing data.
- Use longer TTLs for stable reference data and configuration.
- Invalidate or refresh cache entries when source data changes.


Rate Limiting and Retry Logic
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Rate limiting protects your service, while retry logic protects callers.

- Use token bucket or sliding window limits for API traffic.
- Return ``429 Too Many Requests`` with a ``Retry-After`` header when throttling.
- Add exponential backoff with jitter for client retries.
- Use circuit breakers for unstable downstream dependencies.


Streaming and Server-Sent Events
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use streaming when clients need incremental updates instead of polling.

- Use Server-Sent Events (SSE) for one-way server-to-client updates.
- Use reactive streams when the backend emits data over time.
- Keep backpressure in mind so slow clients do not overwhelm the service.
- Prefer streaming for live feeds, AI responses, and dashboard updates.


API State Management
~~~~~~~~~~~~~~~~~~~~

Stateful workflows need protection against duplicates and partial failure.

- Make write operations idempotent where possible.
- Use idempotency keys for payment, order, and webhook endpoints.
- Use the saga pattern for multi-step distributed workflows.
- Store enough state to resume or compensate after a failure.


API Monitoring
~~~~~~~~~~~~~~

If you cannot measure an API, you cannot operate it reliably.

- Track latency, error rate, and request throughput.
- Expose metrics with Micrometer or a similar instrumentation library.
- Scrape metrics into Prometheus and visualize them in Grafana.
- Add distributed tracing with OpenTelemetry and Jaeger when requests cross services.


API Tools and Frameworks
------------------------

- Postman
- Insomnia
- Swagger / OpenAPI
- Apigee
- AWS API Gateway
- Express.js
- RAML
