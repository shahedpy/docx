Architecture Patterns
=====================

Architecture patterns help teams decide how application code is organized, how
services communicate, and how failures are contained.

Start with :doc:`system design fundamentals <system_design>` and the
:doc:`client-to-API boundary <../backend/api>`. These patterns address different
concerns and can be combined; they are not successive maturity levels.

.. list-table:: Choose a pattern by the problem it solves
   :header-rows: 1
   :widths: 28 36 36

   * - Concern
     - Pattern
     - Use when
   * - Deployment boundaries
     - :ref:`Modular Monolith <architecture-modular-monolith>` or
       :ref:`Microservices <architecture-microservices>`
     - Keep one deployment unless independent releases or scaling justify
       distribution.
   * - Client entry point
     - :ref:`API Gateway <architecture-api-gateway-and-service-mesh>`
     - Clients need consistent routes and shared ingress policies.
   * - Asynchronous reactions
     - :ref:`Event-Driven Architecture <event-driven-architecture>`
     - Work can finish later or several consumers react independently.
   * - Data access models
     - :ref:`CQRS <architecture-cqrs>`
     - Read representations and write rules have substantially different needs.
   * - Cross-service workflows
     - :ref:`Sagas <architecture-distributed-transactions-and-sagas>` and
       :ref:`Durable Execution <architecture-durable-execution>`
     - Local transactions must form a recoverable business process.

.. _architecture-monolith:

Monolith
--------

.. figure:: assets/architecture-patterns-topic-map.svg
   :alt: A monolith contains web, domain, and data access modules in one deployable unit.
         Microservices are separate deployable services that communicate over a network and own
         their data. Circuit breakers and idempotency are independent controls applicable to either
         shape.
   :align: center
   :width: 100%
   :class: topic-infographic

   Deployment boundaries determine how components communicate.

A monolith is an application where most features run together as one deployable
unit.

Monoliths are often easier to build, test, and operate at the beginning of a
product. They become painful when boundaries are unclear, deployments are slow,
or unrelated teams block each other.

.. _architecture-modular-monolith:

Modular Monolith
~~~~~~~~~~~~~~~~

A modular monolith keeps one deployable application while separating business
capabilities, such as orders, inventory, and payments, behind explicit module
interfaces. Modules call those interfaces rather than reaching into another
module's internals or writing its tables directly. Enforce the boundaries
through dependency checks, code review, and module-level tests.

A shared database is compatible with this structure; assign table ownership
and make cross-module transaction boundaries deliberate. One deployment does
not imply one server or one database. Multiple instances can run the same
application behind a load balancer.

Use this approach when one release process and in-process calls meet the
requirements. Keep it when it remains effective. Service extraction becomes
useful when a capability needs independent releases, capacity, or isolation
and the team can operate the extra network boundary. Split incrementally,
starting with a clear contract and data owner rather than moving every module
at once. See `Monolith First <https://martinfowler.com/bliki/MonolithFirst.html>`_
for the reasoning and its limitations.

Monoliths and microservices
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Deployment-shape trade-offs
   :header-rows: 1
   :widths: 22 39 39

   * - Aspect
     - Monolith
     - Microservices
   * - Deployment
     - Most application capabilities ship as one unit.
     - Services can be deployed independently when their contracts allow it.
   * - Scaling
     - Scale the application as a whole.
     - Scale services independently when workload or capacity requires it.
   * - Data
     - Modules may share a database and transaction boundary.
     - Services should own data through explicit contracts; cross-service
       workflows need coordination or eventual consistency.
   * - Operational cost
     - Fewer network and deployment boundaries to operate.
     - Requires service discovery, distributed observability, failure
       handling, and deployment coordination.
   * - Often a fit when
     - One team can change and release the system together and independent
       scaling is not needed.
     - Independent ownership, deployment, or scaling justifies the extra
       distributed-system work.

Start with the simplest shape that meets current requirements. A well-separated
monolith can preserve module boundaries while keeping one deployable unit;
extract a service when a concrete ownership, release, or scaling need supports
the added operational cost.

.. _architecture-microservices:

Microservices
-------------

Microservices split an application into independent services. Each service owns
a focused business capability and can often be deployed separately.

Benefits include independent scaling, smaller ownership boundaries, and easier
technology specialization. Costs include network complexity, distributed
debugging, and harder data consistency.

Compared with a monolith, microservices usually mean multiple codebases or
deployable services, each responsible for a focused capability. This can make
it possible to scale or deploy one capability independently, but it also adds
service discovery, observability, deployment, and data-ownership work. Use
microservices when independent boundaries provide a clear benefit; do not
split a system into services only because the system is growing.

Services can share repository tooling without sharing deployment or data
ownership. A separate physical database server for every service is not
mandatory; the important boundary is exclusive ownership of each service's
data and access through its contract. Shared tables and coordinated releases
can erase the intended independence.

For the comprehensive guide covering microservices architecture, communication
patterns, database-per-service strategies, sagas, security, Spring Boot, Docker,
Kubernetes, and observability, see :doc:`Microservices Architecture <microservices>`.

.. _architecture-api-gateway-and-service-mesh:

API Gateways and Service Meshes
-------------------------------

An API gateway manages traffic entering a service from clients or external
systems. A service mesh manages communication between services inside a
distributed application. They address different traffic paths and can be used
together.

An API gateway can route requests by host, path, method, or configured headers;
apply shared authentication, authorization, and rate-limit policies; validate
or transform protocol data; and collect request telemetry. Keep domain rules
in the services that own them. The gateway should remain a thin policy and
routing layer so that a central bottleneck or outage does not take down every
API.

.. figure:: assets/api-gateway-routing.svg
   :alt: Web and mobile clients send requests through a logical API gateway.
         The gateway applies shared policies and selects an orders or users
         route. Each service still owns domain authorization and business rules.
   :align: center
   :width: 100%
   :class: topic-infographic

   A gateway selects the destination; a request does not visit every service.

Use a gateway when clients need a stable entry point to several backend
capabilities or shared edge policies. It can also front a monolith; it does
not require microservices. Run redundant instances, check upstream health,
and measure gateway latency and saturation. Keep resource-level authorization
in the owning service even when the gateway validates the caller's identity.
See the `Gateway Routing pattern
<https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-routing>`_.

A service mesh adds a managed data plane, often using proxies beside or within
the network path of each service, and a control plane that distributes
identity, traffic, and telemetry configuration. Depending on the product and
configuration, a mesh can provide service identity and mutual TLS, traffic
shaping, timeouts, retries, and telemetry without requiring each service to
implement those transport controls separately.

.. list-table:: API gateway and service mesh responsibilities
   :header-rows: 1
   :widths: 22 39 39

   * - Concern
     - API gateway
     - Service mesh
   * - Traffic path
     - Client-to-service or other north-south ingress.
     - Service-to-service or east-west communication.
   * - Common controls
     - API routes, caller policies, quotas, request validation, and
       API-specific telemetry.
     - Workload identity, encrypted transport, traffic policy, and
       service-to-service telemetry.
   * - Design boundary
     - Exposes a stable API entry point while keeping service addresses
       private.
     - Applies communication policy across participating workloads.
   * - Trade-off
     - Central policies are easier to manage, but gateway capacity and
       availability must match the entire API's needs.
     - Adds proxies, configuration, and operational complexity; it does not
       replace application authorization or domain logic.

Avoid unbounded retries at either layer. A gateway or mesh can repeat a call
after the service has already performed a write, so use bounded timeouts,
retry only safe failures, and protect state-changing operations with
:ref:`idempotency <architecture-idempotency>`. For the distinction between
gateways, reverse proxies, and load balancers, see
:doc:`Load Balancing and Reverse Proxies <../networking/load_balancing>`.

.. _architecture-bff:

Backend-for-Frontend (BFF) Pattern
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A single generic API gateway or one-size-fits-all REST endpoint often forces
web SPAs, native mobile apps, and third-party partners to make multiple
round-trips or download oversized payloads. The **Backend-for-Frontend (BFF)**
pattern introduces a dedicated gateway/aggregation service tailored to each
client experience (for example, a Web BFF and a Mobile BFF):

- **Payload Shaping and Aggregation:** Each BFF combines calls to downstream
  domain microservices in parallel and returns exactly the fields and shapes its
  client view requires, minimizing mobile bandwidth and round-trips.
- **Browser Security Boundary (Token Handler):** For browser SPAs, a Web BFF
  keeps OAuth 2.0 client secrets, access tokens, and refresh tokens strictly on
  the server side, exposing only hardened ``HttpOnly; Secure; SameSite=Lax``
  session cookies to the browser so JavaScript never touches raw tokens.
- **Independent UI Iteration:** Frontend teams can evolve view-specific
  aggregations without modifying shared domain microservices or breaking mobile
  versions.

**Trade-Offs:** BFFs prevent a central API gateway from turning into a bloated
monolith of client-specific logic, but add extra deployable services and risk
duplicating common cross-cutting policies (rate limiting, auth validation) unless
those stay at an upstream edge gateway. Keep domain business rules and database
writes inside the owning domain services, not inside the BFF.

.. _architecture-cqrs:

Command Query Responsibility Segregation (CQRS)
-----------------------------------------------

CQRS separates the model used to change state from the model used to retrieve
it. Commands express business intent, such as ``PlaceOrder``, and enforce
validation and invariants. Queries, such as ``ListOrders``, return a convenient
read representation without changing business state.

Separate models do not require separate services, databases, a broker, or
:ref:`event sourcing <architecture-cqrs-event-sourcing>`. Begin with one data
store when it meets the requirements. Introduce separately stored projections
when their performance or scaling benefit justifies synchronization work.
See the `CQRS pattern
<https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs>`_.

.. figure:: assets/cqrs-models-and-projection.svg
   :alt: CQRS can use separate command and query models over one shared store.
         An optional asynchronous variant commits writes, delivers changes to a
         projector, and updates a read view that queries use. Projection lag can
         make that read view stale.
   :align: center
   :width: 100%
   :figwidth: 600px
   :class: topic-infographic

   Model separation is the core idea; asynchronous projection is an option.

Example: order summary projection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A checkout command validates stock and records an order. A query model can
return an order summary containing the status, item count, and display total
without loading the write-side domain objects. This separation can remain
inside one modular application.

For an asynchronous projection, commit the order and its
:ref:`outbox event <event-driven-transactional-outbox>` together. A projector
consumes committed changes and updates the summary. Design it for duplicate
and out-of-order deliveries; keep progress and projection updates consistent.
Measure lag and provide a rebuild procedure from retained source data.

A successful command may precede the read view's update. Define the user
experience explicitly: return the accepted result or show pending status until
the projection catches up. Recheck stock and other invariants on the write
side rather than trusting a potentially stale summary.

.. _architecture-cqrs-event-sourcing:

CQRS and event sourcing
~~~~~~~~~~~~~~~~~~~~~~~

CQRS separates read and write models. Event sourcing stores the authoritative
history as events from which state can be reconstructed. They can be combined,
but either can be used independently. Publishing integration events from a
conventional database does not make that database event-sourced.

Use CQRS selectively for complex write rules or substantially different read
representations. Straightforward CRUD often benefits more from a shared model.
The cost is extra models, projection maintenance, and consistency decisions;
performance improvements require measurement. See
`Martin Fowler's CQRS discussion <https://martinfowler.com/bliki/CQRS.html>`_.

.. _architecture-feature-flag:

Feature Flag
------------

A feature flag enables or disables behavior without deploying new code.

Feature flags support:

- Gradual rollouts.
- A/B tests.
- Fast rollback of risky features.
- Hiding incomplete work in production.

Remove old flags after rollout so they do not become permanent complexity.

.. _architecture-circuit-breaker:

Circuit Breaker
---------------

A circuit breaker prevents repeated failures from cascading through a system.

When an upstream service fails repeatedly, the circuit opens and new calls fail
fast or use fallback behavior. After a cooldown, the system tries a limited
number of calls again before fully closing the circuit.

The usual states are:

- **Closed** — requests flow normally while failures are monitored.
- **Open** — requests are blocked or fail fast after the failure threshold is
  reached.
- **Half-open** — a small number of test requests are allowed after a delay;
  success closes the circuit and failure opens it again.

.. figure:: assets/circuit-breaker-states.svg
   :alt: Closed allows calls and monitors failures. A failure threshold opens the circuit, blocking
         calls or using fallback. After cooldown, half-open allows limited probes. Successful probes
         close the circuit; failed probes reopen it.
   :align: center
   :width: 100%
   :class: topic-infographic

   Protect an unhealthy dependency while allowing controlled recovery probes.

Circuit breakers reduce pressure on an unhealthy dependency and help prevent
cascading failures. Libraries such as **Resilience4j** and service meshes such as
**Istio** (via Envoy outlier detection) implement this state machine alongside
timeouts, bounded retries, fallbacks, and useful metrics.

.. _architecture-resilience-patterns:

Resilience Patterns
-------------------

Resilience comes from bounding work and choosing what the application does
when a dependency is slow or unavailable. No single pattern prevents every
failure.

Timeouts and retries
~~~~~~~~~~~~~~~~~~~~

Set a deadline for each outgoing dependency call so a slow operation never holds
worker threads or connection pools open indefinitely; failing fast frees
resources for healthy requests. Keep the dependency timeout within the caller's
remaining deadline. Retry only transient failures, use a small maximum attempt
count with exponential backoff and jitter (for example, ``1s``, ``2s``, ``4s``
plus randomized jitter), and stop when the request budget is exhausted. Do not
retry validation errors or other permanent failures. Make repeated writes
idempotent before retrying them.

- **Retryable vs. Non-Retryable HTTP Outcomes:** Safely retry network timeouts,
  connection resets, ``429 Too Many Requests`` (honoring ``Retry-After``), and
  transient upstream errors (``502 Bad Gateway``, ``503 Service Unavailable``,
  ``504 Gateway Timeout``). Do **not** retry ``400``, ``401``, ``403``, ``404``,
  or ``422`` responses, which will fail identically on every attempt.
- **Retry Budgets:** Cap total retries across a service (for example, at most
  10%–20% extra retry traffic above normal request volume) so simultaneous client
  retries cannot amplify a partial outage into a **retry storm**.

Retries at several layers can multiply traffic. Choose one layer to own a
retry policy where possible, and monitor retry volume and dependency health to
avoid retry storms.

Overload Protection, Load Shedding, and Backpressure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Per-client :doc:`rate limiting <rate_limiting>` prevents individual callers from
abusing quotas, but a backend can still collapse when aggregate legitimate traffic
spikes above total capacity or a downstream database slows down:

- **Bounded Queues:** Never leave thread pools, worker queues, or connection pools
  unbounded. An unbounded queue increases queuing latency until all callers hit
  their timeouts, wasting CPU on work whose clients have already disconnected.
- **Load Shedding:** When CPU, memory, or in-flight request concurrency crosses a
  safety threshold, immediately reject excess low-priority requests at the edge
  with ``503 Service Unavailable`` and a ``Retry-After`` header rather than
  degrading latency for every active request.
- **Priority Tiers:** Shed background analytics, batch exports, or non-critical
  enrichment calls before shedding core checkout, login, or payment traffic.
- **Adaptive Concurrency Limits:** Dynamically adjust max concurrent in-flight
  requests using observed latency gradients (AIMD / Little's Law, as used in
  Envoy and Netflix Concurrency Limits) so the service keeps throughput high
  without building deep queues when downstream latency rises.
- **Backpressure:** When streaming or ingesting asynchronous jobs, signal
  producers to slow down (via HTTP ``429``/``503``, gRPC flow control, or queue
  depth watermarks) instead of buffering unbounded payloads in memory.

Bulkhead isolation
~~~~~~~~~~~~~~~~~~

Limit the threads, connections, or concurrent requests assigned to each
dependency or workload. Separate pools prevent one slow service from
consuming all resources needed by unrelated work. Bound waiting queues as
well; an unbounded queue can turn a temporary slowdown into high memory use
and long delays. Use :doc:`observability <../devops/observability>` to track
dependency health, rejected work, and queue pressure.

Fail-fast behavior and graceful degradation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Fail fast when a dependency cannot provide a useful response within the
request's deadline. This releases resources for other work. When possible,
degrade optional features while keeping essential operations available: a
product page may omit recommendations, for example, while an order or payment
still follows its required consistency rules. Define fallbacks explicitly;
cached data may be stale, and a fallback must not silently change the meaning
of a critical write.

Combine these patterns with the :ref:`circuit breaker <architecture-circuit-breaker>`
and monitor their outcomes. A timeout, rejected call, fallback, or opened
circuit should be visible in metrics and logs without exposing secrets.

.. _architecture-idempotency:
.. _backend-idempotency:

Idempotency
-----------

Idempotency means repeated requests produce the same final result.

It matters when clients retry requests after timeouts or network failures. For
example, a payment endpoint should not charge a customer twice just because the
client retried the same request.

Common techniques:

- Idempotency keys.
- Natural unique constraints.
- Safe retry windows.
- Returning the original result for duplicate requests.

Prevent Duplicate Payment Requests
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Duplicate payment requests can happen even when the user interface disables
the payment button after the first click. The backend can still receive the
same request more than once because of network retries, mobile reconnections,
browser refreshes, client bugs, or a user clicking again after a slow response.

The backend must treat repeated attempts for the same payment as retries, not
as new payments.

Idempotency Key Flow
~~~~~~~~~~~~~~~~~~~~

Use an idempotency key for payment, order creation, money transfer,
subscription renewal, webhook, and other state-changing operations where
duplicates are expensive.

Typical flow:

1. The client creates a unique idempotency key, such as a UUID v4.
2. The client sends the payment request with the key in a request header.
3. The server atomically claims the key in its idempotency store and records
   a fingerprint of the request. A separate check followed by insertion is
   unsafe when requests arrive concurrently.
4. For an existing key, the server checks the fingerprint. A different payload
   is rejected; a completed matching request replays the saved response;
   an in-progress request follows the endpoint's wait or conflict policy.
5. For a newly claimed key, the server coordinates the payment with the
   provider, durably records the outcome, and returns the response. Recovery
   must reconcile interrupted operations without creating another charge.

.. figure:: assets/idempotent-payment-retries.svg
   :alt: A first payment request atomically claims an idempotency key and records a completed
         result. A retry with the same key and payload replays the saved response without charging
         again. A different payload is rejected, and an in-progress request must be handled
         according to policy. Durable records and downstream coordination are needed for recovery.
   :align: center
   :width: 100%
   :class: topic-infographic

   Reuse the key and the same payload for a retry of the same action.

Example request:

.. code-block:: http

   POST /api/payments HTTP/1.1
   Content-Type: application/json
   Idempotency-Key: 8b31c7e2-9d12-4f9a-a7f3-3c2a4b7e9f10

   {
     "amount": 1000,
     "currency": "BDT",
     "order_id": "ORD-1001"
   }

.. legacy-anchor:: what-to-store

Idempotency Record Contents
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Store enough information to identify and safely replay the original result:

- The idempotency key.
- A fingerprint or hash of the request body and important headers.
- The operation status, such as ``processing``, ``succeeded``, or ``failed``.
- The original response body and status code.
- A timestamp or expiry time for cleanup.

If the same key is reused with a different request body, reject the request
instead of treating it as a retry. Reusing a key for different payment details
usually means the client has a bug or the request is unsafe.

Storage and Concurrency
~~~~~~~~~~~~~~~~~~~~~~~

Store idempotency keys in a fast, reliable store such as PostgreSQL or Redis.
For financial operations, prefer durable storage or combine Redis with a
database-backed payment record so the system can recover after restarts.

Use an atomic write or unique constraint so two identical requests that arrive
at the same time cannot both create charges.

Example database constraint:

.. code-block:: sql

   CREATE TABLE payment_idempotency_keys (
       id BIGSERIAL PRIMARY KEY,
       idempotency_key UUID NOT NULL UNIQUE,
       request_hash TEXT NOT NULL,
       status TEXT NOT NULL,
       response_status INTEGER,
       response_body JSONB,
       expires_at TIMESTAMPTZ NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT now()
   );

Best Practices
~~~~~~~~~~~~~~

- Generate a truly unique key for each user action.
- Use the same key for retries of the same action.
- Set a time-to-live for stored keys.
- Clean up expired keys regularly.
- Return the original response for duplicate retries.
- Validate that duplicate retries have the same request payload.
- Keep the final payment record protected by database constraints as a second
  layer of defense.
- Do not rely only on disabling frontend buttons; that improves the user
  experience but does not protect the backend.

.. _architecture-distributed-transactions-and-sagas:

Distributed Transactions and Sagas
-----------------------------------

A database transaction can make changes within its own transaction boundary
atomic. It does not automatically make a workflow spanning independent
services and databases atomic. For example, an order, payment, and inventory
service may each commit local state before the next service runs.

Two-phase commit coordinates participants through a prepare phase and a
commit-or-abort decision. It can provide atomicity for compatible participants,
but requires coordination and can hold resources while participants wait. It
may also reduce availability during coordinator or network failures. Use it
only when the participating systems support the required protocol and its
operational trade-offs are acceptable.

A saga coordinates a sequence of local transactions. Reversible steps define
compensating actions for later failure, such as refunding a captured
payment or releasing reserved inventory. A compensation is a new business
operation, not a rollback of history; it can itself fail and needs retries,
monitoring, and reconciliation.

.. list-table:: Saga coordination styles
   :header-rows: 1
   :widths: 24 38 38

   * - Style
     - How it works
     - Trade-off
   * - Choreography
     - Services publish events and other services react to them.
     - Loosely coupled, but the workflow can be hard to see and debug as the
       number of participants grows.
   * - Orchestration
     - A coordinator tracks workflow state and tells each service which
       action to perform next.
     - The process is visible in one place, but the orchestrator becomes
       another component to operate and version.

For each saga, define the workflow state, timeout and retry policy,
compensation for each completed step, and how operators resume or reconcile a
stalled workflow. Make message handlers and compensating actions idempotent.
An :ref:`outbox pattern <event-driven-transactional-outbox>` can publish
events reliably after a local transaction commits. See
:doc:`Event-Driven Systems <event_driven_systems>` for delivery semantics.

Order workflow and compensation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For an order workflow, create a pending order, reserve stock, authorize
payment, then arrange shipment. Each step commits locally. If payment is
declined after stock was reserved, release that reservation and cancel the
pending order. A failed step with no committed effect needs no compensation.
If its outcome is unknown, reconcile it before deciding what to undo.

.. figure:: assets/saga-compensation.svg
   :alt: A pending order and stock reservation succeed, then payment is
         declined. Compensation releases reserved stock and cancels the order.
         Shipping never starts. The forward and compensation paths are separate
         local transactions, not a global database rollback.
   :align: center
   :width: 100%
   :figwidth: 600px
   :class: topic-infographic

   Compensate completed effects; reconcile unknown outcomes before proceeding.

Define a business-specific compensation order, commonly the reverse of
completed dependencies. Irreversible effects need a recovery policy: an
already shipped parcel cannot be undone with a database rollback. Concurrent
workflows can observe intermediate state, so use reservations, status checks,
or other domain controls where isolation matters. Track failed compensation
as unresolved work with an owner. See the `Saga pattern
<https://learn.microsoft.com/en-us/azure/architecture/patterns/saga>`_.

.. _architecture-durable-execution:

Durable Execution
~~~~~~~~~~~~~~~~~

Durable execution persists workflow progress so a process can resume after a
worker crash or a long wait. A saga defines the business steps and recovery
actions; a durable runtime helps execute and recover that workflow. Durable
execution is also useful for processes that do not need compensation.

For example, `Temporal workflow execution
<https://docs.temporal.io/workflow-execution>`_ uses persisted event history,
while `Restate durable execution
<https://docs.restate.dev/foundations/key-concepts>`_ journals operations and
results. Recovery reuses recorded results according to the runtime's rules.
It does not mean every external side effect executes exactly once.

If a payment succeeds but its completion is not recorded before a crash, an
activity may run again. Use a stable business-operation idempotency key at
the payment provider and reconcile uncertain outcomes. See
`Temporal activity idempotency
<https://docs.temporal.io/activity-definition#idempotency>`_. Persisted progress
cannot replace domain-specific compensation.

Define deadlines, retry limits, cancellation handling, workflow versioning,
history retention, and an operator recovery path. Replay-based runtimes also
require workflow code to follow their determinism rules. Use a durable runtime
when long waits and recovery state justify its operational cost; a short local
transaction does not need one.

Verification and failure exercises
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Validate recovery with controlled failures before relying on a workflow:

- Deliver a command or event twice and confirm one intended business effect.
- Crash a worker after an external effect but before recording completion;
  confirm recovery reconciles or safely repeats the operation.
- Delay a CQRS projection and confirm the interface communicates pending or
  stale state while writes still enforce invariants.
- Fail each saga step and a compensation attempt; confirm only completed
  effects are compensated and unresolved work remains visible.
- Trace one workflow ID across services and monitor age, retries, failures,
  and compensation backlog. See :doc:`observability <../devops/observability>`.
