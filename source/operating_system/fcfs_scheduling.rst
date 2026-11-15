.. _fcfs-scheduling-guide:

First Come First Serve (FCFS) Scheduling
========================================

Overview
--------

In multiprogrammed and multitasking operating systems, the **short-term CPU
scheduler** decides which ready process in main memory is assigned the central
processing unit (CPU) whenever a core becomes idle. **First Come First Serve
(FCFS)** (sometimes called *First-In, First-Out* or *FIFO scheduling*) is the
oldest, simplest, and most conceptually straightforward CPU scheduling algorithm.

Under FCFS scheduling, processes are dispatched to the CPU strictly in the order
they arrive in the ready queue. The scheduling policy is strictly
**non-preemptive**: once a process gains access to the CPU, it retains exclusive
control until it voluntarily yields execution by issuing a blocking input/output
(I/O) system call or terminates upon finishing its computation.

.. figure:: assets/fcfs-scheduling-mechanics.svg
   :alt: Architectural diagram illustrating First Come First Serve CPU scheduling mechanics: arriving processes enter a First-In First-Out Ready Queue, the short-term dispatcher dequeues the head process, and the CPU core executes the process non-preemptively until completion or I/O yield.
   :align: center
   :width: 100%
   :class: topic-infographic

   Architectural dispatch lifecycle of First Come First Serve (FCFS) scheduling: arriving processes wait in a FIFO ready queue and execute to completion without preemption.

The Real-World Mental Model
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The intuitive behavior of FCFS mirrors human customer service queues:

- **Single-lane toll booth**: Vehicles enter a single lane and must pass
  through in exact arrival sequence. No trailing vehicle can pass a leading
  vehicle, regardless of how fast it could clear the gate.
- **Grocery checkout register**: Customers are served based strictly on who
  arrived at the counter first. A customer buying a single pack of gum must wait
  for a customer ahead with two fully loaded shopping carts.

Key Characteristics
-------------------

FCFS scheduling exhibits several distinct technical properties:

1. **Non-Preemptive Execution**
   The operating system kernel does not maintain an interval timer to interrupt
   a running process. Context switches occur only when the active process issues
   a blocking system call (such as reading from a storage device or awaiting a
   network packet) or calls ``exit()``.

2. **FIFO Queue Data Structure**
   The ready queue is implemented as a standard First-In, First-Out (FIFO) queue
   (typically a linked list of Process Control Blocks). When a new process is
   created or transitions from waiting to ready, its PCB is appended to the tail
   of the queue. When the CPU becomes idle, the scheduler removes the PCB from
   the head of the queue.

3. **Strict Arrival-Based Fairness**
   Priority is determined entirely by arrival timestamp. No process can jump
   ahead in line, eliminating bias toward specific users or execution
   characteristics.

4. **Zero Starvation Guarantee**
   In any finite set of processes where each process has a finite CPU burst time
   and does not enter an infinite loop, every process is guaranteed to execute
   and terminate within finite time.

5. **High Vulnerability to Mixed Workloads**
   FCFS cannot differentiate between short compute-light tasks and long
   compute-heavy tasks. A CPU-bound process with a huge burst time will monopolize
   the processor while short I/O-bound processes accumulate massive waiting times
   behind it—a vulnerability known as the **Convoy Effect**.

Scheduling Mechanics
--------------------

The lifecycle of an FCFS-managed process proceeds through five coordinated
stages:

1. **Arrival & Queue Insertion**
   As processes enter the system (admitted by the long-term scheduler or
   awakened by an I/O device controller interrupt), the kernel initializes their
   Process Control Block (PCB), stamps their **Arrival Time (AT)**, and enqueues
   them at the tail of the Ready Queue.

2. **Dispatcher Selection**
   When the active CPU core becomes available, the short-term scheduler (CPU
   dispatcher) pops the PCB at the head of the ready queue.

3. **Context Switching**
   The dispatcher saves the execution state of any preceding process, restores
   the selected process's program counter, registers, and memory mappings, and
   switches processor execution to user mode.

4. **Uninterrupted Burst Execution**
   The process runs at full CPU speed for its entire **Burst Time (BT)**.
   Because there is no timer preemption, no timer interrupts trigger context
   switches.

5. **State Transition and Yield**
   Execution concludes through either normal completion or voluntary yielding:

   - *Normal Termination*: The process executes its final instruction and
     calls ``exit()``. The kernel marks the process as Terminated, records its
     **Completion Time (CT)**, and reclaims allocated memory.
   - *Voluntary I/O Block*: The process issues a blocking read/write system
     call. The kernel changes its state to Waiting and moves its PCB to the
     appropriate device queue. Once the I/O operation finishes, the device
     signals an interrupt, and the kernel returns the PCB to the tail of the
     Ready Queue.

Performance Metrics and Formulas
--------------------------------

To analyze and compare CPU scheduling algorithms, operating system designers
rely on standard time metrics:

.. list-table:: Fundamental CPU Scheduling Metrics
   :header-rows: 1
   :widths: 22 28 50

   * - Metric
     - Symbol / Formula
     - Definition
   * - **Arrival Time**
     - :math:`AT`
     - The point in time at which a process enters the ready queue and becomes eligible for CPU execution.
   * - **Burst Time**
     - :math:`BT`
     - The duration of CPU time required by the process to complete its execution cycle.
   * - **Completion Time**
     - :math:`CT`
     - The instant on the system clock when the process completes its execution and exits.
   * - **Turnaround Time**
     - :math:`TAT = CT - AT`
     - The total elapsed time between process arrival in the ready queue and its final completion.
   * - **Waiting Time**
     - :math:`WT = TAT - BT`
     - The total amount of time a process spends waiting in the ready queue before receiving CPU execution.
   * - **Response Time**
     - :math:`RT = T_{\text{first CPU}} - AT`
     - The duration from process arrival until the processor first begins executing instructions for that process.

.. note::

   **Waiting Time Identity in Non-Preemptive Schedulers**:
   Because FCFS executes each process to completion without preemption once
   dispatched, a process never returns to the ready queue during a single CPU
   burst. Therefore, the instant a process first receives the CPU is identical to
   the end of its waiting time, making **Response Time equal to Waiting Time**
   (:math:`RT = WT`).

System-Level Averages
~~~~~~~~~~~~~~~~~~~~~

To evaluate the aggregate efficiency of a schedule over a workload of :math:`n`
processes, operating systems evaluate average turnaround and waiting times:

.. math::

   \overline{TAT} = \frac{1}{n} \sum_{i=1}^{n} TAT_i = \frac{1}{n} \sum_{i=1}^{n} (CT_i - AT_i)

.. math::

   \overline{WT} = \frac{1}{n} \sum_{i=1}^{n} WT_i = \frac{1}{n} \sum_{i=1}^{n} (TAT_i - BT_i)

Practical Example and Gantt Chart Analysis
------------------------------------------

Consider the five processes with varying arrival and burst times:

.. list-table:: Workload Process Parameters
   :header-rows: 1
   :widths: 25 35 40

   * - Process
     - Arrival Time (:math:`AT`)
     - Burst Time (:math:`BT`)
   * - :math:`P_1`
     - 0
     - 8
   * - :math:`P_2`
     - 1
     - 4
   * - :math:`P_3`
     - 2
     - 9
   * - :math:`P_4`
     - 3
     - 5
   * - :math:`P_5`
     - 4
     - 2

Execution Trace
~~~~~~~~~~~~~~~

1. **Time :math:`t = 0`**: :math:`P_1` arrives and enters the empty ready queue.
   The CPU is idle, so :math:`P_1` is dispatched immediately.
2. **Times :math:`t = 1, 2, 3, 4`**: :math:`P_2, P_3, P_4,` and :math:`P_5`
   arrive chronologically and are queued behind :math:`P_1` in the order of their
   arrival.
3. **Time :math:`t = 8`**: :math:`P_1` completes its 8 burst units (:math:`CT = 8`).
   The scheduler dispatches :math:`P_2` from the head of the queue.
4. **Time :math:`t = 12`**: :math:`P_2` completes its 4 burst units (:math:`CT = 12`).
   The scheduler dispatches :math:`P_3`.
5. **Time :math:`t = 21`**: :math:`P_3` completes its 9 burst units (:math:`CT = 21`).
   The scheduler dispatches :math:`P_4`.
6. **Time :math:`t = 26`**: :math:`P_4` completes its 5 burst units (:math:`CT = 26`).
   The scheduler dispatches :math:`P_5`.
7. **Time :math:`t = 28`**: :math:`P_5` completes its 2 burst units (:math:`CT = 28`).
   All processes have terminated.

.. figure:: assets/fcfs-gantt-chart-and-timeline.svg
   :alt: Gantt chart timeline and comprehensive performance calculation table for five processes scheduled under First Come First Serve (FCFS), illustrating completion time, turnaround time, waiting time, and system averages.
   :align: center
   :width: 100%
   :class: topic-infographic

   FCFS Gantt chart trace and performance matrix: individual process timelines, turnaround times, waiting times, and derived workload averages.

Calculation Table
~~~~~~~~~~~~~~~~~

Applying the performance formulas to each process:

.. list-table:: FCFS Execution and Performance Matrix
   :header-rows: 1
   :widths: 14 12 12 14 24 24

   * - Process
     - :math:`AT`
     - :math:`BT`
     - :math:`CT`
     - :math:`TAT = CT - AT`
     - :math:`WT = TAT - BT`
   * - :math:`P_1`
     - 0
     - 8
     - 8
     - :math:`8 - 0 = 8`
     - :math:`8 - 8 = 0`
   * - :math:`P_2`
     - 1
     - 4
     - 12
     - :math:`12 - 1 = 11`
     - :math:`11 - 4 = 7`
   * - :math:`P_3`
     - 2
     - 9
     - 21
     - :math:`21 - 2 = 19`
     - :math:`19 - 9 = 10`
   * - :math:`P_4`
     - 3
     - 5
     - 26
     - :math:`26 - 3 = 23`
     - :math:`23 - 5 = 18`
   * - :math:`P_5`
     - 4
     - 2
     - 28
     - :math:`28 - 4 = 24`
     - :math:`24 - 2 = 22`

Performance Derivations
~~~~~~~~~~~~~~~~~~~~~~~

- **Average Turnaround Time**:

  .. math::

     \overline{TAT} = \frac{8 + 11 + 19 + 23 + 24}{5} = \frac{85}{5} = 17.00\text{ time units}

- **Average Waiting Time**:

  .. math::

     \overline{WT} = \frac{0 + 7 + 10 + 18 + 22}{5} = \frac{57}{5} = 11.40\text{ time units}

Notice that process :math:`P_5` requires only **2 units** of CPU time to complete
its entire work, yet it must wait **22 units** in the queue simply because it
arrived four time units after :math:`P_1`. This accumulation of waiting latency
leads directly to the Convoy Effect.

The Convoy Effect
-----------------

The **Convoy Effect** is a significant performance anomaly inherent to FCFS
scheduling. It occurs when a CPU-bound process with a long burst time is
dispatched ahead of several short, I/O-bound processes.

.. figure:: assets/fcfs-convoy-effect.svg
   :alt: Comparative diagram demonstrating the Convoy Effect in FCFS scheduling: a long CPU-bound process arriving first blocks short processes and inflates average waiting time to 20.0 time units, whereas servicing short processes first reduces average waiting time to 2.5 time units.
   :align: center
   :width: 100%
   :class: topic-infographic

   The Convoy Effect in FCFS: a large compute process acts as a bottleneck on a single-lane road, causing cascading latency and device underutilization.

The Device Utilization Dilemma
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The Convoy Effect harms not only waiting times but overall hardware device
concurrency:

1. **Phase 1 (CPU Monopolization)**: The CPU-bound process executes on the CPU
   core for dozens of milliseconds. Meanwhile, the short I/O-bound processes sit
   idly in the ready queue. Because the I/O-bound processes cannot execute their
   initial instructions, they cannot issue their I/O requests. As a result, the
   hard disks, network interfaces, and peripheral controllers sit **completely
   idle**.
2. **Phase 2 (Device Queue Congestion)**: The CPU-bound process finally completes
   its burst and yields the CPU to perform an I/O operation. The waiting short
   processes are rapidly dispatched one after another. Because their CPU bursts
   are minuscule, they quickly issue their respective I/O requests and migrate
   to the device queues.
3. **Phase 3 (CPU Starvation)**: With all short processes now waiting on I/O and
   the CPU-bound process also performing I/O, the ready queue empties and the
   **CPU core sits completely idle**.

This alternating cycle of starved I/O devices followed by an idle CPU creates poor
overall system throughput and low resource utilization.

Quantitative Impact of Process Reordering
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To quantify the cost of the Convoy Effect, compare two arrival scenarios for the
same set of four processes: :math:`P_1 (BT=24)`, :math:`P_2 (BT=3)`, :math:`P_3 (BT=2)`,
and :math:`P_4 (BT=1)`, all arriving at time :math:`t = 0`:

- **Scenario A (Convoy: :math:`P_1` First)**:
  Gantt chart order: :math:`P_1 [0 \to 24] \to P_2 [24 \to 27] \to P_3 [27 \to 29] \to P_4 [29 \to 30]`.
  Waiting times: :math:`WT_1 = 0, WT_2 = 24, WT_3 = 27, WT_4 = 29`.

  .. math::

     \overline{WT}_{\text{Convoy}} = \frac{0 + 24 + 27 + 29}{4} = \frac{80}{4} = 20.0\text{ time units}

- **Scenario B (Optimal: Shortest First)**:
  Gantt chart order: :math:`P_4 [0 \to 1] \to P_3 [1 \to 3] \to P_2 [3 \to 6] \to P_1 [6 \to 30]`.
  Waiting times: :math:`WT_4 = 0, WT_3 = 1, WT_2 = 3, WT_1 = 6`.

  .. math::

     \overline{WT}_{\text{Optimal}} = \frac{0 + 1 + 3 + 6}{4} = \frac{10}{4} = 2.5\text{ time units}

Reordering the processes reduces average waiting time from **20.0** to **2.5**
time units—an **87.5% reduction in latency**—illustrating why modern general-purpose
operating systems employ preemption and priority-based scheduling algorithms.

Advantages and Disadvantages
----------------------------

.. list-table:: Trade-Offs of First Come First Serve Scheduling
   :header-rows: 1
   :widths: 50 50

   * - Advantages
     - Disadvantages
   * - **Minimal Implementation Complexity**: Requires only a standard FIFO linked list or ring buffer queue.
     - **Elevated Average Waiting Time**: High-burst tasks disproportionately delay short tasks, inflating average turnaround latency.
   * - **Negligible Scheduling Overhead**: O(1) enqueue and dequeue operations; requires no complex priority calculations or dynamic weight rebalancing.
     - **Susceptible to Convoy Effect**: Inefficient execution of mixed workloads causes alternating CPU and I/O hardware starvation.
   * - **Zero Starvation**: Guaranteed progress for all jobs as long as every process has a finite execution duration.
     - **Unsuitable for Interactive Systems**: Inability to preempt running code causes unresponsive desktop user interfaces.
   * - **Fairness by Arrival Sequence**: Free from bias or subjective priority penalties; behaves deterministically.
     - **No Priority Awareness**: Urgent emergency tasks or high-priority operating system daemons cannot jump ahead of background jobs.

.. legacy-anchor:: when-to-use-fcfs

FCFS Use Cases
--------------

Despite its limitations in interactive systems, FCFS remains widely used in
domains where simplicity and order matter most:

1. **Batch Processing Systems**
   In mainframe batch environments or high-throughput computing clusters where
   jobs are submitted overnight and processed sequentially without human
   interaction, FCFS eliminates scheduling overhead and ensures equitable
   order-of-submission execution.

2. **Asynchronous Background Task Queues**
   Message brokers and worker task runners (such as Celery, RabbitMQ, Redis Bull,
   and AWS SQS) default to FIFO queuing for tasks like email generation,
   report rendering, and transactional webhooks where order integrity is
   paramount.

3. **Sub-Queue Component in Complex Schedulers**
   Modern schedulers frequently integrate FCFS as a low-level building block:

   - **Round Robin (RR)** uses FCFS ordering to manage processes that share the
     same priority level.
   - **Multilevel Feedback Queue (MLFQ)** schedulers use FCFS within individual
     priority buckets or at the lowest background priority tier.

4. **Resource-Constrained Embedded Controllers**
   Simple microcontrollers (such as 8-bit AVR or PIC chips) lacking hardware
   timer preemption rely on cooperative, non-preemptive FCFS event queues to
   minimize memory footprints.

Python Reference Implementation
-------------------------------

The following Python script models FCFS scheduling, computes exact process
metrics, and prints an ASCII Gantt chart:

.. code-block:: python

   from dataclasses import dataclass
   from typing import List


   @dataclass
   class Process:
       pid: str
       arrival_time: int
       burst_time: int
       completion_time: int = 0
       turnaround_time: int = 0
       waiting_time: int = 0


   def run_fcfs_scheduling(processes: List[Process]) -> None:
       # Sort processes primarily by Arrival Time (FIFO order)
       sorted_procs = sorted(processes, key=lambda p: p.arrival_time)

       current_time = 0
       gantt_trace = []

       for proc in sorted_procs:
           # If CPU was idle prior to arrival, advance clock
           if current_time < proc.arrival_time:
               gantt_trace.append(("IDLE", current_time, proc.arrival_time))
               current_time = proc.arrival_time

           start_time = current_time
           current_time += proc.burst_time
           proc.completion_time = current_time
           proc.turnaround_time = proc.completion_time - proc.arrival_time
           proc.waiting_time = proc.turnaround_time - proc.burst_time
           gantt_trace.append((proc.pid, start_time, current_time))

       # Display Tabular Metrics
       print(f"{'Process':<8}{'AT':<6}{'BT':<6}{'CT':<6}{'TAT':<8}{'WT':<6}")
       print("-" * 40)
       total_tat = 0
       total_wt = 0
       for p in sorted_procs:
           total_tat += p.turnaround_time
           total_wt += p.waiting_time
           print(
               f"{p.pid:<8}{p.arrival_time:<6}{p.burst_time:<6}"
               f"{p.completion_time:<6}{p.turnaround_time:<8}{p.waiting_time:<6}"
           )

       n = len(sorted_procs)
       print("-" * 40)
       print(f"Average Turnaround Time (Avg TAT): {total_tat / n:.2f}")
       print(f"Average Waiting Time    (Avg WT) : {total_wt / n:.2f}\n")

       # Display ASCII Gantt Chart
       print("Gantt Chart:")
       chart_blocks = "".join(f"|  {pid}  " for pid, _, _ in gantt_trace) + "|"
       timeline_ticks = f"{gantt_trace[0][1]}"
       for pid, start, end in gantt_trace:
           timeline_ticks += f"{end:>7}"
       print(chart_blocks)
       print(timeline_ticks)


   if __name__ == "__main__":
       # Workload from the practical example
       workload = [
           Process(pid="P1", arrival_time=0, burst_time=8),
           Process(pid="P2", arrival_time=1, burst_time=4),
           Process(pid="P3", arrival_time=2, burst_time=9),
           Process(pid="P4", arrival_time=3, burst_time=5),
           Process(pid="P5", arrival_time=4, burst_time=2),
       ]

       run_fcfs_scheduling(workload)

Program Output
~~~~~~~~~~~~~~

Running the script reproduces the exact calculations:

.. code-block:: text

   Process AT    BT    CT    TAT     WT    
   ----------------------------------------
   P1      0     8     8     8       0     
   P2      1     4     12    11      7     
   P3      2     9     21    19      10    
   P4      3     5     26    23      18    
   P5      4     2     28    24      22    
   ----------------------------------------
   Average Turnaround Time (Avg TAT): 17.00
   Average Waiting Time    (Avg WT) : 11.40

   Gantt Chart:
   |  P1  ||  P2  ||  P3  ||  P4  ||  P5  |
   0      8     12     21     26     28

Comparison with Other CPU Schedulers
------------------------------------

.. list-table:: CPU Scheduling Algorithms Comparison
   :header-rows: 1
   :widths: 20 18 18 20 24

   * - Algorithm
     - Preemption
     - Complexity
     - Starvation
     - Optimal Use Case
   * - **FCFS**
     - Non-preemptive
     - :math:`O(1)` queue
     - No
     - Batch processing, simple worker queues.
   * - **Shortest Job First (SJF)**
     - Non-preemptive
     - :math:`O(\log n)` heap
     - Yes (long jobs)
     - Minimizing theoretical average waiting time in batch systems.
   * - :doc:`Shortest Remaining Time First (SRTF) <srtf_scheduling>`
     - Preemptive
     - :math:`O(\log n)` heap
     - Yes (long jobs)
     - Workloads with dynamic job arrival and accurate burst estimations.
   * - **Round Robin (RR)**
     - Preemptive
     - :math:`O(1)` queue
     - No
     - General-purpose interactive and time-sharing desktop OS.
   * - **Priority Scheduling**
     - Either
     - :math:`O(\log n)` heap
     - Yes (low priority)
     - Real-time systems and operating system kernel service management.

Summary
-------

- **First Come First Serve (FCFS)** is the foundational CPU scheduling algorithm
  that serves processes strictly in the order they arrive in the ready queue.
- It operates **non-preemptively**: once a process gains the CPU, it runs until
  completion or voluntary I/O yield.
- **Turnaround Time** measures the total time from arrival to exit (:math:`TAT = CT - AT`),
  while **Waiting Time** measures idle queue delay (:math:`WT = TAT - BT`).
- FCFS is susceptible to the **Convoy Effect**, where long CPU bursts force
  short processes to accumulate excessive waiting time, causing both CPU and
  peripheral device underutilization.
- FCFS is ideal for **batch processing** and **asynchronous worker queues**, and
  serves as an internal building block within modern complex schedulers.

Related Topics
--------------

- :doc:`srtf_scheduling`: Preemptive Shortest Remaining Time First mechanics, starvation mitigation via aging, and optimal latency calculations.
- :doc:`index`: Operating system abstractions, process lifecycles, memory layout, and scheduler hierarchies.
- :doc:`deadlock`: Mutual exclusion, resource-allocation graphs, Coffman conditions, and deadlock avoidance.
- :doc:`../programming/computer_architecture`: Central processing unit cores, execution registers, and system buses.
- :doc:`../devops/linux/commands`: Linux process inspection commands (``ps aux``, ``top``, ``htop``, ``chrt``, ``nice``).
