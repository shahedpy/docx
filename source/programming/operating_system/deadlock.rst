.. _deadlock-guide:

Deadlock
========

Overview
--------

In a multiprogramming and multiprocessing environment, multiple concurrent
processes compete for a finite set of system resources, including CPU time,
physical memory blocks, files, database records, and hardware I/O peripherals.
A **deadlock** is a state where a set of processes is permanently blocked because
each process in the set is holding at least one resource and waiting to acquire
another resource currently held by another process in the same set.

Because every process in the set is waiting for an event (the release of a
resource) that can only be triggered by another waiting process in the set, none
of the processes can ever proceed, finish execution, or release their held
resources without external intervention.

.. note::

   Deadlock is distinct from **starvation** (livelock or indefinite postponement).
   In starvation, a process is perpetually delayed because other higher-priority
   processes continually preempt resources, but the system as a whole makes
   progress. In a deadlock, no process in the deadlocked set makes progress.

Deadlock Characterization
-------------------------

In 1971, computer scientist Edward G. Coffman Jr. formalized that a deadlock
situation can arise if and only if the following four conditions hold
simultaneously (known as the **Coffman conditions**):

1. **Mutual Exclusion**
   At least one resource must be held in a non-shareable mode. Only one process
   at a time can use the resource. If another process requests that resource,
   the requesting process must be delayed until the resource has been released.

2. **Hold and Wait**
   A process must be holding at least one resource and concurrently waiting to
   acquire additional resources that are currently being held by other processes.

3. **No Preemption**
   Resources cannot be forcibly confiscated from a process while it is using
   them. A resource can be released only voluntarily by the holding process
   after it has completed its task.

4. **Circular Wait**
   A closed chain of waiting processes :math:`\{P_0, P_1, \dots, P_n\}` must
   exist such that:

   - :math:`P_0` is waiting for a resource held by :math:`P_1`,
   - :math:`P_1` is waiting for a resource held by :math:`P_2`,
   - :math:`\dots`
   - :math:`P_{n-1}` is waiting for a resource held by :math:`P_n`, and
   - :math:`P_n` is waiting for a resource held by :math:`P_0`.

.. code-block:: text

   +----------------+         Holds R1         +----------------+
   |                | -----------------------> |                |
   |   Process P0   |                          |   Resource R1  |
   |                | <....................... |                |
   +----------------+        Requests R1       +----------------+
          |                                            ^
          | Requests R2                                | Holds R1
          v                                            |
   +----------------+         Holds R2         +----------------+
   |                | <....................... |                |
   |   Resource R2  |                          |   Process P1   |
   |                | -----------------------> |                |
   +----------------+        Requests R2       +----------------+

   Circular dependency: P0 holds R1 and waits for R2; P1 holds R2 and waits for R1.

Resource-Allocation Graphs
--------------------------

Deadlocks can be formally modeled using directed **Resource-Allocation Graphs
(RAGs)**:

- **Vertices**: Divided into two sets:

  - Process nodes :math:`P = \{P_1, P_2, \dots, P_n\}` (represented as circles).
  - Resource type nodes :math:`R = \{R_1, R_2, \dots, R_m\}` (represented as
    rectangles containing dots for each available unit).

- **Directed Edges**:

  - **Request Edge (:math:`P_i \to R_j`)**: Indicates process :math:`P_i` has
    requested an instance of resource type :math:`R_j` and is currently waiting.
  - **Assignment Edge (:math:`R_j \to P_i`)**: Indicates an instance of
    resource type :math:`R_j` has been allocated to process :math:`P_i`.

.. important::

   - If the Resource-Allocation Graph contains **no cycles**, the system is
     guaranteed to be **free of deadlock**.
   - If the graph contains a **cycle** and every resource type in the cycle has
     only **one instance**, a deadlock **definitely exists**.
   - If resource types have **multiple instances**, a cycle indicates the
     *possibility* of deadlock, but does not guarantee it.

Deadlock Handling Strategies
----------------------------

Operating systems and concurrent applications manage deadlocks using four main
strategies:

1. **Deadlock Prevention**
   Imposes structural protocols on how resource requests are made so that at
   least one of the four Coffman conditions can never hold.
2. **Deadlock Avoidance**
   Allows requests dynamically but checks runtime resource-allocation state
   (using algorithms such as Dijkstra's Banker's Algorithm) to ensure the system
   never enters an *unsafe state* that could lead to deadlock.
3. **Deadlock Detection and Recovery**
   Permits the system to enter a deadlocked state, periodically runs detection
   algorithms (e.g., searching for cycles in wait-for graphs), and recovers by
   terminating processes or preempting resources.
4. **Deadlock Ignorance (The Ostrich Algorithm)**
   Ignores the problem entirely, assuming that deadlocks are sufficiently rare
   that the cost of prevention, avoidance, and detection outweighs the occasional
   manual process kill or reboot. Most general-purpose operating systems,
   including Linux and Windows, use this approach for user-space applications.

Deadlock Prevention
-------------------

Deadlock prevention restrains the ways resource requests can be made, ensuring
that at least one of the four necessary conditions cannot occur:

1. Preventing Mutual Exclusion
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The mutual exclusion condition must hold for non-shareable resources:

- **Sharable resources**: Do not require mutual exclusion and cannot cause
  deadlock. For example, multiple processes can safely open a read-only file
  simultaneously.
- **Non-sharable resources**: Hardware devices (printers, tape drives) and exclusive
  write locks cannot be shared without producing incorrect results or corrupted
  state.

.. note::

   Mutual exclusion **cannot be eliminated entirely** because non-sharable
   resources are fundamentally required by physical hardware and concurrent data
   mutation. Prevention must generally target the other three conditions.

2. Preventing Hold and Wait
~~~~~~~~~~~~~~~~~~~~~~~~~~~

To prevent hold and wait, the operating system must guarantee that whenever a
process requests a resource, it does not currently hold any other resources.

- **Protocol 1 (All-or-Nothing Allocation)**:
  Requires each process to request and be allocated all necessary resources
  before beginning execution. If even one resource is unavailable, the process
  receives none and waits.
- **Protocol 2 (Hold-Nothing-Before-Request)**:
  Allows a process to request resources dynamically, but only when it currently
  holds zero resources. If a process holding resources requires additional ones,
  it must release all currently held resources before submitting the new request.

**Trade-offs and Limitations**:

- *Low resource utilization*: Resources allocated early in execution may remain
  idle for long periods before being used.
- *Starvation*: Processes that require multiple popular resources may be forced
  to wait indefinitely if at least one needed resource is always allocated to
  another process.

3. Preventing No Preemption
~~~~~~~~~~~~~~~~~~~~~~~~~~~

To prevent no preemption, the operating system forcibly reclaims resources when
a process cannot proceed:

- **Preemption Protocol**:
  If a process holding some resources requests another resource that cannot be
  immediately allocated to it, the process must release all resources it currently
  holds.
- **State Recovery**:
  The preempted resources are added to the pool of resources for which the
  process is waiting. The process is restarted only when it can successfully
  reacquire both its original resources and the newly requested resources.

**Suitability and Limitations**:

This protocol is effective only for resources whose state can be easily saved
and subsequently restored without side effects, such as CPU registers and
physical memory pages (via page swapping). It cannot be easily applied to
stateful resources such as active database transactions, open network sockets,
or tape drives in mid-write.

4. Preventing Circular Wait
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The most practical and widely implemented prevention strategy is eliminating the
circular-wait condition by imposing a **total ordering** of all resource types:

1. Let :math:`R = \{R_1, R_2, \dots, R_m\}` represent the set of all resource
   types in the system.
2. Define a one-to-one indexing function :math:`F: R \to \mathbb{N}` that assigns
   a unique integer to each resource type:

   - :math:`F(\text{Disk drive}) = 1`
   - :math:`F(\text{Printer}) = 5`
   - :math:`F(\text{Database table lock}) = 10`
   - :math:`F(\text{Network socket}) = 15`

3. **Ordering Rule**:
   Require that each process requests resources in a strictly increasing order
   of enumeration. A process holding resource :math:`R_i` can request resource
   :math:`R_j` if and only if :math:`F(R_j) > F(R_i)`.
   Alternatively, if a process needs a lower-numbered resource, it must first
   release all resources numbered greater than or equal to that resource.

**Mathematical Proof of Prevention**:

Assume a circular wait exists involving processes :math:`\{P_0, P_1, \dots, P_n\}`
and resources :math:`\{R_0, R_1, \dots, R_n\}`:

- :math:`P_0` holds :math:`R_0` and waits for :math:`R_1`, so :math:`F(R_0) < F(R_1)`.
- :math:`P_1` holds :math:`R_1` and waits for :math:`R_2`, so :math:`F(R_1) < F(R_2)`.
- :math:`\dots`
- :math:`P_{n-1}` holds :math:`R_{n-1}` and waits for :math:`R_n`, so :math:`F(R_{n-1}) < F(R_n)`.
- :math:`P_n` holds :math:`R_n` and waits for :math:`R_0`, so :math:`F(R_n) < F(R_0)`.

Combining these inequalities yields:

.. math::

   F(R_0) < F(R_1) < F(R_2) < \dots < F(R_n) < F(R_0)

This implies :math:`F(R_0) < F(R_0)`, which is a logical contradiction.
Therefore, circular wait cannot occur under strict total ordering.

Practical Code Example: Lock Ordering
-------------------------------------

In concurrent application programming, threads frequently encounter deadlocks
when acquiring multiple mutexes in differing order.

Deadlock Vulnerability (Inconsistent Order)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   import threading
   import time

   lock_a = threading.Lock()
   lock_b = threading.Lock()

   def thread_one():
       # Acquires lock_a, then lock_b
       with lock_a:
           time.sleep(0.01)  # Simulates work
           with lock_b:
               print("Thread 1 completed work")

   def thread_two():
       # Acquires lock_b, then lock_a -> CIRCULAR WAIT DEADLOCK
       with lock_b:
           time.sleep(0.01)  # Simulates work
           with lock_a:
               print("Thread 2 completed work")

Deadlock Prevention (Strict Consistent Ordering)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

By establishing a total order (always acquire ``lock_a`` before ``lock_b``),
circular wait is prevented:

.. code-block:: python

   import threading
   import time

   lock_a = threading.Lock()
   lock_b = threading.Lock()

   def thread_one():
       # Adheres to order: lock_a first, then lock_b
       with lock_a:
           time.sleep(0.01)
           with lock_b:
               print("Thread 1 completed work safely")

   def thread_two():
       # Also adheres to order: lock_a first, then lock_b
       with lock_a:
           time.sleep(0.01)
           with lock_b:
               print("Thread 2 completed work safely")

Deadlock Strategy Comparison
----------------------------

.. list-table:: Comparison of Deadlock Handling Approaches
   :header-rows: 1
   :widths: 22 26 26 26

   * - Strategy
     - Mechanism
     - Key Advantage
     - Primary Trade-off
   * - **Prevention**
     - Negates one of the 4 Coffman conditions (e.g., total resource ordering).
     - Provably eliminates deadlock before runtime.
     - Lower resource utilization; requires strict programmer discipline.
   * - **Avoidance**
     - Dynamically evaluates allocation safety (e.g., Banker's Algorithm).
     - Allows flexible request ordering without pre-allocating all resources.
     - Requires advance knowledge of maximum resource claims per process.
   * - **Detection & Recovery**
     - Periodically checks wait-for graphs; aborts or rolls back processes.
     - Maximizes resource concurrency and runtime throughput.
     - Aborting processes wastes computation; rollback requires checkpoints.
   * - **Ignorance**
     - Assumes deadlocks are rare; relies on manual restart or watchdog timer.
     - Zero computational or memory overhead during normal operations.
     - Unresolved deadlocks freeze system components until external intervention.

Related Topics
--------------

- :doc:`index`: The primary Operating System guide covering processes, PCB, context switching, and IPC.
- :doc:`../computer_architecture`: Hardware-level CPU execution, registers, and memory hierarchy.
- :doc:`../../system_analysis_and_design/database`: Database concurrency, locking mechanisms, and deadlock detection.
- :doc:`../../dsa/graph_algorithms`: Graph traversal algorithms, topological sorting, and cycle detection.
