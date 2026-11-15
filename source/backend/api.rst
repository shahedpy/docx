API Fundamentals and Integration
================================

.. figure:: assets/api-topic-map.svg
   :alt: A client sends a method, URL, headers, and optional body to an API. The API validates
         input, executes logic, and accesses a database or service when needed. A status and
         structured response return to the client.
   :align: center
   :width: 100%
   :class: topic-infographic

   An API exposes operations and returns a defined result.

.. _api-what-is-an-api:

.. _what-is-an-api:

Application Programming Interfaces
----------------------------------

API stands for **Application Programming Interface**. It allows two applications to communicate with each other.

Real-Life Example
-----------------

Think of a restaurant:

- You are the client asking for food.
- The waiter acts like the REST API and carries your request to the kitchen.
- The kitchen is the server that prepares the dish.
- The waiter brings the response back to you.

In this example, the waiter is the bridge between the client and the server.

.. legacy-anchor:: how-it-works

Request Processing Workflow
---------------------------
- User makes a request
- API receives the request
- Server processes it
- Database is queried
- Response is sent back

.. legacy-anchor:: why-apis-matter

API Benefits
------------
- Connect applications
- Share data securely
- Save development time
- Power modern apps

Many applications expose or consume APIs.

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

.. _what-is-a-rest-api:

REST APIs
---------

REST API stands for Representational State Transfer Application Programming
Interface.

A REST-style API commonly uses HTTP to let systems exchange representations
of resources. Clients use the interface to retrieve, create, update, or remove
resources according to the API's contract.

.. _api-how-rest-works:

.. legacy-anchor:: how-rest-works

REST Request and Response Lifecycle
-----------------------------------

.. figure:: assets/api-request-verbs-and-status-codes.svg
   :alt: Animated 3-step explanation of REST APIs: Step 1 shows the client-server request and response cycle exchanging data. Step 2 outlines HTTP verbs (GET, POST, PUT, DELETE) and their operational intent. Step 3 demonstrates HTTP response status codes (200 OK, 404 Not Found, 500 Server Error) communicating operation outcomes.
   :align: center
   :width: 100%
   :class: topic-infographic

   The three core pillars of APIs: request-response messaging, semantic HTTP verbs, and outcome status codes.

REST APIs use HTTP methods to work with resources:

- ``GET`` to retrieve data (for example, read the listings catalog)
- ``POST`` to create new data (for example, publish a new listing)
- ``PUT`` to replace or update data (for example, change the price of listing #42)
- ``PATCH`` to update part of the data
- ``DELETE`` to remove data (for example, take down listing #42)

They exchange data over structured HTTP request and response pairs, communicate operational intent using standard verbs, and return numeric status codes (such as ``200 OK``, ``404 Not Found``, or ``500 Internal Server Error``) to indicate whether the action succeeded.

They usually exchange data in JSON format and use resource-oriented URLs such
as ``/listings`` or ``/listings/42``.


Code Example
~~~~~~~~~~~~

Fetching data from a REST API:

.. code-block:: javascript
   :linenos:

   fetch("https://api.example.com/users/1")
     .then(response => {
       if (!response.ok) throw new Error(`HTTP ${response.status}`);
       return response.json();
     })
     .then(data => console.log(data))
     .catch(error => console.error(error));

This code fetches user data from an API and logs the response to the console.


For method semantics and status codes, see :doc:`../networking/http`.

JSON Request and Response Bodies
---------------------------------

JSON (JavaScript Object Notation) is a text format used to exchange structured
data. An API may return JSON in a response body or accept it in a request body.

JSON values are objects, arrays, strings, numbers, booleans, or ``null``.
Objects use quoted names and name-value pairs; arrays hold ordered values.
Nested objects and arrays let an API represent structured records and lists.
A JSON text may contain any one JSON value, including a scalar, though APIs
commonly use an object as the top-level request or response value.

.. code-block:: json

   {
     "name": "Amina",
     "roles": ["editor", "reviewer"],
     "active": true,
     "profile": null
   }

Use double quotes around JSON strings and object member names. The literals
``true``, ``false``, and ``null`` are lowercase. JSON does not allow comments
or trailing commas. A JSON parser checks syntax; the application must still
validate required fields, ranges, permissions, and other business rules.

**JSON vs. XML:**

.. list-table::
   :header-rows: 1
   :widths: 22 39 39

   * - Characteristic
     - JSON
     - XML
   * - Format & Payload Size
     - Lightweight key-value and array notation; smaller wire payloads
     - More verbose due to opening and closing tags
   * - Schema & Data Types
     - Native strings, numbers, booleans, arrays, objects, and ``null``
     - Text nodes by default unless validated with XSD schemas; supports attributes and namespaces
   * - Readability & Tooling
     - Directly maps to objects/dicts in JavaScript, Python, Java, and Go
     - Strict tree syntax useful when document markup or schemas require namespaces
   * - Typical Usage
     - Modern REST APIs, mobile backends, microservices
     - Legacy enterprise systems, SOAP envelopes, configuration manifests

For an HTTP request, ``Content-Type: application/json`` describes a JSON body.
The ``Accept`` request header can state which response formats the client can
handle. In JavaScript, ``JSON.parse`` converts JSON text to a value and
``JSON.stringify`` serializes a value as JSON text. Python's standard
``json.loads`` and ``json.dumps`` perform the corresponding conversions. The
JSON grammar and value types are defined by `RFC 8259
<https://www.rfc-editor.org/rfc/rfc8259.html>`__.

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

An **API** is an interface that lets software interact through an agreed
contract. A **web service** is an API made available over a network using web
protocols. The terms overlap in everyday usage, but not every API is a web
service: a library function is also an API.

An **API gateway** is an HTTP-aware entry point that can route requests and
apply shared policies such as authentication, rate limits, and logging. A
**web server** accepts HTTP connections and serves content or forwards requests;
one product can perform both roles, but the terms describe different
responsibilities. For gateway routing, service meshes, and their operational
trade-offs, see :ref:`API Gateways and Service Meshes
<architecture-api-gateway-and-service-mesh>`.

SOAP
~~~~

Uses XML-based messaging with strict standards and contracts (commonly WSDL).

REST
~~~~

REST is an architectural style for networked systems, not a wire protocol.
HTTP is a common way to implement a REST-style API, and JSON is a common
representation, but REST does not require JSON. A REST design uses a uniform
interface around resources, keeps each request understandable without
server-side client session state, and allows responses to declare whether they
can be cached. Layered intermediaries such as proxies can sit between client
and server. These constraints support independent clients and intermediaries;
they do not guarantee that every API labeled ``REST`` follows them.

The REST constraints are commonly summarized as client-server separation,
stateless requests, cacheable responses, a uniform interface, and a layered
system. Code-on-demand is an optional constraint. Statelessness means each
request carries the context needed to process it; it does not forbid the
server from storing application data such as user records.

SOAP is a protocol with a defined XML message envelope and related standards.
SOAP services commonly publish an interface contract using WSDL. REST and
SOAP therefore differ in kind: REST describes architectural constraints,
while SOAP defines message and processing rules.

JSON-RPC
~~~~~~~~

A lightweight remote procedure call protocol that uses JSON for request and
response payloads.

XML-RPC
~~~~~~~

A remote procedure call protocol that uses XML for payload formatting and is
typically transported over HTTP.

.. _api-graphql:

GraphQL
~~~~~~~

Lets clients request exactly the fields they need through a typed schema and a
single query endpoint.

gRPC
~~~~

Uses Protocol Buffers and HTTP/2 for efficient service-to-service
communication.

.. _api-websocket:

WebSocket APIs
~~~~~~~~~~~~~~

Keep a persistent two-way connection open for real-time communication.

.. _api-webhooks:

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

For a practical workflow covering request construction, response assertions
and API test cases, see :doc:`../software_testing/api_testing`.


API Documentation Formats
-------------------------

- OpenAPI / Swagger
- API Blueprint
- RAML
- Postman Collections
- AsyncAPI

.. _read-api-documentation:

.. legacy-anchor:: how-to-read-api-documentation

API Documentation Structure and Usage
-------------------------------------

.. figure:: assets/api-documentation-reading-flow.svg
   :alt: A documentation page anchors six checks: operation and authentication, request
         construction, response contract, rate and retry rules, and pagination and versioning.
         Request and response examples connect those checks to the actual API exchange.
   :align: center
   :width: 100%
   :class: topic-infographic

   Turn the operation contract into a verified client call.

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
       media_type = content_type.partition(";")[0].strip().lower()
       has_json = media_type == "application/json" or media_type.endswith("+json")
       data = response.json() if response.content and has_json else None
   else:
       request_id = response.headers.get("X-Request-ID", "not provided")
       raise RuntimeError(
           f"API request failed with {response.status_code}; request ID: {request_id}"
       )

When troubleshooting, classify the status code first:

- ``4xx`` usually means the request, credentials, permissions, or selected
  resource needs attention.
- ``429 Too Many Requests`` means the caller must slow down.
- ``5xx`` means the server or an upstream dependency failed; it does not
  prove the request itself was valid.

5. Check Limits and Retry Rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Look for quotas, burst limits, request-size limits, timeouts, and retry rules.
Rate-limit header names such as ``X-RateLimit-Remaining`` are conventions, not
universal standards, so follow the provider's reference. When a response
includes ``Retry-After``, use it to decide when to retry.

Retry only operations that are safe to repeat (or protected by idempotency),
and only for transient failures. Use exponential backoff with random jitter, cap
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

See :doc:`rest_api_design_patterns` for resource naming, methods, status codes,
versioning, pagination, response formats, security, and operational patterns.

API Tools and Frameworks
------------------------

- Postman
- Insomnia
- Swagger / OpenAPI
- Apigee
- AWS API Gateway
- Express.js
- RAML
