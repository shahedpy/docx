Architecture Patterns
=====================

Architecture patterns help teams decide how application code is organized, how
services communicate, and how failures are contained.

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
cascading failures. They should be combined with timeouts, bounded retries,
fallbacks, and useful metrics.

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

What to Store
~~~~~~~~~~~~~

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
