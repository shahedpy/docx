.. _round-robin-scheduling-guide:

Round Robin (RR) Scheduling
===========================

Overview
--------

**Round Robin (RR)** is a preemptive CPU scheduling algorithm designed specifically
for time-sharing and interactive systems. Under Round Robin, every runnable process
in the ready queue receives the CPU for at most a fixed execution window called a
**time quantum** (or **time slice**, denoted :math:`q`). If a process does not
finish within its allocated quantum, a hardware timer interrupt preempts it and
places it at the tail of the circular FIFO ready queue.

.. figure:: assets/round-robin-scheduling-mechanics.svg
   :alt: Diagram showing Round Robin preemptive scheduling with a circular FIFO ready queue, CPU execution for a fixed time quantum q, timer interrupt preemption returning unfinished processes to the tail of the queue, and the performance trade-offs of small versus large time quanta.
   :align: center
   :width: 100%
   :class: topic-infographic

   Round Robin preemptive dispatch cycle using a circular FIFO ready queue and hardware timer interrupts, paired with time quantum sizing trade-offs.

How Round Robin Works
---------------------

1. **Circular FIFO Ready Queue**: New processes are appended to the tail of a FIFO
   ready queue.
2. **Dispatch Head Process**: The scheduler pops the first process from the head
   of the ready queue and sets a hardware interval timer to interrupt after
   :math:`q` time units.
3. **Execute Until Completion or Quantum Expiry**:

   - **Finishes Early (Remaining Burst :math:`\le q`)**: The process voluntarily
     releases the CPU upon calling ``exit()`` or blocking on I/O before the timer
     fires. The scheduler immediately dispatches the next process in the queue.
   - **Quantum Expires (Remaining Burst :math:`> q`)**: The timer fires an interrupt.
     The kernel preempts the running process, saves its context in its PCB, and
     appends it to the tail of the ready queue.

4. **Repeat**: The scheduler picks the next head process until all processes complete.

Choosing the Time Quantum (:math:`q`)
-------------------------------------

Round Robin performance depends heavily on how :math:`q` compares to typical CPU
burst durations and context-switch overhead:

- **Too Small (e.g., :math:`q = 1\text{ ms}`)**:
  Triggers frequent timer interrupts and excessive context switches. The CPU spends
  a significant fraction of clock cycles saving/restoring registers and flushing caches
  instead of executing user instructions.
- **Too Large (e.g., :math:`q \ge \text{maximum burst}`)**:
  Every process finishes within a single quantum without preemption, causing Round
  Robin to degenerate into non-preemptive :doc:`FCFS <fcfs_scheduling>` with poor
  interactive response times.
- **Moderate Quantum (typically :math:`10\text{ ms}` to :math:`100\text{ ms}`)**:
  Balances fast interactive responsiveness with acceptable context-switch overhead
  (ideally keeping context-switch time well below 1–5% of :math:`q`).

Worked Example and Gantt Chart Trace
------------------------------------

Consider three processes arriving at time :math:`t = 0` with a fixed time quantum
:math:`q = 2`:

.. list-table:: Round Robin Example Workload (:math:`q = 2`)
   :header-rows: 1
   :widths: 25 37 38

   * - Process
     - Arrival Time (:math:`AT`)
     - Burst Time (:math:`BT`)
   * - :math:`P_1`
     - 0
     - 7
   * - :math:`P_2`
     - 0
     - 4
   * - :math:`P_3`
     - 0
     - 5

.. figure:: assets/round-robin-gantt-chart-and-timeline.svg
   :alt: Worked Round Robin CPU scheduling example for three processes (P1 burst 7, P2 burst 4, P3 burst 5) arriving at time 0 with time quantum q equals 2, showing the Gantt timeline from t=0 to t=16, completion and waiting metrics, and remaining burst time after each round.
   :align: center
   :width: 100%
   :class: topic-infographic

   Worked Round Robin Gantt chart (q = 2), completion and latency metrics, and round-by-round remaining burst trace.

Round-by-Round Execution Trace
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Round 1 (:math:`t = 0 \to 6`)**:
  - :math:`[0 \to 2]`: :math:`P_1` runs for 2 units (remaining: :math:`7 - 2 = 5`), re-queued.
  - :math:`[2 \to 4]`: :math:`P_2` runs for 2 units (remaining: :math:`4 - 2 = 2`), re-queued.
  - :math:`[4 \to 6]`: :math:`P_3` runs for 2 units (remaining: :math:`5 - 2 = 3`), re-queued.
- **Round 2 (:math:`t = 6 \to 12`)**:
  - :math:`[6 \to 8]`: :math:`P_1` runs for 2 units (remaining: :math:`5 - 2 = 3`), re-queued.
  - :math:`[8 \to 10]`: :math:`P_2` runs for 2 units (remaining: :math:`2 - 2 = 0`) → **:math:`P_2` completes at :math:`CT = 10`**.
  - :math:`[10 \to 12]`: :math:`P_3` runs for 2 units (remaining: :math:`3 - 2 = 1`), re-queued.
- **Round 3 (:math:`t = 12 \to 15`)**:
  - :math:`[12 \to 14]`: :math:`P_1` runs for 2 units (remaining: :math:`3 - 2 = 1`), re-queued.
  - :math:`[14 \to 15]`: :math:`P_3` runs for its final 1 unit (remaining: :math:`1 - 1 = 0`) → **:math:`P_3` completes at :math:`CT = 15`**.
- **Round 4 (:math:`t = 15 \to 16`)**:
  - :math:`[15 \to 16]`: :math:`P_1` runs for its final 1 unit (remaining: :math:`1 - 1 = 0`) → **:math:`P_1` completes at :math:`CT = 16`**.

Calculation Matrix
~~~~~~~~~~~~~~~~~~

.. list-table:: Round Robin Performance Metrics (:math:`q = 2`)
   :header-rows: 1
   :widths: 12 10 10 12 20 20 16

   * - Process
     - :math:`AT`
     - :math:`BT`
     - :math:`CT`
     - :math:`TAT = CT - AT`
     - :math:`WT = TAT - BT`
     - :math:`RT`
   * - :math:`P_1`
     - 0
     - 7
     - 16
     - :math:`16 - 0 = 16`
     - :math:`16 - 7 = 9`
     - 0
   * - :math:`P_2`
     - 0
     - 4
     - 10
     - :math:`10 - 0 = 10`
     - :math:`10 - 4 = 6`
     - 2
   * - :math:`P_3`
     - 0
     - 5
     - 15
     - :math:`15 - 0 = 15`
     - :math:`15 - 5 = 10`
     - 4

- **Average Turnaround Time**: :math:`(16 + 10 + 15) / 3 = 13.67` time units
- **Average Waiting Time**: :math:`(9 + 6 + 10) / 3 = 8.33` time units
- **Average Response Time**: :math:`(0 + 2 + 4) / 3 = 2.00` time units

Benefits and Drawbacks
----------------------

.. list-table:: Trade-offs of Round Robin Scheduling
   :header-rows: 1
   :widths: 50 50

   * - Benefits
     - Drawbacks
   * - **Strict Fairness**: Every ready process receives equal slices of CPU time; no process can monopolize a core.
     - **Context-Switch Overhead**: Frequent timer preemptions consume CPU cycles saving and restoring state.
   * - **Zero Starvation**: With :math:`n` ready processes, each waits at most :math:`(n - 1) \times q` before its next slice.
     - **Sensitivity to :math:`q`**: A poorly chosen quantum either inflates switching overhead or degrades response latency.
   * - **Excellent Response Time**: Ideal for interactive shells, desktops, and time-sharing environments.
     - **Higher Average Turnaround than SJF/SRTF**: Processes with similar burst lengths wait through multiple partial rounds.

Python Reference Implementation
-------------------------------

The following Python script simulates Round Robin scheduling with dynamic queue
insertion and verifies the exact completion times and averages above:

.. code-block:: python

   from collections import deque
   from dataclasses import dataclass
   from typing import List, Tuple


   @dataclass
   class Process:
       pid: str
       arrival_time: int
       burst_time: int
       remaining_time: int = 0
       completion_time: int = 0
       turnaround_time: int = 0
       waiting_time: int = 0
       response_time: int = -1


   def run_round_robin(workload: List[Process], quantum: int) -> None:
       procs = sorted(workload, key=lambda p: p.arrival_time)
       for p in procs:
           p.remaining_time = p.burst_time

       ready_queue: deque[Process] = deque()
       gantt: List[Tuple[str, int, int]] = []
       current_time = 0
       idx = 0
       n = len(procs)
       completed = 0

       while completed < n:
           while idx < n and procs[idx].arrival_time <= current_time:
               ready_queue.append(procs[idx])
               idx += 1

           if not ready_queue:
               next_arrival = procs[idx].arrival_time
               gantt.append(("IDLE", current_time, next_arrival))
               current_time = next_arrival
               continue

           proc = ready_queue.popleft()
           if proc.response_time == -1:
               proc.response_time = current_time - proc.arrival_time

           slice_time = min(quantum, proc.remaining_time)
           start_time = current_time
           current_time += slice_time
           proc.remaining_time -= slice_time
           gantt.append((proc.pid, start_time, current_time))

           while idx < n and procs[idx].arrival_time <= current_time:
               ready_queue.append(procs[idx])
               idx += 1

           if proc.remaining_time > 0:
               ready_queue.append(proc)
           else:
               proc.completion_time = current_time
               proc.turnaround_time = proc.completion_time - proc.arrival_time
               proc.waiting_time = proc.turnaround_time - proc.burst_time
               completed += 1

       print(f"{'Process':<8}{'BT':<6}{'CT':<6}{'TAT':<6}{'WT':<6}{'RT':<6}")
       for p in workload:
           print(
               f"{p.pid:<8}{p.burst_time:<6}{p.completion_time:<6}"
               f"{p.turnaround_time:<6}{p.waiting_time:<6}{p.response_time:<6}"
           )
       print(f"Avg TAT: {sum(p.turnaround_time for p in workload) / n:.2f}")
       print(f"Avg WT : {sum(p.waiting_time for p in workload) / n:.2f}")
       print(f"Avg RT : {sum(p.response_time for p in workload) / n:.2f}")
       print("Gantt  :", " -> ".join(f"{pid}[{s}-{e}]" for pid, s, e in gantt))


   if __name__ == "__main__":
       sample = [
           Process("P1", 0, 7),
           Process("P2", 0, 4),
           Process("P3", 0, 5),
       ]
       run_round_robin(sample, quantum=2)

Related Topics
--------------

- :doc:`fcfs_scheduling`: Non-preemptive FIFO baseline and the convoy effect.
- :doc:`srtf_scheduling`: Preemptive shortest remaining time first scheduling.
- :doc:`priority_and_sjf_scheduling`: Non-preemptive SJF, Priority Scheduling, and aging.
- :doc:`index`: Process states, Process Control Blocks (PCBs), and context switching mechanics.
