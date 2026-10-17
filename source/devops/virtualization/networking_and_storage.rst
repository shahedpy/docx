===================================
Networking and Storage Architecture
===================================

.. figure:: assets/proxmox-networking-bridges.svg
   :alt: Proxmox VE virtual networking diagram showing Linux bridges, VLAN tags 10 and 20, tap and veth interfaces, and bonded physical uplinks.
   :align: center
   :width: 100%
   :class: topic-infographic

   Proxmox VE connects virtual machine TAP adapters and container VETH interfaces through a VLAN-aware Linux bridge (``vmbr0``) and an LACP bonded physical uplink (``bond0``).

Virtualization requires high-throughput, deterministic I/O across two distinct
infrastructure dimensions: **Layer 2 virtual switching** to route network packets
between virtual machines and physical networks, and **block/file storage subsystems**
to hold virtual disk images with low latency and atomic data protection.

Virtual Networking Architecture
-------------------------------

Proxmox VE utilizes standard Linux kernel networking constructs rather than
proprietary virtual switches. This architecture keeps packet forwarding overhead
negligible and allows system administrators to inspect and troubleshoot network
flows using standard Linux utilities (``ip``, ``bridge``, ``ethtool``, ``tcpdump``).

Core Networking Components
~~~~~~~~~~~~~~~~~~~~~~~~~~

Linux Bridge (``vmbrX``)
   A software-emulated Layer 2 switch inside the Linux kernel. Physical network
   interfaces (such as ``eno1``) or bonded interfaces (``bond0``) attach to the
   bridge as uplink switch ports. When a guest workload sends an Ethernet frame, the
   bridge inspects the destination MAC address and forwards the frame to the
   appropriate port.

TAP Interfaces (``tap<VMID>i<NIC>``)
   Virtual Ethernet network adapters created by the kernel for QEMU/KVM virtual
   machines. For example, ``tap100i0`` represents the first virtual network card of
   VM 100. The guest OS sees a paravirtualized VirtIO NIC; the hypervisor sees a TAP
   interface plugged into ``vmbr0``.

VETH Pairs (``veth<CTID>i<NIC>``)
   Virtual Ethernet cable pairs created for LXC containers. One end of the pair
   sits inside the container's network namespace (named ``eth0``), and the opposite
   peer interface (e.g., ``veth101i0``) plugs into the host bridge.

VLAN Tagging and Network Segmentation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Proxmox VE provides native IEEE 802.1Q VLAN support. Rather than creating a separate
bridge for every subnet (e.g., ``vmbr10``, ``vmbr20``), configure ``vmbr0`` as
**VLAN-Aware**:

.. code-block:: text
   :caption: /etc/network/interfaces

   # Physical Network Interfaces
   auto eno1
   iface eno1 inet manual

   auto eno2
   iface eno2 inet manual

   # LACP 802.3ad Network Bond
   auto bond0
   iface bond0 inet manual
       bond-slaves eno1 eno2
       bond-miimon 100
       bond-mode 802.3ad
       bond-xmit-hash-policy layer2+3

   # VLAN-Aware Linux Bridge
   auto vmbr0
   iface vmbr0 inet static
       address 192.168.10.100/24
       gateway 192.168.10.1
       bridge-ports bond0
       bridge-stp off
       bridge-fd 0
       bridge-vlan-aware yes
       bridge-vids 2-4094

Under this configuration:

* The host management interface responds untagged on ``192.168.10.100/24``.
* To place VM 100 in DMZ / Web (VLAN 10), assign **VLAN Tag: 10** in the VM's
  network hardware settings. The bridge automatically tags outgoing egress frames
  with 802.1Q tag 10 and strips the tag when delivering ingress frames to the VM.
* Different VMs on the same host tagged with VLAN 10 and VLAN 20 are completely
  isolated from one another at Layer 2 unless routed through an upstream gateway or
  firewall.

Network Bonding Modes
~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Recommended network bonding modes in Proxmox VE
   :header-rows: 1
   :widths: 20 40 40

   * - Bond Mode
     - Operational Mechanics
     - Infrastructure Requirement
   * - LACP (802.3ad / Mode 4)
     - Dynamic link aggregation; balances traffic flows across active links using hash policies (MAC + IP + Port).
     - Physical switch must support LACP (static or dynamic Port-Channel / LAG).
   * - Active-Backup (Mode 1)
     - One NIC actively transmits; second NIC remains standby and assumes traffic within 100ms if link drops.
     - Works with unmanaged switches or separate, unstacked access switches.

Storage Architectures and Filesystems
-------------------------------------

.. figure:: assets/storage-and-raid-architectures.svg
   :alt: Comparison of hardware RAID with battery-backed cache versus software ZFS storage pools with ARC cache and raw disk passthrough.
   :align: center
   :width: 100%
   :class: topic-infographic

   Hardware RAID delegates parity to an on-card processor with DRAM and BBU, whereas ZFS combines filesystem, volume management, and 256-bit checksums in software.

Storage backends in Proxmox VE are categorized into two fundamental mechanisms:
**Block Storage** and **File Storage**:

.. list-table:: Storage types supported in Proxmox VE
   :header-rows: 1
   :widths: 20 20 30 30

   * - Storage Type
     - Access Level
     - Snapshot Support
     - Shared / Clustered
   * - Directory
     - File
     - Yes (via ``qcow2``)
     - Local (or NFS/CIFS mount)
   * - LVM
     - Block
     - No
     - Local
   * - LVM-Thin
     - Block
     - Yes
     - Local
   * - ZFS (ZPool)
     - Block & File
     - Yes (instant copy-on-write)
     - Local (replicated via ``pvesr``)
   * - Ceph RBD
     - Block
     - Yes
     - Shared (Clustered)
   * - NFS / SMB
     - File
     - Yes (via ``qcow2``)
     - Shared

Deep Dive: Hardware RAID vs. ZFS on Linux
-----------------------------------------

When selecting storage for virtual machine hosting, engineers must evaluate the
architectural trade-offs between hardware RAID and software-defined ZFS:

Hardware RAID (PERC H710 / MegaRAID)
   * **Parity Offload:** Parity calculations for RAID 5 and RAID 6 are calculated by
     an onboard LSI/Broadcom processor, consuming zero host CPU cycles.
   * **Write-Back Caching:** Random write operations are absorbed instantly by 512MB
     to 2GB of onboard DRAM cache. A healthy battery backup unit (BBU) or
     supercapacitor ensures unflushed cache survives host power outages.
   * **Limitation:** The hardware RAID controller hides physical drive health, sector
     errors, and SMART telemetry. If silent bit-rot occurs on a platters or flash cells,
     the controller cannot detect or correct the corrupt block.

ZFS on Linux (ZFS Storage Pools)
   * **End-to-End Data Integrity:** Every data and metadata block is hashed with a
     256-bit checksum (fletcher4 or SHA-256). When reading data, ZFS re-verifies the
     hash; if corruption is detected, ZFS automatically pulls the clean block from parity
     or mirror disks and repairs the damaged block in place (**self-healing**).
   * **Copy-on-Write (CoW):** Blocks are never overwritten in place. Modified data is
     written to an empty block before metadata pointers are updated atomically. This
     eliminates the classical RAID "write hole" and allows instantaneous, zero-cost
     snapshots.
   * **Adaptive Replacement Cache (ARC):** ZFS manages its own in-memory read cache
     in host RAM. ARC dynamically balances between Most Recently Used (MRU) and Most
     Frequently Used (MFU) data.
   * **ARC Memory Tuning:** By default, ZFS allocates up to 50% of host RAM for ARC.
     On a hypervisor where VMs require dedicated memory, limit maximum ARC consumption:

     .. code-block:: bash
        :caption: /etc/modprobe.d/zfs.conf

        # Limit ZFS ARC to 16 GB max (value in bytes: 16 * 1024^3)
        options zfs zfs_arc_max=17179869184

ZIL and SLOG (Sync Write Acceleration)
   When virtual machines issue synchronous writes (e.g., database transactions with
   ``fsync``), ZFS commits data to the ZFS Intent Log (ZIL) before acknowledging the
   guest. To prevent slow disk pool write bottlenecks, deploy a **Separate Intent
   Log (SLOG)** on an enterprise NVMe/SAS SSD featuring **Power Loss Protection (PLP)**
   (such as an Intel Optane or Kioxia CD series).

   .. warning::

      Consumer NVMe SSDs without enterprise Power Loss Protection (PLP) experience
      severe latency penalties during sync writes (often dropping from 50,000 IOPS to
      under 800 IOPS) and risk silent data loss during abrupt power cutoffs.

Disk Expansion and Storage Management
-------------------------------------

Increasing VM Disk Size Online
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You can grow a virtual machine's disk online without shutting down the guest:

1. Expand the Virtual Disk in Proxmox
   Via GUI (**VM → Hardware → Hard Disk → Disk Action → Resize**) or CLI:

   .. code-block:: bash

      # Add 20 GB to scsi0 on VM 100
      qm resize 100 scsi0 +20G

2. Expand Partition and Filesystem inside Guest
   SSH into the Linux guest and expand the filesystem online:

   .. code-block:: bash

      # Inside Linux guest:
      # Expand partition 1 on /dev/sda
      sudo growpart /dev/sda 1

      # Resize ext4 filesystem
      sudo resize2fs /dev/sda1

      # (OR for XFS filesystems)
      sudo xfs_growfs /

Live Storage Migration
~~~~~~~~~~~~~~~~~~~~~~

Move a virtual disk between different storage backends (e.g., from local LVM-Thin to
a remote ZFS or Ceph pool) while the virtual machine is actively executing:

.. code-block:: bash

   # Move scsi0 of VM 100 to local-zfs pool live
   qm move-disk 100 scsi0 local-zfs --delete 1

Proxmox uses QEMU dirty-bitmap block streaming: it mirrors all new incoming write
operations to the destination storage pool while sequentially copying existing disk
blocks in the background. Once synchronized, Proxmox atomically switches the disk
pointer without dropping a single packet.

Verification Steps
------------------

.. code-block:: bash

   # Check bridge ports and active MAC learning table
   brctl show vmbr0

   # Verify ZFS pool status and health
   zpool status

   # Check active ZFS ARC memory consumption
   arcstat

Related Topics
--------------

* :doc:`Virtual Machines and Containers <vms_and_containers>`:
  Attaching SCSI VirtIO disks and network bridges to guests.
* :doc:`Administration, Security, and Backups <administration_and_security>`:
  Snapshot management and backup strategies.
* :doc:`Clustering and High Availability <advanced_clustering_and_ha>`:
  Shared Ceph distributed storage across cluster nodes.
