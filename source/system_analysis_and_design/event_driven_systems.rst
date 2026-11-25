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

.. _event-driven-architecture:

Event-Driven Architecture
-------------------------

Producers announce facts and consumers react independently. For example, an
``OrderPlaced`` event can feed separate email, inventory, and analytics
subscriptions. Each subscription receives its own delivery; workers in the
same consumer group divide that subscription's work. The existing delivery
diagram below shows this distinction.

Use this structure for deferred work, burst handling, or independent reactions
to the same fact. It allows consumers to evolve without putting every action
in a synchronous request chain, but introduces delivery delay, duplicate
processing, ordering concerns, and harder end-to-end debugging. A business
invariant that must hold before an order is accepted still needs enforcement
at the responsible transaction boundary.

Include an event ID, event type, schema version, occurrence time, entity ID,
and correlation information. Evolve schemas compatibly and propagate trace
context. Use :ref:`transactional outbox publication
<event-driven-transactional-outbox>` and :ref:`idempotent handlers
<architecture-idempotency>` for reliable effects; asynchronous communication
does not supply those guarantees automatically. See the
`Event-driven architecture style
<https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven>`_.

For deployment choices, read :doc:`Architecture Patterns <architecture_patterns>`;
for a multi-service business transaction, see :ref:`sagas
<architecture-distributed-transactions-and-sagas>`.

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

.. _event-driven-messaging-systems-comparison:

Messaging Systems Comparison
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Messaging topologies serve three distinct delivery patterns:

.. list-table:: Message Queue vs. Pub/Sub vs. Event Streaming
   :header-rows: 1
   :widths: 18 28 30 24

   * - Pattern
     - Delivery Model
     - Retention & Replay
     - Representative Tools
   * - **Message Queue**
     - Point-to-point: each message is processed by **one** competing worker sharing the load.
     - Message is deleted once acknowledged; built for background tasks.
     - RabbitMQ, Amazon SQS
   * - **Pub/Sub**
     - Fan-out: publisher sends to a topic and **every** active subscriber receives its own copy.
     - Typically transient or per-subscription delivery without shared log replay.
     - Google Cloud Pub/Sub, Amazon SNS
   * - **Event Streaming**
     - Append-only log: producers write ordered records; consumer groups track independent offsets.
     - Durable retention lets consumers read at their own pace and replay history.
     - Apache Kafka, AWS Kinesis

Choosing a specific broker or streaming platform depends on whether a workload needs
flexible per-message routing, managed operational simplicity, JMS compatibility, or
high-throughput partitioned log replay:

.. list-table::
   :header-rows: 1
   :widths: 18 24 30 28

   * - System
     - Architecture Model
     - Delivery & Routing Strengths
     - Best Fit
   * - **RabbitMQ**
     - AMQP smart broker / push consumers
     - Flexible exchange routing (``Direct``, ``Fanout``, ``Topic``, ``Headers``); deletes ACKed messages; built-in dead-letter queues (DLQs)
     - Background task queues, complex routing rules, RPC/workflow orchestration
   * - **Apache Kafka**
     - Distributed append-only commit log
     - Pull-based consumer groups with independent offsets; disk retention enables replay across independent pipelines
     - High-volume telemetry, event streaming, CDC, microservices event backbone
   * - **AWS Kinesis**
     - Managed partitioned data stream
     - Shard-based ordered ingestion with configurable retention window and AWS Lambda / analytics integrations
     - Real-time clickstream ingestion, log analytics, AWS-native streaming pipelines
   * - **Google Cloud Pub/Sub & Amazon SNS**
     - Managed topic fan-out messaging
     - Decoupled one-to-many event broadcast to HTTP webhooks, queues (SQS), and serverless functions
     - Cross-service notifications, event fan-out, alert broadcasting
   * - **ActiveMQ**
     - Classic JMS broker (queues & topics)
     - Native JMS API compatibility with OpenWire, AMQP, and STOMP protocol support
     - Existing Java EE / enterprise integrations standardized on JMS
   * - **Amazon SQS**
     - Fully managed cloud queue
     - Zero broker ops; Standard queues (at-least-once, massive scale) and FIFO queues (strict ordering + deduplication)
     - AWS serverless and cloud-native worker decoupling without managing servers

.. _event-driven-topics-partitions-consumer-groups:

Topics, Partitions, and Consumer Groups
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A broker topic or stream is a named channel for related records. A partition
stores an ordered sequence of records and allows a topic to be processed in
parallel. In partitioned brokers, ordering is guaranteed within a partition,
not across every partition in a topic.

Use a stable partition key, such as an order ID, when related events must stay
in the same partition and retain their relative order. A consumer group lets
multiple workers share a topic's partitions; within one group, a partition is
normally assigned to one active consumer at a time. Adding more consumers
than partitions does not increase parallelism for that topic. Consumer offsets
record progress and can be replayed according to the broker's retention
configuration.

In Apache Kafka, cluster metadata, partition leadership, and broker membership
are managed internally by **KRaft** (Kafka Raft metadata mode), which replaces
legacy external Apache ZooKeeper coordination.

.. figure:: assets/kafka-topics-partitions-consumers.svg
   :alt: Apache Kafka architecture showing producers hashing orderId keys into append-only topic partitions P0, P1, and P2 coordinated by KRaft quorum, consumed in parallel within the Billing consumer group and broadcast independently to the Analytics consumer group.
   :align: center
   :class: topic-infographic

   Apache Kafka partition key ordering, KRaft coordination, and independent consumer group offsets.

.. _event-driven-rabbitmq-exchanges:

RabbitMQ AMQP Exchanges
~~~~~~~~~~~~~~~~~~~~~~~

In AMQP 0-9-1 brokers such as RabbitMQ, producers publish messages to an
**Exchange** rather than directly to a queue. The exchange evaluates message
attributes against **Bindings** to route copies into zero or more target queues,
where workers consume and acknowledge each item independently:

- **Direct Exchange:** Delivers to queues whose binding key matches the
  message's ``routingKey`` exactly (for example, ``order.paid``).
- **Fanout Exchange:** Ignores routing keys and broadcasts a copy to every
  bound queue (useful for parallel notifications or audit pipelines).
- **Topic Exchange:** Routes using dot-delimited wildcard patterns where
  ``*`` matches one word and ``#`` matches zero or more words (for example,
  ``order.*`` or ``eu.payments.#``).
- **Headers Exchange:** Matches message header key-value maps instead of
  routing keys using ``x-match: all`` or ``x-match: any`` rules.

.. figure:: assets/rabbitmq-exchange-routing.svg
   :alt: RabbitMQ AMQP message flow from Producer into Direct, Fanout, Topic, and Headers exchanges evaluating bindings to email_queue, analytics_queue, and audit_pdf_queue consumed with acknowledgments by workers.
   :align: center
   :class: topic-infographic

   RabbitMQ exchange types and queue binding behavior.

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

For a worker pool, bound concurrency and queue capacity so a backlog cannot
consume all available connections or memory. Acknowledge a job only after its
durable effects are complete; if the work commits but the acknowledgement is
lost, the broker may deliver it again. Make task effects idempotent and
monitor queue depth, oldest-job age, processing time, retries, and dead-letter
count.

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

.. _event-driven-transactional-outbox:

Transactional Outbox
~~~~~~~~~~~~~~~~~~~~

An application that updates a database and publishes an event has a dual-write
problem: the database commit can succeed while publication fails, or the event
can publish while the database transaction rolls back. A local database
transaction cannot normally make both independent systems commit atomically.

The transactional outbox pattern writes the business change and an event row
to an outbox table in the same database transaction. A separate publisher
reads committed outbox rows, publishes them to the broker, and records or
advances delivery state. If the publisher crashes after sending but before
marking a row delivered, it may send the event again. Give each event a stable
identifier, make consumers idempotent, and define retention and cleanup for
published rows. This provides reliable eventual publication without a
distributed transaction between the application database and broker.

Event Replay and Stream Processing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Replay means consuming retained events again from a saved offset or timestamp.
It can rebuild a derived view, recover after a processing bug is fixed, or
calculate a new result from historical records. Replay does not undo external
effects already performed, so separate rebuildable state from actions such as
sending email or charging a payment, and make replayed handlers safe.

Stream processing continuously consumes events and filters, aggregates, joins,
or enriches them as they arrive. Use it for near-real-time analytics, alerting,
or derived state when the added processing and state-recovery requirements are
justified. Define event retention, offset recovery, ordering keys, and how the
processor handles late or repeated records.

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
