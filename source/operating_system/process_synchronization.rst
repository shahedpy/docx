.. _process-synchronization-guide:

Process Synchronization, Mutexes, and Semaphores
==================================================

Overview
--------

Concurrent processes and threads frequently share access to in-memory variables,
open files, hardware buffers, and kernel queues. **Process synchronization**
coordinates concurrent execution so that shared state remains consistent regardless
of how the operating system CPU scheduler interleaves threads or schedules them
across multiple cores.

Without synchronization, concurrent read-modify-write operations create **race
conditions** and silent data corruption. Operating systems prevent these hazards by
enforcing **critical-section protocols** backed by synchronization primitives such
as **mutexes** and **semaphores**.

.. note::

   This guide covers operating-system synchronization theory, the Critical Section
   Problem, mutexes, semaphores, and the classic Producer–Consumer bounded buffer.
   For production backend concurrency patterns—including Compare-And-Swap (CAS),
   thread pools, event loops, optimistic locking, and distributed fencing tokens—see
   :doc:`Backend Concurrency and Synchronization <../backend/concurrency>`.

Race Conditions and the Critical Section Problem
------------------------------------------------

A **race condition** occurs when the final outcome of concurrent execution depends
on the arbitrary order in which threads interleave their memory reads and writes.

.. figure:: assets/critical-section-and-race-condition.svg
   :alt: Comparison diagram contrasting an unsynchronized race condition where two concurrent threads lose an update on a shared balance variable against the four-stage Critical Section structure and its three correctness requirements: Mutual Exclusion, Progress, and Bounded Waiting.
   :align: center
   :width: 100%
   :class: topic-infographic

   Unsynchronized race condition (Lost Update) contrasted with the four-stage Critical Section structure and its three mandatory correctness properties.

Why Increments Fail Without Synchronization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An apparently atomic statement such as ``counter += 1`` compiles into three
separate CPU instructions: **load** from RAM into a register, **increment** the
register, and **store** the register back to RAM. If Thread ``T1`` is preempted
after loading ``counter = 0``, Thread ``T2`` can also read ``0``, increment to
``1``, and write ``1``; when ``T1`` resumes, it overwrites ``counter`` with ``1``,
losing an entire update.

The same hazard occurs in financial applications: if two concurrent deposits of
``$50`` execute on a shared balance of ``$100`` without locking, both threads can
read ``100`` and write ``150`` instead of ``200``.

Structure of a Synchronized Process
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **critical section** is any segment of code that accesses or modifies a shared
resource. Every synchronized task partitions its execution into four sections:

1. **Entry Section**: Requests permission to enter the critical section (for
   example, calling ``lock()`` or ``wait()``).
2. **Critical Section**: Executes exclusively while reading or mutating shared
   state.
3. **Exit Section**: Releases permission upon leaving the critical section
   (calling ``unlock()`` or ``signal()``).
4. **Remainder Section**: Performs independent, non-critical computation.

Three Requirements for a Correct Solution
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Any valid solution to the Critical Section Problem must satisfy all three
mathematical criteria:

1. **Mutual Exclusion**:
   At most one process or thread may execute inside the critical section at any
   given instant.
2. **Progress**:
   If no process is executing in the critical section and one or more processes
   wish to enter, only processes not in their remainder sections may participate
   in deciding who enters next, and this selection cannot be postponed
   indefinitely.
3. **Bounded Waiting**:
   After a process submits a request to enter its critical section, there must be
   an upper bound on the number of times other processes are allowed to enter
   their critical sections before that request is granted (preventing starvation).

Synchronization Primitives: Mutex vs. Semaphore
-----------------------------------------------

Operating systems provide two foundational synchronization primitives built atop
hardware atomic instructions (such as ``Test-and-Set`` or ``Compare-and-Swap``)
and kernel wait queues: **Mutexes** and **Semaphores**.

.. figure:: assets/mutex-semaphore-producer-consumer.svg
   :alt: Architectural diagram contrasting Mutex ownership locks and Counting Semaphore signaling counters on the left, paired with the five-step Producer-Consumer bounded buffer semaphore protocol on the right.
   :align: center
   :width: 100%
   :class: topic-infographic

   Mutex ownership locks vs. Counting Semaphore signaling counters, applied to coordinate a bounded Producer–Consumer buffer without race conditions or deadlocks.

Mutex (Mutual Exclusion Lock)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **mutex** is a binary lock (``locked`` or ``unlocked``) designed strictly to
protect critical sections:

- **Operations**: ``lock()`` (acquire) and ``unlock()`` (release).
- **Strict Ownership**: Only the thread that successfully called ``lock()`` is
  permitted to call ``unlock()``. Another thread cannot unlock a mutex on behalf
  of the owner.
- **Blocking Behavior**: If the mutex is already held, contending threads are
  placed in a kernel sleep queue until the owner releases the lock.

Semaphore
~~~~~~~~~

Introduced by Edsger Dijkstra, a **semaphore** is a synchronization primitive
governed by a non-negative integer counter and two indivisible operations:

- **``wait()`` (also called ``P()`` or ``down()``)**: Decrements the counter if it
  is greater than zero; if the counter is zero, the calling thread blocks until
  another thread signals.
- **``signal()`` (also called ``V()`` or ``up()``)**: Increments the counter and
  wakes a waiting thread if any are blocked in the queue.

Semaphores come in two forms:

- **Binary Semaphore**: Counter is constrained to ``0`` or ``1``. Can guard mutual
  exclusion or act as a one-shot event signal between two threads.
- **Counting Semaphore**: Counter ranges from ``0`` to :math:`N`, representing the
  number of identical resource permits available (such as open slots in a buffer or
  connections in a pool).

Mutex vs. Semaphore Comparison
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Comparison: Mutex vs. Semaphore
   :header-rows: 1
   :widths: 20 40 40

   * - Aspect
     - Mutex
     - Semaphore
   * - **Mechanism**
     - Locking mechanism with strict thread ownership.
     - Signaling and counting mechanism with no thread ownership.
   * - **State Range**
     - Binary (locked or unlocked).
     - Integer counter: ``0/1`` (binary) or ``0..N`` (counting).
   * - **Release Rule**
     - Must be unlocked by the exact same thread that acquired it.
     - Any thread can invoke ``signal()`` to notify or replenish permits.
   * - **Primary Use Case**
     - Protecting shared data inside a critical section.
     - Coordinating producer/consumer ordering and throttling bounded resource pools.

Classical Problem: Bounded-Buffer Producer–Consumer
---------------------------------------------------

In the **Producer–Consumer problem**, producer threads append items into a shared
fixed-size buffer of :math:`N` slots while consumer threads remove items. Proper
coordination uses **three semaphores** initialized as:

- ``mutex = 1`` (guards mutual exclusion during buffer pointer updates)
- ``empty = N`` (counts free buffer slots available for producers)
- ``full = 0`` (counts filled slots ready for consumers)

.. code-block:: c

   // Producer Thread
   while (true) {
       item = produce_item();
       wait(empty);       // 1. Wait until at least one slot is free
       wait(mutex);       // 2. Acquire exclusive access to buffer
       append(item);      // 3. Critical Section: insert item
       signal(mutex);     // 4. Release buffer mutex
       signal(full);      // 5. Increment count of filled slots
   }

   // Consumer Thread
   while (true) {
       wait(full);        // 1. Wait until at least one item exists
       wait(mutex);       // 2. Acquire exclusive access to buffer
       item = take();     // 3. Critical Section: remove item
       signal(mutex);     // 4. Release buffer mutex
       signal(empty);     // 5. Increment count of free slots
       consume_item(item);
   }

Common Synchronization Pitfalls
-------------------------------

- **Reversed Wait Order (Deadlock)**: If the producer calls ``wait(mutex)`` before
  ``wait(empty)`` when the buffer is full, the producer holds ``mutex`` while
  sleeping on ``empty``. The consumer cannot enter to drain the buffer because it
  blocks on ``wait(mutex)``, causing an immediate :doc:`deadlock <deadlock>`.
- **Missing ``unlock()`` / ``signal()`` on Error Paths**: Returning early from a
  function or raising an exception without releasing a held mutex leaves every
  waiting thread blocked permanently. Prefer RAII guards or ``with lock:`` blocks.
- **Inconsistent Multi-Lock Ordering**: Acquiring multiple locks in opposite
  sequences across threads creates circular wait deadlocks. Always establish a
  global lock hierarchy.
- **Signaling Before State Update**: Calling ``signal()`` before completing the
  shared buffer update exposes partially initialized data to awakened consumers.

Related Topics
--------------

- :doc:`deadlock`: Coffman conditions, Resource-Allocation Graphs, and lock ordering prevention.
- :doc:`threads_and_multithreading`: Shared process address spaces vs. per-thread stacks and registers.
- :doc:`index`: Interprocess communication (shared memory and message passing).
- :doc:`../backend/concurrency`: Lock-free Compare-And-Swap (CAS), thread pools, event loops, and distributed locks.
