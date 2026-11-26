.. _file-systems-and-io-guide:

File Systems, Disk Scheduling, and I/O Management
=================================================

Overview
--------

A **file system** is the operating system subsystem that organizes, stores,
retrieves, and enforces access controls on persistent data across storage devices
(SSDs, HDDs, NVMe drives, and network shares). Alongside file systems, the **I/O
management** layer abstracts heterogeneous hardware peripherals behind uniform
device drivers, memory buffers, page caches, and asynchronous interrupt handlers.

File Attributes and Directory Structures
----------------------------------------

Every file managed by the OS carries structured metadata attributes:

- **Name**: Human-readable identifier (e.g., ``report.pdf``).
- **Type**: Format classification (regular file, directory, symlink, executable).
- **Size**: Current byte length and allocated block count.
- **Permissions**: Access control bits (read, write, execute; ACLs).
- **Timestamps**: Creation, last modification, and last access timestamps.

Operating systems organize file metadata using **directory structures**:

- **Single-Level Directory**: All files reside inside one flat root namespace.
  Simple to implement, but causes naming collisions and poor scalability when
  multiple users or packages share a system.
- **Tree-Structured Directory**: Files are grouped hierarchically inside nested
  directories (``/bin``, ``/etc``, ``/home/user``), enabling clean isolation,
  relative path traversal, and scalable organization.

File Allocation Methods
-----------------------

Filesystems map logical file offsets onto physical storage blocks using three
classical allocation strategies:

.. figure:: assets/file-allocation-and-directory-structures.svg
   :alt: Diagram comparing Contiguous, Linked, and Indexed disk block allocation methods on the left, alongside Single-Level and Tree-Structured directory hierarchies on the right.
   :align: center
   :width: 100%
   :class: topic-infographic

   Disk block allocation strategies (Contiguous, Linked, and Indexed) paired with Single-Level vs. Tree-Structured directory hierarchies.

.. list-table:: Comparison of File Block Allocation Methods
   :header-rows: 1
   :widths: 18 28 27 27

   * - Method
     - Block Layout
     - Advantages
     - Disadvantages
   * - **Contiguous**
     - Consecutive physical blocks (e.g., ``4, 5, 6, 7``).
     - Fastest sequential and random reads; minimal metadata (start + length).
     - External fragmentation; difficult to grow files in place.
   * - **Linked**
     - Scattered blocks chained by next-block pointers (``4 → 9 → 12 → 15``).
     - Zero external fragmentation; files grow effortlessly.
     - Pointer overhead per block; slow random access (:math:`O(n)` traversal).
   * - **Indexed**
     - A dedicated **index block** (or inode) lists all data block addresses.
     - Fast direct random access; zero external fragmentation.
     - Index block storage overhead for tiny files.

.. note::

   Modern filesystems such as **ext4**, **XFS**, **APFS**, and **NTFS** combine
   **extent trees** (contiguous runs of blocks) with multi-level **indexed inodes**
   to achieve both sequential throughput and fast random access.

Disk Scheduling Algorithms
--------------------------

On mechanical Hard Disk Drives (HDDs), positioning the physical read/write head
over the target cylinder (**seek time**) dominates I/O latency. Disk scheduling
algorithms reorder queued cylinder requests to minimize total head movement:

- **FCFS (First Come First Serve)**: Serves requests strictly in arrival order.
  Fair and simple, but can swing wildly across the platter.
- **SSTF (Shortest Seek Time First)**: Always selects the pending request closest
  to the current head position. Reduces seek distance, but can starve distant
  outer/inner tracks.
- **SCAN (Elevator Algorithm)**: Moves the head in one direction serving all
  requests until reaching the end of the disk, then reverses direction and sweeps
  back.
- **C-SCAN (Circular SCAN)**: Sweeps in one direction only; upon reaching the
  end, jumps back to cylinder ``0`` without servicing requests on the return
  trip, providing more uniform wait times.

.. figure:: assets/disk-scheduling-and-io-management.svg
   :alt: Animated diagram tracing the SCAN (Elevator) disk scheduling algorithm from initial cylinder 53 up to 199 and back down to 14 on top, paired with the five core pillars of operating system I/O management (Device Drivers, Buffering, Caching, Spooling, and Interrupts) on the bottom.
   :align: center
   :width: 100%
   :class: topic-infographic

   SCAN (Elevator) cylinder sweep trace (331 total tracks) paired with the five core operating system I/O management mechanisms.

Worked SCAN Example
~~~~~~~~~~~~~~~~~~~

Suppose a disk with cylinders ``0–199`` has its head initially at **53** moving
toward higher cylinders (``199``), with pending requests
``[98, 183, 37, 122, 14, 124, 65]``:

- **Outbound Sweep (``53 → 199``)**: ``53 → 65 → 98 → 122 → 124 → 183 → 199``
  (distance = :math:`199 - 53 = 146` tracks).
- **Return Sweep (``199 → 14``)**: ``199 → 37 → 14``
  (distance = :math:`199 - 14 = 185` tracks).
- **Total Head Movement**: :math:`146 + 185 = 331` cylinders.

Python Verification: SCAN Seek Distance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   def scan_seek_distance(requests: list[int], head: int, disk_max: int = 199) -> int:
       upper = sorted(r for r in requests if r >= head)
       lower = sorted((r for r in requests if r < head), reverse=True)
       order = upper + [disk_max] + lower
       pos = head
       total = 0
       for target in order:
           total += abs(target - pos)
           pos = target
       print("Order:", " -> ".join(map(str, [head] + order)))
       return total


   if __name__ == "__main__":
       queue = [98, 183, 37, 122, 14, 124, 65]
       print("Total Seek:", scan_seek_distance(queue, head=53))  # 331

HDD vs. SSD Storage Characteristics
-----------------------------------

.. list-table:: Storage Comparison: HDD vs. SSD
   :header-rows: 1
   :widths: 18 41 41

   * - Aspect
     - Hard Disk Drive (HDD)
     - Solid State Drive (SSD / NVMe)
   * - **Mechanism**
     - Mechanical spinning magnetic platters + moving actuator arm.
     - Non-volatile NAND flash memory with zero moving parts.
   * - **Access Latency**
     - Milliseconds (typically ``5–10 ms`` seek + rotational delay).
     - Microseconds (typically ``0.05–0.1 ms``).
   * - **Throughput**
     - ``~100–200 MB/s`` sequential.
     - ``~500 MB/s`` (SATA) up to ``7+ GB/s`` (PCIe Gen4/5 NVMe).
   * - **Durability**
     - Sensitive to mechanical shock and wear on moving parts.
     - Shock-resistant; bounded by flash program/erase write endurance.
   * - **Primary Use Cases**
     - Cold backups, archival object storage, high-capacity bulk media.
     - OS boot volumes, transactional databases, real-time workloads.

I/O Management Mechanisms
-------------------------

Although Solid State Drives eliminate mechanical cylinder seek penalties,
operating system I/O subsystem design still governs overall application throughput
and latency through five core mechanisms:

1. **Device Drivers**: Kernel modules that translate standardized VFS/block I/O
   operations into hardware-specific controller commands (e.g., NVMe submission
   queues, USB packets).
2. **Buffering**: Staging in-flight data in temporary RAM buffers to smooth speed
   mismatches between fast CPUs and slower peripherals or mismatched block sizes.
3. **Caching**: Retaining frequently accessed disk blocks in the OS **page cache**
   in RAM so repeat reads complete in nanoseconds without touching storage.
4. **Spooling**: Queuing jobs onto disk for exclusive, non-shareable slow devices
   (such as network printers) so applications do not block waiting on hardware.
5. **Interrupts (IRQs)**: Asynchronous hardware signals notifying the CPU that a
   DMA transfer has completed, allowing the scheduler to wake blocked processes.

Related Topics
--------------

- :doc:`virtual_memory_and_paging`: Swap backing storage, page faults, and page cache interaction.
- :doc:`system_calls`: File I/O system calls (``openat()``, ``read()``, ``write()``, ``close()``, ``ioctl()``).
- :doc:`kernel_architecture`: How device drivers run in Monolithic, Microkernel, Hybrid, and Modular kernels.
- :doc:`../devops/linux/administration_fundamentals`: Linux storage inspection tools (``lsblk``, ``df``, ``iostat``).
