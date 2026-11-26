.. _threads-and-multithreading-guide:

Threads and Multithreading
==========================

Overview
--------

A **thread** is the smallest dispatchable unit of CPU execution within a process.
While a traditional single-threaded process maintains one flow of control, a
**multithreaded process** contains multiple independent threads of execution that
run concurrently (via CPU time-slicing) or in parallel (across multiple CPU cores).

Threads within the same process share the process's memory address space and
operating system resources while retaining their own private execution state.
This lightweight sharing model allows applications to remain responsive, share
in-memory data structures directly, and scale across multi-core hardware with far
lower overhead than spawning separate processes.

.. figure:: assets/process-threads-and-memory-sharing.svg
   :alt: Architectural diagram showing multiple threads (T1, T2, T3) inside a single operating system process sharing Code, Data, Heap, and Open Files while maintaining private Program Counters, CPU Registers, and Stacks, alongside multithreading benefits and a web browser example.
   :align: center
   :width: 100%
   :class: topic-infographic

   Memory sharing inside a multithreaded process: shared Code, Data, Heap, and Open Files vs. per-thread Program Counter, CPU registers, and call stack, illustrated with a browser worker architecture.

Shared vs. Per-Thread State
---------------------------

When the operating system creates multiple threads inside a single process
(for example, ``PID 101`` with threads ``T1``, ``T2``, and ``T3``), resources are
strictly partitioned into shared and private regions:

- **Shared Across All Threads in the Process**:

  - **Code (Text) Section**: Compiled machine instructions of the executable.
  - **Data Section**: Global and static variables.
  - **Heap**: Dynamically allocated objects (``malloc()``, ``new``).
  - **OS Resources**: Open file descriptors, network sockets, signals, and working directory.

- **Private to Each Individual Thread**:

  - **Thread ID (TID)**: Unique identifier for the thread within the kernel or runtime.
  - **Program Counter (PC)**: Address of the next instruction that specific thread will execute.
  - **CPU Register Set**: General-purpose registers, condition flags, and stack pointers.
  - **Private Call Stack**: Function arguments, local variables, and return addresses for that thread's call chain.

Process vs. Thread Comparison
-----------------------------

.. list-table:: Architectural Comparison: Process vs. Thread
   :header-rows: 1
   :widths: 20 40 40

   * - Dimension
     - Process
     - Thread
   * - **Isolation**
     - Strongly isolated; each process has its own private virtual address space protected by the MMU.
     - Shares the parent process's virtual address space; a bug in one thread can corrupt another thread's memory.
   * - **Resource Ownership**
     - Owns independent code, data, heap, file descriptors, and security credentials.
     - Shares code, data, heap, and open files; owns only a TID, PC, registers, and stack.
   * - **Creation & Switch Cost**
     - Higher latency and memory footprint; switching requires updating page tables (``CR3``) and flushing TLBs.
     - Lightweight creation and fast context switching within the same address space without TLB invalidation.
   * - **Inter-Unit Communication**
     - Requires explicit IPC mechanisms (pipes, sockets, message queues, shared memory segments).
     - Direct, high-speed communication via shared heap/global variables (requires synchronization).
   * - **Fault Impact**
     - A crash or segmentation fault terminates only the offending process.
     - An unhandled fatal signal or memory corruption in one thread typically crashes the entire process.

Benefits of Multithreading
--------------------------

1. **Responsiveness**:
   Interactive applications keep the user-interface thread responsive even while
   slow I/O or background tasks execute on separate worker threads.
2. **Resource Sharing**:
   Because threads automatically share heap memory and open descriptors, applications
   avoid duplicating large in-memory caches or setting up explicit kernel IPC channels.
3. **Economy**:
   Allocating virtual memory tables and duplicating resources for a new process
   (e.g., ``fork()``) is significantly more expensive than allocating a thread stack
   and kernel thread descriptor.
4. **Scalability and Parallelism**:
   On multi-core processors, a single-threaded process can utilize at most one core.
   A multithreaded process can execute independent threads simultaneously across
   multiple physical CPU cores.

Real-World Example: Modern Web Browser
--------------------------------------

A modern web browser demonstrates how processes and threads complement each other:

- **Process Isolation**: Browser engines often isolate separate tabs or origins into
  distinct **processes** so a crash or exploit in one tab cannot read memory from
  another tab.
- **Internal Multithreading**: Within an active browser process, specialized threads
  collaborate concurrently:

  - **UI / Main Thread**: Handles mouse clicks, scrolling, and keyboard input without freezing.
  - **Network / Loading Threads**: Fetch HTML, stylesheets, scripts, and media over HTTP sockets.
  - **Rendering & Worker Threads**: Parse DOM trees, composite graphics layers, and run background Web Workers.

User-Level vs. Kernel-Level Threading Models
--------------------------------------------

Operating systems and language runtimes map user-space threads to kernel-scheduled
execution entities (kernel threads) using three classic models:

- **Many-to-One**: Many user-level threads map to a single kernel thread. Thread
  switching happens rapidly in user space, but a blocking system call in one thread
  stalls the entire process and multiple CPU cores cannot be used simultaneously.
- **One-to-One**: Each user-level thread maps directly to a dedicated kernel thread
  (used by Linux ``pthreads`` via ``clone()`` and Windows threads). Provides true
  multi-core parallelism and non-blocking isolation per thread, bounded by kernel
  thread creation limits.
- **Many-to-Many (M:N)**: Multiplexes :math:`M` user-level threads or coroutines
  onto :math:`N` kernel threads (used conceptually by Go's goroutine scheduler and
  user-space async task pools), combining low-cost concurrency with multi-core
  parallelism.

.. note::

   Because threads share mutable heap and global data, concurrent updates without
   coordination introduce **race conditions**. See :doc:`process_synchronization`
   for mutexes, semaphores, and critical-section design.

Related Topics
--------------

- :doc:`index`: Process lifecycle, virtual memory segments, Process Control Blocks (PCBs), and context switching.
- :doc:`process_synchronization`: Race conditions, critical sections, mutexes, and semaphores for multithreaded coordination.
- :doc:`round_robin_scheduling`: Preemptive time-slicing across ready execution units.
- :doc:`../backend/concurrency`: Production backend concurrency models including thread pools, event loops, and lock-free CAS.
