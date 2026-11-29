.. _backend-concurrency:

=============================================
Backend Concurrency and Synchronization
=============================================

.. figure:: assets/concurrency-architecture-topic-map.svg
   :alt: Architectural topic map organizing backend concurrency into four domains: Hardware and CPU Scheduling Models, In-Memory Synchronization Primitives, Execution Architectures and Decoupling, and Distributed State and Resilience.
   :align: center
   :width: 100%
   :class: topic-infographic

   Core architectural domains of backend concurrency, synchronization, and distributed coordination.

Modern backend systems handle thousands of concurrent operations per second. Whether
serving high-volume REST APIs, streaming financial transactions, orchestrating event-driven
pipelines, or booking inventory, multiple execution threads and distributed server nodes
simultaneously contend for shared CPU cycles, in-memory data structures, database rows, and
external payment gateways.

Without disciplined concurrency engineering, concurrent operations trigger insidious bugs:
**race conditions, lost updates, deadlocks, live-locks, thread exhaustion, split-brain writes,
and duplicate billing mutations**. Because these defects depend on arbitrary operating system
scheduling intervals and network latency variations, they rarely reproduce in local development
environments and manifest instead under high production load.

This guide provides an end-to-end engineering reference covering the 11 foundational concurrency
mechanisms—from hardware CPU time-slicing and in-memory locks to asynchronous event loops,
distributed fencing tokens, and network idempotency.

.. contents:: On this page
   :local:
   :depth: 2

---

Hardware and CPU Scheduling Models
==================================

All software concurrency executes on physical CPU cores managed by operating system schedulers.
Understanding the boundary between single-core interleaving and multi-core simultaneous execution
is essential for choosing correct server architectures.

Concept 01: Concurrency vs. Parallelism
---------------------------------------

The terms *concurrency* and *parallelism* are frequently conflated, but they describe
fundamentally distinct runtime execution models:

* **Concurrency is about structure and composition:** It is the composition of independently
  executing processes or tasks. On a single CPU core, concurrency is achieved through rapid
  **time-slicing (preemptive multitasking)**. The OS scheduler allocates brief time quantum
  slices (e.g., 5ms to 20ms) to Task A, pauses it via context switch, runs Task B, and alternates.
  Tasks take turns so rapidly that execution appears simultaneous to external observers, but at any
  exact physical nanosecond, **only one task executes on the hardware**.
* **Parallelism is about simultaneous execution:** It requires **multiple physical CPU cores**.
  Core 1 executes Task A while Core 2 executes Task B at the exact same physical clock cycle.
  Parallelism physically divides computations across hardware units.

.. figure:: assets/concurrency-vs-parallelism-execution-models.svg
   :alt: Architectural comparison showing single-core Concurrency rapidly interleaving time slices of Task A and Task B, versus multi-core Parallelism running Task A on Core 1 and Task B on Core 2 at the exact same instant.
   :align: center
   :width: 100%
   :class: topic-infographic

   Concurrency interleaves tasks on shared cores; Parallelism executes tasks simultaneously on multiple physical cores.

Architectural Implications for Backend Design
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Architectural Trade-Offs: Concurrency vs. Parallelism
   :header-rows: 1
   :widths: 22 39 39

   * - Dimension
     - Concurrency (Interleaved / Cooperative)
     - Parallelism (Hardware Simultaneous)
   * - Primary Workload
     - **I/O-bound operations**: Network sockets, database queries, HTTP API calls, disk reads.
     - **CPU-bound operations**: Cryptography, image resizing, machine learning inference, JSON serialization of massive datasets.
   * - Hardware Needs
     - Operates efficiently on single-core or multi-core virtual machines.
     - Requires multi-core physical CPUs or multi-vCPU instances.
   * - Scaling Strategy
     - Asynchronous non-blocking event loops (Node.js, Python asyncio, Go goroutines).
     - Multi-process worker clustering, multiprocessing pools, or horizontal node scaling.
   * - Bottleneck
     - Context-switch overhead, memory cache misses, thread scheduling queue latency.
     - Memory bus bandwidth, cache coherence protocols (MESI), CPU thermal limits.

.. note::
   As Rob Pike summarized: *"Concurrency is about dealing with lots of things at once.
   Parallelism is about doing lots of things at once."* A concurrent system can execute in
   parallel on multi-core hardware, but concurrency remains architecturally valuable even on a
   single core because it allows I/O latency to be hidden behind active computation.

Concept 02: Race Conditions and Lost Updates
--------------------------------------------

A **race condition** occurs when the correctness of a program depends on the relative timing or
interleaving of multiple execution threads. The most prevalent race condition in backend
engineering is the **Lost Update Problem**, which arises during concurrent **Read-Modify-Write**
cycles on shared state.

.. figure:: assets/race-condition-lost-update-timeline.svg
   :alt: Memory hazard timeline showing Thread A and Thread B reading shared counter at zero, computing increments independently, and both writing one back to memory, causing one increment to silently vanish.
   :align: center
   :width: 100%
   :class: topic-infographic

   The Lost Update hazard: Concurrent read-modify-write cycles cause updates to silently overwrite each other.

The Anatomy of a Lost Update
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Consider two concurrent threads, Thread A and Thread B, incrementing a shared database counter or
in-memory variable initialized to ``counter = 0``:

1. **Time 1 (Thread A Read):** Thread A reads the current value from memory (``0``) into CPU register ``EAX``.
2. **Time 2 (Thread B Read):** Before Thread A writes back, the OS preempts Thread A. Thread B runs,
   reading the identical value from memory (``0``) into its own CPU register ``EBX``.
3. **Time 3 (Thread A Compute & Write):** Thread A resumes, computes ``0 + 1 = 1``, and writes ``1``
   back to the shared memory address.
4. **Time 4 (Thread B Compute & Write):** Thread B computes ``0 + 1 = 1``, and writes ``1`` back to
   the shared memory address, completely overwriting Thread A's modification.

**Outcome:** Two distinct increment operations completed, but ``counter`` equals ``1`` instead of
the expected ``2``. Exactly one update was silently obliterated.

In e-commerce or ticketing systems, this exact sequence causes inventory stockouts and oversold
airline seats: two customers checkout the final remaining seat simultaneously; both requests read
``seats_available = 1``, both decrement to ``0``, and both checkout successfully, selling the same seat twice.

---

In-Memory Synchronization Primitives
====================================

When concurrent threads execute inside the same operating system process, backend runtimes use
synchronization primitives to protect shared memory boundaries and prevent race conditions.

Concepts 03 & 04: Mutex Locks and Deadlocks
-------------------------------------------

A **Mutex** (Mutual Exclusion object) is a synchronization lock that enforces strict single-thread
access to a critical section of code. When Thread A acquires the mutex, it enters the critical
section and executes exclusively. Any subsequent thread (Thread B) attempting to acquire the same
mutex is halted by the operating system and placed into a wait queue until Thread A explicitly
releases the lock.

.. figure:: assets/mutex-lock-and-deadlock-prevention.svg
   :alt: Left side shows a Mutex Lock blocking Thread B outside a critical section while Thread A executes. Right side shows a Deadlock where Thread A holds Lock 1 waiting for Lock 2, while Thread B holds Lock 2 waiting for Lock 1.
   :align: center
   :width: 100%
   :class: topic-infographic

   Mutual exclusion guarantees linear critical path execution; inconsistent lock ordering causes circular wait deadlocks.

The Danger of Deadlocks
~~~~~~~~~~~~~~~~~~~~~~~

While mutexes prevent data corruption, improper lock management introduces **deadlocks**. A deadlock
occurs when two or more threads are permanently blocked, each holding a lock that the other thread
needs to proceed.

A classic deadlock occurs under the following interleaving:

1. Thread A acquires ``Lock 1`` (e.g., User Account A).
2. Thread B acquires ``Lock 2`` (e.g., User Account B).
3. Thread A requests ``Lock 2`` to complete a transfer, but finds it locked by Thread B. Thread A sleeps.
4. Thread B requests ``Lock 1`` to complete an opposite transfer, but finds it locked by Thread A. Thread B sleeps.

Both threads wait indefinitely. The CPU core goes idle, requests time out, connection pools exhaust,
and the server freezes.

Deadlock Prevention: Global Lock Ordering
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To mathematically guarantee deadlock freedom, a system must break at least one of the four
**Coffman conditions** (Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait). In
backend application logic, breaking the **Circular Wait** condition through **Global Lock Ordering**
is the standard architectural solution:

.. code-block:: python

   def transfer_funds(account_from, account_to, amount):
       # Enforce strict, global lock acquisition ordering based on account ID
       first_lock, second_lock = (
           (account_from.lock, account_to.lock)
           if account_from.id < account_to.id
           else (account_to.lock, account_from.lock)
       )

       with first_lock:
           with second_lock:
               account_from.balance -= amount
               account_to.balance += amount

Because all threads acquire locks in identical ascending numerical order (Lock 1 before Lock 2),
a circular dependency graph is impossible.

Concept 05: Counting Semaphores and Permit Pools
------------------------------------------------

While a mutex is binary (allowing exactly 1 thread), a **Counting Semaphore** maintains an internal
counter of available permits, allowing up to $N$ threads to access a shared resource concurrently.

.. figure:: assets/semaphore-permit-pool-lifecycle.svg
   :alt: Counting semaphore with three permits. Threads 1, 2, and 3 hold permits, while Threads 4 and 5 wait in a queue until a finished thread releases its permit.
   :align: center
   :width: 100%
   :class: topic-infographic

   Semaphores throttle access to bounded resource pools by distributing and reclaiming finite permits.

Semaphore Operational Mechanics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Initialization:** The semaphore is instantiated with $N$ permits (e.g., ``permits = 3``).
2. **Acquire (P / wait):** A thread requests a permit via ``acquire()``. If ``permits > 0``, the
   counter decrements by 1 and the thread enters immediately. If ``permits == 0``, the thread blocks
   in a FIFO queue.
3. **Release (V / signal):** When a thread finishes, it calls ``release()``. The counter increments
   by 1, and the operating system wakes the next waiting thread in the queue.

Production Use Cases for Semaphores
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Database Connection Pools:** A database server can handle only 100 concurrent queries before CPU
  thrashing occurs. A semaphore with 100 permits bounds concurrent client queries, queuing excess requests
  safely without overloading the database.
* **Outbound Third-Party Rate Throttling:** When integrating with a third-party payment or credit
  scoring API that permits at most 10 concurrent HTTP requests, a semaphore bounds outgoing network
  connections, preventing 429 Too Many Requests errors.

Concept 06: Atomic Operations and Compare-And-Swap (CAS)
--------------------------------------------------------

Traditional mutex locks require operating system kernel intervention: when a thread blocks, the OS
moves it to a wait queue and performs an expensive context switch (costing 1,000 to 3,000 CPU cycles).
**Atomic operations** bypass operating system locks entirely by using dedicated CPU hardware instructions.

An atomic operation completes in a single, uninterruptible hardware step. The CPU memory bus enforces
cache coherence across all cores, ensuring that no other thread or core can read or modify the memory
address midway through the operation.

.. figure:: assets/compare-and-swap-atomic-state-machine.svg
   :alt: Compare-And-Swap state machine showing Step 1 Read, Step 2 Compute, and Step 3 Hardware CMPXCHG instruction branching into write success on match or retry loop on contention.
   :align: center
   :width: 100%
   :class: topic-infographic

   Compare-And-Swap (CAS) executes lock-free updates by validating memory equality at the physical CPU instruction level.

The Compare-And-Swap (CAS) Algorithm
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The cornerstone of lock-free concurrency is the **Compare-And-Swap (CAS)** primitive (e.g., the
``CMPXCHG`` instruction on x86/x64 architectures):

1. **Step 1 (Read):** The thread reads the target memory address and stores the observed value as
   ``expected_value`` (e.g., ``5``).
2. **Step 2 (Compute):** The thread computes the desired update locally in a CPU register
   (``new_value = 5 + 1 = 6``).
3. **Step 3 (Hardware CAS):** The thread issues the atomic CAS instruction:
   ``CAS(memory_address, expected_value, new_value)``.

   * **Branch A (Match):** If ``*memory_address == expected_value``, the CPU atomically writes
     ``new_value`` into memory and returns ``true``. The update is committed.
   * **Branch B (Mismatch):** If another thread altered ``*memory_address`` in the interim
     (e.g., it is now ``7``), the CAS fails and returns ``false`` without modifying memory.

4. **Retry Loop:** Upon failure, the thread re-reads the new memory value and loops back to Step 1.

Why CAS Matters in Production
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Zero Thread Blocking:** No threads sleep or wake up; no kernel context switches occur.
* **Immunity to Deadlocks:** Because threads never hold exclusive locks, deadlocks are mathematically
  impossible.
* **Foundation of Modern Concurrency:** Java's ``java.util.concurrent.atomic`` (``AtomicInteger``,
  ``AtomicReference``), Go's ``sync/atomic`` package, and high-performance ring buffers (such as the
  LMAX Disruptor) are built entirely on hardware CAS primitives.

---

Server Execution Architectures and Decoupling
=============================================

How a server runtime processes incoming client requests determines its throughput, latency
characteristics, and resource consumption under peak load.

.. _backend-process-thread-async-models:

Execution Units: Processes, Threads, and Async Tasks
-----------------------------------------------------

Processes, threads, and asynchronous tasks describe different execution boundaries. A process
owns an address space and operating-system resources; its threads are the execution paths the OS
schedules. An async task is managed by a language runtime and may share an existing thread with
other tasks. These models can be combined within one service.

For deeper coverage of process address spaces and per-thread state, see
:doc:`Threads and Multithreading <../operating_system/threads_and_multithreading>`.

.. container:: infographic-desktop-layout

   .. figure:: assets/process-thread-async-execution-models.svg
      :alt: Three panels compare processes with separate address spaces that coordinate through IPC, threads with private stacks inside one shared address space, and async tasks yielding during nonblocking I/O so an event loop can run other work.
      :align: center
      :width: 100%
      :class: topic-infographic

      Memory ownership, scheduling, and typical workload fit differ across these execution models.

.. container:: infographic-mobile-layout

   .. figure:: assets/process-thread-async-execution-models-mobile.svg
      :alt: Three panels compare processes with separate address spaces that coordinate through IPC, threads with private stacks inside one shared address space, and async tasks yielding during nonblocking I/O so an event loop can run other work.
      :align: center
      :width: 100%
      :class: topic-infographic

      Memory ownership, scheduling, and typical workload fit differ across these execution models.

The differences that matter when choosing an execution model are:

* **Processes** provide separate address spaces by default, which helps isolate faults and
  independently running workloads. They typically coordinate through inter-process communication
  (IPC), including messages, pipes, sockets, or explicitly shared memory.
* **Threads** share their process's address space and operating-system resources, while keeping
  private execution state such as their stacks and registers. Shared mutable data needs
  synchronization. Whether CPU-heavy threads run in parallel depends on the language runtime and
  hardware.
* **Async tasks** let a runtime manage many units of work over one or more threads. In a common
  event-loop design, a task yields when it is waiting on non-blocking I/O so another task can run.
  Async scheduling alone does not execute CPU-heavy work in parallel; a blocking call can stall the
  event loop.

Choose the boundary that matches the work. Use processes for independent CPU-heavy jobs when the
runtime and available cores support parallel execution, or when stronger fault isolation is needed.
Use a bounded thread pool for blocking libraries or work that must share in-process resources. Use
async tasks when many operations spend time waiting on non-blocking I/O. Services often combine all
three; for pool sizing, queue behavior, and event-loop mechanics, see
:ref:`Thread Pools vs. Event Loops <backend-thread-pools-event-loops>`.

.. _backend-thread-pools-event-loops:

Concept 07: Thread Pools vs. Event Loops
----------------------------------------

Spawning a new operating system thread for every incoming HTTP request (the classic 1-thread-per-connection
model) fails at scale. In Linux and POSIX systems, a single OS thread reserves a dedicated stack of
1MB to 8MB. Spawning 10,000 concurrent threads consumes 10GB to 80GB of RAM purely for thread stacks,
while the OS scheduler expends significant CPU time thrashing between thread contexts.

Backend runtimes solve this using two primary paradigms: **Worker Thread Pools** and
**Asynchronous Event Loops**.

.. figure:: assets/thread-pool-vs-event-loop-runtimes.svg
   :alt: Comparison of a Worker Thread Pool dispatching tasks from a queue to fixed worker threads, versus a Single-Threaded Asynchronous Event Loop multiplexing non-blocking I/O events.
   :align: center
   :width: 100%
   :class: topic-infographic

   Worker Thread Pools allocate fixed threads for blocking operations; Event Loops multiplex non-blocking I/O on a single thread.

Architectural Comparison
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Thread Pools vs. Asynchronous Event Loops
   :header-rows: 1
   :widths: 20 40 40

   * - Feature
     - Worker Thread Pool
     - Asynchronous Event Loop
   * - Execution Model
     - Pre-allocates a fixed pool of $N$ threads (e.g., 50–200). Requests queue until an idle worker thread claims them.
     - A single execution thread continuously loops, registering socket file descriptors with the OS kernel (``epoll`` on Linux, ``kqueue`` on macOS/BSD).
   * - Blocking Behavior
     - Worker threads can safely perform blocking I/O (synchronous database calls, disk reads).
     - **Must never block the main thread.** Any synchronous sleep or heavy computation freezes all concurrent connections.
   * - Concurrency Limit
     - Bounded by the pool size. When all workers are occupied, incoming requests queue and eventually time out.
     - Extremely high (100,000+ simultaneous connections), limited only by available file descriptors and RAM.
   * - Best Fit
     - CPU-bound computations, legacy blocking JDBC/ORM libraries, long synchronous data processing.
     - Highly concurrent, I/O-bound microservices, WebSockets, streaming endpoints, and proxy gateways.
   * - Prominent Implementations
     - Java Spring Boot (Tomcat default), Python Celery, Go worker pools, Ruby Puma.
     - Node.js (libuv), Python FastAPI/Tornado (asyncio), Nginx, Netty, Redis.

Concept 08: Producer-Consumer Pattern
--------------------------------------

Direct synchronous coupling between request ingestion and background execution causes cascading
system failures: if an upstream web service receives a burst of 10,000 requests per second while a
downstream processing service can only handle 1,000 per second, the downstream service exhausts its
threads and crashes.

The **Producer-Consumer Pattern** decouples the execution rates of producers and consumers by
introducing an intermediary **Shared Bounded Buffer (Queue)**.

.. figure:: assets/producer-consumer-buffer-architecture.svg
   :alt: Producer-Consumer pattern showing multiple producers publishing tasks into a bounded shared queue buffer, which absorbs burst pressure while consumers process tasks at a steady rate.
   :align: center
   :width: 100%
   :class: topic-infographic

   The Producer-Consumer pattern decouples execution velocities and absorbs traffic surges through bounded buffering.

Key Architectural Guarantees
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Velocity Decoupling:** Producers (e.g., user-facing HTTP request handlers) push task payloads
   into the queue and return an immediate ``202 Accepted`` response to the client in under 10ms.
   Consumers (background workers) poll the queue and execute long-running tasks (e.g., PDF generation,
   fraud analysis, email delivery) at their own steady ingestion rate.
2. **Backpressure Protection:** In-memory queues must **always be bounded** (e.g., ``max_capacity = 10,000``).
   If producers outpace consumers for an extended period, the bounded buffer fills up, forcing the
   system to apply backpressure: either rejecting new tasks with HTTP 429 / 503, or pausing upstream
   producers until queue space becomes available. Unbounded queues lead to Out-Of-Memory (OOM) crashes.
3. **Queue Implementations:** In-process concurrency uses thread-safe blocking queues (e.g.,
   Java ``ArrayBlockingQueue``, Python ``queue.Queue``, Go channels). Distributed architectures use
   durable message brokers (RabbitMQ, Apache Kafka, AWS SQS, Redis Streams).

---

Distributed State and Concurrency Control
=========================================

In production microservices and clustered server fleets, multiple independent nodes run across
separate physical machines. In-memory locks (mutexes, semaphores, CAS) are powerless across
process boundaries. Distributed coordination requires database-level and network-level concurrency
controls.

Concept 09: Pessimistic vs. Optimistic Locking
----------------------------------------------

When multiple transactions concurrently read and modify the same database rows, database engines
offer two contrasting concurrency control strategies:

.. figure:: assets/pessimistic-vs-optimistic-locking-flow.svg
   :alt: Comparison of Pessimistic Locking using SELECT FOR UPDATE to lock rows immediately, versus Optimistic Locking using version columns to verify non-collision at write time.
   :align: center
   :width: 100%
   :class: topic-infographic

   Pessimistic locking prevents conflicts via exclusive locks; Optimistic locking detects conflicts at write time using version checks.

Pessimistic Locking
~~~~~~~~~~~~~~~~~~~

Pessimistic locking assumes data collisions are frequent and catastrophic. When a transaction reads
a row, it immediately acquires an exclusive row-level lock using ``SELECT ... FOR UPDATE``:

.. code-block:: sql

   -- Transaction 1 acquires exclusive lock on order 101
   BEGIN;
   SELECT id, status, balance FROM orders
   WHERE id = 101
   FOR UPDATE;

   -- Row 101 is locked. Transaction 2 executing the same query BLOCKS here.
   UPDATE orders SET balance = balance - 50 WHERE id = 101;
   COMMIT; -- Lock is released only upon commit or rollback

* **Advantage:** Guarantees zero write collisions; impossible for another transaction to alter the row.
* **Drawback:** Concurrent transactions block and wait in the database engine, degrading throughput
  and risking database deadlocks.

Optimistic Locking
~~~~~~~~~~~~~~~~~~

Optimistic locking assumes data collisions are rare. Transactions read rows freely without acquiring
locks, but include a dedicated ``version`` column:

.. code-block:: sql

   -- Step 1: Read row freely without locks
   SELECT id, balance, version FROM orders WHERE id = 101;
   -- Returned: balance = 100, version = 5

   -- Step 2: Compute update locally (balance = 100 - 50 = 50)

   -- Step 3: Conditional atomic update checking version
   UPDATE orders
   SET balance = 50, version = version + 1
   WHERE id = 101 AND version = 5;

* **Outcome Verification:** The application checks the number of affected rows:

  * If ``rows_affected == 1``, the update succeeded; no other transaction modified the row.
  * If ``rows_affected == 0``, another concurrent transaction updated the row first (bumping its version
    to 6). The current transaction aborts, rolls back, and retries.

* **Advantage:** Maximum read and write throughput; zero database row-level locking.
* **Drawback:** Under high write contention, transactions suffer frequent retries and rollback overhead.

Decision Matrix
~~~~~~~~~~~~~~~

.. list-table:: When to Choose Pessimistic vs. Optimistic Locking
   :header-rows: 1
   :widths: 20 40 40

   * - Criterion
     - Pessimistic Locking (``FOR UPDATE``)
     - Optimistic Locking (``version`` check)
   * - Contention Rate
     - High write contention (e.g., flash sales, limited event seat booking).
     - Low write contention (e.g., user profile updates, blog posts, CRM records).
   * - Read vs. Write Ratio
     - Write-heavy or balanced read/write workflows.
     - Read-heavy (90%+ reads, infrequent concurrent writes).
   * - Cost of Retry
     - High (complex multi-step business logic where re-executing is expensive).
     - Low (cheap, simple calculations where retrying takes under 5ms).
   * - Database Load
     - High lock manager overhead, risk of connection pool starvation.
     - Minimal database locking overhead, scalable across read replicas.

Concept 10: Distributed Locks and Fencing Tokens
------------------------------------------------

When multiple application servers must coordinate exclusive access to a shared external resource
(such as writing an aggregated file to S3 or executing a scheduled singleton job), a distributed lock
coordinator (such as Redis via Redlock, Apache ZooKeeper, or etcd) is deployed.

The Flaw in Naive Distributed Locks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A common distributed lock implementation uses Redis with a time-to-live (TTL) lease:
``SET lock:resource node_id NX PX 30000`` (holding the lock for 30 seconds).

However, as distributed systems researcher Martin Kleppmann demonstrated, **naive distributed locks
are unsafe in asynchronous networks**. Consider this production failure scenario:

1. **Server A** acquires the distributed lock with a 30-second TTL.
2. **Server A** enters a major **Stop-The-World (STW) Garbage Collection pause**, or experiences an
   unresponsive OS page fault, freezing the process for 35 seconds.
3. While Server A is frozen, its 30-second lock lease expires in Redis.
4. **Server B** acquires the now-available lock and safely writes data to shared storage.
5. **Server A** wakes up from its GC pause. Believing it still holds the valid lock, Server A writes
   to shared storage, **corrupting and overwriting Server B's valid data**.

.. figure:: assets/distributed-locks-and-fencing-tokens.svg
   :alt: Distributed locking architecture with Redis/ZooKeeper issuing monotonic fencing tokens. Server A with stale token 42 is rejected by storage, while Server B with token 43 commits.
   :align: center
   :width: 100%
   :class: topic-infographic

   Monotonic fencing tokens protect shared storage against stale writes caused by GC pauses and network lag.

The Solution: Monotonically Increasing Fencing Tokens
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To solve this hazard, the distributed lock manager must issue a **monotonically increasing integer
(fencing token)** every time a lock is granted:

1. When Server A acquires the lock, the lock coordinator issues **Token = 42**.
2. Server A pauses during a GC pause, and its lock lease expires.
3. Server B acquires the lock. The coordinator increments the counter and issues **Token = 43**.
4. Server B sends its write to the storage engine tagged with ``Token: 43``. The storage engine records
   that the highest token processed is ``43``, and accepts the write.
5. Server A wakes up and sends its write tagged with stale ``Token: 42``.
6. The storage engine validates the token:
   $$42 \le 43 \implies \text{REJECT}$$
   Server A's write is rejected with an error, preventing data corruption.

.. tip::
   ZooKeeper zxid numbers, etcd revision numbers, and PostgreSQL sequences serve as natural,
   fault-tolerant monotonic fencing token generators.

Concept 11: Idempotency Keys and Safe Network Retries
-----------------------------------------------------

In distributed networks, communication over TCP/IP is inherently unreliable. When an API client
issues an HTTP ``POST /api/v1/charges`` request to charge a customer $99, the server may process
the payment successfully, but the network drops the HTTP response packet before it reaches the client.

From the client's perspective, the request timed out. The client's automated retry mechanism
re-sends the exact same ``POST /api/v1/charges`` request. Without safeguards, the server processes
the charge a second time, **billing the customer twice ($198 total)**.

.. figure:: assets/api-idempotency-key-deduplication.svg
   :alt: Comparison of an unsafe API retry causing double billing ($198), versus an Idempotency-Key header deduplicating the retry and returning the cached $99 receipt.
   :align: center
   :width: 100%
   :class: topic-infographic

   Idempotency keys guarantee exactly-once mutation semantics across network retries and timeout recoveries.

An operation is **idempotent** if applying it multiple times yields the exact same state and result
as applying it once ($f(f(x)) = f(x)$).

Production Implementation with Idempotency Keys
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To make non-idempotent HTTP methods (``POST``, ``PATCH``) safe for retries, production APIs (such as
Stripe, PayPal, and Adyen) enforce an **Idempotency-Key** HTTP header:

1. **Client Generation:** The client generates a unique UUID v4 (e.g., ``Idempotency-Key: 9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d``)
   and attaches it to the request header.
2. **Atomic Reserve in Server Cache:** The server attempts to atomically store the key in Redis with
   a short TTL (e.g., 2 minutes) using atomic ``SET key "IN_PROGRESS" NX EX 120``:

   * **Key Accepted (First Request):** The server processes the business transaction, executes the
     payment, stores the final HTTP status code and response body in Redis, and returns the response.
   * **Key Found with "IN_PROGRESS":** Another concurrent request with the identical key is actively
     executing. The server rejects the duplicate with HTTP ``409 Conflict``.
   * **Key Found with Cached Response (Retry Request):** The server identifies that this key was
     already successfully processed. **It skips the payment mutation entirely** and immediately
     replays the cached HTTP response body and status code (``200 OK``) to the client.

.. code-block:: python

   import json
   import redis

   r = redis.Redis()

   def process_payment_with_idempotency(idempotency_key: str, amount: int, account_id: str):
       cache_key = f"idempotency:{idempotency_key}"

       # Atomic check-and-reserve
       is_new = r.set(cache_key, "IN_PROGRESS", nx=True, ex=120)

       if not is_new:
           cached = r.get(cache_key)
           if cached == b"IN_PROGRESS":
               return {"error": "Concurrent request in progress"}, 409
           # Return identical cached response from previous successful execution
           return json.loads(cached), 200

       try:
           # Execute actual mutation once
           payment_result = charge_credit_card(account_id, amount)

           # Cache response for 24 hours
           r.set(cache_key, json.dumps(payment_result), ex=86400)
           return payment_result, 200
       except Exception as err:
           # Clear in-progress key on infrastructure error to allow clean retries
           r.delete(cache_key)
           raise err

---

Production Scenarios and Failure Analysis
=========================================

Real-world production environments reveal failure modes that unit tests rarely expose.
The following analyses detail operational edge cases and concrete remediations.

Scenario 1: High-Contention CAS Live-Lock and CPU Spikes
--------------------------------------------------------

Under extreme write contention (e.g., 1,000 threads attempting to increment the same atomic counter
simultaneously), Compare-And-Swap (CAS) retry loops experience **live-lock**. While one thread
succeeds on each loop, 999 threads fail, re-read, re-compute, and retry in tight loops.

* **Symptom:** CPU utilization spikes to 100% across all cores, while effective transaction throughput
  drops to near zero.
* **Remediation 1 (Exponential Backoff with Jitter):** Failed CAS attempts must introduce brief,
  randomized pauses before retrying:
  $$\text{backoff} = \min(\text{max\_backoff}, \text{base} \times 2^{\text{attempt}}) \pm \text{jitter}$$
* **Remediation 2 (Cell Striping / LongAdder):** Java's ``LongAdder`` and distributed metrics counters
  split a single logical counter across an array of independent cells. Each thread hashes its thread ID
  to increment a specific cell without contention. The total sum is aggregated only when reading the counter.

Scenario 2: Event Loop Starvation by CPU-Bound Operations
---------------------------------------------------------

In asynchronous single-threaded runtimes (Node.js, Python asyncio), executing CPU-intensive work on
the main thread starves all concurrent I/O operations.

* **Failure Mode:** A developer adds a synchronous cryptographic hash (e.g., ``bcrypt.hashSync()``)
  or parses a 50MB JSON payload directly inside an async HTTP route.
* **Impact:** The single thread blocks for 300ms computing the hash. During this interval, the event
  loop cannot execute any I/O callbacks. Hundreds of active HTTP connections time out, and health check
  probes fail, prompting Kubernetes to restart the container prematurely.
* **Remediation:** Offload all CPU-bound workloads to a background **Worker Thread Pool** or a separate
  multiprocessing service, keeping the main event loop thread strictly dedicated to non-blocking I/O.

---

Architectural Checklist and Best Practices
==========================================

Apply this operational checklist when designing concurrent backend services:

1. **Classify Workload Characteristics:** Determine whether operations are **I/O-bound** (favoring
   asynchronous event loops and high connection multiplexing) or **CPU-bound** (favoring worker
   thread pools sized to match available physical CPU cores: $N_{\text{threads}} = N_{\text{cores}}$).
2. **Enforce Global Lock Ordering:** Document and strictly enforce lock acquisition hierarchies
   across all services to mathematically eliminate circular wait deadlocks.
3. **Bound Every Queue:** Never initialize an unbounded in-memory queue. Set hard capacity thresholds
   and implement explicit backpressure rejection policies (HTTP 429 / 503).
4. **Prefer Optimistic Locking for Read-Heavy Data:** Use row version numbers (``UPDATE ... WHERE version = :v``)
   for low-contention entities, reserving pessimistic locks (``SELECT ... FOR UPDATE``) strictly for
   high-contention financial transactions and inventory reservations.
5. **Attach Fencing Tokens to Distributed Locks:** Ensure that downstream storage engines validate
   monotonically increasing fencing tokens to reject stale writes from paused or partitioned nodes.
6. **Mandate Idempotency Keys on Mutation Endpoints:** Require an ``Idempotency-Key`` header on all
   payment, order placement, and email dispatch APIs to ensure fault-tolerant retry safety.

---

Verification and Testing
========================

Because concurrency defects depend on non-deterministic thread scheduling, standard unit testing is
insufficient. Use the following diagnostic tools to verify concurrency correctness:

* **ThreadSanitizer (TSan):** Compile C++, Go (``go test -race``), or Rust services with ThreadSanitizer
  enabled. TSan intercepts memory accesses and flags data races during continuous integration testing.
* **Adversarial Concurrency Stress Tests:** Execute automated scripts that fire hundreds of simultaneous
  requests against a single entity using tools like Locust, k6, or JMeter:

  .. code-block:: bash

     # Concurrently fire 50 checkout requests for an item with stock = 1
     seq 1 50 | xargs -n 1 -P 50 curl -s -X POST http://localhost:8000/api/v1/orders \
       -H "Content-Type: application/json" \
       -d '{"item_id": 999, "quantity": 1}'

  Verify that exactly 1 request succeeds (HTTP 200) and 49 requests fail cleanly with HTTP 409 / 422.
* **Database Deadlock Monitoring:** Enable deadlock logging in your database engine to capture the
  competing queries and transaction logs:

  .. code-block:: sql

     -- PostgreSQL: inspect currently blocked queries and lock holders
     SELECT blocked_locks.pid     AS blocked_pid,
            blocking_locks.pid    AS blocking_pid,
            blocked_activity.query AS blocked_statement,
            blocking_activity.query AS current_statement_in_blocking_process
     FROM  pg_catalog.pg_locks         blocked_locks
     JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
     JOIN pg_catalog.pg_locks         blocking_locks
         ON blocking_locks.locktype = blocked_locks.locktype
         AND blocking_locks.database IS NOT DISTINCT FROM blocked_locks.database
         AND blocking_locks.relation IS NOT DISTINCT FROM blocked_locks.relation
         AND blocking_locks.page IS NOT DISTINCT FROM blocked_locks.page
         AND blocking_locks.tuple IS NOT DISTINCT FROM blocked_locks.tuple
         AND blocking_locks.virtualxid IS NOT DISTINCT FROM blocked_locks.virtualxid
         AND blocking_locks.transactionid IS NOT DISTINCT FROM blocked_locks.transactionid
         AND blocking_locks.classid IS NOT DISTINCT FROM blocked_locks.classid
         AND blocking_locks.objid IS NOT DISTINCT FROM blocked_locks.objid
         AND blocking_locks.objsubid IS NOT DISTINCT FROM blocked_locks.objsubid
         AND blocking_locks.pid != blocked_locks.pid
     JOIN pg_catalog.pg_stat_activity blocking_activity ON blocking_activity.pid = blocking_locks.pid
     WHERE NOT blocked_locks.granted;

---

Related Guides
==============

- :doc:`REST API Design Patterns <rest_api_design_patterns>`
  Best practices for API versioning, idempotency keys, rate limiting, and error contracts.
- :doc:`API Architecture Reference <api_architecture>`
  Core HTTP method semantics, safe vs. idempotent methods, and REST constraints.
- :doc:`SQL Transactions, ACID, and Concurrency Control <../sql/transactions_and_concurrency>`
  ACID guarantees, SQL isolation levels (Read Committed, Repeatable Read, Serializable), and MVCC.
- :doc:`Redis Architecture and Data Structures <../system_analysis_and_design/redis>`
  Distributed caching, Redis WATCH/MULTI transactions, and Redlock coordination.
- :doc:`Event-Driven Systems <../system_analysis_and_design/event_driven_systems>`
  Asynchronous messaging, Kafka/RabbitMQ consumer groups, and outbox patterns.
- :doc:`Production Launch Checklist <production_launch_checklist>`
  Pre-launch adversarial verification covering rate limiting, idempotency, and database performance.
