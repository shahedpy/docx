.. _system-calls-guide:

System Calls
============

Overview
--------

A **system call** is the controlled programmatic interface and hardware trap
mechanism through which a user-space application requests privileged services from
the operating system kernel.

Because user applications execute in unprivileged **User Mode (Mode Bit = 1)**,
they are strictly prohibited by processor hardware from directly accessing disk
controllers, modifying page tables, allocating physical memory, creating new
processes, or transmitting raw network packets. Whenever a program needs these
capabilities, it must cross the privilege boundary through a system call into
**Kernel Mode (Mode Bit = 0)**.

.. figure:: assets/system-call-execution-and-categories.svg
   :alt: Diagram showing the four-step system call trap lifecycle transitioning between User Mode (Mode Bit 1) and Kernel Mode (Mode Bit 0) for a file read operation, alongside the six standard categories of operating system system calls.
   :align: center
   :width: 100%
   :class: topic-infographic

   System call trap workflow (User Mode to Kernel Mode transition and return) paired with the six functional categories of POSIX and Linux system calls.

How System Calls Execute
------------------------

Most developers do not write raw assembly trap instructions directly. Instead,
programs invoke high-level wrappers provided by the standard C library (such as
``glibc`` or ``musl`` on Linux, or ``ntdll.dll`` on Windows), which handle argument
marshalling and error reporting.

Step-by-Step Trap Lifecycle
~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **User Program Invocation (User Mode, Mode Bit = 1)**:
   The application calls a wrapper function such as ``read(fd, buf, 1024)``. The C
   library places the system call number (e.g., ``__NR_read``) and its arguments
   into architecture-defined CPU registers (e.g., ``%rax``, ``%rdi``, ``%rsi``,
   ``%rdx`` on x86_64).
2. **Hardware Trap Transition (Mode Bit ``1 → 0``)**:
   The wrapper executes a synchronous trap instruction (``syscall`` on x86_64,
   ``svc`` on ARM64). The processor hardware saves the user instruction pointer and
   flags, flips the **Mode Bit from 1 to 0**, switches to the kernel stack, and
   jumps to the kernel's **System Call Handler** via the Interrupt Descriptor Table
   (IDT) or syscall entry vector.
3. **Kernel Validation & Execution (Kernel Mode, Mode Bit = 0)**:
   The kernel looks up the system call number in the **System Call Table**
   (dispatching to ``sys_read``). It verifies that the file descriptor ``fd`` is
   valid, confirms process permissions, ensures the user buffer pointer ``buf`` does
   not overlap protected kernel memory, and performs the requested I/O operation (such
   as reading from the page cache or scheduling an NVMe disk read).
4. **Return to User Mode (Mode Bit ``0 → 1``)**:
   The kernel places the return value (number of bytes read, or ``-1`` with an
   error code) in the return register (``%rax``) and executes ``sysret`` or
   ``iret``. The CPU flips the **Mode Bit back to 1**, restores user registers, and
   resumes execution right after the wrapper call.

Library Functions vs. System Calls
----------------------------------

Not every function called from a C, Python, or Go program is a system call:

- **Pure User-Space Library Functions**: Functions such as ``strlen()``, ``memcpy()``,
  ``abs()``, and ``sin()`` operate entirely on data already inside the process's
  virtual memory. They execute in User Mode with zero kernel traps.
- **Buffered Library Wrappers**: Functions in the C standard I/O library such as
  ``printf()``, ``fprintf()``, and ``fread()`` maintain an internal buffer in User
  Space. Calling ``printf()`` ten times for short strings may trigger only **one**
  ``write()`` system call when the buffer flushes, dramatically reducing costly
  User-to-Kernel mode switches.
- **Direct System Call Wrappers**: Functions such as ``openat()``, ``read()``,
  ``write()``, ``close()``, ``fork()``, ``execve()``, and ``socket()`` map directly
  to underlying kernel entry points.

.. list-table:: Library Functions vs. Direct System Calls
   :header-rows: 1
   :widths: 22 39 39

   * - Dimension
     - Standard Library Function (e.g., ``printf``, ``strlen``)
     - System Call (e.g., ``write``, ``fork``)
   * - **Execution Mode**
     - Runs in User Mode (Mode Bit = 1); calls the kernel only if buffered I/O needs flushing.
     - Transitions CPU into Kernel Mode (Mode Bit = 0) via a hardware trap.
   * - **Portability**
     - Standardized across operating systems by language specs (ISO C, POSIX stdio).
     - OS- and kernel-specific interface (Linux syscalls differ from Windows NT syscalls).
   * - **Overhead**
     - Normal user-space function call (nanoseconds).
     - Higher latency due to trap entry, validation, stack switch, and return.

Six Categories of System Calls
------------------------------

Operating systems group hundreds of available system calls into six functional
domains:

1. **Process Control**
   Manage process creation, program image replacement, synchronization, and
   termination: ``fork()``, ``clone()``, ``execve()``, ``waitpid()``, ``exit()``.
2. **File Management**
   Create, open, read, write, reposition, and delete files: ``open()`` /
   ``openat()``, ``read()``, ``write()``, ``lseek()``, ``close()``, ``unlink()``.
3. **Device Management**
   Request, release, configure, and transfer data with hardware peripherals and
   virtual devices: ``ioctl()``, ``read()``, ``write()``, ``mmap()``.
4. **Information Maintenance**
   Query or update kernel metadata, process identifiers, system clocks, and host
   configuration: ``getpid()``, ``getuid()``, ``uname()``, ``clock_gettime()``.
5. **Communication (IPC & Networking)**
   Establish local interprocess conduits or network connections and exchange data:
   ``pipe()``, ``shmget()``, ``mmap()``, ``socket()``, ``connect()``, ``sendto()``.
6. **Protection & Access Control**
   Inspect and modify ownership, permissions, and security capabilities on files and
   processes: ``chmod()``, ``chown()``, ``umask()``, ``setuid()``.

Common POSIX / Linux System Calls Reference
-------------------------------------------

.. list-table:: Core System Calls and Their Kernel Responsibilities
   :header-rows: 1
   :widths: 24 22 54

   * - System Call
     - Category
     - Purpose
   * - ``open()`` / ``openat()``
     - File Management
     - Opens or creates a file and returns a non-negative integer **file descriptor** (``fd``).
   * - ``read()``
     - File / Device
     - Reads up to ``count`` bytes from an open file descriptor into a user-space memory buffer.
   * - ``write()``
     - File / Device
     - Writes bytes from a user-space memory buffer to an open file descriptor (file, pipe, or socket).
   * - ``close()``
     - File Management
     - Releases an open file descriptor so kernel resources and table slots can be reused.
   * - ``fork()``
     - Process Control
     - Creates a child process by duplicating the calling process (using Copy-On-Write memory pages).
   * - ``execve()``
     - Process Control
     - Replaces the current process's memory image with a new executable program binary.
   * - ``waitpid()``
     - Process Control
     - Suspends the parent process until a child process changes state and reaps its exit status.
   * - ``socket()``
     - Communication
     - Creates a new communication endpoint for network (TCP/UDP) or local Unix domain I/O.
   * - ``ioctl()``
     - Device Management
     - Sends device-specific control commands (e.g., terminal baud rate, disk geometry) to a driver.
   * - ``chmod()`` / ``chown()``
     - Protection
     - Updates file permission mode bits or user/group ownership on filesystem objects.

Practical Example: Reading a File with POSIX System Calls
---------------------------------------------------------

The following C program reads ``data.txt`` directly through the three fundamental
file-management system calls—``open()``, ``read()``, and ``close()``—without using
buffered ``stdio.h`` wrappers:

.. code-block:: c

   #include <fcntl.h>
   #include <unistd.h>

   int main(void) {
       char buffer[1024];
       ssize_t bytes_read;

       // 1. open(): request a file descriptor from the kernel
       int fd = open("data.txt", O_RDONLY);
       if (fd < 0) {
           return 1;
       }

       // 2. read(): trap into kernel to copy bytes into buffer
       while ((bytes_read = read(fd, buffer, sizeof(buffer))) > 0) {
           // 3. write(): send bytes to standard output (fd = 1)
           write(STDOUT_FILENO, buffer, (size_t)bytes_read);
       }

       // 4. close(): release the file descriptor in kernel table
       close(fd);
       return 0;
   }

Tracing System Calls at Runtime
-------------------------------

On Linux, engineers inspect the exact sequence of system calls invoked by any
executable using ``strace``:

.. code-block:: bash

   # Trace file-related system calls executed by a command
   strace -e trace=openat,read,write,close cat data.txt

Observing ``strace`` output reveals how user-space commands translate directly into
kernel ``openat()``, ``read()``, ``write()``, and ``close()`` traps, making it an
essential diagnostic tool for permission errors (``EACCES``), missing files
(``ENOENT``), and unexpected I/O bottlenecks.

Related Topics
--------------

- :doc:`introduction_to_operating_systems`: Dual-mode operation (Mode Bit 1 vs. Mode Bit 0) and the 5-stage OS execution model.
- :doc:`kernel_architecture`: How Monolithic, Microkernel, Hybrid, and Modular kernels dispatch system call handlers.
- :doc:`index`: Process creation (``fork``/``exec``), termination (``exit``/``wait``), and interprocess communication.
- :doc:`../devops/linux/commands`: Linux diagnostic commands including manual section 2 system call references.
