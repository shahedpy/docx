.. _computer-architecture:

Computer System Architecture and Organization
=============================================

.. figure:: assets/computer-system-block-diagram.svg
   :alt: Computer System Block Diagram illustrating the Von Neumann architecture: Input Unit, Central Processing Unit (ALU and Control Unit with Registers), Memory Unit (Primary and Secondary Storage), and Output Unit connected via data, address, and control buses.
   :align: center
   :width: 100%
   :class: topic-infographic

   A computer system takes input, processes instructions through the CPU, stores intermediate and persistent state in memory, and renders results through output devices.

Overview
--------

A **computer system** is an integrated collection of hardware components and
system software that cooperatively accept raw data, process instructions according
to a programmed sequence, store information, and deliver human- or machine-readable
results.

The foundational design of nearly all general-purpose modern computers is based
on the **Von Neumann Architecture** (introduced by mathematician and physicist
John von Neumann in 1945). Its central defining characteristic is the
**stored-program concept**: program instructions and operational data share the
same physical, addressable memory space.

.. _operating-system:

Operating System
~~~~~~~~~~~~~~~~

An **operating system (OS)** is system software that manages hardware resources
and provides common services to applications. It coordinates processes,
memory, files, devices, and network access so programs can use the computer
through controlled interfaces rather than managing hardware directly. For the
dedicated guide covering process lifecycles, memory layout, scheduling, IPC,
and deadlock prevention, see :doc:`Operating System <../operating_system/index>`.

The Four Primary Subsystems
~~~~~~~~~~~~~~~~~~~~~~~~~~~

At a functional level, every computer system consists of four primary subsystems:

1. **Input Unit**: Ingests data and instructions from external users, sensors, or networks.
2. **Central Processing Unit (CPU)**: Interprets and executes machine instructions.
3. **Memory Unit**: Holds instructions, active operational state, and persistent storage.
4. **Output Unit**: Translates internal digital results into human-perceptible or mechanical forms.

These subsystems communicate and exchange data through a shared highway of
conductors known as **system buses**.

The Six Key Functional Units
----------------------------

1. Input Unit
~~~~~~~~~~~~~

The **Input Unit** acts as the sensory interface between the external world and
the digital computer. Humans interact using text, mouse gestures, voice, touch,
or environmental variables; computers operate strictly on discrete binary
voltages (``0`` and ``1``).

Key Responsibilities
^^^^^^^^^^^^^^^^^^^^

* **Accepts external input**: Captures keystrokes, sensor readings, coordinate
  movements, or network packets.
* **Signal conversion**: Encodes human-understandable information into binary
  machine-readable data (such as ASCII/UTF-8 character codes or PCM audio samples).
* **Transmission**: Transfers converted binary streams across the system bus into
  the Memory Unit or directly into CPU registers.

Common Input Devices
^^^^^^^^^^^^^^^^^^^^

* **Keyboards**: Electromechanical switch matrix generating unique binary scancodes.
* **Pointing Devices**: Optical mice, trackpads, and touchscreens providing spatial coordinates.
* **Optical Scanners & Cameras**: Digitizing reflected light patterns into raster images.
* **Microphones**: Analog transducers paired with Analog-to-Digital Converters (ADCs).
* **Sensors**: Thermocouples, accelerometers, gyroscopes, and ambient light meters.

2. Central Processing Unit (CPU)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Central Processing Unit (CPU)** is the computational core and executive
"brain" of the computer system. It reads instructions from memory, interprets
their operational meaning, orchestrates data movement, and performs all arithmetic
and logical calculations.

The CPU houses three essential internal components:

* **Arithmetic Logic Unit (ALU)**: The computational execution engine.
* **Control Unit (CU)**: The operational supervisor and sequence conductor.
* **Internal CPU Registers**: Ultra-fast, microscopic storage cells located directly
  on the silicon processor die.

Key Internal Registers
^^^^^^^^^^^^^^^^^^^^^^

* **Program Counter (PC)**: Holds the memory address of the next instruction to be fetched.
* **Instruction Register (IR)**: Stores the current instruction while it is being decoded and executed.
* **Accumulator (ACC)**: Holds intermediate arithmetic and logical results during computations.
* **Memory Address Register (MAR)**: Holds the physical memory address currently being read from or written to.
* **Memory Data Register (MDR)**: Holds data read from or waiting to be written to memory.
* **Status / Flags Register**: Maintains one-bit condition flags (such as Zero, Carry, Negative, and Overflow).

3. Arithmetic Logic Unit (ALU)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Arithmetic Logic Unit (ALU)** is the specific circuit within the CPU where
actual data transformations occur. When code evaluates an addition or an ``if``
statement condition, the execution takes place inside the ALU.

Functional Capabilities
^^^^^^^^^^^^^^^^^^^^^^^

* **Arithmetic Operations**: Performs fundamental elementary math:
  addition (``+``), subtraction (``-``), multiplication (``*``), and division (``/``).
* **Logical Operations**: Evaluates boolean truth conditions:
  ``AND``, ``OR``, ``NOT``, and ``XOR``.
* **Relational Comparisons**: Tests magnitude relationships:
  equal (``==``), not equal (``!=``), greater than (``>``), and less than (``<``).
* **Bitwise Shifts**: Shifts bits left or right for multiplication/division by
  powers of two, cryptographic hashing, and data packing.
* **Condition Flags**: Sets hardware status flags in the Flags Register based on
  calculation outcomes (e.g., setting the **Zero Flag** if two compared values are identical).

4. Control Unit (CU)
~~~~~~~~~~~~~~~~~~~~

The **Control Unit (CU)** does not execute arithmetic calculations itself; rather,
it acts as the supervisor, coordinator, and traffic controller of the entire
computer system. It ensures instructions execute in strict, synchronized order.

Core Responsibilities
^^^^^^^^^^^^^^^^^^^^^

* **Instruction Fetching**: Coordinates with the Program Counter and system bus to
  retrieve the next instruction from memory into the Instruction Register.
* **Instruction Decoding**: Deconstructs binary opcodes into micro-operations,
  determining what operation needs to be performed and which registers or memory
  addresses are involved.
* **Control Signals**: Issues precise microsecond timing pulses across the Control
  Bus to activate the ALU, open register gates, and signal memory read/write cycles.
* **System Coordination**: Synchronizes data transfer between input devices,
  internal registers, main memory, and output peripherals.
* **Branching & Flow Control**: Adjusts the Program Counter when encountering loops,
  function calls, jumps, or conditional branches.

5. Memory Unit
~~~~~~~~~~~~~~

The **Memory Unit** provides storage capacity for executable program instructions,
active working data, intermediate calculation results, and long-term files.

Computer systems organize memory into a **Memory Hierarchy**, balancing speed,
capacity, volatility, and cost:

.. list-table::
   :widths: 18 16 22 22 22
   :header-rows: 1

   * - Memory Level
     - Typical Latency
     - Typical Capacity
     - Volatility
     - Function
   * - **CPU Registers**
     - ~0.5 – 1 ns
     - A few hundred bytes
     - Volatile
     - Immediate operand storage inside CPU.
   * - **CPU Cache (L1–L3)**
     - 1 – 20 ns
     - Megabytes (e.g., 32 MB)
     - Volatile
     - Buffers frequently accessed memory blocks.
   * - **Primary RAM**
     - 50 – 100 ns
     - Gigabytes (e.g., 16 – 64 GB)
     - Volatile
     - Holds executing processes and operating system.
   * - **Secondary Storage**
     - 10 – 100 µs (SSD)
     - Terabytes (e.g., 1 – 4 TB)
     - Non-Volatile
     - Retains persistent files, databases, and OS.

Primary Memory (Main Memory)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Primary memory is directly accessible by the CPU via the memory address bus:

* **RAM (Random Access Memory)**: High-speed, volatile read-write storage.
  Data is lost when electrical power is removed.

  * *DRAM (Dynamic RAM)*: Uses a transistor-capacitor pair per bit. Requires
    periodic electrical refreshing; used for system main memory.
  * *SRAM (Static RAM)*: Uses a multi-transistor flip-flop circuit. Faster,
    denser, and does not require refreshing; used for high-speed L1/L2/L3 CPU cache.

* **ROM (Read-Only Memory)**: Non-volatile, permanent storage. Retains critical
  initialization instructions across power cycles (such as the UEFI/BIOS bootstrap
  firmware required to boot the operating system).

Secondary Memory (Mass Storage)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Secondary memory provides permanent, non-volatile data storage independent of power:

* **Solid-State Drives (SSD / NVMe)**: Employs high-speed NAND flash memory chips
  with no moving parts, delivering high IOPS and gigabyte-per-second throughput.
* **Hard Disk Drives (HDD)**: Stores magnetized data on spinning mechanical platters,
  delivering cost-effective mass storage for cold backups and archives.
* **Removable Storage**: USB flash drives, optical media, and external SAN/NAS arrays.

6. Output Unit
~~~~~~~~~~~~~~

The **Output Unit** reverses the function of the Input Unit: it takes digital
binary results produced by the CPU and Memory Unit and translates them into
forms that humans can understand or that physical machines can respond to.

Common Output Devices
^^^^^^^^^^^^^^^^^^^^^

* **Display Monitors**: Decodes frame-buffer memory into rasterized pixels across
  HDMI or DisplayPort channels to show text, graphics, and video.
* **Printers & Plotters**: Renders digital text and vector blueprints onto tangible
  hard-copy paper.
* **Audio Speakers & Headphones**: Converts discrete digital audio samples into
  continuous analog voltage waves via Digital-to-Analog Converters (DACs).
* **Projectors**: Projects high-luminance visual displays onto physical presentation screens.
* **Industrial Actuators & Motors**: Converts control bytes into physical motion
  in robotics, CNC manufacturing, and automation hardware.

System Interconnects: The System Buses
--------------------------------------

The distinct units of a computer system communicate across shared physical lines
grouped into three primary **system buses**:

.. list-table::
   :widths: 20 20 60
   :header-rows: 1

   * - Bus Name
     - Direction
     - Function
   * - **Data Bus**
     - Bidirectional
     - Carries the actual data bytes and instruction words between CPU, memory, and I/O devices. The bus width (e.g., 32-bit or 64-bit) determines how much data transfers per clock cycle.
   * - **Address Bus**
     - Unidirectional
     - Carries memory addresses from the CPU to identify which specific byte in RAM or I/O port is targeted. The bus width determines maximum addressable memory ($2^{32} = 4\text{ GB}$, $2^{64} = 16\text{ Exabytes}$).
   * - **Control Bus**
     - Bidirectional
     - Carries synchronization signals, read/write commands, clock pulses, interrupt requests (IRQ), and bus acknowledgments.

The Machine Instruction Execution Cycle
---------------------------------------

Every instruction executed by software (from a simple variable assignment to a
complex machine learning inference) undergoes a repeating four-phase hardware
sequence known as the **Instruction Cycle**:

.. figure:: assets/instruction-cycle-execution-flow.svg
   :alt: Machine Instruction Execution Cycle Diagram illustrating the four hardware phases: Fetch (PC to MAR to IR), Decode (Control Unit), Execute (ALU), and Store (Writeback to registers and RAM), with a continuous execution feedback loop.
   :align: center
   :width: 100%
   :class: topic-infographic

   The hardware instruction execution cycle: the CPU fetches instructions from memory, decodes operation codes, executes arithmetic/logic operations in the ALU, and writes state back to registers and RAM in a continuous loop.

1. **Fetch**:

   * The Control Unit checks the address in the **Program Counter (PC)**.
   * The address is placed on the Address Bus via the **Memory Address Register (MAR)**.
   * The instruction byte is retrieved from memory and copied into the
     **Instruction Register (IR)**.
   * The Program Counter increments to point to the subsequent instruction address.

2. **Decode**:

   * The Control Unit inspects the binary opcode inside the Instruction Register.
   * It determines the operation to perform and identifies any necessary operands
     (registers, literal constants, or memory addresses).

3. **Execute**:

   * The Control Unit signals the **ALU** or registers to carry out the operation
     (e.g., adding two values or evaluating a comparison).

4. **Store (Writeback)**:

   * The computed result is written back to an internal register (like the Accumulator)
     or stored in a primary memory address.

.. legacy-anchor:: why-architecture-matters-to-software-engineers

Architecture Implications for Software Engineering
--------------------------------------------------

Modern high-level languages (Python, Go, Java, TypeScript) abstract away physical
hardware, but software performance is directly constrained by computer architecture:

* **The Von Neumann Bottleneck**: CPU execution speeds (clock cycles measured in
  gigahertz) outstrip memory bus throughput. Code performance is frequently
  limited by the latency of transferring data from RAM to the CPU rather than
  raw compute speed.
* **Memory Locality**: CPUs fetch memory in fixed-size blocks called **cache lines**
  (typically 64 bytes). Code that exhibits strong *temporal locality* (reusing
  recently accessed variables) and *spatial locality* (accessing contiguous array
  elements in memory) runs up to 50× faster than code that fragments memory access.
* **CPU-Bound vs. I/O-Bound Workloads**: When processing compute-heavy algorithms,
  the ALU and CPU cores are saturated. When reading files or issuing network
  requests, the CPU waits on Input/Output units, making asynchronous event loops,
  threading, or multi-processing essential.

Related Topics
--------------

- :doc:`Fundamentals of Programming <fundamentals>`
- :doc:`Structured Programming Language <structured_programming>`
- :doc:`Python <python>`
- :doc:`Go <go>`
- :doc:`Data Structures and Algorithms <../dsa/index>`
