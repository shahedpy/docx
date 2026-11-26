.. _priority-and-sjf-scheduling-guide:

Shortest Job First (SJF) and Priority Scheduling
================================================

Overview
--------

While :doc:`First Come First Serve (FCFS) <fcfs_scheduling>` dispatches processes
strictly by arrival order, **Shortest Job First (SJF)** and **Priority
Scheduling** reorder ready processes based on execution cost or operational
urgency. Understanding both algorithms—alongside their shared **starvation**
hazard and **aging** mitigation—completes the classical CPU scheduling foundation
alongside :doc:`SRTF <srtf_scheduling>` and :doc:`Round Robin <round_robin_scheduling>`.

.. figure:: assets/priority-scheduling-and-aging.svg
   :alt: Architectural comparison of Non-Preemptive Shortest Job First (SJF) scheduling and Priority Scheduling, illustrating burst-length ordering, starvation risk for low-priority tasks, and priority aging remediation alongside core scheduling performance metrics.
   :align: center
   :width: 100%
   :class: topic-infographic

   Shortest Job First (SJF) burst-length selection vs. Priority Scheduling with dynamic priority aging to prevent indefinite starvation.

Shortest Job First (Non-Preemptive SJF)
---------------------------------------

**Shortest Job First (SJF)** selects the ready process with the smallest next CPU
burst time. In its **non-preemptive** form, once the dispatcher assigns the CPU
to the shortest available process, that process executes uninterrupted until it
completes its CPU burst or blocks for I/O.

How SJF Works
~~~~~~~~~~~~~

1. Examine all processes currently waiting in the ready queue.
2. Select the process with the minimum CPU burst duration (:math:`BT`). Break ties
   using FCFS arrival order.
3. Run the selected process to completion before re-evaluating the ready queue.

For example, if three processes arrive at :math:`t = 0` with bursts
:math:`P_1 (6)`, :math:`P_2 (2)`, and :math:`P_3 (4)`:

- **Execution order**: :math:`P_2 [0 \to 2] \to P_3 [2 \to 6] \to P_1 [6 \to 12]`
- **Waiting times**: :math:`WT(P_2) = 0`, :math:`WT(P_3) = 2`, :math:`WT(P_1) = 6`
- **Average waiting time**: :math:`(0 + 2 + 6) / 3 = 2.67` time units (compared to
  :math:`(0 + 6 + 8) / 3 = 4.67` under FCFS).

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

- **Optimal Average Waiting Time**: Among all non-preemptive policies when bursts
  are known, SJF yields the minimum possible average waiting time because moving a
  shorter job ahead of a longer job reduces the wait of the shorter job more than
  it increases the wait of the longer job.
- **Burst Prediction Difficulty**: Interactive operating systems do not know future
  CPU burst lengths in advance and must approximate them using **exponential
  averaging** (detailed in :doc:`srtf_scheduling`).
- **Preemptive Variant**: When SJF is allowed to preempt an active process upon the
  arrival of a shorter job, it becomes :doc:`Shortest Remaining Time First (SRTF) <srtf_scheduling>`.

Priority Scheduling
-------------------

Under **Priority Scheduling**, each process is assigned a numeric priority rank,
and the CPU is allocated to the ready process with the highest priority. (By
convention, some kernels treat lower integers such as ``0`` as highest priority,
while others treat higher integers as highest priority.)

Modes of Operation
~~~~~~~~~~~~~~~~~~

- **Non-Preemptive Priority Scheduling**: A newly arrived higher-priority process
  is placed at the head of the ready queue and receives the CPU only after the
  currently running process finishes or yields.
- **Preemptive Priority Scheduling**: If a newly arrived process has strictly
  higher priority than the currently executing process, the kernel immediately
  preempts the active process, saves its PCB state, and dispatches the higher-priority
  task.

.. note::

   SJF is actually a special case of Priority Scheduling where the priority key is
   the inverse of the predicted next CPU burst length.

Starvation and Priority Aging
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Both SJF and Priority Scheduling suffer from **starvation (indefinite blocking)**:
if high-priority (or short) processes continuously enter the ready queue, a
low-priority (or long) process may wait indefinitely without ever receiving CPU time.

The standard kernel solution is **Aging**:

- The scheduler periodically increases the effective priority of every waiting
  process in proportion to the time it has spent waiting in the ready queue.
- Eventually, even the lowest-priority process ages into a high-priority tier and
  is guaranteed execution within a bounded time window.

Scheduling Performance Metrics Summary
--------------------------------------

All CPU scheduling algorithms are evaluated using three core latency formulas:

- **Turnaround Time (:math:`TAT`)**: Total time from process arrival to completion:

  .. math::

     TAT = CT - AT

- **Waiting Time (:math:`WT`)**: Total time spent waiting in the ready queue:

  .. math::

     WT = TAT - BT

- **Response Time (:math:`RT`)**: Time from arrival until the process first gets the CPU:

  .. math::

     RT = T_{\text{first CPU}} - AT

Unified CPU Scheduling Comparison
---------------------------------

.. list-table:: Comparison of Core CPU Scheduling Algorithms
   :header-rows: 1
   :widths: 18 16 32 16 18

   * - Algorithm
     - Preemptive
     - Selection Criterion
     - Starvation
     - Primary Strength
   * - :doc:`FCFS <fcfs_scheduling>`
     - No
     - Earliest arrival time (FIFO)
     - No
     - Simplicity; zero scheduling overhead
   * - **SJF**
     - No
     - Shortest next CPU burst
     - Yes
     - Optimal non-preemptive average waiting time
   * - :doc:`SRTF <srtf_scheduling>`
     - Yes
     - Shortest remaining CPU burst
     - Yes
     - Provably minimal average waiting time
   * - **Priority**
     - Either
     - Highest priority rank (with Aging)
     - Yes (unless aged)
     - Supports urgent real-time and system tasks
   * - :doc:`Round Robin <round_robin_scheduling>`
     - Yes
     - Circular FIFO with fixed quantum :math:`q`
     - No
     - Interactive responsiveness and fairness

Related Topics
--------------

- :doc:`fcfs_scheduling`: Non-preemptive FIFO scheduling and the convoy effect.
- :doc:`srtf_scheduling`: Preemptive shortest-job scheduling, burst estimation formulas, and aging.
- :doc:`round_robin_scheduling`: Time-sliced circular scheduling for interactive fairness.
- :doc:`types_of_operating_systems`: Real-time priority scheduling and priority inheritance protocols.
