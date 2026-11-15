Developer Vocabulary and Core Concepts
=======================================

.. figure:: assets/developer-vocabulary-core-concepts.svg
   :alt: Developer vocabulary domains and system lifecycle diagram showing Web and API Architecture, Application Layers and Systems, Version Control and Build, and Runtime Operations and Security.
   :align: center
   :width: 100%
   :class: topic-infographic

   Architectural domains and system lifecycle connecting developer vocabulary across the software engineering process.

.. _developer-vocabulary:

Overview
--------

Software engineering teams rely on a shared lexicon to communicate clearly
during architectural reviews, sprint planning, pull request discussions, and
incident responses. While new developers often encounter these terms in isolated
definitions or informal jargon, professional systems connect them across four
core engineering domains:

1. **Web and API Architecture**: How clients, network endpoints, and services
   exchange formatted messages and cache expensive queries.
2. **Application Layers and Systems**: How data stores, computational workers,
   presentation layers, and cloud infrastructure partition responsibilities.
3. **Version Control, Build, and Quality**: How source code is versioned, tested,
   bundled, and guarded against regressions.
4. **Runtime, Operations, and Security**: How running systems are configured,
   provisioned, deployed, and secured against unauthorized access.

This guide provides precise, production-grade definitions, concrete technical
examples, and cross-references to the canonical implementation guides in this
documentation.

.. list-table:: Foundational Developer Vocabulary Quick-Reference
   :header-rows: 1
   :widths: 18 24 34 24
   :class: wrapped-table

   * - Term
     - Domain
     - Core Concept & Architectural Role
     - Syntax / Tool Example
   * - :ref:`API <vocab-term-api>`
     - Web & API Architecture
     - Formal communication contract decoupling consumers from service implementation details.
     - REST, GraphQL, gRPC, SDKs
   * - :ref:`Endpoint <vocab-term-endpoint>`
     - Web & API Architecture
     - Specific network URI and HTTP method combination exposing an accessible resource.
     - ``POST /api/v1/orders``
   * - :ref:`HTTP Methods <vocab-term-http-methods>`
     - Web & API Architecture
     - Standardized verbs defining operational action intent on targeted resources.
     - ``GET``, ``POST``, ``PUT``, ``DELETE``
   * - :ref:`Headers <vocab-term-headers>`
     - Web & API Architecture
     - Key-value metadata controlling authentication, content negotiation, caching, and limits.
     - ``Authorization``, ``Content-Type``
   * - :ref:`REST <vocab-term-rest>`
     - Web & API Architecture
     - Architectural style governing stateless, decoupled, resource-oriented web communication.
     - Uniform Interface, Stateless
   * - :ref:`JSON <vocab-term-json>`
     - Web & API Architecture
     - Lightweight text format used to serialize and exchange structured data between APIs.
     - ``{"status": "ok", "code": 200}``
   * - :ref:`Payload <vocab-term-payload>`
     - Web & API Architecture
     - Actual structured data transmitted in the request or response body, separate from headers.
     - ``{"user_id": 42, "role": "admin"}``
   * - :ref:`Middleware <vocab-term-middleware>`
     - Web & API Architecture
     - Pipeline functions intercepting and transforming requests between ingress and handlers.
     - Auth, CORS, Rate Limiters
   * - :ref:`Cache <vocab-term-cache>`
     - Web & API Architecture
     - High-speed, in-memory data store reducing primary database load and round-trip latency.
     - Redis, Memcached, CDNs
   * - :ref:`Frontend <vocab-term-frontend>`
     - Application Layers & Systems
     - Client presentation and UI reactivity executing directly in the user browser or mobile app.
     - React, Vue, HTML5, TypeScript
   * - :ref:`Backend <vocab-term-backend>`
     - Application Layers & Systems
     - Server logic enforcing business rules, data persistence, transactions, and background tasks.
     - FastAPI, Django, Go, Node.js
   * - :ref:`Database <vocab-term-database>`
     - Application Layers & Systems
     - Dedicated storage engine providing persistent, indexed, transactional record management.
     - PostgreSQL, MySQL, Redis, MongoDB
   * - :ref:`Server <vocab-term-server>`
     - Application Layers & Systems
     - Physical machine, VM, or long-running software daemon listening on network interfaces.
     - Nginx, Caddy, Gunicorn, Linux VM
   * - :ref:`Cloud <vocab-term-cloud>`
     - Application Layers & Systems
     - On-demand, utility-billed delivery of remote compute, storage, networking, and services.
     - AWS, GCP, Azure, Hetzner
   * - :ref:`Branch <vocab-term-branch>`
     - Version Control & Build
     - Lightweight, movable pointer to a revision commit enabling isolated development.
     - ``git checkout -b feature/auth``
   * - :ref:`Merge <vocab-term-merge>`
     - Version Control & Build
     - Reconciling and integrating commit history from a divergent branch into a target trunk.
     - ``git merge feature/auth``
   * - :ref:`Bug <vocab-term-bug>`
     - Version Control & Build
     - Unintentional defect or logic flaw yielding unexpected crashes, faults, or erroneous output.
     - Fixed via tests, linters & debugger
   * - :ref:`Dependency <vocab-term-dependency>`
     - Version Control & Build
     - External third-party package or library required for the software to compile or execute.
     - ``package.json``, ``pyproject.toml``
   * - :ref:`Build <vocab-term-build>`
     - Version Control & Build
     - Automated transformation of raw source code into deployable, optimized runtime artifacts.
     - Docker image, compiled binary, bundle
   * - :ref:`Runtime <vocab-term-runtime>`
     - Runtime, Operations & Security
     - Underlying engine managing execution, memory allocation, and system resources while running.
     - V8 engine, CPython, JVM, Go runtime
   * - :ref:`Environment <vocab-term-environment>`
     - Runtime, Operations & Security
     - Isolated configuration tier (Dev, Staging, Prod) defining secrets, URLs, and data scopes.
     - ``ENV=production``, ``DATABASE_URL``
   * - :ref:`Deployment <vocab-term-deployment>`
     - Runtime, Operations & Security
     - Transferring and activating verified software builds across host server or cloud instances.
     - Rolling release, Blue-Green, Canary
   * - :ref:`Authentication (AuthN) <vocab-term-authentication>`
     - Runtime, Operations & Security
     - Cryptographic verification proving the declared identity of a user, service, or machine.
     - OAuth 2.0, Passwords/Argon2, MFA
   * - :ref:`Authorization (AuthZ) <vocab-term-authorization>`
     - Runtime, Operations & Security
     - Access-control validation determining what permissions an authenticated identity holds.
     - RBAC, OAuth Scopes, ABAC policies

Web and API Architecture
------------------------

Modern distributed systems communicate across computer networks using structured
contracts, standardized protocols, and layered processing pipelines.

.. _vocab-term-api:

API (Application Programming Interface)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An **API** is a formal contract and interface that allows two software components
to communicate without exposing internal implementation details, data schemas,
or execution logic.

- **Purpose**: Decouples consumers from providers, enabling independent updates
  and modular architecture.
- **Common Standards**: REST (HTTP/JSON), GraphQL, gRPC (HTTP/2 with Protocol
  Buffers), and WebSockets.
- **Example**: A payment gateway exposing a structured POST method allowing
  e-commerce platforms to process transactions without accessing banking databases
  directly.

For end-to-end API design and structuring, see :doc:`Backend Development
<../backend/index>`.

.. _vocab-term-endpoint:

Endpoint
~~~~~~~~

An **Endpoint** is a specific network location—typically represented by a URL or
URI combined with an HTTP method—where an API resource or service function can
be accessed by client requests.

- **Structure**: ``[Protocol]://[Host]:[Port]/[Resource-Path]``

Common endpoint patterns include:

- ``GET /api/v1/users`` (Retrieves list of users)
- ``POST /api/v1/orders`` (Creates a new order resource)
- ``DELETE /api/v1/sessions/current`` (Terminates the current user session)

For network routing and server packet traversal, see :doc:`Networking
Fundamentals <../networking/index>`. For complete URL anatomy, see
:ref:`Endpoint: Resource Addressing and Structure <api-term-endpoint>`.

.. _vocab-term-http-methods:

HTTP Methods
~~~~~~~~~~~~

**HTTP Methods** (or verbs) define the operational action intent to execute on an
API resource, establishing whether an operation is safe (read-only) or
idempotent (repeatable without cumulative side-effects).

- **Standard Verbs**: ``GET`` (retrieve), ``POST`` (create), ``PUT`` (replace),
  ``PATCH`` (modify), ``DELETE`` (remove).
- **Semantics**: Methods decouple actions from endpoint paths, keeping URIs
  predictable and noun-based.

For the safety and idempotency matrix, see :ref:`HTTP Methods: Semantic Action
Verbs <api-term-http-methods>`.

.. _vocab-term-headers:

Headers
~~~~~~~

**Headers** are key-value metadata fields transmitted alongside HTTP requests and
responses, conveying authentication credentials, media types, caching policies,
and rate limits without cluttering message bodies.

- **Request Headers**: ``Authorization`` (bearer tokens), ``Accept`` (desired format),
  ``Content-Type`` (body MIME type).
- **Response Headers**: ``Cache-Control`` (expiration), ``ETag`` (cache validation),
  ``X-RateLimit-Remaining`` (quota).

For header categories and envelope design, see :ref:`Headers: Protocol and
Context Metadata <api-term-headers>`.

.. _vocab-term-rest:

REST (Representational State Transfer)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**REST** is an architectural style for distributed networked systems that models
entities as resources manipulated through standardized representations and
stateless request-response cycles.

- **Core Constraints**: Client-server separation, stateless interactions,
  cacheable representations, uniform interfaces, and layered infrastructure.
- **Benefits**: Scalability, independent client/server deployments, and protocol
  predictability.

For complete architectural constraints and guarantees, see :ref:`REST:
Architectural Style and Constraints <api-term-rest>`.

.. _vocab-term-json:

JSON (JavaScript Object Notation)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**JSON** is a lightweight, human-readable, language-independent text serialization
format used to exchange structured key-value maps and arrays across APIs and
microservices.

- **Types**: Object, array, string, number, boolean, null (`RFC 8259
  <https://www.rfc-editor.org/rfc/rfc8259.html>`__).
- **Lifecycle**: Serialized from memory objects via ``JSON.stringify``/``json.dumps``
  and parsed back into native structures upon receipt.

For data typing, schemas, and serialization lifecycles, see :ref:`JSON: Data
Serialization and Payloads <api-term-json>`.

.. _vocab-term-payload:

Payload
~~~~~~~

The **Payload** refers to the actual data transmitted within the body of a network
request or response message, distinct from transport headers, query parameters,
or protocol metadata.

- **Request Payload**: Data submitted by the client (such as JSON data inside a
  ``POST`` or ``PUT`` body).
- **Response Payload**: The dataset returned by the server upon completing the
  request.
- **Example Payload**:

.. code-block:: json

   {
     "account_id": "usr_94821",
     "transaction_type": "settlement",
     "amount": 250.75,
     "currency": "USD"
   }

.. _vocab-term-middleware:

Middleware
~~~~~~~~~~

**Middleware** is software code or functions executed sequentially between the
arrival of an incoming client request and the generation of the final handler
response in a backend application.

- **Common Functions**: Authentication validation, request logging, Cross-Origin
  Resource Sharing (CORS) enforcement, response compression, and rate limiting.
- **Pipeline Execution**: Request passes through Middleware A → Middleware B →
  Handler → Middleware B → Middleware A → Response.
- **Example**: A rate-limiting middleware that inspects client IP addresses, checks
  a memory store, and rejects requests exceeding 100 queries per minute with HTTP
  ``429 Too Many Requests``.

.. _vocab-term-cache:

Cache
~~~~~

A **Cache** is a high-speed, temporary storage layer—often residing in fast memory
like RAM—that stores copies of frequently accessed or computationally expensive
data so subsequent requests can be served with minimal latency.

- **Purpose**: Alleviates query load on primary databases and reduces round-trip
  response times from hundreds of milliseconds to microseconds.
- **Common Technologies**: Redis, Memcached, HTTP browser caches, and Content
  Delivery Networks (CDNs).
- **Strategy**: Cache-aside (lazy loading), write-through, or time-to-live (TTL)
  eviction policies.

For distributed caching design and trade-offs, see :doc:`System Analysis and
Design <../system_analysis_and_design/index>`.

Application Layers and Systems
------------------------------

Enterprise software systems partition tasks across distinct architectural
layers, separating user interactions, computational logic, persistent storage,
and host hardware.

.. _vocab-term-frontend:

Frontend
~~~~~~~~

The **Frontend** (client-side) encompasses the presentation layer, visual layout,
and user interaction mechanisms executed directly within the user's browser,
mobile app, or desktop client.

- **Core Technologies**: HTML5 (semantic structure), CSS3 (typography and visual
  styling), JavaScript/TypeScript (client reactivity), and frameworks such as
  React, Vue, or Angular.
- **Responsibilities**: Form validation, rendering UI components, state
  management, and submitting API network requests.

For frontend architecture and responsive styling, see :doc:`Frontend Development
<../frontend/index>`.

.. _vocab-term-backend:

Backend
~~~~~~~

The **Backend** (server-side) comprises the background logic, services, workers,
and persistence mechanisms responsible for processing data, enforcing security,
orchestrating workflows, and calculating business operations.

- **Core Technologies**: Python (FastAPI, Django), Go, Node.js, Java, PostgreSQL,
  and message queues.
- **Responsibilities**: User authentication, transactional consistency, credit
  processing, data integrity, background jobs, and API routing.

For backend architecture and framework guides, see :doc:`Backend Development
<../backend/index>`.

.. _vocab-term-database:

Database
~~~~~~~~

A **Database** is an organized, persistent collection of electronic data stored,
indexed, queried, and managed by a dedicated Database Management System (DBMS).

- **Relational Databases (RDBMS)**: Use structured schemas, tables, primary/foreign
  keys, and SQL (e.g., PostgreSQL, MySQL). Provide ACID (Atomicity, Consistency,
  Isolation, Durability) guarantees.
- **Non-Relational (NoSQL)**: Document stores (MongoDB), key-value stores (Redis),
  or wide-column stores (Cassandra) optimized for flexible schemas or high-velocity
  write throughput.

For relational schema design, indexing, and transactional SQL, see :doc:`SQL
<../sql/index>` and :doc:`PostgreSQL Operations <../postgres/index>`.

.. _vocab-term-server:

Server
~~~~~~

A **Server** refers either to a physical computing machine or a long-running
software daemon listening on network interfaces and ports to serve requests
from clients.

- **Web Servers**: Reverse proxies and HTTP servers (e.g., Nginx, Apache, Caddy)
  terminating SSL/TLS, routing static assets, and proxying requests.
- **Application Servers**: Runtimes hosting backend code (e.g., Gunicorn, Uvicorn).
- **Physical vs Virtual**: Dedicated bare-metal hardware, Virtual Machines (VMs),
  or lightweight containerized instances (Docker).

For web server configuration and reverse proxy setups, see :doc:`DevOps and
Infrastructure <../devops/index>`.

.. _vocab-term-cloud:

Cloud
~~~~~

The **Cloud** represents on-demand delivery of computing resources, storage,
databases, networking, and analytics accessed over the internet with pay-as-you-go
pricing.

Cloud delivery models include:

- **IaaS (Infrastructure as a Service)**: Raw virtual machines, storage, and
  networks (e.g., AWS EC2, GCP Compute Engine).
- **PaaS (Platform as a Service)**: Managed runtime platforms where developers
  deploy application code without managing VMs (e.g., Heroku, Google App Engine).
- **SaaS (Software as a Service)**: Finished web applications delivered directly
  to end users (e.g., GitHub, Slack).

Version Control, Build, and Quality
-----------------------------------

Software engineering is a collaborative, iterative practice. Version control
systems maintain lineage and history, while automated build processes package
code safely for production.

.. _vocab-term-branch:

Branch
~~~~~~

In Git, a **Branch** is a lightweight, moveable pointer to a specific commit in
the repository's directed acyclic graph (DAG) of revisions.

- **Purpose**: Allows engineers to isolate feature development, experiments, or
  bug fixes without destabilizing the shared trunk or production branch
  (``main`` or ``master``).
- **Common Workflow**: Feature branching (``feature/user-auth``), bugfix
  branching (``fix/payment-rounding``), or release staging branches.

.. _vocab-term-merge:

Merge
~~~~~

A **Merge** is the operational process of integrating changes and commit history
from one branch into another.

- **Fast-Forward Merge**: Moves the current branch pointer forward when no diverging
  commits exist.
- **3-Way Merge**: Creates a new merge commit combining two distinct, divergent lines
  of work.
- **Merge Conflicts**: Occur when changes on both branches alter identical lines of
  code, requiring developer intervention to reconcile differences.

For Git branch management and merge resolution, see :doc:`Git <../git/index>`.

.. _vocab-term-bug:

Bug
~~~

A **Bug** is an unintentional defect, logic flaw, unexpected state, or syntax
error in software source code or configuration that produces incorrect results,
unexpected behavior, or system crashes.

- **Prevention and Remediation**: Writing deterministic unit and integration
  tests, applying static code analysis and linters, performing peer code reviews,
  and reproducing defects with automated regression suites.

For code defect indicators and clean code practices, see
:doc:`Code Quality Warning Signs <code_quality_warning_signs>`.

.. _vocab-term-dependency:

Dependency
~~~~~~~~~~

A **Dependency** is an external software library, module, package, or framework
authored outside the immediate project that the project imports and relies upon
to execute functionality.

- **Package Managers**: ``pip`` (Python), ``npm`` / ``yarn`` (JavaScript),
  ``cargo`` (Rust), ``go modules`` (Go).
- **Manifest Files**: Explicit configuration files locking dependency versions
  (e.g., ``requirements.txt``, ``package.json``, ``go.mod``).
- **Risk Management**: Dependencies must be scanned continuously for security
  vulnerabilities and breaking semantic version upgrades.

.. _vocab-term-build:

Build
~~~~~

The **Build** is the automated procedure of transforming human-written source
code into deployable artifacts, optimized bundles, or executable binaries.

Build pipeline phases include:

- Compiling typed source code into machine code or bytecode (e.g., Go, Java, C++).
- Transpiling, minifying, and tree-shaking web assets (e.g., TypeScript to JS,
  Vite/Webpack bundling).
- Packaging container images (Docker build) or standalone executables.
- Executing static linters and unit test suites before publishing the artifact.

Runtime, Operations, and Security
---------------------------------

Once built, software must execute within an operating context that isolates
variables, exposes network listeners, and protects against unauthorized access.

.. _vocab-term-runtime:

Runtime
~~~~~~~

The **Runtime** refers to the execution environment, virtual machine, or
interpreting engine that executes software programs and manages system resources
while the application is actively running.

- **Responsibilities**: Dynamic memory allocation, garbage collection, thread
  scheduling, and system call translation.

Standard runtimes include:

- The Python interpreter (CPython) executing ``.py`` bytecode.
- The V8 JavaScript engine powering Node.js and Google Chrome.
- The Java Virtual Machine (JVM) executing ``.class`` bytecode.
- The Go runtime managing goroutine scheduling and channel communication.

.. _vocab-term-environment:

Environment
~~~~~~~~~~~

An **Environment** is a distinct, isolated software and hardware context
configured with specific settings, secrets, and datasets for running applications
at different lifecycle stages.

.. list-table:: Standard Software Environments
   :header-rows: 1
   :widths: 20 40 40

   * - Environment
     - Primary Purpose
     - Typical Characteristics
   * - **Development (Dev)**
     - Local developer laptops or sandboxes.
     - Mock databases, hot reload, verbose debugging logs, unminified assets.
   * - **Staging (UAT)**
     - Pre-production replica for validation.
     - Production-like data and scale, integrated test services, final QA gate.
   * - **Production (Prod)**
     - Live customer-facing system.
     - High availability, encrypted secrets, strict access control, active monitoring.

.. _vocab-term-deployment:

Deployment
~~~~~~~~~~

**Deployment** is the automated or coordinated procedure of transferring,
installing, configuring, and activating a verified software build onto a target
server or cloud platform to make it available to end users.

Common deployment strategies include:

- **Rolling Deployment**: Incrementally replaces instances running the old
  version with the new version, maintaining zero downtime.
- **Blue-Green Deployment**: Deploys the new version (Green) alongside the
  existing production version (Blue), switching router traffic once health
  checks pass.
- **Canary Release**: Routes a small percentage (e.g., 5%) of live traffic to the
  new build to observe error rates before full rollout.

For production release strategies and pipelines, see :doc:`DevOps and
Infrastructure <../devops/index>`.

.. _vocab-term-authentication:

Authentication (AuthN)
~~~~~~~~~~~~~~~~~~~~~~

**Authentication** (**AuthN**) is the cryptographic and identity verification
process of proving **who** a user, service, or machine claims to be.

- **Common Mechanisms**: Passwords with salt/hashing (Argon2, bcrypt), Multi-Factor
  Authentication (MFA), OAuth 2.0 / OpenID Connect (OIDC), SSH keypairs, and
  Client TLS Certificates (mTLS).
- **Core Question**: *"Are you truly the identity associated with this account?"*

.. _vocab-term-authorization:

Authorization (AuthZ)
~~~~~~~~~~~~~~~~~~~~~

**Authorization** (**AuthZ**) is the access-control validation process of verifying
**what permissions** an authenticated identity possesses and what operations they
are allowed to perform.

- **Common Mechanisms**: Role-Based Access Control (RBAC), Attribute-Based Access
  Control (ABAC), and permission scopes.
- **Core Question**: *"Does this authenticated user have permission to delete this
  database record?"*

For token structures, access tokens, refresh tokens, and OAuth flows, see
:doc:`Authentication and Security <../authentication/index>`.

Git and Team Collaboration Terms
--------------------------------

In addition to branches and merges, distributed engineering teams communicate daily
using Git primitives and code hosting workflows:

.. list-table:: Version Control and Collaboration Vocabulary
   :header-rows: 1
   :widths: 18 42 40

   * - Term
     - Definition
     - Practical CLI or Tool Example
   * - **Commit**
     - A permanent, cryptographically hashed snapshot of staged changes with an
       author, timestamp, and message.
     - ``git commit -m "feat(auth): add JWT expiration validation"``
   * - **Push**
     - Uploads local branch commits to a remote repository server.
     - ``git push origin feature/payments``
   * - **Pull**
     - Fetches commits from a remote branch and immediately merges them into the
       current local branch.
     - ``git pull origin main``
   * - **Repository (Repo)**
     - The complete file directory and ``.git`` tracking database containing all
       commits, branches, and tags.
     - ``git init my-app`` or ``git clone <url>``
   * - **Issue**
     - A tracked ticket on platforms like GitHub or GitLab describing a bug,
       feature request, task, or design question.
     - Assigned to team members with labels, milestones, and acceptance criteria.
   * - **Pull Request (PR)**
     - A formal request to review, discuss, and merge code changes from a feature
       branch into a target release branch.
     - Integrates automated CI checks, automated linting, and peer approvals.

For comprehensive Git and GitHub team workflows, see :doc:`Git <../git/index>`
and :doc:`GitHub <../git/github>`.

Core Concept Comparisons
------------------------

Several developer terms are frequently confused because they operate as
interdependent pairs across system architecture:

.. list-table:: Frequently Confused Concept Pairs
   :header-rows: 1
   :widths: 22 39 39

   * - Concept Pair
     - Primary Distinction
     - Scenario Comparison
   * - **AuthN vs. AuthZ**
     - **Authentication** verifies *identity*; **Authorization** verifies
       *privileges*.
     - Logging in with username and password is *AuthN*; granting admin dashboard
       access is *AuthZ*.
   * - **Frontend vs. Backend**
     - **Frontend** executes in the client; **Backend** executes on secure server
       infrastructure.
     - Rendering a button and capturing a click is *Frontend*; writing the order to
       PostgreSQL is *Backend*.
   * - **API vs. Endpoint**
     - An **API** is the complete contract and interface; an **Endpoint** is a single
       URL/method entry point.
     - Stripe API provides billing capabilities; ``POST /v1/charges`` is one
       specific API endpoint.
   * - **Build vs. Runtime**
     - **Build** prepares and compiles the application; **Runtime** is the state
       and engine while executing.
     - Running ``tsc`` or ``docker build`` is *Build*; garbage collection during
       traffic is *Runtime*.
   * - **Branch vs. Merge**
     - **Branch** diverges a parallel path of work; **Merge** reconciles and joins
       divergent paths back.
     - ``git checkout -b feature/search`` creates a *branch*; ``git merge feature/search``
       executes a *merge*.

Related Topics
--------------

- :doc:`Programming Fundamentals <fundamentals>`: Variables, control flow, functions,
  and computational thinking.
- :doc:`Git and Version Control <../git/index>`: Commits, branching strategies, and
  resolving merge conflicts.
- :doc:`Networking Fundamentals <../networking/index>`: DNS, HTTP/HTTPS, TCP/IP, and
  packet lifecycles.
- :doc:`Backend Development <../backend/index>`: RESTful API design, middleware patterns,
  and server architectures.
- :doc:`Authentication and Security <../authentication/index>`: Token flows, password
  hashing, and session security.
- :doc:`DevOps and Infrastructure <../devops/index>`: Automated deployment pipelines,
  containerization, and server administration.
