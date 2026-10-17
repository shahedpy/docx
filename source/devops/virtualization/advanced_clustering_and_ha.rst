===============================================
Clustering, High Availability, and Advanced Ops
===============================================

.. figure:: assets/cluster-ha-architecture.svg
   :alt: Architecture of a three-node Proxmox VE High Availability cluster featuring dual Corosync rings, quorum consensus calculation, shared Ceph storage pools, and automatic watchdog fencing.
   :align: center
   :width: 100%
   :class: topic-infographic

   Proxmox VE multi-node cluster architecture showing redundant Corosync communication links, quorum voting, shared storage fabric, and automated watchdog fencing for HA failover.

Clustering transforms independent Proxmox VE hypervisors into an elastic,
centrally managed compute cloud. Proxmox clusters enable single-pane-of-glass
administration, seamless live workload migrations, distributed hyperconverged
storage through Ceph, and automated High Availability (HA) failover with zero
downtime.

Cluster Architecture and Corosync Quorum
----------------------------------------

Proxmox VE multi-node clustering relies on the **Corosync Cluster Engine** and the
in-memory **Proxmox Cluster Filesystem (``pmxcfs``)**. Unlike legacy hypervisors,
Proxmox does not require an external SQL database or heavy management appliance
(such as VMware vCenter). Every node in the cluster runs identical management
daemons and possesses a local, synchronized copy of all cluster configurations.

Corosync Network Requirements
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Corosync is an ultra-low-latency, real-time messaging protocol that tracks cluster
membership and votes. Adhere strictly to these network constraints:

* **Latency:** Round-trip latency (RTT) between cluster nodes must remain
  consistently **under 2 milliseconds** (preferably < 0.5 ms).
* **Dedicated Physical Links:** Never route Corosync traffic across shared,
  congested corporate LANs or high-latency WAN links.
* **Redundant Rings (Multi-Link):** Always configure at least two independent Corosync
  network links (Ring 0 and Ring 1) on separate physical network switches.

The Quorum Principle
~~~~~~~~~~~~~~~~~~~~

A Proxmox cluster operates on strict majority voting (**Quorum**):

.. math::

   \text{Quorum Threshold} = \left\lfloor \frac{\text{Total Votes}}{2} \right\rfloor + 1

* In a **3-node cluster**, Total Votes = 3. Quorum threshold = 2. If 1 node fails,
  the remaining 2 nodes possess 2/3 votes (> 50%) and retain quorum. Workloads
  continue executing without interruption.
* If a cluster loses quorum (e.g., 2 nodes fail simultaneously in a 3-node cluster,
  leaving only 1 survivor), ``pmxcfs`` instantly switches to **read-only mode**.
  All VM migrations, configuration edits, and HA actions are blocked to prevent
  catastrophic **split-brain** data corruption.

Solving the Two-Node Split-Brain Problem (QDevice)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A two-node cluster is inherently fragile: if one node drops offline, the remaining
node has only 1 out of 2 votes (50%), losing quorum immediately.

To deploy a supported 2-node cluster, deploy an external lightweight **QDevice
(Corosync Quorum Device)** on a separate physical machine, Raspberry Pi, or external
Linux server:

.. code-block:: bash

   # Install the corosync-qdevice package on both Proxmox nodes
   apt update && apt install -y corosync-qdevice

   # On an external Debian/Ubuntu host (e.g., 192.168.10.250), install the daemon:
   # apt install corosync-qnetd

   # From node 1, initialize the external QDevice witness:
   pvecm qdevice setup 192.168.10.250

The QDevice adds a 3rd vote to the cluster, ensuring that if either physical node
fails, the surviving node plus the QDevice maintain 2 out of 3 votes (66%), preserving
uninterrupted quorum.

Cluster Creation and Node Join Procedures
-----------------------------------------

1. Initialize the Cluster on Node 1

   .. code-block:: bash

      # Create cluster 'prod-cluster' specifying ring0 and redundant ring1
      pvecm create prod-cluster \
        --link0 10.10.10.1 \
        --link1 10.20.20.1

2. Join Subsequent Nodes
   From the shell of Node 2 (and Node 3), join the existing cluster:

   .. code-block:: bash

      # Join prod-cluster via Node 1's IP
      pvecm add 10.10.10.1 \
        --link0 10.10.10.2 \
        --link1 10.20.20.2

3. Verify Quorum and Membership

   .. code-block:: bash

      pvecm status

High Availability (HA) and Watchdog Fencing
-------------------------------------------

Proxmox High Availability automatically restarts virtual machines and containers
on healthy survivor nodes when a physical host fails.

HA Architecture Components
~~~~~~~~~~~~~~~~~~~~~~~~~~

Cluster Resource Manager (``pve-ha-crm``)
   Elected by quorum to coordinate cluster-wide failover decisions. Monitors node
   heartbeats and schedules service recovery.
Local Resource Manager (``pve-ha-lrm``)
   Runs on each local node; communicates with the CRM and instructs KVM/LXC to
   start, stop, or fence resources.
Watchdog / Fencing Engine
   Hardware or software watchdog (``/dev/watchdog``). If a node loses quorum or its
   LRM hangs, the watchdog resets the host kernel within 60 seconds (**STONITH: Shoot
   The Other Node In The Head**) to prevent two physical hosts from mounting the same
   virtual disk simultaneously.

Configuring HA Workloads
~~~~~~~~~~~~~~~~~~~~~~~~

1. In the web GUI, navigate to **Datacenter → HA → Resources → Add**.
2. Select the VM or Container ID (e.g., ``vm:100``).
3. Set **Max Restart:** ``1`` (attempts to restart locally first).
4. Set **Max Relocate:** ``1`` (moves to another node if local restart fails).
5. Set **Group:** Assign an HA Group to prioritize preferred physical failover targets.

Live Migration: Shared vs. Local Storage
----------------------------------------

Proxmox VE supports zero-downtime live migration:

.. list-table:: Live migration mechanisms in Proxmox VE
   :header-rows: 1
   :widths: 25 38 37

   * - Migration Mode
     - Storage Architecture
     - Migration Speed & Mechanics
   * - Shared Storage Migration
     - Ceph RBD, NFS, iSCSI, or SAN accessible to both nodes.
     - **Extremely fast (1 to 5 seconds).** Disk images remain in place; QEMU transfers only active RAM pages and CPU register state.
   * - Local Storage Live Migration
     - Local disks (ZFS or LVM-Thin) on each node.
     - **Bandwidth dependent.** QEMU sets up an in-memory Network Block Device (NBD) mirror, streaming the entire disk across the network while migrating RAM.

Executing Live Migration via CLI
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   # Migrate VM 100 online from current node to pve-node-02
   qm migrate 100 pve-node-02 --online 1 --with-local-disks 1

Hyperconverged Storage: Ceph Fundamentals
-----------------------------------------

Ceph is a self-healing, distributed object and block storage cluster natively
integrated into Proxmox VE. In a hyperconverged architecture, physical storage
drives (NVMe/SSD) inside each compute node are pooled together into a unified,
redundant cluster storage pool:

* **OSDs (Object Storage Daemons):** One daemon per physical drive. Handles storage,
  replication, and data recovery.
* **MONs (Monitors):** Maintain maps of cluster state and consensus (odd number
  required, e.g., 3 MONs).
* **MGRs (Managers):** Track storage utilization, daemon metrics, and PG status.
* **CRUSH Map:** The algorithmic placement engine that mathematically calculates
  where data replicas reside across failure domains (racks, nodes, drives) without
  a central lookup table.

.. warning::

   Ceph requires a dedicated, non-blocking **10GbE or 25GbE+ network fabric**. Running
   Ceph storage replication over 1GbE links causes severe latency spikes, OSD heartbeats
   to timeout, and catastrophic cluster stalling under heavy VM disk I/O.

PCIe and GPU Passthrough (VFIO)
-------------------------------

PCIe passthrough grants a virtual machine direct, exclusive hardware control of a
physical PCIe card (such as an NVIDIA GPU, Coral TPU, or SAS HBA):

1. Enable IOMMU in Bootloader
   Edit ``/etc/kernel/cmdline`` (systemd-boot) or ``/etc/default/grub``:

   .. code-block:: bash

      # For Intel CPUs:
      intel_iommu=on iommu=pt

      # For AMD CPUs:
      amd_iommu=on iommu=pt

   Update configuration: ``update-grub`` (or ``proxmox-boot-tool refresh``) and reboot.

2. Load VFIO Kernel Modules
   Add the following drivers to ``/etc/modules``:

   .. code-block:: text

      vfio
      vfio_iommu_type1
      vfio_pci
      vfio_virqfd

3. Blacklist Host GPU Drivers
   Prevent the Proxmox host kernel from seizing the GPU on boot:

   .. code-block:: bash
      :caption: /etc/modprobe.d/blacklist.conf

      blacklist nouveau
      blacklist nvidia
      blacklist nvidiafb
      blacklist radeon
      blacklist amdgpu

4. Assign PCIe Device to VM
   In the Proxmox GUI, open the VM's **Hardware** tab, click **Add → PCI Device**,
   select the GPU, and check:
   * **All Functions:** Passes audio controller and GPU cores together.
   * **Primary GPU:** Enables video output during guest boot.
   * **PCI-Express:** Simulates native PCIe bus (requires Machine Type ``q35``).

Infrastructure as Code (IaC) and Automation
-------------------------------------------

Automate Proxmox infrastructure deployments using industry-standard DevOps tools:

Terraform / OpenTofu Integration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Deploy VMs declaratively using the modern `bpg/proxmox <https://registry.terraform.io/providers/bpg/proxmox/latest/docs>`_
provider:

.. code-block:: hcl
   :caption: main.tf

   terraform {
     required_providers {
       proxmox = {
         source  = "bpg/proxmox"
         version = "0.66.0"
       }
     }
   }

   provider "proxmox" {
     endpoint = "https://192.168.10.100:8006/"
     api_token = "terraform-bot@pve!terraform-token=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
     insecure  = true
   }

   resource "proxmox_virtual_environment_vm" "k8s_worker" {
     name        = "k8s-worker-01"
     node_name   = "pve01"
     vm_id       = 301

     cpu {
       cores = 4
       type  = "host"
     }

     memory {
       dedicated = 8192
     }

     disk {
       datastore_id = "local-zfs"
       file_id      = "local:iso/debian-12.5.0-amd64-netinst.iso"
       interface    = "scsi0"
       size         = 40
       discard      = "on"
       iothread     = true
     }

     network_device {
       bridge = "vmbr0"
       model  = "virtio"
     }
   }

Ansible Automation
~~~~~~~~~~~~~~~~~~

Manage Proxmox clusters and containers using the official ``community.general.proxmox``
collection:

.. code-block:: yaml
   :caption: playbook.yml

   - name: Provision Web Container
     hosts: localhost
     tasks:
       - name: Create LXC container
         community.general.proxmox:
           vmid: 205
           node: pve01
           api_host: 192.168.10.100
           api_user: root@pam
           api_password: "{{ pve_password }}"
           hostname: nginx-lb
           ostemplate: "local:vztmpl/debian-12-standard_12.2-1_amd64.tar.zst"
           cores: 2
           memory: 1024
           netif: '{"net0":"name=eth0,ip=192.168.10.205/24,gw=192.168.10.1,bridge=vmbr0"}'
           state: present

Verification Steps
------------------

.. code-block:: bash

   # Verify cluster communication and vote tally
   pvecm status

   # Verify HA manager cluster status and active recovery states
   ha-manager status

   # Verify IOMMU isolation groups for PCIe passthrough
   find /sys/kernel/iommu_groups/ -type l

Related Topics
--------------

* :doc:`Virtualization Fundamentals <fundamentals>`:
  Core hypervisor architectures and ``pmxcfs`` mechanics.
* :doc:`Networking and Storage Architecture <networking_and_storage>`:
  Bridges, VLANs, and ZFS storage pools.
* :doc:`Terraform Fundamentals <../terraform>`:
  Declarative infrastructure as code principles.
