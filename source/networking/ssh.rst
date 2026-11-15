.. _secure-shell-ssh:

Secure Shell (SSH) and Network Device Management
================================================

.. figure:: assets/ssh-remote-management.svg
   :alt: Secure Shell architecture diagram showing an engineer workstation connecting over an encrypted TCP port 22 tunnel to a Cisco switch, the four-step handshake workflow, CCNA protocol essentials, and a comparison matrix against legacy Telnet.
   :align: center
   :width: 100%
   :class: topic-infographic

   SSH encrypts remote device management traffic over TCP port 22, replacing unencrypted Telnet sessions.

Overview
--------

**Secure Shell (SSH)** is a cryptographic network protocol operating at the
Application layer (Layer 7) that provides secure remote command-line login,
device configuration, and administrative control over untrusted networks.
Network engineers and systems administrators use SSH to manage network devices—such
as Cisco routers, switches, and firewalls—as well as Unix/Linux servers,
without requiring physical access or a serial console cable in the server room.

SSH was created to replace insecure legacy protocols such as **Telnet**,
**rlogin**, and **rsh**, which transmit passwords, usernames, and administrative
commands in unencrypted cleartext.

.. legacy-anchor:: why-use-ssh

SSH Benefits and Use Cases
~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Encrypted Communication**: Encrypts all transmitted data, commands, and
  responses using robust symmetric ciphers (such as AES or ChaCha20).
* **Secure Remote Login**: Authenticates client identities using passwords or
  asymmetric public-key cryptography before granting terminal access.
* **Credential Protection**: Protects administrative usernames and secrets from
  network eavesdropping, packet sniffing, and unauthorized interception.
* **Remote Router & Switch Administration**: Allows complete configuration,
  monitoring, and diagnostics of enterprise infrastructure across local or wide
  area networks.
* **Data Integrity**: Uses Message Authentication Codes (HMAC) to ensure packets
  have not been modified or injected in transit.

Protocol Essentials and CCNA Core Points
----------------------------------------

In networking and certification curricula (such as Cisco CCNA), understanding
the core attributes of SSH is essential:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Specification
     - Detail
   * - **Full Form**
     - Secure Shell
   * - **Protocol Suite**
     - TCP/IP Protocol Suite
   * - **OSI Layer**
     - Layer 7 (Application Layer)
   * - **Transport Protocol**
     - TCP (Transmission Control Protocol) for reliable delivery
   * - **Default Port**
     - **TCP Port 22**
   * - **Recommended Version**
     - **SSH Version 2 (SSHv2)**; SSHv1 contains known cryptographic weaknesses
   * - **Primary Purpose**
     - Secure remote management and interactive terminal access
   * - **Target Systems**
     - Cisco Routers & Switches, firewalls, Linux/Unix servers, embedded network appliances

SSH vs. Telnet Comparison
-------------------------

Telnet was historically the default method for accessing remote command lines on
network equipment. Because Telnet sends all session data in cleartext, it is
vulnerable to interception by any observer on the network path.

.. list-table::
   :header-rows: 1
   :widths: 22 39 39

   * - Feature
     - SSH (Secure Shell)
     - Telnet (Legacy)
   * - **Security**
     - Encrypted session (confidentiality guaranteed)
     - Cleartext (plaintext transmission)
   * - **Default Port**
     - **TCP 22**
     - **TCP 23**
   * - **Transport**
     - TCP (reliable byte stream)
     - TCP (reliable byte stream)
   * - **Credential Protection**
     - Passwords and keys encrypted in transit
     - Passwords and usernames transmitted in cleartext
   * - **Data Integrity**
     - Cryptographic checksums (HMAC) prevent tampering
     - None; susceptible to packet injection and tampering
   * - **Remote Access**
     - Yes
     - Yes
   * - **Industry Status**
     - **Standard & Required** for modern operations
     - **Deprecated & Prohibited** on production networks

SSH Session Negotiation Workflow
--------------------------------

An SSH session establishes security through a four-stage lifecycle before an
engineer can run administrative commands:

1. **TCP Connection Initiation**:
   The client workstation initiates a standard TCP 3-way handshake (SYN, SYN-ACK,
   ACK) with the target device on destination port ``22``.

2. **Protocol Version and Key Exchange**:
   Both endpoints exchange protocol strings (confirming SSHv2 compatibility).
   They use an asymmetric key agreement algorithm—such as **Diffie-Hellman** or
   **ECDH**—to derive a shared session secret. The network switch presents its
   public **host key** to the client. The client verifies the host key against
   its local cache (e.g., ``~/.ssh/known_hosts``) to verify the device's
   identity and eliminate Man-in-the-Middle (MITM) attacks.

3. **User Authentication over the Encrypted Tunnel**:
   Once symmetric encryption (e.g., AES) is active, all further communication is
   encrypted. The client sends user credentials—either a username/password or a
   cryptographic signature using a private key—through the secure tunnel. The
   device validates the credentials against its local user database or an
   enterprise AAA server (RADIUS/TACACS+).

4. **Encrypted Interactive Shell Session**:
   Upon successful authentication, the device opens a virtual terminal (VTY)
   channel. The network engineer can safely inspect configurations, verify
   operational state, and apply changes.

.. _essential-ssh-commands:

Essential SSH Commands (Client Administration Toolkit)
------------------------------------------------------

Day-to-day administration of Linux servers, cloud infrastructure, and network
appliances relies on a core set of client-side SSH commands, utilities, and
runtime flags. The following reference matrix provides an executive cheatsheet of
the essential commands, followed by detailed usage guidelines and practical
examples:

.. list-table:: Essential SSH Commands and Access Patterns Cheatsheet
   :header-rows: 1
   :widths: 22 34 16 28

   * - Operation / Task
     - Command Syntax & Example
     - Mode / Flag
     - Operational Behavior & Notes
   * - **Basic Remote Shell**
     - ``ssh user@host``
     - Default (TCP ``22``)
     - Connects to remote host on default port. Prompts for password or authenticates automatically via active SSH agent key.
   * - **Custom Port Access**
     - ``ssh -p 2222 user@host``
     - ``-p <port>``
     - Targets non-standard port to evade automated scanners, access port-forwarded NAT rules, or reach containerized daemons.
   * - **Identity Key Selection**
     - ``ssh -i ~/.ssh/id_ed25519 user@host``
     - ``-i <identity>``
     - Bypasses default key discovery order; prevents ``Too many authentication failures`` when multiple private keys exist.
   * - **Generate Keypair**
     - ``ssh-keygen -t ed25519 -C "admin@corp"``
     - Asymmetric PKI
     - Generates modern elliptic-curve public/private keypair (Ed25519 offers faster handshakes and superior security over legacy RSA).
   * - **Install Public Key**
     - ``ssh-copy-id -i ~/.ssh/id_ed25519.pub user@host``
     - Passwordless
     - Appends public key directly into remote ``~/.ssh/authorized_keys`` with strict ``0600`` permissions for passwordless access.
   * - **Secure File Copy (SCP)**
     - ``scp config.tar.gz user@host:/var/backups/``
     - Push / Pull
     - Transfers files encrypted over SSH. Use ``-r`` for recursive directories and uppercase ``-P <port>`` for custom ports.
   * - **Interactive SFTP**
     - ``sftp user@host``
     - Interactive
     - Opens secure interactive file management session supporting ``ls``, ``cd``, ``get <remote>``, and ``put <local>``.
   * - **Local Port Forwarding**
     - ``ssh -L 8080:localhost:80 user@host``
     - ``-L [bind:]port:host:hostport``
     - Tunnels remote service to local workstation. Accessing ``http://localhost:8080`` securely reaches remote private service.
   * - **Bastion Jump Host**
     - ``ssh -J jump@bastion:22 user@target``
     - ``-J <bastion>``
     - Transparently traverses an intermediate DMZ jump host or bastion proxy to reach isolated internal private network nodes.
   * - **Verbose Debugging**
     - ``ssh -v user@host`` (or ``-vv``, ``-vvv``)
     - Diagnostics
     - Outputs detailed traces of cipher negotiation, offered public keys, server responses, and reasons for authentication failure.

1. Basic Remote Shell Connection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The fundamental command connects to a remote host on default TCP port 22:

.. code-block:: bash

   ssh user@192.168.1.50
   ssh admin@router.corp.internal

* Upon first connection, the client prompts to verify the remote host's public
  key fingerprint, saving it to ``~/.ssh/known_hosts``.
* If no username is specified (e.g., ``ssh 192.168.1.50``), the client defaults
  to the current local operating system username.

2. Connect to a Non-Standard Port (``-p``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To evade automated internet port scanners, access containerized daemons, or
comply with custom firewall rules, SSH servers often listen on alternative ports:

.. code-block:: bash

   ssh -p 2222 admin@10.0.0.1

.. note::

   When specifying a custom port with ``ssh``, use a lowercase ``-p 2222``. Note
   that ``scp`` uses a capital ``-P 2222`` for port selection.

3. Select a Specific Private Identity Key (``-i``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When an administrator manages multiple servers across different organizations,
they typically maintain distinct private keys. The ``-i`` flag specifies the
exact key file:

.. code-block:: bash

   ssh -i ~/.ssh/id_ed25519_prod devops@prod-server.corp.com

* Explicitly targeting a key prevents the client from cycling through multiple
  default keys, avoiding the common error: ``Too many authentication failures``.

4. Generate a Cryptographic Keypair (``ssh-keygen``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Public-key authentication is far more secure than passwords. Generate a modern
asymmetric keypair using the high-performance **Ed25519** elliptic-curve algorithm:

.. code-block:: bash

   ssh-keygen -t ed25519 -C "admin@company.com"

* Press Enter to accept the default location (``~/.ssh/id_ed25519``).
* Enter a strong passphrase to encrypt the private key on disk.
* Produces two files:
  - Private key: ``~/.ssh/id_ed25519`` (kept secret; never shared).
  - Public key: ``~/.ssh/id_ed25519.pub`` (installed on remote servers).

5. Install Public Key to Remote Server (``ssh-copy-id``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The quickest and safest way to configure passwordless public-key authentication
is using ``ssh-copy-id``:

.. code-block:: bash

   ssh-copy-id -i ~/.ssh/id_ed25519.pub admin@192.168.1.50

* Appends the specified public key to ``~/.ssh/authorized_keys`` on the target.
* Automatically creates the remote ``~/.ssh`` directory and enforces strict
  POSIX file permissions (``0700`` on directory, ``0600`` on ``authorized_keys``).

6. Secure File Copy (``scp``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``scp`` utility transfers files between hosts through the encrypted SSH
transport layer:

.. code-block:: bash

   # Copy a local file to a remote server directory
   scp router-backup.cfg admin@192.168.1.50:/var/backups/

   # Recursively copy an entire directory using a non-standard port
   scp -P 2222 -r ./network-configs/ admin@192.168.1.50:/etc/configs/

7. Interactive Secure File Transfer (``sftp``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For interactive file management (listing, navigating directories, downloading,
and uploading), open an SFTP session:

.. code-block:: bash

   sftp admin@192.168.1.50

Common internal SFTP commands:

* ``ls``: List remote files
* ``pwd``: Print remote working directory
* ``get firmware.bin``: Download file from remote server to local machine
* ``put update.pkg``: Upload local file to remote server
* ``bye`` or ``exit``: Terminate session

8. Local Port Forwarding / SSH Tunneling (``-L``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Local port forwarding maps a local TCP port to a remote destination through the
secure SSH encrypted tunnel:

.. code-block:: bash

   # Syntax: ssh -L [local_port]:[target_destination]:[target_port] user@bastion
   ssh -L 8080:localhost:80 admin@10.0.0.50

* The client listens on local port ``8080``. Any traffic sent to
  ``http://localhost:8080`` travels through the encrypted SSH connection to
  ``10.0.0.50`` and is forwarded to port ``80``.
* Extremely valuable for securely accessing web management consoles, Grafana
  dashboards, or PostgreSQL databases (``5432``) bound strictly to localhost on
  remote servers.

9. Bastion / Jump Host Traversal (``-J``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To connect to private, internal servers in an isolated DMZ, use the ``-J`` flag
to tunnel transparently through a designated jump host or bastion:

.. code-block:: bash

   ssh -J bastion.corp.com:22 admin@10.10.20.15

* Replaces tedious multi-step manual logins or legacy ``ProxyCommand`` netcat pipelines.
* Supports chaining multiple jump bastions separated by commas:
  ``ssh -J jump1,jump2 admin@target.internal``.

10. Verbose Debugging & Diagnostics (``-v``, ``-vvv``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When a connection hangs or authentication is rejected, enable verbose logging:

.. code-block:: bash

   ssh -v admin@192.168.1.50      # Basic debugging (offered keys, handshake)
   ssh -vvv admin@192.168.1.50     # Maximum trace (cipher details, raw state)

Diagnostic output immediately reveals:

* Whether the server's TCP port 22 is reachable or blocked by a firewall.
* Which private identity keys are being tested against the server.
* The exact cryptographic ciphers negotiated.
* Why authentication failed (e.g., ``Permission denied (publickey)``).

Client Configuration Optimization (``~/.ssh/config``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Rather than typing long flags repeatedly, configure persistent host aliases in
``~/.ssh/config``:

.. code-block:: text

   Host core-switch
       HostName 10.10.100.1
       User admin
       Port 2222
       IdentityFile ~/.ssh/id_ed25519_net
       ProxyJump jump.corp.internal

Now, simply running ``ssh core-switch`` automatically applies the custom port,
identity key, and jump host traversal.

File Permission Rules
~~~~~~~~~~~~~~~~~~~~~

OpenSSH enforces strict client-side file permissions. If permissions are too open,
the client will ignore keys and abort connections:

.. code-block:: bash

   chmod 700 ~/.ssh
   chmod 600 ~/.ssh/id_*
   chmod 644 ~/.ssh/*.pub
   chmod 600 ~/.ssh/config

.. tip::

   To verify SSH public-key authentication against services that do not provide
   interactive shell access (such as GitHub), use the ``-T`` flag to disable
   pseudo-terminal allocation:

   .. code-block:: bash

      ssh -T git@github.com

   For connection verification details, verbose debugging, and port 443 fallback,
   see :ref:`github-ssh-authentication`.

Configuring SSH on Cisco Network Devices
----------------------------------------

Enabling SSH on Cisco IOS requires satisfying cryptographic prerequisites before
the daemon can accept inbound connections on virtual terminal lines.

Prerequisites
~~~~~~~~~~~~~

To enable SSH on Cisco IOS:

* A non-default device hostname.
* An IP domain name (required by Cisco IOS to generate the cryptographic key label).
* A generated RSA key pair with a minimum modulus of 1024 bits (2048 bits recommended).
* At least one local user account with administrative privilege or AAA integration.
* Virtual teletype (VTY) lines configured to allow SSH connections.

Configuration Steps
~~~~~~~~~~~~~~~~~~~

1. Enter global configuration mode and set a unique hostname and domain name:

   .. code-block:: text

      Switch# configure terminal
      Switch(config)# hostname SW-CORE-01
      SW-CORE-01(config)# ip domain-name example.com

2. Generate the RSA cryptographic key pair:

   .. code-block:: text

      SW-CORE-01(config)# crypto key generate rsa modulus 2048

3. Enforce SSH Version 2:

   .. code-block:: text

      SW-CORE-01(config)# ip ssh version 2

4. Create an administrative user account with a strong secret:

   .. code-block:: text

      SW-CORE-01(config)# username admin privilege 15 secret SuperSecretPassword123!

5. Configure virtual terminal (VTY) lines to accept **only** SSH connections:

   .. code-block:: text

      SW-CORE-01(config)# line vty 0 4
      SW-CORE-01(config-line)# login local
      SW-CORE-01(config-line)# transport input ssh
      SW-CORE-01(config-line)# exit

.. tip::

   Setting ``transport input ssh`` explicitly disables Telnet on those VTY
   lines. Never leave ``transport input all`` configured on production network
   devices.

Essential Remote Management Commands
------------------------------------

Once connected through SSH, network engineers use operational commands to
inspect device health and topology:

* **Inspect Active Configuration**:

  .. code-block:: text

     SW-CORE-01# show running-config

  Displays the current memory-resident configuration, including interface
  settings, VLANs, and routing protocols.

* **Verify Interface Status**:

  .. code-block:: text

     SW-CORE-01# show ip interface brief

  Provides a summary of all physical and logical interfaces, assigned IP
  addresses, Layer 1 status (``Status``), and Layer 2 line protocol
  (``Protocol``).

* **Inspect VLAN Configuration**:

  .. code-block:: text

     SW-CORE-01# show vlan brief

  Lists all configured Virtual LANs and displays which switchports are assigned
  to each VLAN.

* **Verify Active SSH Sessions**:

  .. code-block:: text

     SW-CORE-01# show ip ssh
     SW-CORE-01# show ssh

  Confirms SSH version, authentication timeout, retry counts, and currently
  active remote sessions with client IP addresses.

Security Hardening Best Practices
---------------------------------

1. **Restrict VTY Access with ACLs**:
   Apply an Access Control List (ACL) to virtual terminal lines so that only
   authorized management subnets or jump hosts can initiate SSH connections:

   .. code-block:: text

      SW-CORE-01(config)# ip access-list standard MGMT-HOSTS
      SW-CORE-01(config-std-nacl)# permit 10.10.100.0 0.0.0.255
      SW-CORE-01(config-std-nacl)# exit
      SW-CORE-01(config)# line vty 0 4
      SW-CORE-01(config-line)# access-class MGMT-HOSTS in

2. **Configure Authentication Timeouts and Retries**:
   Mitigate brute-force attempts by shortening connection timeouts and limiting
   failed attempts:

   .. code-block:: text

      SW-CORE-01(config)# ip ssh time-out 60
      SW-CORE-01(config)# ip ssh authentication-retries 3

3. **Use Dedicated Out-of-Band (OOB) Management**:
   Whenever possible, route SSH management traffic over dedicated management
   VLANs or physical management ports rather than production data paths.

Verification
------------

1. Connect from a client workstation or terminal:

   .. code-block:: bash

      ssh admin@10.10.100.1

2. On the switch, confirm that the inbound session is running under SSHv2:

   .. code-block:: text

      SW-CORE-01# show ssh
      %No SSHv1 server connections running.
      Connection Version Mode Encryption  Hmac         State             Username
      0          2.0     IN   aes256-ctr  hmac-sha2-256 Session started   admin

3. Verify that Telnet access is rejected:

   .. code-block:: bash

      telnet 10.10.100.1
      # Output: Connection refused by remote host

Troubleshooting
---------------

Connection Refused
~~~~~~~~~~~~~~~~~~

* **Cause**: SSH is not active, RSA keys have not been generated, or the VTY
  lines lack ``transport input ssh``.
* **Solution**: Run ``show ip ssh`` on the console. If SSH is disabled, ensure
  a hostname and domain name are set, generate the RSA key pair with ``crypto
  key generate rsa``, and verify the VTY line configuration.

Host Key Verification Failed
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Cause**: The network device was replaced, re-provisioned, or its RSA keys
  were regenerated, causing a mismatch with the client's ``known_hosts`` file.
* **Solution**: On the client machine, remove the old key fingerprint:

  .. code-block:: bash

     ssh-keygen -R 10.10.100.1

  Then reconnect and verify the fingerprint provided by the device console.

Authentication Failure
~~~~~~~~~~~~~~~~~~~~~~

* **Cause**: Incorrect username, password, or missing ``login local`` on the VTY
  lines.
* **Solution**: Check that the local user has an active secret and that the VTY
  lines specify ``login local`` (or point to an active AAA method list).

Connection Timed Out
~~~~~~~~~~~~~~~~~~~~

* **Cause**: Network routing failure, an intermediate firewall blocking TCP port
  22, or an ``access-class`` ACL denying the client's IP address.
* **Solution**: Verify basic ICMP reachability with ``ping``, inspect the
  management ACL applied to the VTY lines, and ensure TCP port 22 is permitted
  along the network path.

Related Topics
--------------

* :doc:`OSI Model <osi_model>`
* :doc:`TCP/IP Protocol Suite and Data Transmission <tcp_ip>`
* :doc:`Networking Quick Reference <quick_reference>`
* :doc:`MikroTik RouterOS Basics <mikrotik>`
* :doc:`Network Automation and a Python Lab <network_automation>`
* :doc:`SSH and a LAMP Web Server <../devops/linux/ssh_and_lamp>`
