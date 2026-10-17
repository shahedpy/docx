=============================
Virtualization and Proxmox VE
=============================

.. figure:: assets/proxmox-architecture.svg
   :alt: Architecture diagram of Proxmox VE showing management plane, KVM virtual machines, LXC containers, storage plugins, networking bridges, and underlying Debian Linux kernel.
   :align: center
   :width: 100%
   :class: topic-infographic

   Proxmox Virtual Environment unifies enterprise KVM hypervisors, lightweight LXC containers, software-defined storage, and multi-node clustering on top of Debian Linux.

Virtualization abstracts physical computing hardware into software-defined
compute, memory, storage, and network resources. In modern DevOps and
infrastructure engineering, virtualization provides the foundational layer for
multi-tenant environments, isolated staging platforms, private clouds, and
high-density homelabs.

Proxmox Virtual Environment (VE) is a leading open-source enterprise
virtualization platform. Built upon Debian Linux and an enterprise LTS kernel,
Proxmox combines two complementary virtualization technologies—hardware-assisted
virtual machines (KVM) and lightweight operating-system containers (LXC)—into a
single, cohesive management plane controlled through an intuitive web interface,
a comprehensive REST API, and command-line utilities.

Core Platform Capabilities
--------------------------

.. list-table:: Core pillars of Proxmox Virtual Environment
   :header-rows: 1
   :widths: 25 75

   * - Platform Pillar
     - Practical Implementation
   * - Unified Hypervisor
     - Run Windows, BSD, and arbitrary Linux guests via QEMU/KVM alongside high-density Linux containers via LXC on the same physical host.
   * - Software-Defined Storage
     - Native integration with ZFS, Ceph RBD, LVM-Thin, NFS, iSCSI, and Proxmox Backup Server (PBS) with thin provisioning and instant snapshotting.
   * - Enterprise Networking
     - Linux bridges (``vmbr``), 802.1Q VLAN trunking, LACP link aggregation, and Software-Defined Networking (SDN with EVPN/VXLAN).
   * - Distributed Clustering
     - Multi-node clustering powered by Corosync and the in-memory Proxmox Cluster Filesystem (``pmxcfs``) without external database dependencies.
   * - High Availability (HA)
     - Automated watchdog fencing, cluster resource managers (CRM/LRM), and sub-minute VM failover across cluster nodes.
   * - Backup & Security
     - Live incremental backups with dirty-bitmap tracking, client-side encryption, granular role-based access control (RBAC), and three-tier firewalls.

Learning Sequence
-----------------

Follow this sequential curriculum to master virtualization from basic hypervisor
concepts to enterprise cluster operations and bare-metal server deployments:

1. :doc:`Virtualization Fundamentals <fundamentals>`:
   Understand Type 1 vs. Type 2 hypervisors, explore how VMs compare to
   containers, dissect Proxmox VE's internal subsystems (``pmxcfs``, Corosync,
   KVM, LXC), and analyze how Proxmox compares against VMware ESXi and Hyper-V.
2. :doc:`Installation and Initial Configuration <installation_and_configuration>`:
   Prepare hardware, configure BIOS/UEFI virtualization extensions (VT-x/AMD-V
   and IOMMU), evaluate hardware RAID versus IT-mode HBAs, install Proxmox VE
   from bootable media, configure static management networking, and set up the
   no-subscription package repositories.
3. :doc:`Virtual Machines and LXC Containers <vms_and_containers>`:
   Provision high-performance VMs with VirtIO drivers and the QEMU Guest Agent,
   deploy high-density LXC containers, manage templates, allocate CPU sockets and
   NUMA nodes, configure memory ballooning, and automate deployments with Cloud-Init.
4. :doc:`Networking and Storage Architecture <networking_and_storage>`:
   Configure Linux bridges (``vmbr0``), network bonding (LACP), and VLAN
   segmentation. Master local and shared storage architectures, contrasting
   hardware RAID with ZFS storage pools, ARC cache sizing, and live disk expansion.
5. :doc:`Administration, Security, and Backups <administration_and_security>`:
   Harden the hypervisor with SSH key authentication and fail2ban, configure the
   Proxmox three-tier firewall, manage users and API tokens, set up automated
   VZDump and Proxmox Backup Server (PBS) deduplicated backups, and test disaster
   recovery.
6. :doc:`Clustering, High Availability, and Advanced Operations <advanced_clustering_and_ha>`:
   Build multi-node Proxmox clusters, understand Corosync quorum calculations,
   configure automated High Availability with hardware watchdog fencing, deploy
   Ceph hyperconverged storage, pass physical GPUs to VMs (VFIO), and automate
   infrastructure with Terraform and Ansible.

.. toctree::
   :maxdepth: 1
   :caption: Virtualization Guides

   fundamentals
   installation_and_configuration
   vms_and_containers
   networking_and_storage
   administration_and_security
   advanced_clustering_and_ha

Related Topics
--------------

* :doc:`Linux Server Administration <../linux/system_administration>`:
  Core Debian commands, systemd unit management, journalctl logging, and storage.
* :doc:`Docker Fundamentals <../docker>`:
  Application-level containerization compared with OS-level LXC containers.
* :doc:`Kubernetes Fundamentals <../kubernetes/index>`:
  Container orchestration across distributed virtual or bare-metal worker nodes.
* :doc:`Networking Fundamentals <../../networking/index>`:
  Subnetting, TCP/IP, VLAN tagging, and default gateway routing.
* :doc:`Backup and Disaster Recovery <../backup_recovery>`:
  Enterprise recovery point objectives (RPO) and recovery time objectives (RTO).
