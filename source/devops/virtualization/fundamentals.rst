===========================
Virtualization Fundamentals
===========================

.. figure:: assets/virtualization-types-and-layers.svg
   :alt: Comparison of Type 1 Bare-Metal Hypervisor, Type 2 Hosted Hypervisor, and OS Containers illustrating architectural layers from hardware to application.
   :align: center
   :width: 100%
   :class: topic-infographic

   Type 1 hypervisors execute directly on physical hardware, Type 2 hypervisors run inside a host desktop operating system, and OS containers share the host Linux kernel.

Virtualization is the process of creating a software-based representation of
physical computing resources, including processors, memory, storage devices, and
network interfaces. It allows organizations and engineers to consolidate multiple
isolated operating environments onto a single physical server, maximizing
hardware utilization, streamlining deployments, and reducing physical footprint
and power consumption.

Hypervisor Architecture: Type 1 vs. Type 2
------------------------------------------

A hypervisor (or Virtual Machine Monitor, VMM) is the software, firmware, or
hardware layer that creates, runs, and manages virtual machines. Hypervisors fall
into two primary architectural categories:

.. list-table:: Architectural comparison of hypervisor types
   :header-rows: 1
   :widths: 22 39 39

   * - Characteristic
     - Type 1 (Bare-Metal / Native)
     - Type 2 (Hosted)
   * - Execution Layer
     - Runs directly on host hardware in CPU Ring 0 with hardware virtualization extensions.
     - Runs as an application inside a conventional host OS (Windows, macOS, Linux).
   * - Overhead & Latency
     - Extremely low; CPU instructions execute directly on physical cores; direct I/O path.
     - High; I/O and CPU calls traverse both the hypervisor application and host OS kernel.
   * - Enterprise Features
     - Live migration, high availability clustering, SR-IOV, enterprise storage fabrics.
     - Basic snapshots and local disk passthrough; rarely clustered in production.
   * - Common Examples
     - Proxmox VE (KVM), VMware ESXi, Microsoft Hyper-V Server, XCP-ng / Xen.
     - VMware Workstation, Oracle VirtualBox, VMware Fusion, Parallels Desktop.
   * - Recommended Use Case
     - Production servers, enterprise datacenters, multi-tenant cloud platforms, homelabs.
     - Local workstation software development, sandbox testing, software packaging.

Virtual Machines vs. Containers
-------------------------------

While both virtual machines (VMs) and containers provide isolated execution
environments, their isolation boundaries exist at fundamentally different layers
of the operating system stack:

.. list-table:: Virtual Machines (KVM) compared with OS Containers (LXC)
   :header-rows: 1
   :widths: 25 37 38

   * - Dimension
     - Virtual Machine (KVM)
     - OS Container (LXC)
   * - Isolation Boundary
     - Full hardware emulation; distinct guest OS kernel; hypervisor boundary.
     - Shared host Linux kernel; isolated via Linux namespaces and ``cgroups``.
   * - Operating System Support
     - Arbitrary OS (Linux, Windows Server, FreeBSD, OpenBSD, legacy OSs).
     - Linux guests only (must be compatible with the host Linux kernel).
   * - Resource Overhead
     - Requires dedicated memory allocation, virtual disk images, and guest kernel RAM.
     - Near-zero overhead; memory and CPU dynamically shared with the host OS.
   * - Boot Time
     - 10 to 60 seconds (full OS boot sequence, BIOS/UEFI initialization).
     - Sub-second (processes spawn directly within host kernel).
   * - Device Passthrough
     - Full PCIe, GPU, and USB passthrough via VFIO with dedicated memory mapping.
     - Device node mounting via cgroup rules; no dedicated PCIe memory isolation.
   * - Typical Workload
     - Windows services, database servers requiring distinct kernel tuning, untrusted code.
     - Web servers, background workers, microservices, internal network utilities.

Proxmox VE Architectural Subsystems
-----------------------------------

Proxmox Virtual Environment is not a monolithic program; it is an orchestrated
collection of open-source components integrated on top of a Debian Linux base:

Kernel-based Virtual Machine (KVM)
   KVM is a Linux kernel module that turns the Linux kernel into a Type 1
   hypervisor. By utilizing processor extensions (Intel VT-x or AMD-V), KVM allows
   virtual machines to execute CPU instructions directly on the physical host
   processor without software interpretation, achieving near-native execution
   speeds. QEMU (Quick Emulator) works alongside KVM to emulate peripheral
   hardware, such as disk controllers, network cards, and display adapters.

Linux Containers (LXC)
   LXC provides operating-system-level virtualization. It runs isolated Linux
   environments using kernel namespaces (Process ID, Network, Mount, IPC, UTS, and
   User) and Control Groups (``cgroups``) for resource metering and limitation.
   Proxmox manages LXC through the ``pct`` command-line tool and web interface.

Proxmox Cluster Filesystem (``pmxcfs``)
   A unique, database-driven filesystem created by Proxmox. It stores all cluster
   and node configuration files (under ``/etc/pve/``) in an in-memory SQLite
   database. Changes made on any cluster node are immediately and synchronously
   replicated across all other nodes via Corosync, ensuring that cluster state,
   virtual machine configurations, and storage definitions remain consistent.

Corosync Cluster Engine
   An enterprise-grade, group communication system that provides membership
   tracking, quorum enforcement, and low-latency message passing between cluster
   nodes.

Proxmox Management Daemons
   * ``pvedaemon``: The internal REST API server handling privileged system
     management tasks and command execution.
   * ``pveproxy``: A lightweight reverse proxy listening on HTTPS port 8006,
     terminating TLS, authenticating user sessions, and routing requests to
     ``pvedaemon``.
   * ``pvestatd``: A background status daemon that periodically polls node,
     storage, VM, and container metrics and writes them to ``pmxcfs`` and
     optional external time-series backends.

Hypervisor Comparison: Proxmox VE vs. VMware ESXi
-------------------------------------------------

Following the acquisition of VMware by Broadcom and subsequent changes to licensing
and product availability, Proxmox VE has emerged as the premier open-source
alternative for both enterprise datacenters and home infrastructure.

.. list-table:: Feature-by-feature comparison: Proxmox VE vs. VMware ESXi
   :header-rows: 1
   :widths: 22 39 39

   * - Feature
     - Proxmox VE
     - VMware ESXi / vSphere
   * - License & Cost
     - 100% open source (GNU AGPLv3). Optional per-CPU enterprise support subscriptions.
     - Proprietary commercial software. Per-core annual subscription licensing.
   * - Hardware Compatibility
     - Runs on any standard x86-64 hardware recognized by Linux (Realtek, Broadcom, Intel, NVMe).
     - Strict Hardware Compatibility List (HCL); unsupported NICs and storage controllers fail to boot.
   * - Storage Systems
     - Native ZFS, Ceph RBD (hyperconverged built-in), LVM-Thin, NFS, iSCSI, CIFS.
     - VMFS, vSAN (requires additional licensing), NFS, iSCSI.
   * - Container Integration
     - Native, fully supported LXC container management alongside virtual machines.
     - Requires Tanzu / vSphere with Tanzu extensions and significant licensing overhead.
   * - Cluster Management
     - Built-in multi-node web GUI included free; no external management appliance required.
     - Requires vCenter Server appliance (VCSA) running as a dedicated heavy virtual machine.
   * - Backup Integration
     - Native VZDump and direct integration with Proxmox Backup Server (PBS) with deduplication.
     - Requires third-party enterprise backup software (e.g., Veeam, Commvault).
   * - API & Automation
     - Open, fully documented REST API with native CLI tools, Terraform provider, and Ansible modules.
     - vSphere REST API and PowerCLI, with varying feature access depending on license tiers.

Verification Steps
------------------

Verify that hardware virtualization extensions are present and active on your
Linux host before installing or configuring Proxmox VE:

.. code-block:: bash

   # Check if CPU virtualization extensions are present (Intel VT-x: vmx; AMD-V: svm)
   egrep -c '(vmx|svm)' /proc/cpuinfo

   # Expected result: A number greater than 0 (e.g., 8, 16, 32, representing active logical cores)

   # Verify KVM module loading and operational status
   lsmod | grep kvm

   # Expected output shows kvm and the vendor-specific module loaded:
   # kvm_intel             372736  0
   # kvm                  1040384  1 kvm_intel

Related Topics
--------------

* :doc:`Installation and Initial Configuration <installation_and_configuration>`:
  Step-by-step setup and repository configuration.
* :doc:`Virtual Machines and Containers <vms_and_containers>`:
  Workload provisioning, resource sizing, and Guest Agent configuration.
* :doc:`Docker Fundamentals <../docker>`:
  Application containers contrasted with LXC OS containers.
