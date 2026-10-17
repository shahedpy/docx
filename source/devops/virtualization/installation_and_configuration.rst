=========================================
Installation and Initial Configuration
=========================================

Overview
--------

Installing Proxmox Virtual Environment (VE) transforms a bare-metal server into an
enterprise-ready virtualization host. This guide covers the complete deployment
lifecycle: sizing hardware, configuring host firmware (BIOS/UEFI), understanding
storage controller modes, walking through the graphical installer, and applying
critical post-installation configuration changes such as enabling the
community-supported package repositories.

Hardware Requirements and Planning
----------------------------------

Before provisioning a host, evaluate minimum specifications and production
sizing guidelines:

.. list-table:: Minimum vs. Production Hardware Recommendations
   :header-rows: 1
   :widths: 22 38 40

   * - Component
     - Minimum (Lab / Evaluation)
     - Recommended (Production)
   * - CPU
     - 64-bit x86 processor with Intel VT-x or AMD-V support; 4 cores.
     - Dual-socket Intel Xeon (E5 v2/v3/v4, Scalable) or AMD EPYC; 16+ physical cores with VT-d / AMD-Vi.
   * - Memory (RAM)
     - 4 GB DDR3/DDR4 (host OS + 1 basic container).
     - 32 GB to 512+ GB DDR4/DDR5 ECC Registered memory. Budget 1 GB RAM per 1 TB storage if running ZFS.
   * - Storage Controller
     - Standard SATA AHCI or hardware RAID with write cache.
     - LSI / Broadcom SAS HBA in IT-mode for ZFS; or Hardware RAID controller with NVRAM and healthy battery backup unit (BBU).
   * - Operating Disks
     - Single 64 GB SSD.
     - Redundant enterprise SATA/SAS SSDs in RAID 1 (ZFS Mirror or HW RAID 1) with Power Loss Protection (PLP).
   * - VM Data Disks
     - Single HDD or SSD.
     - High-endurance NVMe / SAS enterprise SSDs organized in RAID 10 (mirrored vdevs) or distributed Ceph pools.
   * - Network Interfaces
     - 1x 1GbE onboard NIC.
     - Minimum 2x 1GbE (Management / VMs) + 2x 10GbE / 25GbE (Storage / Corosync cluster interconnect) with LACP bonding.

Firmware Preparation (BIOS / UEFI)
----------------------------------

Reboot the host and enter the BIOS setup utility (typically ``F2``, ``F12``, or
``Del``). Ensure the following parameters are explicitly configured:

Processor Settings
   * **Virtualization Technology (Intel VT-x / AMD-V):** Must be **Enabled**.
     Enables hardware-assisted virtualization for KVM.
   * **Direct I/O Virtualization (Intel VT-d / AMD-Vi / IOMMU):** Must be
     **Enabled**. Required for PCI/GPU device passthrough and memory isolation.
   * **Execute Disable (XD / NX bit):** Must be **Enabled** for security memory
     protection.
   * **Hardware Prefetchers & Hyper-Threading:** Must be **Enabled** for optimal
     multi-tenant guest scheduling.
   * **Node Interleaving (NUMA):** Must be **Disabled**. Disabling interleaving
     preserves Non-Uniform Memory Access (NUMA) topology, allowing Proxmox to schedule
     VM vCPUs on the exact physical socket where their memory resides.

Power and Performance Profiles
   * Set **System Profile** to **Performance Per Watt (OS)** or **Performance**.
     Avoid deep C-states (C3/C6) if running latency-sensitive virtual machines, as CPU
     wake-up latency can introduce erratic network jitter.

Boot Mode
   * Select **UEFI** for modern systems or **BIOS / Legacy** for older enterprise
     hardware where UEFI implementation on storage controllers may be unstable.
   * **Secure Boot:** Proxmox VE 8.x supports Secure Boot, but disabling it is
     frequently recommended when building custom DKMS kernel modules (such as ZFS
     updates or proprietary hardware drivers).

Storage Preparation: Hardware RAID vs. HBA IT-Mode
--------------------------------------------------

How your storage controller communicates with drives determines your filesystem
selection:

.. important::

   **The Golden Rule of ZFS:** Never configure ZFS on top of a hardware RAID
   virtual disk. A hardware RAID controller hides physical drive health, SMART
   telemetry, and physical block allocation from the operating system. If the
   controller's internal cache flushes out of order during a power loss, ZFS's
   transactional guarantees are compromised, risking catastrophic pool failure.

Option A: Dedicated Hardware RAID (e.g., PERC H710 / MegaRAID)
   * The controller manages disk arrays in hardware.
   * Configure **Virtual Disk 0** as RAID 1 across two drives for the Proxmox OS.
   * Configure **Virtual Disk 1** as RAID 10 or RAID 6 across the remaining drives
     for VM storage.
   * Verify that the controller write cache is set to **Write-Back** and confirm
     that the battery backup unit (BBU) or supercapacitor is charged and healthy.
   * During Proxmox installation, choose the **ext4** or **xfs** filesystem.

Option B: Host Bus Adapter (HBA) / IT-Mode (Target for ZFS)
   * The storage controller is flashed to Initiator Target (IT) mode (or configured
     in HBA / non-RAID mode).
   * All physical SAS/SATA drives are passed directly through to the operating system
     as raw block devices (``/dev/sda``, ``/dev/sdb``, etc.).
   * During Proxmox installation, choose **zfs (RAID1)** or **zfs (RAID10)** as the
     root filesystem.

Step-by-Step Installation
-------------------------

1. Prepare Installation Media
   Download the official Proxmox VE ISO from `proxmox.com <https://www.proxmox.com/en/downloads>`_.
   Write the ISO to a USB flash drive (minimum 4 GB) using ``dd`` or Rufus (in **DD mode**):

   .. code-block:: bash

      # On Linux / macOS (replace /dev/sdX with your actual USB drive identifier)
      sudo dd if=proxmox-ve_8.x.iso of=/dev/sdX bs=4M status=progress conv=fsync

2. Boot the Installer
   Insert the USB drive into the target server, power on, and press the one-time
   boot menu key (e.g., ``F11`` on Dell, ``F12`` on Lenovo, ``F9`` on HP). Select
   the USB drive and choose **Install Proxmox VE (Graphical)**.

3. Target Harddisk Selection
   * Accept the End User License Agreement (EULA).
   * Select your installation target disk from the dropdown.
   * Click **Options** to customize filesystems:

     * For Hardware RAID: Choose ``ext4`` or ``xfs``.
     * For raw drives / HBA: Choose ``zfs (RAID1)``, select the two OS drives, and
       optionally set ``ashift=12`` (standard for 4Kn/512e advanced format drives).

4. Location, Time Zone, and Keyboard
   Select your country, local timezone, and keyboard layout. Precise time
   synchronization is critical for multi-node clustering and certificate validity.

5. Administrator Password and Email
   Enter a strong password for the ``root`` administrator account and specify an
   administrative email address where system alerts, SMART failures, and cron reports
   will be routed.

6. Management Network Configuration
   Select the primary management network interface (e.g., ``eno1`` or ``eth0``).
   Proxmox VE requires a static IP address:
   * **FQDN:** Fully qualified domain name (e.g., ``pve01.lab.example.com``).
   * **IP Address (CIDR):** Management IP (e.g., ``192.168.10.100/24``).
   * **Gateway:** Default router IP (e.g., ``192.168.10.1``).
   * **DNS Server:** Primary resolver (e.g., ``1.1.1.1`` or internal DNS).

7. Complete Installation
   Review the configuration summary, click **Install**, and allow the installer to
   partition disks and unpack packages. Once complete, remove the USB drive and click
   **Reboot**.

Accessing the Web Interface
---------------------------

Once the server finishes booting, connect to the management dashboard from any
workstation on the same subnet:

.. code-block:: text

   https://192.168.10.100:8006/

.. note::

   Because Proxmox VE generates a self-signed TLS certificate during initial setup,
   your web browser will display a certificate warning (e.g., ``NET::ERR_CERT_AUTHORITY_INVALID``).
   Proceed past the warning to open the login page.

Login Credentials
   * **User name:** ``root``
   * **Password:** The password set during installation
   * **Realm:** Select **Linux PAM standard authentication**

Navigating the GUI Layout
   * **Server View (Left Sidebar):** Displays the Datacenter hierarchy, including
     all cluster nodes, virtual machines, LXC containers, and storage pools.
   * **Content Panel (Center):** Updates dynamically based on the selected object.
     When the node is selected, displays Summary (CPU, RAM, KVM version), System,
     Network, Certificates, Firewall, and Disks.
   * **Task Log (Bottom Panel):** Streams live real-time output and status codes
     for background tasks, VM creations, migrations, and backups.

Post-Installation Repository Configuration
------------------------------------------

By default, Proxmox VE comes configured with the Enterprise repository, which
requires a paid subscription key. To use Proxmox without a commercial license,
disable the enterprise repository and enable the community-supported
``pve-no-subscription`` repository.

Log in to the Proxmox host via SSH or open the Node Shell in the web GUI:

1. Disable the Enterprise Repository
   Edit ``/etc/apt/sources.list.d/pve-enterprise.list`` and comment out the
   active entry:

   .. code-block:: bash

      # Comment out the enterprise repository
      sed -i 's|^deb https://enterprise.proxmox.com|#deb https://enterprise.proxmox.com|g' /etc/apt/sources.list.d/pve-enterprise.list

2. Enable the No-Subscription Repository
   Add the community repository to ``/etc/apt/sources.list``:

   .. code-block:: bash

      cat << 'EOF' >> /etc/apt/sources.list

      # Proxmox VE No-Subscription Repository (Community Supported)
      deb http://download.proxmox.com/debian/pve bookworm pve-no-subscription
      EOF

3. Disable the Ceph Enterprise Repository (if not using paid Ceph support)
   Edit ``/etc/apt/sources.list.d/ceph.list`` (if present):

   .. code-block:: bash

      if [ -f /etc/apt/sources.list.d/ceph.list ]; then
          sed -i 's|^deb https://enterprise.proxmox.com|#deb https://enterprise.proxmox.com|g' /etc/apt/sources.list.d/ceph.list
          cat << 'EOF' >> /etc/apt/sources.list.d/ceph.list
      deb http://download.proxmox.com/debian/ceph-quincy bookworm no-subscription
      EOF
      fi

4. Update Packages and Upgrade the Host
   Refresh package indices and perform a full distribution upgrade:

   .. code-block:: bash

      apt update
      apt dist-upgrade -y

   .. warning::

      Always run ``apt dist-upgrade`` (or ``pveupgrade``) rather than ``apt upgrade``.
      Proxmox updates frequently involve dependency additions, kernel changes, and
      package replacements that standard ``apt upgrade`` will refuse to install.

5. Reboot if the Kernel was Updated

   .. code-block:: bash

      # Check running kernel vs newly installed kernel
      uname -r
      # If a newer pve-kernel was installed, reboot the host
      reboot

Verification and Health Checks
------------------------------

Confirm that the Proxmox installation and repository updates completed cleanly:

.. code-block:: bash

   # Verify active Proxmox version and package release levels
   pveversion -v

   # Expected output confirms active core packages:
   # proxmox-ve: 8.x.x
   # pve-manager: 8.x.x
   # kernel: 6.x.x-pve
   # qemu-server: 8.x.x
   # corosync: 3.x.x

   # Check status of core daemons
   systemctl status pvedaemon pveproxy pvestatd

Troubleshooting
---------------

Certificate Warning on Every Login
   * *Cause:* Self-signed certificate issued during installation.
   * *Solution:* Navigate to **Node → System → Certificates** in the web GUI and
     order an automated, trusted Let's Encrypt TLS certificate using ACME (via HTTP-01
     or DNS-01 challenge).

Subscription Warning Dialog on Login
   * *Cause:* Informational prompt notifying the administrator that the host is
     running without a commercial support subscription.
   * *Resolution:* Click **OK** to dismiss. To remove the prompt in a lab environment,
     inspect the packaged UI file (``/usr/share/javascript/proxmox-widget-toolkit/proxmoxlib.js``)
     or deploy standard post-install community scripts.

Web GUI Inaccessible on Port 8006
   * *Symptom:* Browser times out when connecting to ``https://<ip>:8006``.
   * *Check:* Connect via physical console and check if the interface is up:

     .. code-block:: bash

        ip a show vmbr0
        systemctl status pveproxy

   * *Fix:* Ensure ``pveproxy`` is running and verify that local firewall rules are
     not blocking incoming TCP port 8006.

Related Topics
--------------

* :doc:`Virtualization Fundamentals <fundamentals>`:
  Architectural overview of KVM, LXC, and Proxmox daemons.
* :doc:`Virtual Machines and Containers <vms_and_containers>`:
  Deploying your first virtual machine and container.
* :doc:`Networking and Storage Architecture <networking_and_storage>`:
  Bridge networking, VLANs, software-defined storage, and ZFS pools.
