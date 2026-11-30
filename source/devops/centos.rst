CentOS Server Preparation
=========================

This guide prepares a fresh CentOS server to run a Django project in production
using uWSGI and Nginx. CentOS Linux 7 and 8 are end-of-life; use a supported
RHEL-family release. Repository names, package availability, and SELinux policy
vary by distribution. The CRB command below applies to compatible version 9
hosts, not every CentOS or RHEL release.


Access the Server
-----------------

Set permissions on your SSH private key and connect to the server:

.. code-block:: bash

    chmod 400 file_name.pem
    ssh -i path-to-your-key.pem ec2-user@your-server-ip


Create a new user
-----------------

Create a new user for managing the application (replace ``username``):

.. code-block:: bash

    sudo adduser username
    sudo passwd username
    sudo usermod -aG wheel username

Optional: Passwordless Sudo
---------------------------

Open the sudoers file safely:

.. code-block:: bash

    sudo EDITOR=nano visudo

Add this line at the bottom (replace ``username``):

.. code-block:: text

    username ALL=(ALL) NOPASSWD:ALL


Initial System Setup
--------------------

Update packages:

.. code-block:: bash

    sudo dnf -y update

Enable the extra package repositories and install build tools:

.. code-block:: bash

    sudo dnf -y install epel-release
    sudo dnf config-manager --set-enabled crb
    sudo dnf -y groupinstall "Development Tools"

Install base tools:

.. code-block:: bash

    sudo dnf -y install nano wget git nginx rsync gcc cmake curl firewalld policycoreutils-python-utils

Enable Nginx at boot and start it now:

.. code-block:: bash

    sudo systemctl enable --now nginx

.. _centos-firewall:

Ensure the active firewall zone permits administrative SSH before changing
firewall state. Keep console access and a second SSH session available. Once
firewalld is active, verify the zone and add the web services before Certbot:

.. code-block:: bash

    # On a fresh host with firewalld stopped, prepare its permanent default zone.
    sudo firewall-offline-cmd --add-service=ssh
    sudo firewall-offline-cmd --add-service=http
    sudo firewall-offline-cmd --add-service=https
    sudo systemctl enable --now firewalld
    sudo firewall-cmd --get-active-zones
    # Replace public with the zone receiving the server interface.
    FIREWALL_ZONE=public
    sudo firewall-cmd --zone="$FIREWALL_ZONE" --add-service=ssh
    sudo firewall-cmd --zone="$FIREWALL_ZONE" --permanent --add-service=ssh
    sudo firewall-cmd --zone="$FIREWALL_ZONE" --permanent --add-service=http
    sudo firewall-cmd --zone="$FIREWALL_ZONE" --permanent --add-service=https
    sudo firewall-cmd --reload

Use ``firewall-offline-cmd`` only while firewalld is stopped. For an existing
running firewall, begin with the active-zone check and preserve its policy.

Generate SSH Keys (ED25519)
---------------------------

Create the .ssh directory if it doesn't exist and set proper permissions:

.. code-block:: bash

    sudo -iu username
    mkdir -p ~/.ssh
    ls -ld ~/.ssh
    sudo chown -R username:username ~/.ssh
    chmod 700 ~/.ssh

Add your local public key to the server authorized keys:

.. code-block:: bash

    nano ~/.ssh/authorized_keys
    chmod 600 ~/.ssh/authorized_keys

Generate a dedicated SSH key on the server and add it to the SSH agent:

.. code-block:: bash

    ssh-keygen -t ed25519 -a 100 -C "shahed@aws-server" -f ~/.ssh/id_ed25519_[project_name]

Optional: configure SSH for GitHub key selection:

.. code-block:: bash

    nano ~/.ssh/config

.. code-block:: text

    Host *
       AddKeysToAgent yes
    Host github-[project_name]
       HostName github.com
       User git
       IdentityFile ~/.ssh/id_ed25519_[project_name]

Verify the SSH connection to GitHub:

.. code-block:: bash

    ssh -T git@github.com

When using a custom host alias defined in ``~/.ssh/config``:

.. code-block:: bash

    ssh -T git@github-[project_name]

See :ref:`github-ssh-authentication` for expected output and troubleshooting guidance.

Install Dependencies
--------------------

.. code-block:: bash
 
    sudo dnf -y install bzip2-devel cairo cairo-devel cryptopp-devel \
    expat-devel gdal gdal-devel libffi-devel libpcap-devel libcurl-devel \
    libxml2-devel ncurses-devel openssl-devel proj proj-devel python3-devel \
    pango pango-devel readline-devel sqlite sqlite-devel tk-devel \
    xz-devel xerces-c-devel zlib-devel gcc python3 python3-pip

Use a currently supported Python release compatible with the application and
Django version. Python 3.8 is end-of-life; do not use its old source-build recipe
for a new server. Confirm the interpreter before creating the virtual environment:

.. code-block:: bash

    python3 --version

If your project uses PostgreSQL client libraries, also install:

.. code-block:: bash

    sudo dnf -y install postgresql-devel

Install PostgreSQL
------------------

Verify the architecture of the server:

.. code-block:: bash

    uname -m

Official downloads and installation instructions for PostgreSQL on Red Hat/CentOS:

`PostgreSQL for Red Hat <https://www.postgresql.org/download/linux/redhat/>`_


Configure Django Environment
----------------------------

Before this step, deploy the project checkout to ``/var/www/myproject``, create
its ``venv`` with the supported interpreter, and install the project requirements
including uWSGI. The service below requires a dedicated ``django`` account:

.. code-block:: bash

    sudo useradd --system --home-dir /var/www/myproject --shell /sbin/nologin django
    sudo chown -R django:nginx /var/www/myproject

Run this once when provisioning the account. Keep deployed code read-only to the
service in a hardened deployment; grant write access only to required data paths.
Create an environment file:

.. code-block:: bash

    nano /var/www/myproject/.env

Example values:

.. code-block:: text

    DEBUG=False
    SECRET_KEY=YOUR_GENERATED_SECRET_KEY
    ALLOWED_HOSTS=example.com,www.example.com
    DATABASE_URL=postgres://YOUR_DATABASE_USER:YOUR_DATABASE_PASSWORD@127.0.0.1:5432/YOUR_DATABASE_NAME

Make sure your Django settings load these values (for example with
``python-decouple`` or ``django-environ``). Protect the file:

.. code-block:: bash

    sudo chown django:nginx /var/www/myproject/.env
    sudo chmod 600 /var/www/myproject/.env

Run Django Production Tasks
---------------------------

.. code-block:: bash

    cd /var/www/myproject
    source venv/bin/activate
    sudo -u django venv/bin/python manage.py migrate
    sudo -u django venv/bin/python manage.py collectstatic --noinput
    sudo -u django venv/bin/python manage.py check --deploy

Configure uWSGI Service
-----------------------

Create a systemd unit file:

.. code-block:: bash

    sudo nano /etc/systemd/system/uwsgi-myproject.service

Use this template (replace ``myproject`` and ``config.wsgi``):

.. code-block:: ini

    [Unit]
    Description=uWSGI daemon for Django project
    After=network.target

    [Service]
    User=django
    Group=nginx
    WorkingDirectory=/var/www/myproject
    EnvironmentFile=/var/www/myproject/.env
    RuntimeDirectory=uwsgi
    RuntimeDirectoryMode=0755
    ExecStart=/var/www/myproject/venv/bin/uwsgi \
        --master \
        --processes 3 \
        --chdir /var/www/myproject \
        --module config.wsgi:application \
        --home /var/www/myproject/venv \
        --socket /run/uwsgi/myproject.sock \
        --chmod-socket=660 \
        --vacuum \
        --die-on-term
    Restart=always
    KillSignal=SIGQUIT
    Type=simple

    [Install]
    WantedBy=multi-user.target

Enable and start uWSGI:

.. code-block:: bash

    sudo systemctl daemon-reload
    sudo systemctl enable --now uwsgi-myproject
    sudo systemctl status uwsgi-myproject

Configure Nginx
---------------

Create Nginx server config:

.. code-block:: bash

    sudo nano /etc/nginx/conf.d/myproject.conf

Example configuration:

.. code-block:: nginx

    server {
        listen 80;
        server_name example.com www.example.com;

        location /static/ {
            alias /var/www/myproject/static/;
        }

        location / {
            include uwsgi_params;
            uwsgi_pass unix:/run/uwsgi/myproject.sock;
        }
    }

Test and start Nginx:

.. code-block:: bash

    sudo nginx -t
    sudo systemctl reload nginx

Install Certbot (Let's Encrypt)
-------------------------------

Install Certbot using Snap and issue certificates with the Nginx plugin:

.. code-block:: bash

    sudo dnf install snapd -y
    sudo systemctl enable --now snapd.socket
    sudo ln -s /var/lib/snapd/snap /snap
    sudo snap install core
    sudo snap install --classic certbot
    sudo ln -s /snap/bin/certbot /usr/bin/certbot
    sudo certbot --nginx

Firewall and SELinux
--------------------

HTTP and HTTPS were enabled during :ref:`initial firewall setup <centos-firewall>`.
Verify the same active zone:

.. code-block:: bash

    sudo firewall-cmd --zone="$FIREWALL_ZONE" --list-all

For a TCP upstream, allow Nginx outbound network connections when required by
SELinux policy. This boolean does not fix UNIX-socket labels or permissions:

.. code-block:: bash

    sudo setsebool -P httpd_can_network_connect 1

Validate Server Health
----------------------

After deployment, verify the core service layers before handing traffic to the
application.

.. code-block:: bash

    sudo systemctl status nginx
    sudo systemctl status uwsgi-myproject
    sudo journalctl -u uwsgi-myproject -n 50 --no-pager
    curl -I -H "Host: example.com" http://127.0.0.1/

Check resource pressure and availability:

.. code-block:: bash

    uptime
    free -h
    df -h
    top

If your application exposes a dedicated health endpoint, use it for automated
checks and load balancer probes:

.. code-block:: bash

    curl -f https://example.com/health/

PostgreSQL Database Backups
---------------------------

After PostgreSQL is installed and the application database is configured, this
script provides a compact plain-SQL backup for the Django server. Replace the
database settings and S3 bucket with values for the host. Run it as a dedicated
``pgbackup`` account with access to the database and bucket. Since ``DB_PASS``
is configured in the script, restrict its ownership and permissions. For
protected password-file storage, archive validation, systemd scheduling, and
restore guidance, use the canonical
:ref:`Automated PostgreSQL Backups to Amazon S3
<postgresql-automated-backups-s3>` procedure.

.. code-block:: bash

    #!/bin/bash

    umask 077

    # Database configurations
    DB_HOST=""
    DB_USER=""
    DB_PASS=""
    DB_PORT=""
    DB_NAME=""

    # Backup configurations
    BACKUP_DIRECTORY="/opt/backups"
    BACKUP_FILE_NAME="${DB_NAME}_$(date +%Y_%m_%d_%H_%M_%S).psql"
    BACKUP_PATH="$BACKUP_DIRECTORY/$BACKUP_FILE_NAME"

    # Log configurations
    LOG_DIRECTORY="/var/log/postgresql/backup"
    LOG_FILE="$LOG_DIRECTORY/database.log"

    # S3 configurations
    BUCKET="YOUR_S3_BUCKET"
    S3_PATH="s3://$BUCKET/postgres/databases/$BACKUP_FILE_NAME"

    # Create required directories
    mkdir -p "$BACKUP_DIRECTORY" "$LOG_DIRECTORY" || exit 1

    # Logging function
    log() {
        printf '[%s] [%s] %s\n' \
            "$(date '+%Y-%m-%d %H:%M:%S %z')" \
            "$1" "$2" >> "$LOG_FILE"
    }

    # Prevent concurrent backup execution
    exec 9>"$LOG_DIRECTORY/database.lock" || exit 1

    if ! flock -n 9; then
        log WARNING "Another backup process is running"
        exit 1
    fi

    # Start execution timer
    START_TIME=$(date +%s)

    log INFO "----------------------------------------"
    log INFO "Database backup process started"

    # Database dumping
    log INFO "Dumping database: $DB_NAME"

    if PGPASSWORD="$DB_PASS" pg_dump \
        -h "$DB_HOST" \
        -U "$DB_USER" \
        -p "$DB_PORT" \
        -d "$DB_NAME" \
        > "$BACKUP_PATH" 2>> "$LOG_FILE"; then

        log INFO "Database dumped successfully"

    else
        log ERROR "Database dump failed"
        rm -f -- "$BACKUP_PATH"
        exit 1
    fi

    # Check backup file
    if [ ! -s "$BACKUP_PATH" ]; then
        log ERROR "Backup file is empty"
        rm -f -- "$BACKUP_PATH"
        exit 1
    fi

    log INFO "Backup file: $BACKUP_FILE_NAME"
    log INFO "Backup size: $(du -h "$BACKUP_PATH" | cut -f1)"

    # Upload backup to AWS S3
    log INFO "Uploading backup to AWS S3"

    if /usr/local/bin/aws s3 cp \
        "$BACKUP_PATH" \
        "$S3_PATH" \
        --only-show-errors >> "$LOG_FILE" 2>&1; then

        log INFO "Backup uploaded successfully"
        log INFO "Destination: $S3_PATH"

    else
        log ERROR "AWS S3 upload failed"
        log WARNING "Local backup retained: $BACKUP_PATH"
        exit 1
    fi

    # Remove local backup only after successful upload
    if rm -- "$BACKUP_PATH"; then
        log INFO "Local backup file removed"
    else
        log ERROR "Failed to remove local backup file"
        exit 1
    fi

    # Calculate execution duration
    END_TIME=$(date +%s)
    DURATION=$((END_TIME - START_TIME))

    log INFO "Execution duration: ${DURATION} seconds"
    log INFO "Database backup completed successfully"
    log INFO "----------------------------------------"

    exit 0

Prepare the backup account and directories. Save the script as
``/usr/local/sbin/postgresql-backup-s3.sh``:

.. code-block:: bash

    sudo useradd --system --user-group --create-home \
        --home-dir /var/lib/pgbackup --shell /sbin/nologin pgbackup
    sudo mkdir -p /opt/backups /var/log/postgresql/backup
    sudo chown pgbackup:pgbackup /opt/backups /var/log/postgresql/backup
    sudo chmod 750 /var/log/postgresql/backup
    sudo nano /usr/local/sbin/postgresql-backup-s3.sh
    sudo chown pgbackup:pgbackup /usr/local/sbin/postgresql-backup-s3.sh
    sudo chmod 700 /usr/local/sbin/postgresql-backup-s3.sh

Configure log rotation in ``/etc/logrotate.d/postgresql-backup``:

.. code-block:: bash

    sudo nano /etc/logrotate.d/postgresql-backup

Add this configuration to the file:

.. code-block:: text

    /var/log/postgresql/backup/*.log {
        daily
        rotate 365
        maxage 365
        missingok
        notifempty
        compress
        delaycompress
        dateext
        dateformat -%Y-%m-%d
        create 0600 pgbackup pgbackup
        su pgbackup pgbackup
    }

Check the script syntax, run it as the backup account, and inspect the log:

.. code-block:: bash

    sudo -u pgbackup bash -n /usr/local/sbin/postgresql-backup-s3.sh
    sudo logrotate -d /etc/logrotate.d/postgresql-backup
    sudo -u pgbackup /usr/local/sbin/postgresql-backup-s3.sh
    sudo tail -n 50 /var/log/postgresql/backup/database.log

The ``logrotate -d`` command prints the actions it would take without rotating
files. Follow new log entries while a run is in progress with:

.. code-block:: bash

    sudo tail -f /var/log/postgresql/backup/database.log
