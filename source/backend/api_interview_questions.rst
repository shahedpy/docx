API Interview Questions: Fundamentals and HTTP Semantics
========================================================

This review set turns the visible API questions into concise interview
answers. It covers API basics, REST constraints, and common HTTP semantics.
For deeper explanations, follow the links to the canonical API and HTTP guides.

API Fundamentals
----------------

What Is an API?
~~~~~~~~~~~~~~~

An **Application Programming Interface (API)** is a defined interface that
lets software components request capabilities or exchange data. Its contract
describes available operations and the inputs, outputs, errors, and access
rules callers should expect. An API can be a library interface or a network
service; it does not have to use HTTP.

See :ref:`api-what-is-an-api` for the API overview.

How Is an API Different from a Web Service?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An **API** is the broader concept: an interface and contract between software
components. A **web service** exposes an API over a network using web
protocols. A library function is an API, but it is not a web service. A web
service can use REST, SOAP, or another interface style.

How Does an HTTP API Work?
~~~~~~~~~~~~~~~~~~~~~~~~~~

A client sends an HTTP request to a server implementation. The server parses
the method, target URI, headers, and optional body; applies authentication,
authorization, and validation; runs application logic; and may call a database,
cache, or another service. It returns a status code, headers, and an optional
response body. The API is the contract for this exchange, not necessarily a
separate server component or a direct database connection.

.. figure:: assets/api-topic-map.svg
   :alt: A client sends a method, URL, headers, and optional body to an API. The API validates input, runs application logic, and may call a data store or service before returning a status and response.
   :align: center
   :width: 100%
   :class: topic-infographic

   A network API defines the request and response exchanged across the application boundary.

See :ref:`api-how-rest-works` for the request lifecycle.

What Are the Main Parts of an HTTP API Exchange?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Method**: The request semantics, such as ``GET`` or ``PATCH``.
- **Target URI**: The resource address, including its path and any query
  parameters.
- **Headers**: Metadata such as authentication credentials and media types.
- **Request content**: Optional input data, commonly JSON for web APIs.
- **Response**: A status code, headers, and optional content.

The method and target URI together identify the operation. Authentication is
common, but the credential mechanism depends on the API contract.

See :ref:`essential-api-terms` for the illustrated API vocabulary.

What Are Common API Types?
~~~~~~~~~~~~~~~~~~~~~~~~~~

APIs can be grouped by who may use them or by how they combine operations:

- **Public or open API**: Intended for use by external developers. It may
  still require credentials, approval, or rate limits.
- **Partner API**: Shared with selected external organizations.
- **Internal API**: Intended for systems or teams within an organization.
- **Composite API**: Combines multiple service or data operations behind one
  client-facing request.

These labels are not all mutually exclusive: the first three describe access
scope, while *composite* describes how an API combines work.

For the broader catalog, see :ref:`api-terms-every-developer-should-know`.

REST Concepts
-------------

What Is a REST API?
~~~~~~~~~~~~~~~~~~~

**Representational State Transfer (REST)** is an architectural style for
distributed hypermedia systems. A REST API follows REST's architectural
constraints. HTTP is commonly used to implement REST-style APIs, but sending
JSON over HTTP alone does not make an API RESTful.

See :ref:`api-term-rest` for the canonical REST explanation.

What Constraints Define REST?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

REST has five required constraints and one optional constraint:

1. **Client-server**: Separate client concerns from server data and business
   logic.
2. **Stateless**: Each request carries the context needed to process it. This
   does not prevent the server from storing application data.
3. **Cache**: Responses indicate whether they can be reused by a cache.
4. **Uniform interface**: Use a consistent interface built around:

   - identifying resources;
   - manipulating resources through representations;
   - self-descriptive messages; and
   - hypermedia as the engine of application state (HATEOAS).

5. **Layered system**: Components may communicate through intermediaries and
   need not know whether they are connected directly to the origin server.
6. **Code-on-demand (optional)**: A server may extend client behavior by
   transferring executable code.

The four uniform-interface items are parts of one constraint, not four
additional top-level constraints. See Roy Fielding's
`REST dissertation <https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm>`__.

How Do REST and SOAP Differ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: REST and SOAP describe different things
   :header-rows: 1
   :widths: 22 39 39

   * - Aspect
     - REST
     - SOAP
   * - Kind
     - Architectural style with a set of constraints
     - Standardized messaging framework and protocol
   * - Message format
     - Uses representations; JSON is common but not required
     - SOAP 1.2 messages use an XML serialization
   * - Transport
     - HTTP is common for Web APIs
     - Uses protocol bindings; HTTP is one option
   * - Interface description
     - No single description format is required by REST
     - WSDL is commonly used with SOAP services

REST and SOAP are not direct alternatives at the same level: REST describes
an architectural style, while SOAP specifies message and processing rules.
The name **SOAP** is no longer treated as an acronym in the SOAP 1.2
specification. See the
`W3C SOAP 1.2 specification <https://www.w3.org/TR/soap12/>`__.

HTTP and Resource Semantics
---------------------------

What Is an API Endpoint?
~~~~~~~~~~~~~~~~~~~~~~~~

An **endpoint** is a URI at which an API exposes a resource or operation. In
an HTTP API, the method and target URI describe the core operation; parameters,
headers, and request content can further constrain it. For example,
``GET /v1/users/42`` requests a representation of a
user resource; the path alone does not describe every possible operation on
that resource.

See :ref:`api-term-endpoint` for URI structure and parameters.

What Is HTTP?
~~~~~~~~~~~~~

**HTTP** is an application-layer protocol for exchanging requests and
responses between clients and servers. Methods describe request semantics;
status codes report the outcome; and headers describe message metadata and
representations.

See :doc:`HTTP <../networking/http>` for message structure, methods, headers,
and status codes.

How Does HTTPS Differ from HTTP?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**HTTPS is HTTP carried over Transport Layer Security (TLS).** TLS protects
the connection against eavesdropping and tampering and lets the client
authenticate the server. HTTPS does not replace application authentication
or authorization. The conventional default ports are 80 for HTTP and 443 for
HTTPS, but deployments can configure other ports. Use HTTPS for production
web API traffic, including traffic on internal networks.

See :doc:`HTTP vs HTTPS <../networking/http>` and
`RFC 8446, TLS 1.3 <https://www.rfc-editor.org/rfc/rfc8446.html>`__.

What Are the Main HTTP Methods?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Common HTTP API methods
   :header-rows: 1
   :widths: 18 82

   * - Method
     - Common meaning
   * - ``GET``
     - Retrieve a representation.
   * - ``HEAD``
     - Retrieve response metadata without response content.
   * - ``POST``
     - Ask the target resource to process the submitted content.
   * - ``PUT``
     - Create or replace the state of the known target resource.
   * - ``PATCH``
     - Apply a patch document to the target resource.
   * - ``DELETE``
     - Request removal of the target resource's association.
   * - ``OPTIONS``
     - Ask which communication options are available.

These are common API methods, not the complete set defined by HTTP. See
`RFC 9110, HTTP Semantics <https://www.rfc-editor.org/rfc/rfc9110.html>`__.

What Do Safe and Idempotent Mean?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Safe** means the client does not request a change to the target resource.
**Idempotent** means repeating an identical request has the same intended
effect on server state as making it once. The response can differ between
retries, and the server may record incidental effects such as access logs.

.. figure:: assets/api-method-safety-idempotency.svg
   :alt: A matrix classifies GET, HEAD, OPTIONS, and TRACE as safe and idempotent; PUT and DELETE as state-changing but idempotent; and POST and PATCH as state-changing with no general idempotency guarantee. The safe but non-idempotent cell is empty.
   :align: center
   :width: 100%
   :class: topic-infographic

   Safety describes the requested action; idempotency describes the intended effect of repeating it.

RFC 9110 defines ``GET``, ``HEAD``, ``OPTIONS``, and ``TRACE`` as safe, and
defines ``PUT``, ``DELETE``, and safe methods as idempotent. See
:ref:`api-term-http-methods` for the API-focused summary.

How Do GET and POST Differ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~

``GET`` requests a representation and is safe and idempotent. ``POST`` asks
the target resource to process the submitted representation according to that
resource's own semantics; creating a resource is one common use. ``POST`` is
not generally idempotent, although an API can add safeguards that make a
particular operation safe to retry.

For example, ``GET /v1/users?role=admin`` retrieves a filtered collection,
while ``POST /v1/users`` may submit a representation for creating a user.
Putting data in a request body or URI is a common convention, not the
definition of either method.

How Do PUT and PATCH Differ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``PUT`` asks the server to create or replace the state of the known target
resource using the enclosed representation. ``PATCH`` applies a patch
document whose media type defines how the changes are interpreted. ``PUT``
is idempotent by HTTP semantics. ``PATCH`` has no general idempotency
guarantee, although a particular patch can be designed to be idempotent.

.. figure:: assets/api-put-patch-comparison.svg
   :alt: Side-by-side comparison: PUT sends a complete representation and replaces the target state; PATCH sends a patch document with a changed role field while the other user fields remain according to the API's patch format.
   :align: center
   :width: 100%
   :class: topic-infographic

   PUT replaces the target state; PATCH applies changes described by a patch document.

For replacement-style ``PUT``, send the representation required by the API
contract. An omitted field may be reset or defaulted according to that
contract. A patch format such as JSON Merge Patch defines its own rules for
fields that are absent or set to ``null``. See
`RFC 5789, PATCH Method for HTTP <https://www.rfc-editor.org/rfc/rfc5789.html>`__.

When Should an API Use DELETE?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``DELETE`` when the client requests removal of the target resource's
association or current functionality. HTTP does not require the server to
erase the underlying bytes or reclaim storage; a service may retain, archive,
or soft-delete data according to its contract and retention rules. Repeating
the same ``DELETE`` has the same intended effect, but a later response may be
different (for example, ``204 No Content`` followed by ``404 Not Found``).

What Is Idempotency in an API?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Idempotency is a property of the intended server-side effect: making the
same request more than once leaves the target in the same requested state as
making it once. It does not promise identical response bodies or status
codes.

``GET``, ``HEAD``, ``OPTIONS``, ``TRACE``, ``PUT``, and ``DELETE`` are
idempotent under HTTP semantics. ``POST`` and ``PATCH`` are not guaranteed to
be idempotent by their method semantics; an API may define additional
guarantees. For an important non-idempotent write such as creating a payment,
an API can accept an idempotency key and atomically associate it with the
operation result. Clients should retry only when the method semantics or API
contract makes the retry safe.

For implementation patterns, see :doc:`REST API Design Patterns
<rest_api_design_patterns>`.

Related Topics
--------------

- :doc:`API Fundamentals and Integration <api>`
- :doc:`HTTP <../networking/http>`
- :doc:`REST API Design Patterns <rest_api_design_patterns>`
- :doc:`Authentication <../authentication/index>`
- :doc:`Backend Security Vulnerabilities <web_security_threats>`
