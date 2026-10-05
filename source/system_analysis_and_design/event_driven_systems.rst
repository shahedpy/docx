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
