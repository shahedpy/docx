.. _virtual-memory-and-paging-guide:

Virtual Memory, Demand Paging, and Page Replacement
===================================================

Overview
--------

**Virtual memory** separates a process's logical address space from physical RAM
capacity, allowing programs larger than installed physical memory to execute
safely while increasing the degree of multiprogramming. Inactive portions of a
process's address space remain on secondary storage (swap / backing store) until
actually referenced.

Demand Paging and Page Faults
-----------------------------

Under **Demand Paging**, the operating system loads pages into physical RAM frames
lazily—only when a running instruction attempts to access them. Each Page Table
Entry includes a **Valid (Present) Bit**:

- ``Valid = 1``: The page resides in physical RAM; the MMU translates the virtual
  address directly in hardware.
- ``Valid = 0``: The page is not currently mapped in RAM (either on disk or an
  unallocated address). Accessing it triggers a **Page Fault** hardware trap.

.. figure:: assets/demand-paging-and-page-fault-flow.svg
   :alt: Architectural diagram showing a demand-paged Page Table with Valid/Present bits on the left, paired with the eight-step animated Page Fault handling loop from CPU reference and OS trap to disk read, TLB/Page Table update, and instruction restart on the right.
   :align: center
   :width: 100%
   :class: topic-infographic

   Demand paging Page Table Valid/Present bit semantics paired with the eight-step operating system Page Fault handling workflow.

Eight-Step Page Fault Handling Flow
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. The CPU references a virtual memory address.
2. The MMU inspects the Page Table Entry and finds ``Valid Bit = 0``.
3. Hardware raises a synchronous **Page Fault** trap into Kernel Mode.
4. The OS checks the process's memory map to confirm the address is legal. (An
   illegal address terminates the process with a Segmentation Fault.)
5. The kernel locates the missing page block on backing disk storage.
6. The kernel selects a free RAM frame—or evicts a **victim page** using a page
   replacement policy if all frames are occupied.
7. Storage DMA transfers the required page from disk into the physical RAM frame
   (meanwhile, the CPU scheduler dispatches other ready processes).
8. The kernel sets ``Valid Bit = 1``, updates the Page Table and Translation
   Lookaside Buffer (TLB), and **restarts the trapped instruction** seamlessly.

.. note::

   A page fault is **not** inherently a bug or crash—it is a normal operating system
   mechanism for lazy loading and copy-on-write memory allocation.

Page Replacement Algorithms
---------------------------

When physical RAM is full and a page fault occurs, the kernel must select an
existing resident page to evict.

.. figure:: assets/page-replacement-and-thrashing.svg
   :alt: Diagram tracing a 3-frame page replacement example for reference string 1, 2, 3, 1, 4 under FIFO and LRU on top, contrasted with Belady's Anomaly under FIFO on the bottom left and Thrashing causes and mitigations on the bottom right.
   :align: center
   :width: 100%
   :class: topic-infographic

   FIFO vs. LRU 3-frame page replacement trace alongside Belady's Anomaly and working-set thrashing mitigation.

Algorithm Comparison
~~~~~~~~~~~~~~~~~~~~

.. list-table:: Comparison of Page Replacement Algorithms
   :header-rows: 1
   :widths: 16 28 28 28

   * - Algorithm
     - Eviction Strategy
     - Advantages
     - Disadvantages
   * - **FIFO**
     - Evicts the oldest loaded page in memory.
     - Simple FIFO queue implementation; low runtime overhead.
     - Ignores recency/frequency; can evict hot pages and suffers from Belady's anomaly.
   * - **LRU (Least Recently Used)**
     - Evicts the page unused for the longest time.
     - Exploits temporal locality well; immune to Belady's anomaly.
     - Higher tracking overhead (approximated in hardware using reference/access bits).
   * - **Optimal (OPT)**
     - Evicts the page that will not be used for the longest time in the future.
     - Achieves the provably minimum page fault count.
     - Impossible to implement online because future references are unknown; used as a benchmark.

Worked 3-Frame Replacement Example
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Consider ``3`` physical frames and the reference string ``1, 2, 3, 1, 4``:

.. list-table:: FIFO vs. LRU Trace (3 Frames)
   :header-rows: 1
   :widths: 10 12 24 24 30

   * - Step
     - Page
     - FIFO Frames
     - LRU Frames
     - Event
   * - 1
     - ``1``
     - ``[1, -, -]``
     - ``[1, -, -]``
     - Page Fault (cold miss)
   * - 2
     - ``2``
     - ``[1, 2, -]``
     - ``[1, 2, -]``
     - Page Fault (cold miss)
   * - 3
     - ``3``
     - ``[1, 2, 3]``
     - ``[1, 2, 3]``
     - Page Fault (cold miss)
   * - 4
     - ``1``
     - ``[1, 2, 3]``
     - ``[1, 2, 3]``
     - **Hit** (``1`` already in RAM; LRU refreshes ``1``)
   * - 5
     - ``4``
     - ``[4, 2, 3]`` (evicts ``1``)
     - ``[1, 4, 3]`` (evicts ``2``)
     - Page Fault (FIFO evicts oldest ``1``; LRU evicts least-recent ``2``)

Belady's Anomaly
----------------

**Belady's Anomaly** is the counterintuitive phenomenon where giving a process
**more** physical RAM frames causes **more** page faults under FIFO replacement.

For example, running FIFO on the reference string
``1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5`` yields:

- With **3 frames**: **9** page faults
- With **4 frames**: **10** page faults

Algorithms that satisfy the **stack inclusion property**—such as **LRU** and
**Optimal (OPT)**—are mathematically immune to Belady's anomaly.

Thrashing
---------

**Thrashing** occurs when the sum of active processes' **working sets** (the pages
actively referenced within a time window) exceeds available physical RAM. Processes
continuously fault and steal frames from one another, causing the OS to spend nearly
all its time paging to disk while useful CPU utilization collapses.

Mitigation Strategies
~~~~~~~~~~~~~~~~~~~~~

- **Reduce Degree of Multiprogramming**: Suspend or swap out whole processes via
  the medium-term scheduler so remaining processes fit in RAM.
- **Working-Set / Page-Fault Frequency (PFF) Control**: Allocate frames according
  to measured working-set size or halt new admissions when fault rates spike.
- **Increase Physical RAM**: Expand memory capacity to accommodate active working
  sets without swap pressure.

Related Topics
--------------

- :doc:`memory_management`: Logical vs. physical addresses, paging translation, segmentation, and fragmentation.
- :doc:`index`: Process scheduling hierarchies (long-, medium-, and short-term schedulers).
- :doc:`../devops/server_health_checks`: Observing real-world Linux swap thrashing with ``free -h`` and ``vmstat``.
