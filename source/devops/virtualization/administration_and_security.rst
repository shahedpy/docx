==============================
Administration and Security
==============================

.. figure:: assets/backup-and-restore-workflow.svg
   :alt: Step-by-step workflow showing source workload, client-side chunking and encryption, Proxmox Backup Server deduplicated datastore, and rapid file or VM recovery.
   :align: center
   :width: 100%
   :class: topic-infographic

   Proxmox VE backup and disaster recovery pipeline utilizing QEMU dirty-bitmap tracking, client-side AES-GCM encryption, global chunk deduplication, and granular file restore.

Operating a production virtualization cluster requires robust security posture,
least-privilege access governance, network micro-segmentation, and verified backup
pipelines. This guide details administrative procedures for securing Proxmox VE,
configuring role-based access control, hardening hypervisor interfaces, and
implementing disaster recovery workflows.

Identity, Authentication, and Role-Based Access Control (RBAC)
--------------------------------------------------------------

Proxmox VE enforces granular authorization across all cluster objects using a
tripartite model: **Realms**, **Permission Paths**, and **Roles**.

Authentication Realms
~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Authentication Realms in Proxmox VE
   :header-rows: 1
   :widths: 25 35 40

   * - Realm
     - User Format
     - Purpose & Best Practices
   * - Linux PAM (``pam``)
     - ``root@pam``, ``devops@pam``
     - Authenticates against host Linux system accounts in ``/etc/passwd`` and ``/etc/shadow``. Use strictly for local host administration and emergency console recovery.
   * - Proxmox VE (``pve``)
     - ``developer@pve``, ``ci-bot@pve``
     - Internal Proxmox authentication realm. Credentials reside in ``/etc/pve/user.cfg`` and replicate cluster-wide. Recommended for engineers, team members, and API automation.
   * - OpenID Connect / LDAP / AD
     - ``user@company-ad``
     - Enterprise single sign-on (SSO). Delegated authentication against Okta, Keycloak, Active Directory, or FreeIPA.

Permission Paths and Roles
~~~~~~~~~~~~~~~~~~~~~~~~~~

Permissions are granted using the tuple: **[Path, User/Group/Token, Role]**.

* **Paths:** Hierarchical object identifiers:
  * ``/`` (Entire cluster and datacenter)
  * ``/vms`` (All virtual machines and containers)
  * ``/vms/100`` (Virtual Machine 100 specifically)
  * ``/storage/local-zfs`` (A specific storage pool)
  * ``/nodes/pve01`` (Host node administration)
* **Predefined Roles:**
  * ``Administrator``: Full cluster permissions.
  * ``PVEVMAdmin``: Full management of VMs and containers (create, stop, console, snapshot), but cannot modify physical host networking or node storage backends.
  * ``PVEVMUser``: Can view, start, stop, and access VM consoles.
  * ``PVEAuditor``: Read-only visibility into cluster metrics and configs.

API Tokens for Automation
~~~~~~~~~~~~~~~~~~~~~~~~~

Never embed ``root@pam`` credentials in CI/CD pipelines, Terraform scripts, or
Ansible playbooks. Instead, generate scoped API Tokens:

.. code-block:: bash

   # Create an automation user in the PVE realm
   pveum user add terraform-bot@pve --comment "Terraform Automation Service Account"

   # Create an API token with privilege separation (token cannot exceed user's rights)
   pveum user token add terraform-bot@pve terraform-token --privsep 1

   # Assign PVEVMAdmin permissions specifically to the /vms path
   pveum acl modify /vms -token 'terraform-bot@pve!terraform-token' -role PVEVMAdmin

Two-Factor Authentication (2FA)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Enforce Two-Factor Authentication (TFA) on all administrative users via the web GUI
(**Datacenter → Two-Factor Authentication**) or CLI. Proxmox supports:

* **Time-based One-Time Passwords (TOTP):** Compatible with Google Authenticator,
  Authy, and 1Password.
* **WebAuthn / FIDO2:** Hardware security keys (YubiKey) with cryptographic origin
  binding.

Proxmox Three-Tier Distributed Firewall
---------------------------------------

Proxmox features a kernel-level firewall based on Linux Netfilter (``iptables`` and
``ipset``) orchestrated across three distinct scopes:

1. **Datacenter / Cluster Scope:** Defines cluster-wide security policies, default
   drop rules, and reusable **Security Groups** and **IP Sets**.
2. **Node Scope:** Protects host hypervisor interfaces (such as SSH on port 22, web
   GUI on port 8006, and Corosync cluster traffic).
3. **VM / Container Scope:** Per-guest firewall rules attached directly to virtual
   network interfaces (``tap``/``veth``) before traffic enters the virtual bridge.

Firewall Best Practices
~~~~~~~~~~~~~~~~~~~~~~~

* **Input Policy:** Keep the default cluster input policy set to **DROP**.
* **Output Policy:** Set to **ACCEPT**.
* **Management Security Group:** Define an IP Set containing administrative bastion
  hosts and permit incoming TCP 8006 (Web GUI) and TCP 22 (SSH) only from those
  trusted management addresses.
* **IP/MAC Filtering:** Enable **IP Filter** and **MAC Filter** on guest interfaces
  to prevent rogue or compromised VMs from performing ARP spoofing, MAC cloning, or
  rogue DHCP server attacks on the virtual bridge.

Host Hardening and Maintenance
------------------------------

SSH Security Hardening
~~~~~~~~~~~~~~~~~~~~~~

Disable remote password logins to protect the physical hypervisor from credential
stuffing and brute-force attacks:

.. code-block:: bash
   :caption: /etc/ssh/sshd_config.d/hardening.conf

   # Enforce SSH key-based authentication only
   PermitRootLogin prohibit-password
   PasswordAuthentication no
   X11Forwarding no
   MaxAuthTries 3

Deploying Fail2ban
~~~~~~~~~~~~~~~~~~

Install Fail2ban to automatically block brute-force attempts targeting the Proxmox
web interface (port 8006) and SSH (port 22):

.. code-block:: bash

   apt update && apt install -y fail2ban

   cat << 'EOF' > /etc/fail2ban/jail.d/proxmox.conf
   [proxmox]
   enabled = true
   port = 8006
   filter = proxmox
   logpath = /var/log/daemon.log
   maxretry = 3
   bantime = 3600
   findtime = 600

   [sshd]
   enabled = true
   port = 22
   maxretry = 3
   bantime = 86400
   EOF

   systemctl restart fail2ban

Monitoring and Telemetry Export
-------------------------------

While the Proxmox web interface provides immediate CPU, RAM, and I/O metrics,
production environments require persistent time-series monitoring and centralized
alerting:

* **Prometheus Export:** Deploy ``pve-exporter`` (a community Prometheus exporter)
  to scrape node health, temperature sensors, VM resource utilization, and storage
  pool capacity into Grafana dashboards.
* **Native InfluxDB Integration:** Proxmox VE natively supports streaming metric
  telemetry directly into InfluxDB. In the web GUI, navigate to **Datacenter → Metric
  Server → Add → InfluxDB (v2)** to push cluster metrics at 10-second intervals.
* **System Logging:** Review structured audit and system logs using ``journalctl``:

  .. code-block:: bash

     # Follow live hypervisor cluster events
     journalctl -f -u pve-cluster -u pvedaemon

     # Review task log history
     pvesh get /nodes/{node}/tasks

Backup and Disaster Recovery
----------------------------

Snapshots vs. Backups
~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Snapshots compared with Backups
   :header-rows: 1
   :widths: 22 39 39

   * - Attribute
     - Snapshot
     - Backup (VZDump / PBS)
   * - Location
     - Stored within the same storage pool / metadata tree as the virtual disk.
     - Stored on separate physical media, remote NAS, or off-site backup server.
   * - Disaster Recovery
     - **Not a backup.** If the underlying disk array or storage pool fails, all snapshots are lost.
     - Complete recovery artifact. Survives total host and storage pool destruction.
   * - Creation Overhead
     - Instantaneous (copy-on-write pointer freeze).
     - Streams disk chunks over network to backup datastore.
   * - Primary Use Case
     - Rollback point immediately prior to applying risky OS updates or package upgrades.
     - Long-term archiving, ransomware defense, and disaster recovery.

VZDump Backup Modes
~~~~~~~~~~~~~~~~~~~

Proxmox's native backup utility, ``vzdump``, supports three modes:

1. **Snapshot Mode (Recommended):** The VM continues running without interruption.
   QEMU creates a temporary dirty-bitmap and copy-on-write cache to freeze the block
   state at backup initiation. Incoming guest writes are redirected to new blocks
   while existing blocks are streamed to the backup destination.
2. **Suspend Mode:** Pauses the VM, flushes memory state, streams the disk image,
   and resumes VM execution.
3. **Stop Mode:** Shuts the VM down completely, executes a cold disk copy, and restarts
   the VM. Guarantees 100% crash consistency for legacy operating systems lacking
   guest agents.

Proxmox Backup Server (PBS) Integration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Integrating Proxmox VE with **Proxmox Backup Server (PBS)** provides enterprise-grade
backup capabilities:

* **Global Deduplication:** Backup archives are split into 4MB chunks and hashed
  (SHA-256). Duplicate chunks across different VMs, OS versions, and daily backups
  are stored only once.
* **Client-Side Encryption:** Chunks are encrypted on the hypervisor host using
  AES-256-GCM before traversing the network. The backup server never possesses the
  decryption key.
* **Incremental Forever:** Thanks to QEMU dirty-bitmaps, subsequent daily backups of
  a 500GB virtual machine often finish in less than 20 seconds, transferring only the
  few hundred megabytes of changed data.
* **Granular Single-File Restore:** Download individual files or directories directly
  from an encrypted backup archive through the web GUI without restoring the full VM.

Verification and Restore Drill
------------------------------

Regularly test your disaster recovery procedure by restoring a VM to an isolated
test network:

.. code-block:: bash

   # List available backups on local or PBS storage
   pvesm list local --content backup

   # Restore backup archive to VM ID 900 on storage pool local-zfs
   qmrestore /var/lib/vz/dump/vzdump-qemu-100-2026_10_17.vma.zst 900 --storage local-zfs

   # Verify restored VM configuration and boot status
   qm config 900
   qm start 900

Related Topics
--------------

* :doc:`Networking and Storage Architecture <networking_and_storage>`:
  ZFS snapshots and storage pools.
* :doc:`Clustering and High Availability <advanced_clustering_and_ha>`:
  Corosync quorum and HA manager watchdog fencing.
* :doc:`Backup and Disaster Recovery Strategy <../backup_recovery>`:
  Enterprise RPO/RTO calculations and disaster recovery planning.
