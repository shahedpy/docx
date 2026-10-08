SSH and a LAMP Web Server
=========================

SSH provides encrypted remote login and file transfer. A LAMP stack combines
Linux, Apache HTTP Server, a MySQL-compatible database such as MariaDB, and
PHP. This guide uses Ubuntu or Debian package names for a basic lab server;
production deployments should use maintained releases and a reviewed
firewall policy.

Connect to a Linux Host with SSH
--------------------------------

Create a dedicated Ed25519 key on the client if you do not already have one
for this purpose:

.. code-block:: bash

   ssh-keygen -t ed25519 -a 100 -C "workstation-to-server"

Keep the private key on the client and restrict its permissions:

.. code-block:: bash

   chmod 700 ~/.ssh
   chmod 600 ~/.ssh/id_ed25519

Add only the public key (``~/.ssh/id_ed25519.pub``) to the account's
``~/.ssh/authorized_keys`` file using a trusted initial access method. On the
server, restrict the account's SSH directory and authorized-key file:

.. code-block:: bash

   chmod 700 ~/.ssh
   chmod 600 ~/.ssh/authorized_keys

Never copy a private key into a server's ``authorized_keys`` file. Connect
from the client:

.. code-block:: bash

   ssh -i ~/.ssh/id_ed25519 USERNAME@SERVER_ADDRESS

Configure an alias in the client-side ``~/.ssh/config``:

.. code-block:: text

   Host lab-web
       HostName SERVER_ADDRESS
       User USERNAME
       IdentityFile ~/.ssh/id_ed25519
       IdentitiesOnly yes

Then connect with ``ssh lab-web``. Verify the server host key using a trusted
channel on the first connection. Do not bypass host-key checking to silence a
warning.

Harden Remote Access Carefully
------------------------------

Use a non-root account with narrowly scoped ``sudo`` access. If you plan to
disable password login, first confirm key-based login in a second session and
retain console access. Back up the SSH configuration, validate it, and reload
the distribution's SSH service only after validation:

.. code-block:: bash

   sudo sshd -t
   sudo systemctl reload ssh
   sudo systemctl status ssh

On distributions where the service is named ``sshd``, use that service name.
Permit SSH through the active firewall before changing remote access rules.
Avoid exposing database ports directly to the public internet.

Install the LAMP Packages
-------------------------

Update packages and install Apache, MariaDB, PHP, and the PHP database
extension on a Debian or Ubuntu lab host:

.. code-block:: bash

   sudo apt update
   sudo apt install --yes apache2 mariadb-server php libapache2-mod-php php-mysql
   sudo systemctl enable --now apache2 mariadb
   sudo systemctl status apache2 mariadb

Allow HTTP and HTTPS only through the firewall manager already used by the
host. If using UFW, check its current rules and allow SSH before enabling it
remotely:

.. code-block:: bash

   sudo ufw status verbose
   sudo ufw allow OpenSSH
   sudo ufw allow 'Apache Full'

Do not enable UFW blindly on a host managed by firewalld or another network
policy. A cloud security rule or upstream firewall may also need to allow web
traffic.

Deploy and Verify a Simple PHP Page
-----------------------------------

Apache's default document root on Debian-family systems is
``/var/www/html``. Install a small application there through a controlled
deployment process. Verify PHP from the command line:

.. code-block:: bash

   php --version
   apache2ctl configtest
   curl --fail --head http://127.0.0.1/

The HTTP response confirms Apache is serving a page; it does not prove the
application or database is healthy. Do not leave a public ``phpinfo()`` page
on the server because it exposes configuration details.

Create a dedicated database and least-privilege database account for the
application. Store credentials in a protected secret mechanism or restricted
environment file, not in a public web directory or source repository. Use
TLS, automatic security updates where appropriate, application health checks,
and tested backups before serving real users.

Related Topics
--------------

* :doc:`Linux System Administration <system_administration>`
* :doc:`Linux Development Workstation Setup <workstation_setup>`
* :doc:`Nginx <../nginx>`
* :doc:`Server Health Check Operations <../server_health_checks>`
* :doc:`Backup and Disaster Recovery <../backup_recovery>`
