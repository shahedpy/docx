.. _operating-system-guide:

Operating System
================

Overview
--------

An **operating system (OS)** is system software that manages computer hardware,
software resources, and provides common services for computer programs. It acts
as an intermediary between users and computer hardware, translating user and
application requests into hardware instructions. Operating systems are essential
for running applications and managing system resources, including central
processing units (CPUs), physical memory, persistent storage, and input/output
(I/O) devices.

.. toctree::
   :maxdepth: 1
   :caption: Operating System Topics

   introduction_to_operating_systems
   kernel_architecture
   system_calls
   types_of_operating_systems
   threads_and_multithreading
   fcfs_scheduling
   srtf_scheduling
   priority_and_sjf_scheduling
   round_robin_scheduling
   process_synchronization
   deadlock
   memory_management
   virtual_memory_and_paging
   file_systems_and_io

For a comprehensive guide covering foundational definitions, why an OS is needed,
core functional subsystems, dual-mode operation (User vs. Kernel Mode), 5-stage
execution lifecycles, and essential terminology, see
:doc:`Introduction to Operating Systems <introduction_to_operating_systems>`.

Without an operating system, every application program would require custom code
to interact directly with specific processor architectures, disk controllers,
graphics devices, and network cards. The OS abstracts these physical components
into consistent, secure abstractions such as files, virtual memory spaces,
sockets, and processes.

Types of Operating System
-------------------------

Operating systems are categorized by their execution model, user concurrency,
hardware platform, and latency requirements.

For an exhaustive architectural deep-dive into each execution paradigm,
illustrated hardware diagrams, and comparison matrices, see
:doc:`Types of Operating Systems <types_of_operating_systems>`.

1. **Batch Operating System**
   Processes jobs in batches without direct user interaction. Users submit jobs
   to an operator or queue; the operating system groups similar jobs and executes
   them sequentially to maximize throughput on expensive mainframe hardware.

2. **Time-Sharing Operating System**
   Uses rapid CPU scheduling and multiprogramming to allocate small time slices
   (quanta) to each user or task. Multiple users can interact with the system
   simultaneously, giving each user the illusion of a dedicated computer.

3. **Real-Time Operating System (RTOS)**
   Operates under strict timing constraints where correctness depends not only
   on the output value but also on the time at which the output is delivered.
   RTOS platforms are divided into:

   - *Hard real-time*: Missing a deadline constitutes catastrophic system failure
     (e.g., flight avionics, medical pacemakers, anti-lock braking systems).
   - *Soft real-time*: Missing a deadline degrades service quality but does not
     cause fatal failure (e.g., video streaming, audio playback, online gaming).

4. **Distributed Operating System**
   Coordinates a collection of independent, networked computers and presents
   them to users as a unified, single-system image. Computation and data storage
   are distributed across multiple physical nodes to improve fault tolerance and
   computational scalability.

5. **Network Operating System (NOS)**
   Runs on dedicated servers to manage network traffic, file sharing, printer
   queues, user authentication, and network security across a local area network
   (LAN) or wide area network (WAN). Common historical and modern examples
   include Novell NetWare and server editions of Linux and Windows Server.

6. **Embedded Operating System**
   Tailored for resource-constrained microcontrollers and dedicated appliances,
   such as routers, smart thermostats, automobile infotainment systems, and IoT
   sensors. These systems feature minimal memory footprints, fast boot times,
   and deterministic resource usage (e.g., FreeRTOS, VxWorks, Zephyr).

7. **Mobile Operating System**
   Designed specifically for smartphones, tablets, and wearable devices. Mobile
   operating systems incorporate touch-first user interfaces, cellular and Wi-Fi
   power management, sensor integration (GPS, accelerometers), and strict
   application sandboxing (e.g., Android, iOS).

8. **Multiprogramming Operating System**
   Keeps multiple programs loaded in physical memory concurrently. When the
   currently executing program yields the CPU to wait for an I/O operation
   (such as reading a disk or waiting for user input), the operating system
   switches CPU execution to another ready program, preventing processor idle time.

9. **Multiprocessing Operating System**
   Coordinates two or more physical processors or CPU cores within a single
   computer system. By sharing system memory, buses, and peripheral devices,
   a multiprocessing OS executes multiple instructions and processes in true
   parallelism, significantly increasing processing power and resilience against
   individual core failures.

10. **Single-User Operating System**
    Designed to serve one user at any given time. Single-user systems can be
    further classified into:

    - *Single-user, single-tasking*: Executes one program for one user at a time
      (e.g., MS-DOS).
    - *Single-user, multitasking*: Allows a single user to run multiple desktop
      applications simultaneously (e.g., early desktop macOS and Windows).

11. **Multi-User Operating System**
    Enables multiple concurrent users to access computer resources, execute
    programs, and share hardware while strictly enforcing memory isolation, file
    permissions, and user account security (e.g., Linux, Unix, modern Windows
    Server).

.. list-table:: Summary of Operating System Classifications
   :header-rows: 1
   :widths: 24 26 50

   * - OS Type
     - Primary Focus
     - Distinctive Feature
   * - Batch
     - High throughput
     - Processes grouped jobs sequentially without interactive user intervention.
   * - Time-Sharing
     - Low response latency
     - Allocates time slices to give multiple interactive users concurrent access.
   * - Real-Time (RTOS)
     - Deterministic timing
     - Guarantees execution within strict, predictable deadlines.
   * - Distributed
     - Scalability and resilience
     - Unifies multiple networked machines into a single logical system.
   * - Network (NOS)
     - Centralized network services
     - Manages shared storage, network policies, and identity across hosts.
   * - Embedded
     - Resource efficiency
     - Minimal footprint designed for specialized appliances and microcontrollers.
   * - Mobile
     - Battery and sensor management
     - Optimized for touch, wireless communications, and sandboxed app models.
   * - Multiprogramming
     - Maximizing CPU utilization
     - Switches CPU to a ready job whenever the active job waits for I/O.
   * - Multiprocessing
     - True parallel execution
     - Distributes threads and processes across multiple physical CPU cores.
   * - Single-User
     - Personal workstation simplicity
     - Dedicated to one operator, optimizing desktop interface responsiveness.
   * - Multi-User
     - Secure resource sharing
     - Enforces access control and memory protection across multiple user sessions.

Processes
---------

A **process** is a program in execution. While a program is a passive entity
stored on persistent disk as an executable file, a process is an active entity
loaded into main memory (RAM) by the OS **loader**, complete with an allocated
address space, a program counter, processor registers, a unique Process
Identifier (PID), and system resources.

.. list-table:: Program vs. Process Comparison
   :header-rows: 1
   :widths: 18 41 41

   * - Aspect
     - Program
     - Process
   * - **Nature**
     - Passive collection of instructions stored on disk.
     - Active, executing instance of a program in RAM.
   * - **Runtime State**
     - Has no execution state.
     - Maintains dynamic state (New, Ready, Running, Waiting, Terminated).
   * - **Resources**
     - Holds only disk storage space.
     - Allocates CPU time, virtual memory, open files, and I/O handles.
   * - **Existence**
     - Persists independently on disk even when not running.
     - Exists only during execution lifetime from creation to termination.
   * - **Multiplicity**
     - One binary file on disk.
     - Multiple independent processes can run concurrently from the same program.

Execution within a process progresses strictly sequentially. Modern operating
systems manage two classic styles of program execution:

- **Batch system**: Executes background jobs submitted in batches without
  interactive user control, optimizing processor and device utilization.
- **Time-shared system**: Executes user programs interactively, rapidly switching
  between processes so multiple users can interact with their applications
  concurrently.

Process Components
------------------

In a modern operating system with virtual memory, a process's memory layout is
partitioned into distinct functional segments:

.. figure:: assets/process-memory-layout.svg
   :alt: Process Virtual Memory Layout Diagram illustrating the functional segments of an executing operating system process: Stack growing downward from high memory (0xFFFFFFFF), dynamic Heap growing upward, Data and BSS segments, and Text (code) at low memory (0x00000000), with CPU execution context registers (%rsp, %rbp, %rip).
   :align: center
   :width: 100%
   :class: topic-infographic

   Virtual address space architecture of an executing process in virtual memory, showing dynamic growth boundaries and hardware registers.

1. **Text Section**
   Contains the compiled executable machine code instructions. This section is
   typically read-only and shareable across multiple instances of the same
   program.

2. **Program Counter & Registers**
   Reflects the current state of execution. The **program counter (PC)** tracks
   the memory address of the next instruction to be fetched and executed.
   Hardware registers hold temporary operands, status flags, and the current
   stack pointer.

3. **Stack**
   Contains temporary activation records, including function parameters, local
   variables, and caller return addresses. The stack dynamically grows downward
   as functions are invoked and shrinks as functions return.

4. **Data Section**
   Stores global and static variables. It is divided into the initialized data
   segment (variables with explicit starting values) and the uninitialized data
   segment (conventionally called **BSS**, initialized to zero by the OS loader).

5. **Heap**
   Stores memory allocated dynamically at runtime (for example, through
   ``malloc()`` in C or ``new`` in C++ and Java). The heap expands upward toward
   higher memory addresses as memory is allocated, and shrinks as memory is freed.

Process States
--------------

During its lifetime, a process moves through five discrete states depending on
its current execution activity and resource availability:

.. figure:: assets/process-state-transitions.svg
   :alt: State transition diagram illustrating the five operating system process states (New, Ready, Running, Waiting, Terminated) and their transition triggers: Admitted, Scheduler Dispatch, Preemption, I/O or Event Wait, I/O or Event Completion, and Exit.
   :align: center
   :width: 100%
   :class: topic-infographic

   Five-state process lifecycle diagram showing transitions driven by admission, CPU scheduling, timer preemption, blocking I/O, and termination.

1. **New**: The process is being created and its data structures initialized in
   kernel memory.
2. **Ready**: The process is loaded in main memory and waiting to be assigned to
   a processor core by the short-term CPU scheduler.
3. **Running**: Instructions belonging to the process are actively executing on
   a CPU core.
4. **Waiting (Blocked)**: The process cannot execute until an external event or
   I/O operation completes (such as reading from disk, receiving network data,
   or waiting for a child process).
5. **Terminated**: The process has finished execution; its resources are
   reclaimed, leaving only exit accounting records for its parent.

.. list-table:: Process State Transitions
   :header-rows: 1
   :widths: 28 22 50

   * - Transition
     - Trigger
     - Description
   * - New → Ready
     - Admitted
     - The OS accepts the job and allocates memory for its address space.
   * - Ready → Running
     - Scheduler dispatch
     - The short-term CPU scheduler assigns a free core to the process.
   * - Running → Ready
     - Interrupt / Timer expiry
     - The process's time quantum expires or a higher-priority task interrupts it.
   * - Running → Waiting
     - I/O or event wait
     - The process issues a blocking system call or waits for an external event.
   * - Waiting → Ready
     - I/O or event completion
     - The hardware device signals an interrupt; data is available in memory.
   * - Running → Terminated
     - Exit
     - The process executes its final instruction or receives a fatal signal.

Process Control Block (PCB)
---------------------------

The **Process Control Block (PCB)** (also known as a task descriptor or
``task_struct`` in Linux) is the kernel data structure that stores all metadata
needed to manage an individual process. Each process receives its own PCB upon
creation, which is reclaimed when the process terminates:

.. figure:: assets/pcb-and-context-switching.svg
   :alt: Diagram detailing the eight core fields inside a kernel Process Control Block (PCB) alongside the hardware context-switching flow that saves Process P1 state into PCB P1 and restores Process P2 state from PCB P2 on the CPU.
   :align: center
   :width: 100%
   :class: topic-infographic

   Process Control Block (PCB) metadata structure paired with the kernel context-switching pipeline saving and restoring CPU execution state.

- **Process State**: Indicates whether the process is New, Ready, Running,
  Waiting, or Terminated.
- **Process Identifier (PID)**: A unique integer identifying the process within
  the operating system.
- **Program Counter**: The address of the next instruction to execute when the
  process is resumed.
- **CPU Registers**: Includes accumulators, index registers, stack pointers, and
  general-purpose registers that must be preserved during context switches.
- **CPU-Scheduling Information**: Priority level, scheduling queue pointers, and
  budget metrics used by scheduling algorithms.
- **Memory-Management Information**: Value of base and limit registers, page
  tables, or segment tables defining the process's virtual address space.
- **Accounting Information**: Total CPU time consumed, clock limits, job or
  process numbers, and user/group IDs.
- **I/O Status Information**: List of open file descriptors, allocated I/O
  devices, and active network connections.

Context Switching
-----------------

When an interrupt occurs (such as a hardware timer tick or an I/O completion)
or a system call requires yielding the processor, the operating system performs a
**context switch**:

1. Saves the execution context (program counter, processor registers, stack
   pointer) of the currently running process into its PCB.
2. Updates the process state (for example, from Running to Ready or Waiting).
3. Selects another process from the ready queue.
4. Restores the saved register state and memory mapping of the selected process
   from its PCB into the CPU hardware.
5. Sets the program counter to the restored instruction address to resume
   execution.

.. note::

   **Context-switching overhead**: A context switch performs pure administrative
   work; the processor executes no application instructions while switching.
   The duration of a context switch depends heavily on memory speed, hardware
   register count, and whether address translation caches (Translation
   Lookaside Buffers, or TLBs) must be flushed.

Process Scheduling
------------------

Multiprogramming maximizes CPU utilization by maintaining multiple runnable
processes. The operating system utilizes three types of schedulers:

- **Short-Term Scheduler (CPU Scheduler)**: Executes frequently (typically every
  few milliseconds). Selects which process from the ready queue receives the CPU
  next. Must be extremely fast to minimize system overhead.
- **Long-Term Scheduler (Job Scheduler)**: Executes less frequently (seconds or
  minutes). Controls the **degree of multiprogramming** by deciding which jobs
  from persistent storage are admitted into main memory.
- **Medium-Term Scheduler (Swapper)**: Temporarily removes processes from
  physical memory to secondary disk storage (swapping out) when memory pressure
  is high, and later reintroduces them (swapping in) to continue execution.

Processes circulate among specialized kernel queues:

- **Job Queue**: Stores all processes registered in the operating system.
- **Ready Queue**: Stores all processes residing in main memory that are ready
  and waiting for CPU execution.
- **Device Queues**: Stores processes waiting for a specific I/O device (such as
  a disk controller or network interface).

For an in-depth analysis of non-preemptive queue scheduling, Gantt chart
construction, performance metrics, and the convoy effect, see
:doc:`First Come First Serve (FCFS) Scheduling <fcfs_scheduling>`.
For preemptive shortest-job scheduling, dynamic arrival preemption, starvation
mitigation via aging, and optimal average waiting time calculations, see
:doc:`Shortest Remaining Time First (SRTF) Scheduling <srtf_scheduling>`.
For non-preemptive SJF, priority scheduling, and priority aging, see
:doc:`Shortest Job First (SJF) and Priority Scheduling <priority_and_sjf_scheduling>`,
and for circular time-sliced scheduling, see
:doc:`Round Robin (RR) Scheduling <round_robin_scheduling>`.

Multitasking in Mobile Systems
------------------------------

Mobile operating systems handle concurrency under strict battery and memory
constraints:

- **iOS**:
  Prioritizes immediate user interface responsiveness by keeping only one
  application active in the foreground. Background applications are suspended in
  RAM to preserve power. Only specific approved background tasks (such as audio
  playback, location monitoring, push notifications, and background downloads)
  are permitted limited background execution time.
- **Android**:
  Executes foreground and background services independently. Applications rely
  on background services and modern scheduling frameworks (such as
  ``WorkManager``) to perform deferred tasks. Under memory pressure, Android's
  out-of-memory (OOM) killer terminates background processes with lower priority
  scores to protect foreground interactivity.

Process Creation
----------------

Operating systems organize processes in a tree hierarchy where a parent process
spawns child processes, each receiving a unique Process Identifier (PID):

- **Unix/Linux (``fork()`` and ``exec()``)**:

  - ``fork()``: Creates a new child process as an exact duplicate of the parent
    process. Modern kernels use **Copy-On-Write (COW)** so memory pages are
    shared until either process writes to them.
  - ``exec()`` family (e.g., ``execve()``): Replaces the process's memory space
    with a new executable binary, resetting the stack, heap, and instruction
    pointer while preserving file descriptors and process attributes.

- **Windows (``CreateProcess()``)**:
  Creates both a new process and its primary thread in a single system call.
  Unlike Unix's two-step ``fork``/``exec`` model, Windows requires specifying the
  target executable program file and its parameters at invocation time.

Process Termination
-------------------

A process terminates when it finishes executing its instructions or when an
external signal forces its closure:

- **``exit()`` (Unix)**:
  A process voluntarily terminates execution and returns an integer exit status
  to the operating system for its parent to inspect.
- **``abort()`` (Unix)**:
  Abnormally terminates a process, typically triggering a core dump for
  debugging. A parent process can also terminate a child using signals (e.g.,
  ``SIGKILL`` or ``SIGTERM``).
- **``wait()`` / ``waitpid()`` (Unix)**:
  Suspends execution of the parent process until a child process terminates,
  retrieving the child's exit status and allowing the operating system to deallocate
  the child's PCB.

Orphan and Zombie Processes
~~~~~~~~~~~~~~~~~~~~~~~~~~~

When parent and child lifecycles become unsynchronized, two special process
states arise:

- **Zombie Process**:
  A child process that has finished execution (called ``exit()``), but whose
  parent has not yet called ``wait()`` to collect its exit status. The process's
  memory space is freed, but its entry in the kernel process table remains so
  the parent can read the return code. If not reaped, excess zombies exhaust
  available PIDs.
- **Orphan Process**:
  A child process whose parent terminated without waiting for it. The operating
  system resolves orphans by re-parenting them to the system root process
  (``init`` or ``systemd``, PID 1). The root process periodically executes
  ``wait()`` to reap terminated orphans and purge them from the process table.

Interprocess Communication (IPC)
--------------------------------

Processes executing concurrently in an operating system may be independent or
cooperating. Cooperating processes require **Interprocess Communication (IPC)**
mechanisms to share data, synchronize operations, and distribute computation.

IPC Models
~~~~~~~~~~

There are two primary IPC models:

1. **Shared Memory**:
   Communicating processes establish a shared memory region within their virtual
   address spaces. After creation, processes read and write data directly to the
   shared area without kernel intervention, achieving high performance.
   Synchronization (such as mutexes or semaphores) must be handled by application
   code to prevent race conditions.
2. **Message Passing**:
   Processes exchange structured messages using system calls (such as
   ``send()`` and ``receive()``). The operating system kernel manages message
   queuing and delivery. While slower than shared memory due to kernel context
   switches, message passing is simpler to coordinate and works seamlessly
   across networked machines.

Synchronization Models
~~~~~~~~~~~~~~~~~~~~~~

Communication can be blocking or non-blocking:

- **Blocking (Synchronous)**:

  - *Blocking send*: The sending process blocks until the receiving process or
    the message queue acknowledges receipt.
  - *Blocking receive*: The receiving process blocks until a message becomes
    available.

- **Non-blocking (Asynchronous)**:

  - *Non-blocking send*: The sender transmits the message and resumes
    execution immediately without waiting.
  - *Non-blocking receive*: The receiver retrieves a valid message if one is
    present, or receives a null/error indication and continues without waiting.

Buffering Capacities
~~~~~~~~~~~~~~~~~~~~

Messages exchanged through a queue reside in temporary buffers:

- **Zero Capacity**: The queue has a maximum length of zero. The sender must
  block until the receiver is ready to receive the message (known as a
  *rendezvous*).
- **Bounded Capacity**: The queue holds up to a fixed number :math:`n` of
  messages. If the queue is not full, the sender continues without waiting; if
  the queue is full, the sender blocks until buffer space becomes available.
- **Unbounded Capacity**: The queue has unlimited theoretical capacity. The
  sender never blocks when transmitting messages.

Communication in Client-Server Systems
--------------------------------------

Modern operating systems provide several client-server communication mechanisms:

- **Sockets**:
  An endpoint for network communication defined by an IP address concatenated
  with a port number. Sockets provide bidirectional communication across a
  network (using TCP for reliable streams or UDP for datagrams) or locally on
  Unix-like systems via Unix domain sockets.
- **Remote Procedure Calls (RPC)**:
  Abstracts network communication by allowing an application to invoke a
  subroutine on a remote machine as if it were a local function call. Client and
  server **stubs** handle parameter serialization (marshalling) and deserialization
  (unmarshalling).
- **Pipes**:
  A conduit that allows two processes to communicate sequentially:

  - *Ordinary (anonymous) pipes*: Unidirectional channels used between related
    processes (parent and child) that cease to exist once processes close them.
  - *Named pipes (FIFOs)*: Bidirectional conduits that exist as persistent
    entities in the filesystem, accessible by unrelated processes.

Examples of IPC Systems
-----------------------

- **POSIX**:
  Provides shared memory via ``shm_open()``, ``ftruncate()``, and ``mmap()``,
  paired with POSIX semaphores (``sem_open()``) for memory synchronization.
- **Mach Microkernel**:
  All system operations and communications occur through message passing. Every
  task has designated message ports; even kernel system calls are formatted as
  messages sent to kernel task ports.
- **Windows**:
  Uses **Local Procedure Calls (LPC)** and Advanced LPC (ALPC) for high-speed
  message passing between processes on the same system, alongside named pipes
  and mailslots.

Resource Contention and Deadlock
--------------------------------

When multiple concurrent processes execute and compete for finite resources
(such as CPU, memory blocks, files, and database locks), improper synchronization
and allocation ordering can result in **deadlock**—a condition where every
process in a set is permanently blocked waiting for resources held by others in
the set.

For complete coverage of deadlock characterization, the four Coffman conditions,
prevention strategies, and Banker's Algorithm avoidance, see
:doc:`Deadlock <deadlock>`.

Operating System Architecture Map and Key Distinctions
------------------------------------------------------

.. figure:: assets/os-architecture-concept-map.svg
   :alt: Radial concept map connecting the central Operating System kernel hub to its six core domains: Kernel and System Calls, Processes and Threads, CPU Scheduling, Synchronization and Deadlock, Memory and Virtual Memory, and File Systems and I/O Management.
   :align: center
   :width: 100%
   :class: topic-infographic

   Unified Operating System architecture concept map linking the six core engineering domains covered in this curriculum.

Common Architectural Misconceptions to Avoid
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Page Faults Are Not Errors**: A page fault during :doc:`demand paging <virtual_memory_and_paging>` is a normal OS mechanism to load a valid page from disk into RAM—unlike a segmentation fault caused by an illegal memory access.
- **Unsafe State Is Not Deadlock**: An unsafe state in :doc:`Banker's Algorithm <deadlock>` means the OS can no longer guarantee deadlock avoidance, not that a circular wait has already occurred.
- **Threads Share Heap, Never Stacks**: :doc:`Threads <threads_and_multithreading>` share code, globals, heap, and open files within their parent process, while each thread keeps its own Program Counter, CPU registers, and call stack.
- **SJF Optimality Requires Burst Knowledge**: Shortest Job First minimizes average waiting time only when CPU burst lengths are known or accurately estimated in advance.
- **More Frames Do Not Always Help FIFO**: Under :doc:`FIFO page replacement <virtual_memory_and_paging>`, adding RAM frames can trigger **Belady's Anomaly**, whereas LRU and Optimal are immune.

Related Topics
--------------

- :doc:`Introduction to Operating Systems <introduction_to_operating_systems>`: Core concepts, hardware abstraction, 8 major functions, dual-mode execution, and foundational terminology.
- :doc:`Kernel Architecture Models <kernel_architecture>`: Monolithic, Microkernel, Hybrid, and Modular (LKM) kernel designs and trade-offs.
- :doc:`System Calls <system_calls>`: Trap mechanics, the six functional categories of system calls, library wrappers vs. syscalls, and POSIX file I/O traces.
- :doc:`Types of Operating Systems <types_of_operating_systems>`: Comprehensive taxonomy, execution paradigms, hardware parallelism, RTOS determinism, and comparison matrices.
- :doc:`Threads and Multithreading <threads_and_multithreading>`: Shared process memory vs. private thread stacks/registers, threading models, and browser concurrency.
- :doc:`First Come First Serve (FCFS) Scheduling <fcfs_scheduling>`: Non-preemptive queue scheduling, turnaround/waiting formulas, and the convoy effect.
- :doc:`Shortest Remaining Time First (SRTF) Scheduling <srtf_scheduling>`: Preemptive shortest-job scheduling, burst estimation, and optimal waiting times.
- :doc:`Shortest Job First (SJF) and Priority Scheduling <priority_and_sjf_scheduling>`: Burst-ordered dispatch, starvation hazards, and dynamic priority aging.
- :doc:`Round Robin (RR) Scheduling <round_robin_scheduling>`: Circular FIFO queues, time quantum sizing, and Gantt trace analysis.
- :doc:`Process Synchronization, Mutexes, and Semaphores <process_synchronization>`: Race conditions, critical-section criteria, mutex ownership, semaphores, and Producer–Consumer buffers.
- :doc:`Deadlock <deadlock>`: Detailed analysis of Coffman conditions, Resource-Allocation Graphs, prevention mechanisms, and Banker's Algorithm avoidance.
- :doc:`Memory Management <memory_management>`: MMU logical-to-physical translation, contiguous allocation, paging, segmentation, and fragmentation.
- :doc:`Virtual Memory, Demand Paging, and Page Replacement <virtual_memory_and_paging>`: Page fault handling, FIFO/LRU/OPT replacement, Belady's Anomaly, and thrashing.
- :doc:`File Systems, Disk Scheduling, and I/O Management <file_systems_and_io>`: File block allocation, directory trees, SCAN disk scheduling, HDD vs. SSD, and I/O mechanisms.
- :doc:`../programming/computer_architecture`: Central processing unit, memory hierarchy, and hardware buses.
- :doc:`../programming/fundamentals`: Programming language compilation, interpreters, and runtime execution.
- :doc:`../networking/ports`: Network sockets, port allocation, and transport-layer communication.
- :doc:`../devops/linux/commands`: Linux process management commands (``ps``, ``top``, ``kill``).
