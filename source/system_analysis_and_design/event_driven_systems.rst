Event-Driven Systems
====================

.. figure:: assets/event-driven-systems-topic-map.svg
   :alt: A producer publishes an event to a broker queue or topic. A worker consumes it and performs
         a side effect. Success acknowledges the message; bounded retries handle transient failure
         and persistent failure goes to a dead-letter path. Delivery may repeat, so side effects
         need idempotency.
   :align: center
   :width: 100%
   :class: topic-infographic

   An event decouples the producer from independently executed work.

Event-driven systems communicate through events, queues, and background
workers instead of doing every task directly inside the request path.

.. _event-driven-queue:

Queue
-----

A queue stores tasks or messages to be processed asynchronously.

In a typical queue flow, a producer sends a message to the queue and a
consumer or worker receives and processes it later. The producer and consumer
do not need to be online at the same time, so a temporary outage or traffic
spike does not necessarily lose the work. The queue should define delivery,
acknowledgement, retry, and dead-letter behavior explicitly.

Queues are useful for work that is slow, retryable, or not required before the
user receives a response.

Examples:

- Sending email.
- Processing uploaded files.
- Charging invoices.
- Generating reports.

.. _event-driven-pub-sub:

Pub/Sub
-------

Pub/sub lets publishers send messages to topics while subscribers receive
messages from the topics they care about.

Unlike a simple queue, pub/sub is often used when one event should notify many
independent consumers.

.. figure:: assets/queue-and-pubsub-delivery.svg
   :alt: A work queue assigns each message to one worker from a competing group, subject to the
         broker delivery and retry policy. A pub/sub topic fans an event out to independent
         subscriptions, each of which receives its own delivery. These topologies solve different
         distribution needs.
   :align: center
   :width: 100%
   :class: topic-infographic

   Competing workers divide work; independent subscribers each receive an event.

.. _event-driven-event:

Event
-----

An event represents something that happened in the system.

Examples:

- ``UserSignedUp``
- ``PaymentSucceeded``
- ``OrderShipped``
- ``PasswordResetRequested``

Events should describe facts that already happened, not commands asking
something to happen.

.. _event-driven-worker:

Worker
------

A worker processes background jobs from a queue or event stream.

Workers usually run outside the web request process so slow jobs do not block
users. They should be retry-safe because background jobs can fail halfway
through and run again.

Queues are useful for email notifications, payment processing, order
fulfillment, image processing, and other work that does not need to complete
before the initial response. They improve decoupling and burst handling, but
they also introduce eventual consistency and operational concerns such as
duplicate delivery and poison messages.

Delivery, retries, and dead-letter queues
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Delivery guarantees describe what can happen when a producer, broker, or
consumer fails. Confirm the broker's acknowledgement and redelivery behavior
for the chosen configuration.

.. list-table:: Common message delivery semantics
   :header-rows: 1
   :widths: 22 38 40

   * - Semantics
     - Behavior
     - Design consequence
   * - At-most-once
     - A message is delivered zero or one times; a failure can lose it.
     - Avoids duplicate processing, but may not suit work that must complete.
   * - At-least-once
     - A message is retried until acknowledged, so it can be delivered more
       than once.
     - Make the consumer idempotent or deduplicate using a stable message or
       business key.
   * - Exactly-once
     - A broker may provide exactly-once behavior within a defined transaction
       or processing boundary.
     - State the boundary explicitly. External side effects such as charging a
       payment still need idempotency and reconciliation.

For retryable failures, use a bounded retry count and delay with backoff and
jitter. Do not retry permanent input errors indefinitely. After the retry
policy is exhausted, a broker or worker can move the message to a
dead-letter queue (DLQ) so it does not block ordinary work. A DLQ needs an
owner, monitoring, retention, and a safe procedure for inspecting and
reprocessing messages after the cause is fixed. Preserve enough context to
diagnose the failure without logging secrets. See :ref:`idempotency guidance
<architecture-idempotency>` for protecting side effects from duplicate work.

.. _event-driven-cron-job:

Cron Job
--------

A cron job runs scheduled tasks automatically.

Typical uses:

- Nightly cleanup.
- Periodic billing.
- Sending reminders.
- Syncing external data.
- Refreshing materialized reports.

Cron jobs are time-based. Queues and event streams are activity-based.
