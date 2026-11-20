.. _server-health-checks:

Server Health Checks and Performance Triage
===========================================

.. figure:: assets/server-health-check-operations-topic-map.svg
   :alt: A server health console collects system overview, memory and storage, and networking checks around the same symptom. CPU, process, service, RAM, disk, inode, I/O, interface, DNS, route, and socket evidence help locate the bottleneck. These are parallel diagnostic areas, not yes/no branches.
   :align: center
   :width: 100%
   :class: topic-infographic

   Correlate measurements across CPU, memory, storage, and networking before changing system configuration.

Overview
--------

Server health checks verify that the operating system kernel, hardware resources,
runtime daemons, application runtimes, and network connectivity function within
expected operational bounds. When a production server experiences severe latency,
timeouts, elevated error rates, or total unresponsiveness, incident responders must
follow an evidence-based diagnostic triage before taking destructive recovery actions
such as restarting services or rebooting the host.

The primary objective of performance triage is to rapidly isolate which underlying
subsystem is saturated:

* **Compute (CPU):** Excessive run-queue lengths, user-space CPU starvation, or hypervisor steal time.
* **Memory (RAM):** Memory exhaustion, lack of reclaimable page cache, and aggressive swap thrashing.
* **Storage (Block I/O):** High I/O wait times, saturated disk channels, 100% full partitions, or inode exhaustion.
* **Network & Sockets:** Upstream packet loss, latency spikes, port collision, or backlogged socket listen queues.
* **Kernel & Runtime:** Out-Of-Memory (OOM) killer terminations, hardware controller faults, or service unit crashes.

.. _slow-server-10-commands:

10 Linux Commands to Debug a Slow Server
----------------------------------------

.. figure:: assets/slow-server-debug-commands.svg
   :alt: 10 Linux commands to debug a slow server organized into three triage phases: server overload (uptime, top, free -h), storage and disk I/O (vmstat 1, iostat -x, df -h), and network and logs (ss -tulpn, ping, dmesg -T, journalctl -xe).
   :align: center
   :width: 100%
   :class: topic-infographic

   The 10 essential Linux performance commands arranged into a structured three-phase triage runbook.

When responding to an alert or an incident involving a slow server, execute this
structured sequence across three distinct phases:

.. list-table:: The 10-Command Slow Server Triage Runbook
   :header-rows: 1
   :widths: 10 20 30 40

   * - Phase
     - Command
     - Subsystem Target
     - Primary Triage Indicator
   * - **Phase 1**
     - ``uptime``
     - System Load vs. vCPUs
     - Compare 1, 5, and 15-minute load averages against total CPU core count (``nproc``).
   * - **Phase 1**
     - ``top``
     - Process-Level Resource Hogs
     - Identify top CPU (``Shift+P``) and memory (``Shift+M``) consumers; inspect ``%us`` vs. ``%sy`` vs. ``%wa``.
   * - **Phase 1**
     - ``free -h``
     - Available RAM & Swap
     - Check ``available`` memory (not bare ``free``); identify active swap allocation.
   * - **Phase 2**
     - ``vmstat 1``
     - Live Run Queue & I/O Wait
     - Inspect runnable queue (``r``), blocked processes (``b``), swap in/out (``si``/``so``), and wait (``wa``).
   * - **Phase 2**
     - ``iostat -x 1 5``
     - Block Device Saturation
     - Check disk utilization (``%util > 90%``) and average request await latencies (``r_await``, ``w_await``).
   * - **Phase 2**
     - ``df -h`` (and ``df -i``)
     - Filesystem & Inodes
     - Check for 100% full filesystems; inspect inode exhaustion via ``df -i``.
   * - **Phase 3**
     - ``ss -tulpn``
     - Listening Sockets & Ports
     - Confirm daemon is bound to expected interface (``0.0.0.0`` vs ``127.0.0.1``); inspect backlogged queues.
   * - **Phase 3**
     - ``ping <host>``
     - Network Path Latency
     - Measure round-trip time (RTT) and packet loss to default gateway, DNS, and upstream databases.
   * - **Phase 3**
     - ``dmesg -T | tail -n 50``
     - Kernel Ring Buffer
     - Inspect kernel crash alerts, hardware controller faults, and Out-Of-Memory (OOM) killer invocations.
   * - **Phase 3**
     - ``journalctl -xe``
     - Service Error Traces
     - Review recent systemd unit crash traces, startup errors, unhandled exceptions, and exit codes.

.. _phase-1-server-overload:

Phase 1: Server Overload Triage (CPU and Memory)
------------------------------------------------

Phase 1 determines whether the host is experiencing severe computational or memory
saturation.

1. uptime: Load Average vs. Core Capacity
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``uptime`` command provides the current system time, duration since boot, number
of active user sessions, and three load average numbers representing the 1, 5, and
15-minute intervals:

.. code-block:: bash

   uptime
   # Example output:
   # 14:22:10 up 45 days,  3:18,  2 users,  load average: 8.42, 6.15, 3.20

On Linux, **load average** measures the average number of threads that are in either
a runnable state (using or waiting for CPU) or in an uninterruptible sleep state
(waiting for disk I/O, lock acquisition, or kernel uninterruptible operations).

To interpret load average accurately, compare it against the total number of available
CPU cores:

.. code-block:: bash

   # Check total logical CPU cores
   nproc
   # Alternatively: lscpu | grep "^CPU(s):"

**Triage Rule of Thumb:**

* **Load Average < nproc:** The server has spare compute capacity.
* **Load Average == nproc:** The server compute capacity is 100% fully utilized without queuing.
* **Load Average > nproc:** Tasks are backing up in the run queue. A load average of 8.0 on a 4-core machine means an average of 4 tasks are stalled waiting for CPU or I/O.
* **Trend Analysis:** If the 1-minute load is significantly higher than the 15-minute load (e.g., 8.42 vs 3.20), load is sharply rising. If the 1-minute load is lower, the spike is subsiding.

2. top: Real-Time Process Resource Consumption
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

While ``uptime`` indicates overall load, ``top`` (or ``htop``) reveals which specific
processes and threads are responsible:

.. code-block:: bash

   top

Essential interactive navigation shortcuts in ``top``:

* **``Shift+P`` (or ``P``):** Sort process list by percentage of CPU consumption (default).
* **``Shift+M`` (or ``M``):** Sort process list by resident memory consumption (``%MEM`` / ``RES``).
* **``Shift+T`` (or ``T``):** Sort process list by cumulative CPU run time.
* **``1``:** Toggle display between aggregate CPU statistics and individual core usage.
* **``c``:** Toggle full command-line arguments vs. bare process names.
* **``k``:** Send a signal (e.g., ``15`` for ``SIGTERM``, ``9`` for ``SIGKILL``) to a target PID.
* **``q``:** Quit the monitor.

Inspect the aggregate CPU state line (``%Cpu(s)``):

.. list-table:: CPU State Indicators in top
   :header-rows: 1
   :widths: 15 25 60

   * - CPU Metric
     - Meaning
     - Diagnostic Significance
   * - ``%us``
     - User Space CPU
     - CPU consumed by user applications (Python, Node.js, Java, Nginx, PostgreSQL). High value indicates heavy application compute.
   * - ``%sy``
     - Kernel / System CPU
     - CPU spent servicing system calls, context switches, or page faults. High value indicates heavy I/O overhead or spinlocks.
   * - ``%ni``
     - Nice Priority
     - Time spent running low-priority processes configured with ``nice``.
   * - ``%id``
     - Idle Time
     - Unused CPU capacity. If ``%id`` is high while load average is also high, the bottleneck is disk I/O, not CPU!
   * - ``%wa``
     - I/O Wait Time
     - Time CPU cores idle while blocked waiting for disk or network I/O. **Values > 10–15% indicate a severe storage bottleneck.**
   * - ``%hi`` / ``%si``
     - Hardware & Software Interrupts
     - Time servicing network or driver interrupts. Spikes indicate network packet floods or malfunctioning device drivers.
   * - ``%st``
     - Steal Time
     - CPU cycles stolen by the hypervisor to service other virtual machines on the same physical host. **Values > 5–10% indicate noisy neighbor contention in cloud environments.**

For scripted or non-interactive snapshots, capture batch mode output:

.. code-block:: bash

   # Take a single batch snapshot showing the top 20 processes
   top -b -n 1 | head -n 27

3. free -h: Physical Memory Saturation and Swap Thrashing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Memory starvation degrades system performance when the kernel exhausts physical RAM
and begins aggressively swapping memory pages to disk:

.. code-block:: bash

   free -h
   # Example output:
   #                total        used        free      shared  buff/cache   available
   # Mem:            15Gi        11Gi       1.2Gi       840Mi       3.6Gi       3.2Gi
   # Swap:          4.0Gi       2.8Gi       1.2Gi

**Interpreting Memory Columns:**

* **``total``:** Total physical RAM installed on the machine.
* **``used``:** Memory currently claimed by running processes.
* **``free``:** Unused memory containing zero data. In Linux, low free memory is normal because the kernel uses spare RAM for caching disk blocks (``buff/cache``).
* **``buff/cache``:** Memory utilized by filesystem metadata buffers and page cache. The kernel can instantly evict this data if application processes demand more memory.
* **``available``:** The single most critical metric. Represents the estimated amount of memory available for starting new applications without swapping.
* **``Swap: used``:** Active swap space in use. If ``available`` drops close to zero and swap usage is climbing, the system is actively thrashing swap pages, degrading execution speed by several orders of magnitude.

.. _phase-2-disk-and-storage:

Phase 2: Storage and Disk I/O Bottlenecks
-----------------------------------------

Phase 2 identifies storage hardware saturation, write queue backlog, and storage
capacity exhaustion.

4. vmstat 1: Live Run Queue and I/O Wait Streaming
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``vmstat`` (Virtual Memory Statistics) utility streams real-time operating system
telemetry at a fixed interval (e.g., every 1 second):

.. code-block:: bash

   vmstat 1 5
   # Example output:
   # procs -----------memory---------- ---swap-- -----io---- -system-- ------cpu-----
   #  r  b   swpd   free   buff  cache   si   so    bi    bo   in   cs us sy id wa st
   #  2  0 286720 1258291 368640 3774873    0    0   120   340 1200 3400 35  8 55  2  0
   #  5  2 286720 1245184 368640 3774873    0    4   450  8200 4500 8900 12 18  0 70  0

**Key Columns to Inspect:**

* **``procs -> r`` (Run Queue):** Number of runnable processes waiting for CPU execution. If ``r`` exceeds available CPU cores for consecutive intervals, the processor is overloaded.
* **``procs -> b`` (Blocked Queue):** Number of processes in uninterruptible sleep (usually waiting for disk I/O). **If ``b > 0``, tasks are actively stalled on storage.**
* **``swap -> si`` (Swap In) & ``so`` (Swap Out):** Memory blocks read from and written to swap space per second. **Any persistent non-zero values indicate that the machine has run out of RAM and is thrashing swap.**
* **``io -> bi`` & ``bo``:** Blocks received from (``bi``) and sent to (``bo``) block devices. High ``bo`` indicates heavy write flushing.
* **``system -> cs`` (Context Switches):** Voluntary and involuntary thread context switches per second. High numbers (> 50,000/sec) indicate heavy lock contention or excessive thread spawning.
* **``cpu -> wa`` (I/O Wait):** Percentage of time CPU is waiting on outstanding I/O. In the second sample line above, ``wa=70%`` and ``b=2`` confirms a severe storage bottleneck.

5. iostat -x: Extended Block Device Saturation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``iostat`` tool (available in the ``sysstat`` package) breaks down I/O metrics per
individual block storage device (e.g., ``sda``, ``nvme0n1``):

.. code-block:: bash

   # Run extended statistics every 1 second, printing 5 iterations
   iostat -xz 1 5

.. note::

   If ``iostat`` is not installed, install it using ``sudo apt install sysstat`` (Debian/Ubuntu)
   or ``sudo dnf install sysstat`` (RHEL/Rocky Linux).

**Key Extended Metrics:**

* **``%util`` (Device Utilization):** The percentage of elapsed time during which I/O requests were being processed by the storage device. **Values approaching 100% indicate that the physical disk is completely saturated.**
* **``r_await`` and ``w_await``:** The average time (in milliseconds) for read and write requests served by the device, including queue time and service time.
  * NVMe SSDs: Expected < 1–2 ms.
  * SATA SSDs: Expected < 5 ms.
  * HDDs: Expected < 15–20 ms.
  * **Spikes over 50–100 ms indicate severe storage backlog.**
* **``r/s`` and ``w/s``:** Read and write Input/Output Operations Per Second (IOPS). Compare against the provisioned cloud IOPS tier (e.g., AWS EBS gp3 baseline 3,000 IOPS).
* **``avgqu-sz``:** Average request queue length. Values significantly greater than 1 indicate requests are queueing up faster than the disk can service them.

6. df -h and df -i: Filesystem Capacity and Inode Exhaustion
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A filesystem reaching 100% capacity triggers database write halts, log writing errors,
and process crashes:

.. code-block:: bash

   df -h

Check all mounted volumes, paying particular attention to:

* Root filesystem (``/``)
* Variable data partition (``/var`` or ``/var/log``)
* Database mount point (``/var/lib/postgresql``, ``/var/lib/mysql``)
* Ephemeral directory (``/tmp``)

**The Invisible Disk Killer: Inode Exhaustion**

Even when ``df -h`` reports hundreds of gigabytes of free disk space, a filesystem
cannot create new files if its metadata inode table is full:

.. code-block:: bash

   df -i

If the ``IUse%`` column reaches 100%, services return ``No space left on device``
errors. Inode exhaustion is typically caused by millions of tiny session files,
un-rotated cache items, or broken queue directories.

To locate directories containing the largest number of files:

.. code-block:: bash

   # Find directories containing the highest number of files
   find / -xdev -printf '%h\n' 2>/dev/null | sort | uniq -c | sort -k1 -rn | head -n 15

To locate the largest disk-consuming directories:

.. code-block:: bash

   # Inspect top disk space consumers inside /var
   du -ahx /var | sort -rh | head -n 20

.. _phase-3-network-and-logs:

Phase 3: Network Latency, Kernel Events, and Service Logs
---------------------------------------------------------

Phase 3 isolates network connection failures, kernel-level terminations, and systemd
daemon crash traces.

7. ss -tulpn: Socket Statistics and Port Ownership
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``ss`` utility inspects socket state, replacing the deprecated ``netstat`` tool:

.. code-block:: bash

   sudo ss -tulpn

**Option Flags:**

* ``-t``: Display TCP sockets.
* ``-u``: Display UDP sockets.
* ``-l``: Show only listening sockets (omit active established connections).
* ``-p``: Display process ID (PID) and executable name owning each socket.
* ``-n``: Show numeric IP addresses and port numbers rather than resolving service names.

**Diagnostic Checkpoints:**

1. **Binding Address:**
   * Bound to ``127.0.0.1:8080``: The service accepts connections *only* from the local loopback interface. External clients and reverse proxies located on other hosts will be rejected with "Connection Refused".
   * Bound to ``0.0.0.0:8080`` or ``:::8080``: The service is listening on all network interfaces.
2. **Listen Queue Backlog (``Recv-Q`` and ``Send-Q``):**
   * For listening sockets, ``Send-Q`` displays the maximum listen backlog capacity (configured via ``listen(fd, backlog)`` and ``net.core.somaxconn``).
   * If ``Recv-Q > 0`` on a listening socket, incoming client TCP connections have completed the three-way handshake but the application process is failing to call ``accept()`` quickly enough, causing incoming requests to stall or drop.

8. ping: Network Path Latency and Packet Loss
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Isolate whether responsiveness issues originate from network transit rather than the
server itself:

.. code-block:: bash

   # Test 4 packets against the local default gateway
   ip route | grep default
   ping -c 4 <DEFAULT_GATEWAY_IP>

   # Test internal database or upstream API
   ping -c 4 db-internal.cluster.local

   # Test external reachability
   ping -c 4 1.1.1.1

**Diagnostic Evaluation:**

* **Packet Loss > 0%:** Indicates network interface card (NIC) buffer drops, link flapping, faulty physical cabling, or routing loop congestion.
* **Spiking RTT Latency / High Jitter:** Suggests transit link congestion, upstream rate limiting, or packet queuing.
* **Destination Host Unreachable:** Indicates routing table misconfiguration or upstream firewall packet drops.

9. dmesg -T | tail: Kernel Ring Buffer and OOM Killer Events
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When an application process silently disappears without generating an application-level
error log, the Linux kernel Out-Of-Memory (OOM) killer has almost certainly terminated
it:

.. code-block:: bash

   sudo dmesg -T | grep -i -E "oom|killed process|error|segfault" | tail -n 25

**Signature OOM Killer Log:**

.. code-block:: text

   [Tue Nov 18 14:15:22 2026] Out of memory: Killed process 21458 (python3) total-vm:4194304kB, anon-rss:3670016kB, file-rss:0kB, shmem-rss:0kB, UID:1000 pgtables:8192kB oom_score_adj:0

The kernel assigns every process an ``oom_score`` based on memory usage. When available
RAM and swap are completely exhausted, the kernel terminates the process with the highest
score to protect operating system integrity.

Other critical hardware and driver faults visible in ``dmesg``:

* **Filesystem remounted read-only:** ``EXT4-fs error (device sda1): remounting filesystem read-only`` (triggered by hardware I/O errors or sector corruption).
* **Storage timeout:** ``sd 0:0:0:0: [sda] timing out command, wait=30s``.
* **Network link down:** ``r8169 0000:03:00.0 eth0: link down``.

10. journalctl -xe: Systemd Service Crash Traces
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The systemd journal aggregates stderr, stdout, and syslog messages across all managed
system units:

.. code-block:: bash

   # Jump to the end with extended catalog explanations and error priority
   sudo journalctl -xe -p err..emerg

To inspect the logs of a specific failing daemon:

.. code-block:: bash

   # Inspect the last 100 log lines of Nginx or PostgreSQL
   sudo journalctl -u nginx.service -n 100 --no-pager
   sudo journalctl -u postgresql.service -n 100 --no-pager

Look for:

* Segmentation faults (``code=dumped, signal=SEGV``)
* Exit status codes (``code=exited, status=1/FAILURE``, ``status=203/EXEC``)
* Configuration syntax errors preventing daemon restarts
* Permission denied errors on socket files or storage directories

.. _sre-triage-correlation-matrix:

Diagnostic Correlation Matrix
-----------------------------

Correlate evidence across multiple tools before taking remedial action:

.. list-table:: Root Cause Correlation Matrix
   :header-rows: 1
   :widths: 20 30 25 25

   * - Observed Symptoms
     - Primary Tool Indicators
     - Root Bottleneck Subsystem
     - Immediate Stabilization Action
   * - High load average, responsive shell, processes waiting
     - ``uptime`` load > nproc; ``top`` shows high ``%wa`` (> 20%); ``vmstat 1`` shows ``b > 0``
     - **Disk I/O Saturation**
     - Run ``iostat -xz 1`` to find saturated drive. Identify process performing write flush with ``iotop -o``.
   * - High load average, sluggish shell, CPU saturated
     - ``top`` shows ``%us > 80%``; ``vmstat 1`` shows ``r > nproc`` and ``wa ~ 0%``
     - **CPU-Bound Process**
     - Identify culprit PID in ``top`` (``Shift+P``). Lower priority with ``renice +10 -p <PID>`` or terminate gracefully with ``kill -15 <PID>``.
   * - System unresponsive, keyboard lag, disk thrashing
     - ``free -h`` available RAM < 5%; ``vmstat 1`` shows active ``si``/``so > 0``
     - **Memory Thrashing (OOM Imminent)**
     - Identify memory-hogging process in ``top`` (``Shift+M``). Terminate runaway process before swap freeze requires hard reboot.
   * - Process vanished without log trace
     - Process absent from ``ps aux``; ``dmesg -T`` shows ``Out of memory: Killed process``
     - **Kernel OOM Killer Termination**
     - Increase swap space or host RAM; tune application memory pool (e.g., JVM heap limits, worker count in Gunicorn/Celery).
   * - Free disk space exists, but writes fail with "No space left"
     - ``df -h`` shows space available; ``df -i`` shows ``IUse% = 100%``
     - **Inode Exhaustion**
     - Delete unneeded temporary files: ``find /tmp -type f -delete``. Identify and prune directory containing millions of tiny files.
   * - High load on cloud VM, but ``%us`` and ``%wa`` are low
     - ``top`` shows ``%st > 10%``; ``vmstat 1`` shows ``st > 10``
     - **Cloud Hypervisor Steal Time**
     - Physical host CPU oversubscribed by cloud provider. Stop and restart instance to move to a different physical hypervisor.
   * - Service active, but external clients receive 502 / Connection Refused
     - ``systemctl status`` active; ``ss -tulpn`` shows socket bound to ``127.0.0.1``
     - **Socket Interface Misconfiguration**
     - Reconfigure service listen address to ``0.0.0.0`` or appropriate private VPC IP. Check firewall with ``sudo ufw status`` or ``nft list ruleset``.

.. _emergency-incident-stabilization:

Emergency Incident Stabilization Runbook
----------------------------------------

When a server is actively failing under production load, follow this disciplined four-step
stabilization procedure:

Step 1: Capture Diagnostic Evidence
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Do not reboot or restart immediately. A reboot erases live process memory, socket state,
and kernel buffers needed for post-mortem root-cause analysis:

.. code-block:: bash

   # Snapshot volatile triage state into an incident evidence log
   {
     date -u
     uptime
     free -m
     vmstat 1 3
     top -b -n 1 | head -n 30
     df -h
     df -i
     ss -s
     dmesg -T | tail -n 50
   } > /tmp/incident_snapshot_$(date +%Y%m%d_%H%M%S).log 2>&1

Step 2: Relieve Immediate Resource Pressure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **CPU Runaway:** Send a polite termination signal first:

  .. code-block:: bash

     kill -15 <PID>
     # Allow 5-10 seconds for graceful shutdown; force-kill only if unresponsive:
     kill -9 <PID>

* **Storage Full Emergency Relief:** Safely prune systemd journal logs and package cache:

  .. code-block:: bash

     # Retain only the last 2 days of systemd journal logs
     sudo journalctl --vacuum-time=2d

     # Clean APT package cache on Ubuntu/Debian
     sudo apt-get clean

* **Drop Clean Memory Page Caches (Safe Reclaim):**
  If physical RAM is heavily locked in page caches and the system is sluggish:

  .. code-block:: bash

     # Sync pending writes to disk, then free reclaimable page caches
     sync && echo 3 | sudo tee /proc/sys/vm/drop_caches

Step 3: Restart Failing Service Units
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Restart only the isolated failing daemon, observing its startup status:

.. code-block:: bash

   sudo systemctl restart nginx.service
   sudo systemctl status nginx.service --no-pager -l

Step 4: Post-Incident Verification
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Confirm that the system has stabilized into a healthy operational equilibrium:

.. code-block:: bash

   # Verify load average has fallen below core count
   uptime

   # Confirm critical listening sockets are bound and active
   sudo ss -tulpn | grep -E "80|443|5432|3306"

   # Verify no fresh kernel error alarms
   sudo dmesg -T | tail -n 20

Related Documentation
---------------------

* :doc:`Linux Command Reference <linux/commands>`
* :doc:`Linux Administration and DevOps Fundamentals <linux/administration_fundamentals>`
* :doc:`Linux System Administration, Filesystems, and Storage <linux/system_administration>`
* :doc:`Observability and Telemetry Pipeline <observability>`
* :doc:`Nginx Upstream Resilience and Load Balancing <nginx/upstream_resilience>`
