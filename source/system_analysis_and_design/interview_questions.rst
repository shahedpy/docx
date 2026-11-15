.. _backend-and-system-design-interview-questions:

Backend and System Design Topics
================================

.. figure:: assets/backend-and-system-design-interview-questions-topic-map.svg
   :alt: A client calls an API, which reaches data storage and asynchronous workers. Four
         annotations map design topics to protocol and identity, data access, scaling, and
         operational recovery. These are design viewpoints, not stacked runtime layers.
   :align: center
   :width: 100%
   :class: topic-infographic

   Trace a backend request through its components and failure cases.

This backend and system design learning and reference guide organizes core
engineering topics from API and networking fundamentals to data storage,
scalability, and operations. Follow the categories in order to build a foundation,
review concepts and design trade-offs, or follow the complete 4-phase, 20-milestone
:doc:`System Design Roadmap <roadmap>` for a structured curriculum from computer
fundamentals to progressively more complex practice designs.

API and Backend Fundamentals
----------------------------
1. Browser Request Lifecycle
2. REST vs GraphQL
3. REST API Design
4. HTTP Methods
5. PUT vs PATCH
6. Authentication Fundamentals
7. Session vs JWT Authentication
8. API Versioning
9. API Rate Limiting
10. API Security

Networking & Protocols
----------------------
1. Internet Fundamentals
2. DNS Resolution
3. HTTP and HTTPS
4. SSL/TLS
5. TCP/IP
6. WebSocket
7. FTP
8. SMTP
9. POP3
10. IMAP

Databases
---------
1. :ref:`SQL vs NoSQL <sql-vs-nosql>`
2. Database Indexing
3. Database Normalization
4. Database Transactions
5. ACID Properties
6. Database Locking
7. Query Optimization
8. Database Replication
9. Sharding vs Partitioning
10. Database Schema Design

System Design
-------------
1. URL Shortener Design
2. Chat Application Design
3. Social Media Feed Design
4. Notification System Design
5. File Storage System Design
6. Payment System Design
7. Search Engine Design
8. Ride-Sharing Application Design
9. Video Streaming Platform Design
10. Ticket Booking System Design
11. Short-Lived Content System Design
12. Location-Based Service Design
13. Text Storage Service Design
14. Accommodation Booking System Design

Scalability and Performance
---------------------------
1. Application Scaling
2. Vertical vs Horizontal Scaling
3. Load Balancing
4. Caching Fundamentals
5. Redis vs Relational Databases
6. Content Delivery Networks (CDNs)
7. Message Queues
8. Message Queues vs Event Streaming
9. High-Traffic System Design
10. Latency Optimization

DevOps and Architecture
-----------------------
1. Monolithic vs Microservices Architecture
2. Docker Fundamentals
3. Continuous Integration and Delivery (CI/CD)
4. Application Deployment
5. Blue-Green Deployment
6. Environment Variables
7. Application Monitoring
8. Logging vs Monitoring
9. Fault Tolerance
10. Resilient System Design

.. legacy-anchor:: system-design-interview-framework

System Design Framework
-----------------------

Use a repeatable sequence to keep a design discussion tied to requirements and
evidence. State assumptions as assumptions, and revisit them when a design
choice exposes a constraint.

1. **Clarify the problem.** Identify users, core use cases, scope, constraints,
   and important functional requirements. Agree on quality targets such as
   latency, availability, data retention, privacy, and recovery.
2. **Estimate the workload.** Estimate active users, reads and writes per user,
   average and peak requests per second, data size, retention, and bandwidth.
   Show the assumptions and use estimates to identify likely bottlenecks, not
   as precise capacity guarantees.
3. **Define interfaces and data ownership.** Sketch the key APIs, entities,
   relationships, consistency needs, and which component owns each record.
4. **Draw the high-level design.** Trace one important request through the
   client, entry point, application components, data stores, caches, and
   asynchronous workers. Mark trust and failure boundaries.
5. **Deep-dive into the critical paths.** Explain scaling, data distribution,
   failure handling, security, and operational visibility where the
   requirements need them. Avoid adding components without a stated reason.
6. **Compare trade-offs and verify.** Explain alternatives, costs, and
   unresolved risks. Name measurements, failure scenarios, or tests that would
   validate the design.

Practice: Design a URL Shortener
--------------------------------

This example shows how to apply the framework. The values below are
illustrative assumptions; replace them with workload evidence for a real
service.

Requirements and assumptions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Assume the service creates a short code for a long URL, redirects visitors,
supports expiration, and records aggregate click analytics. Keep custom aliases
optional and outside the first version.

* **Functional:** Create a short URL, redirect a known code to its destination,
  return a clear response for an unknown or expired code, and expire links
  according to their configured policy.
* **Quality:** Redirects should be low-latency and available; code generation
  must avoid collisions; analytics may be eventually consistent if that is
  agreed with users.
* **Security and abuse:** Accept only ``http`` and ``https`` destinations,
  rate-limit link creation, and provide a way to report or disable abusive
  links. Do not fetch destination URLs in the redirect request path.

Capacity estimate
~~~~~~~~~~~~~~~~~

For an example of 10 million daily active users, assume each creates 0.1 links
and follows 5 short links per day. That is about 1 million creates and 50
million redirects per day:

.. list-table:: Illustrative request and storage estimates
   :header-rows: 1
   :widths: 36 32 32

   * - Measure
     - Average estimate
     - Five-times peak estimate
   * - Link creation
     - About 12 requests/second
     - About 60 requests/second
   * - Redirects
     - About 580 requests/second
     - About 2,900 requests/second

If link metadata averages 1 kB and links are retained for a year, 1 million
new links per day require roughly 365 GB of raw storage for that year. Indexes,
replicas, backups, and operational headroom add to the actual storage need.
The average request rate is total requests divided by 86,400 seconds; measure
peak traffic rather than assuming it is exactly five times the average.

API and data model
~~~~~~~~~~~~~~~~~~

.. list-table:: Minimal API contract
   :header-rows: 1
   :widths: 21 28 51

   * - Operation
     - Request
     - Result
   * - Create link
     - ``POST /v1/links`` with ``{"url": "https://example.com/page"}``.
     - ``201 Created`` with a generated short URL and optional expiry.
   * - Redirect
     - ``GET /{code}``.
     - ``302 Found`` with a ``Location`` header, or ``404`` for an unknown
       code and ``410`` for a known expired code if that distinction is kept.

A minimal record can contain ``code`` (unique key), ``target_url``,
``created_at``, ``expires_at``, and an optional owner ID. Use a unique database
constraint on ``code``. Generate an unpredictable Base62 code; if a collision
occurs, generate another and retry the insert. Do not expose an internal
sequential database ID as the public code if enumeration is a concern.

High-level design and trade-offs
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Keep the redirect API stateless behind a load balancer. It looks up the code
  in a cache, then reads the source-of-truth database on a miss.
* Store link metadata in a database that can enforce unique codes and the
  required expiry and ownership rules. Add read replicas only if measured read
  demand requires them and the freshness behavior is acceptable.
* Send click events to a queue for asynchronous aggregation so analytics work
  does not block the redirect. Make event processing safe for duplicate
  delivery; see :doc:`event-driven systems <event_driven_systems>`.
* Set cache expiry no later than the link's expiration. If destinations can be
  updated or disabled, invalidate affected cache entries and account for
  already cached redirects.
* Protect creation with rate limits and abuse controls. Monitor redirect
  latency, cache hit rate, database load, error rate, queue lag, and failed
  analytics processing.

Verify the design with tests for code collisions, unknown and expired codes,
redirect behavior, cache expiry and invalidation, duplicate click events,
database or cache failure, and rate-limit enforcement. Revisit database
partitioning or sharding only when measured data size or throughput exceeds
the selected store's capacity.
