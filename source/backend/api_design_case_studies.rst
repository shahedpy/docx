.. _api-design-case-studies:

Production API Design Case Studies
==================================

Overview
--------

Real-world API design combines resource modeling, concurrency control,
idempotency, failure isolation, and security boundaries into one coherent
contract. This guide walks through three end-to-end production API designs:

1. **E-Commerce Orders REST API** — Resource modeling, server-derived pricing,
   inventory reservation, state transitions, and pagination.
2. **Idempotent Payments API** — Payment intent state machines, atomic
   idempotency keys, double-entry accounting, and provider reconciliation.
3. **Scalable Webhook Delivery System** — Transactional outbox ingestion,
   per-subscriber partitioned queues, backoff with circuit breaking, cryptographic
   signing, and SSRF protection.

For related canonical designs, see :ref:`Practice: Design a URL Shortener
<backend-and-system-design-topics>` (URL shortener API and redirect caching),
:doc:`Rate Limiting Architecture and Algorithms <../system_analysis_and_design/rate_limiting>`
(distributed public API rate limiter), and
:ref:`Production Runbook: Debugging a Slow API Endpoint <api-slow-endpoint-triage>`.

---

Case Study 1: E-Commerce Orders REST API
----------------------------------------

An orders API sits at the intersection of catalogs, carts, inventory, and
payments. Its contract must prevent client price tampering, duplicate orders,
and invalid state transitions.

Core Endpoints
~~~~~~~~~~~~~~

.. list-table:: Orders REST API contract
   :header-rows: 1
   :widths: 12 30 58

   * - Method
     - Path
     - Semantics & Contract Notes
   * - ``POST``
     - ``/v1/orders``
     - Creates an order from item SKUs and quantities. Requires
       ``Idempotency-Key`` header; returns ``201 Created`` with ``Location``
       and server-computed totals.
   * - ``GET``
     - ``/v1/orders``
     - Lists orders scoped strictly to the authenticated caller/tenant using
       cursor pagination (``?cursor=...&limit=20&status=paid``).
   * - ``GET``
     - ``/v1/orders/{order_id}``
     - Retrieves a single order with line items and current fulfillment state.
       Returns ``404 Not Found`` if missing or owned by another user (:ref:`web-security-bola`).
   * - ``POST``
     - ``/v1/orders/{order_id}/cancellations``
     - Requests cancellation as an explicit transition sub-resource. Returns
       ``409 Conflict`` if the order is already shipped.

Critical Design Rules
~~~~~~~~~~~~~~~~~~~~~

* **Never Trust Client Prices or Totals:** Clients submit only ``product_id``
  (or ``sku``) and integer ``quantity``. The server reads authoritative unit
  prices, tax rules, and discount eligibility from the catalog/pricing service
  and snapshots those values onto immutable ``order_items`` rows so future price
  changes do not alter historical orders.
* **Atomic Inventory Reservation and Idempotency:** Wrap order creation and
  stock reservation inside an atomic transaction (or Saga with compensating
  stock release if payment fails). Enforce an ``Idempotency-Key`` so mobile
  network retries never place two identical orders.
* **Explicit State Machine Validation:** Model order status transitions strictly
  (``pending_payment`` → ``paid`` → ``packed`` → ``shipped`` → ``delivered``, or
  ``cancelled`` before shipment). Reject illegal transitions (such as cancelling
  after delivery) with ``409 Conflict`` and structured RFC 9457 Problem Details.

---

Case Study 2: Idempotent Payments API
-------------------------------------

Payment endpoints face unavoidable network timeouts, duplicate client retries,
and asynchronous card-network callbacks. A resilient payments API guarantees
that a customer is never charged twice for one checkout intent.

For the foundational idempotency key storage schema and concurrency locks, see
:ref:`Idempotency <backend-idempotency>`.

Payment Intent State Machine
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Separate **creating a payment intent** from **capturing/confirming funds**, and
enforce a strict server-side state machine:

.. code-block:: text

   requires_payment_method ──▶ processing ──▶ succeeded
                                   │
                                   └──▶ failed / requires_action (3DS)

Contract and Execution Safeguards
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Mandatory ``Idempotency-Key`` on All Mutations:** Require clients to send a
   unique UUID per payment attempt (``POST /v1/payment-intents`` and
   ``POST /v1/payment-intents/{id}/confirm``).
2. **Atomic Claim + Payload Fingerprint:** Store ``(merchant_id, idempotency_key)``
   with a unique constraint and a SHA-256 hash of the canonical request body.
   * Same key + same payload + ``succeeded`` → replay the stored ``200``/``201`` response.
   * Same key + same payload + ``processing`` → return ``409 Conflict`` (or wait briefly) so concurrent retries do not execute a second charge.
   * Same key + *different* payload → reject with ``422 Unprocessable Content`` to catch client key-reuse bugs.
3. **Double-Entry Ledger Bookkeeping:** Record every financial movement as
   balanced debit and credit ledger entries (:math:`\sum \text{Debits} = \sum \text{Credits}`)
   rather than overwriting a mutable balance column, preserving a complete audit
   trail for refunds and chargebacks.
4. **Asynchronous Webhook Reconciliation:** If an upstream card processor times
   out mid-call, mark the intent ``processing`` and reconcile the authoritative
   outcome via signed provider webhooks and scheduled status polling—never
   blindly issue a new charge on an unknown timeout.

---

Case Study 3: Scalable Webhook Delivery System
----------------------------------------------

Delivering outbound webhooks reliably at scale is fundamentally harder than
receiving them: subscribers run slow, flaky, or misconfigured servers, and a
single stalled tenant must never delay events for thousands of healthy customers.

End-to-End Architecture
~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   Domain DB + Outbox Table ──▶ Outbox Relay ──▶ Event Router / Kafka
                                                        │
                     ┌──────────────────────────────────┴─────────────────────────────┐
                     ▼                                                                ▼
         Per-Endpoint Partition / Queue                                   Per-Endpoint Partition / Queue
           (Healthy Subscriber A)                                           (Slow Subscriber B)
                     │                                                                │
                     ▼                                                                ▼
         Worker + SSRF Egress Proxy                                       Backoff + Circuit Breaker ──▶ DLQ

Key Engineering Mechanisms
~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Transactional Outbox Ingestion:** Domain services commit business state
   and an ``outbox_events`` row inside the same database transaction, ensuring
   events are never lost if a service crashes right after committing nor
   published if the transaction rolls back (see :ref:`event-driven-transactional-outbox`).
2. **Per-Subscriber Isolation (Prevent Noisy Neighbors):** Do not process all
   customers through one shared FIFO queue. Partition delivery queues or apply
   per-endpoint concurrency caps and **circuit breakers**: if Subscriber B times
   out repeatedly, route its pending deliveries into delayed retry buckets or
   open its circuit without starving Subscriber A.
3. **Bounded Timeouts, Exponential Backoff, and DLQ:** Enforce aggressive
   connect/read timeouts (for example, 3–5 seconds), retry transient ``5xx`` /
   ``429`` / network failures with exponential backoff + jitter over a bounded
   window (such as 24–72 hours), and move permanently failing deliveries to a
   **Dead-Letter Queue (DLQ)** with operator visibility and manual replay APIs.
4. **Cryptographic Signing and Anti-Replay:** Sign every delivery using
   HMAC-SHA256 over ``"{timestamp}.{raw_body}"`` in a header such as
   ``X-Webhook-Signature: t=1767225600,v1=...`` so consumers can verify payload
   integrity and reject stale replays outside a 5-minute tolerance window.
   Support **dual active secrets** during secret rotation so consumers can
   migrate without downtime.
5. **SSRF Egress Hardening:** Webhook target URLs are user-supplied. Route all
   outbound webhook HTTP requests through a dedicated egress proxy that permits
   only ``https://`` (in production), disables automatic redirects, resolves DNS
   prior to socket connection, and blocks loopback, link-local, RFC 1918 private
   subnets, and cloud metadata IPs (``169.254.169.254``) (see :ref:`web-security-ssrf`).
6. **Thin vs. Fat Event Payloads:** Include a unique ``event_id`` (for consumer
   idempotency) and ``created_at`` timestamp. Prefer **thin events** (ID + event
   type, prompting sensitive consumers to fetch details over authenticated REST)
   when payloads contain PII or when strict ordering matters.

Related Topics
--------------

- :doc:`API Fundamentals and Integration <api>`
- :doc:`REST API Design Patterns <rest_api_design_patterns>`
- :doc:`API Performance, Large Payloads, and Asynchronous Operations <api_performance_and_async_workflows>`
- :doc:`Backend Concurrency and Synchronization <concurrency>`
- :doc:`Backend Security Vulnerabilities and Defenses <web_security_threats>`
- :doc:`Event-Driven Systems <../system_analysis_and_design/event_driven_systems>`
- :doc:`Rate Limiting Architecture and Algorithms <../system_analysis_and_design/rate_limiting>`
