===============================
Virtual Machines and Containers
===============================

Overview
--------

Proxmox Virtual Environment provides dual-engine workload orchestration, allowing
system engineers to deploy full-fledged hardware-emulated **Virtual Machines (QEMU/KVM)**
and lightweight, near-native **Linux Containers (LXC)** from the same management
pane. This guide covers provisioning best practices, optimal hardware driver
selection, guest agent integration, container security modes, template creation,
and cloning workflows.

Workload Selection: When to Use VM vs. LXC
------------------------------------------

Selecting the right workload model optimizes host memory, CPU, and operational
security:

.. list-table:: Decision matrix: Virtual Machine vs. LXC Container
   :header-rows: 1
   :widths: 25 38 37

   * - Requirement
     - Virtual Machine (KVM)
     - LXC Container
   * - Kernel Customization
     - Dedicated guest kernel; supports custom modules, WireGuard in-kernel, or non-Linux OS.
     - Constrained to the host Linux kernel; cannot load arbitrary guest kernel modules.
   * - Operating System
     - Any OS (Windows Server, Debian, RHEL, FreeBSD, OpenBSD, pfSense).
     - Linux distributions only (Debian, Ubuntu, Alpine, AlmaLinux, Rocky).
   * - Security Isolation
     - Maximum (hardware virtualization ring boundary; hardware memory encryption).
     - Good for unprivileged containers; not recommended for executing untrusted multi-tenant code.
   * - Density & Memory Efficiency
     - High overhead (guest OS memory base + QEMU process memory).
     - Extreme density (zero guest kernel RAM; memory shared dynamically with host).
   * - Backup & Migration
     - Live migration across nodes without disruption; live snapshots with RAM state.
     - Fast migration on shared storage; snapshots do not capture live RAM state.

Creating and Configuring Virtual Machines
-----------------------------------------

When creating a VM via the web GUI (**Create VM**) or CLI (``qm create``), configure
hardware parameters for maximum throughput and compatibility:

General & OS Settings
   * **VM ID & Name:** Specify an ID (e.g., ``100``) and descriptive hostname.
   * **OS Type:** Select **Linux** (kernel 6.x/5.x) or **Microsoft Windows**.
   * **ISO Image:** Choose an ISO stored in your ``local`` storage pool.

System Configuration
   * **Machine Type:** Choose **q35** for modern OSs and PCIe passthrough support,
     or **i440fx** (legacy default) for older operating systems.
   * **BIOS:** Choose **OVMF (UEFI)** for modern operating systems and GPT boot disks;
     choose **SeaBIOS** for legacy MBR systems.
   * **QEMU Guest Agent:** Always check **Enabled**. This enables the guest agent
     communication socket between the hypervisor and guest OS.
   * **TPM 2.0:** Required for Windows 11 and BitLocker; add a vTPM device backed by
     your local storage.

Disks Configuration
   * **Bus/Device:** Select **SCSI** and set the SCSI Controller to **VirtIO SCSI Single**.
     This provides a dedicated I/O queue per disk with high throughput and low CPU overhead.
   * **Cache:** Set to **Write back (unsafe)** for maximum lab performance, or
     **None** / **Default (Write-Through)** for production data integrity.
   * **Discard:** Check **Enabled**. Allows the guest OS (via ``fstrim``) to notify the
     underlying storage pool when files are deleted, reclaiming thin-provisioned space.
   * **IO Thread:** Check **Enabled**. Assigns dedicated QEMU I/O threads to process disk
     read/write queues independently of the vCPU threads.

CPU & Memory Allocation
   * **Sockets & Cores:** Allocate cores based on workload. On multi-socket physical
     servers, prefer multiple cores on 1 socket before spanning across sockets to prevent
     cross-socket interconnect latency.
   * **Type:** Set to **host** for maximum performance. This exposes all instruction
     sets of the physical CPU (AVX, AES-NI, SSE) directly to the guest VM. Use
     **x86-64-v2-AES** or **kvm64** only in heterogeneous clusters where nodes have
     different physical CPU generations.
   * **NUMA:** Check **Enabled** if allocating large memory blocks (e.g., > 16 GB) on
     multi-socket servers.
   * **Memory & Ballooning:** Set minimum and maximum RAM. The VirtIO ballooning driver
     allows Proxmox to reclaim unused RAM from the guest if the host experiences memory
     pressure. For critical database servers (e.g., PostgreSQL), disable ballooning and
     assign fixed RAM to avoid latency spikes.

Network Configuration
   * **Model:** Always choose **VirtIO (paravirtualized)**. It bypasses legacy Realtek
     or Intel e1000 emulation, utilizing a direct Linux shared-memory ring buffer for
     near-line-rate network speeds.
   * **Bridge:** Select ``vmbr0`` (or the appropriate VLAN trunk bridge).
   * **VLAN Tag:** Specify a tag (e.g., ``10``, ``20``) if network segmentation is used.

CLI Example: Creating a High-Performance Linux VM
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   # Create VM 100 with 4 vCPUs, 8GB RAM, VirtIO SCSI Single, and 50GB thin-provisioned disk
   qm create 100 --name web-prod-01 \
     --memory 8192 --balloon 4096 \
     --cores 4 --sockets 1 --cpu host --numa 1 \
     --ostype l26 \
     --machine q35 --bios ovmf \
     --agent 1 \
     --scsihw virtio-scsi-single \
     --scsi0 local-zfs:50,discard=on,iothread=1 \
     --net0 virtio,bridge=vmbr0,firewall=1 \
     --cdrom local:iso/debian-12.5.0-amd64-netinst.iso \
     --boot order=scsi0;cdrom

Installing Guest Operating Systems
----------------------------------

Linux Guests
   * Standard Linux distributions (Debian, Ubuntu, Fedora, Rocky, AlmaLinux) natively
     include the open-source VirtIO SCSI, network, and balloon drivers in their kernels.
   * Complete standard installation, reboot, and install the QEMU Guest Agent:

     .. code-block:: bash

        # Inside Debian / Ubuntu guest:
        sudo apt update && sudo apt install -y qemu-guest-agent
        sudo systemctl enable --now qemu-guest-agent

        # Inside RHEL / Rocky / AlmaLinux guest:
        sudo dnf install -y qemu-guest-agent
        sudo systemctl enable --now qemu-guest-agent

Windows Guests and VirtIO Drivers
   * Windows installation ISOs do not include paravirtualized VirtIO drivers by default.
   * Download the official VirtIO driver ISO (`virtio-win.iso <https://pve.proxmox.com/wiki/Windows_VirtIO_Drivers>`_)
     and upload it to Proxmox storage.
   * Add a second CD/DVD drive to the VM hardware attached to ``virtio-win.iso``.
   * During the Windows Setup "Where do you want to install Windows?" step, no disks
     will appear. Click **Load Driver**, browse to the VirtIO CD, and select:
     * Storage: ``viostor\w11\amd64`` (or matching OS version)
     * Network: ``NetKVM\w11\amd64``
     * Ballooning: ``Balloon\w11\amd64``
   * After Windows finishes installing, open the VirtIO CD drive in Windows Explorer,
     run ``virtio-win-gt-x64.exe``, and install the complete driver suite and the
     **QEMU Guest Agent service**.

Creating and Managing LXC Containers
------------------------------------

LXC containers offer instant deployment and high density.

1. Download OS Templates
   Download verified container templates directly via the GUI (**Storage → CT Templates → Templates**)
   or through the CLI:

   .. code-block:: bash

      # Update community appliance metadata
      pveam update

      # List available standard Linux templates
      pveam available --section system

      # Download standard Debian 12 Minimal template to local storage
      pveam download local debian-12-standard_12.2-1_amd64.tar.zst

2. Provision Container via CLI (``pct create``)

   .. code-block:: bash

      # Create unprivileged container 200 with 2 cores, 2GB RAM, static IP
      pct create 200 local:vztmpl/debian-12-standard_12.2-1_amd64.tar.zst \
        --hostname api-worker-01 \
        --cores 2 --memory 2048 --swap 512 \
        --ostype debian \
        --rootfs local-zfs:16 \
        --net0 name=eth0,bridge=vmbr0,ip=192.168.10.150/24,gw=192.168.10.1 \
        --unprivileged 1 \
        --features nesting=1 \
        --start 1

Container Security: Unprivileged vs. Privileged
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Comparison of LXC container security models
   :header-rows: 1
   :widths: 25 38 37

   * - Mode
     - Architectural Mechanism
     - Operational Impact
   * - Unprivileged (Default)
     - Maps container UID/GID 0 (root) to an unprivileged UID (e.g., 100000) on the host.
     - Even if root inside the container is compromised, the attacker has no privileges on the host kernel.
   * - Privileged
     - Maps container UID 0 directly to host UID 0 (root).
     - Security risk; escaping the container grants full root access to the physical host. Use only for legacy NFS mounts.
   * - Nesting (``nesting=1``)
     - Allows running containerized runtimes (Docker, Podman, systemd-nspawn) inside the LXC container.
     - Recommended and fully supported for unprivileged containers.

VM Templates, Cloning, and Cloud-Init
-------------------------------------

To avoid manual installations for repetitive servers, convert customized VMs into
reusable templates.

Creating a Template
~~~~~~~~~~~~~~~~~~~

1. Install a base OS with the QEMU Guest Agent and Cloud-Init.
2. Clean up SSH host keys and machine IDs:

   .. code-block:: bash

      # Inside Linux guest before templating
      sudo truncate -s 0 /etc/machine-id
      sudo rm -f /etc/ssh/ssh_host_*
      sudo apt clean

3. Shut down the VM. In the Proxmox GUI, right-click the VM and select
   **Convert to template** (or run ``qm template <vmid>``).

Cloning: Full vs. Linked Clones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Full Clone compared with Linked Clone
   :header-rows: 1
   :widths: 25 38 37

   * - Parameter
     - Linked Clone
     - Full Clone
   * - Storage Mechanism
     - Copy-on-Write (CoW) delta disk attached to the read-only base template.
     - Complete, independent copy of the virtual disk image.
   * - Creation Speed
     - Instantaneous (1 to 2 seconds).
     - Depends on disk size and I/O throughput (several minutes).
   * - Storage Consumption
     - Minimal (only modified blocks consume space).
     - Consumes the full provisioned capacity of the virtual disk.
   * - Template Dependency
     - Strict dependency; deleting the base template breaks all linked clones.
     - Completely independent; base template can be modified or deleted safely.

Automating with Cloud-Init
~~~~~~~~~~~~~~~~~~~~~~~~~~

Add a Cloud-Init drive to your VM hardware (**Add → Cloud-Init Drive**). Under the
**Cloud-Init** tab of the VM, pre-configure:
* User credentials and public SSH keys
* DNS domain and resolver
* Network addressing (DHCP or static IP assignment)

When the VM or cloned instance boots, Cloud-Init automatically provisions user
accounts, applies networking, and injects your SSH keys without manual console
intervention.

Verification Steps
------------------

Verify guest agent communication and ballooning operation from the Proxmox host:

.. code-block:: bash

   # Query the QEMU Guest Agent for guest network interfaces and live IPs
   qm guest cmd 100 network-get-interfaces

   # Verify memory ballooning telemetry
   qm guest cmd 100 guest-get-memory-blocks

   # Execute a clean ACPI guest shutdown
   qm shutdown 100

Related Topics
--------------

* :doc:`Networking and Storage Architecture <networking_and_storage>`:
  Bridges, VLANs, and storage pool backends.
* :doc:`Administration, Security, and Backups <administration_and_security>`:
  Snapshot management and Proxmox Backup Server integration.
* :doc:`Clustering, High Availability, and Advanced Operations <advanced_clustering_and_ha>`:
  Multi-node clustering, live VM migration, and HA management.
