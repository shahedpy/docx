CentOS Server Preparation
=========================

Visual Summary
--------------

.. figure:: assets/centos-server-preparation-topic-map.svg
   :alt: Prepare a CentOS Django Server showing Access and users, Base system, Application data, Serving stack, Health validation
   :align: center
   :width: 100%
   :class: topic-infographic

   A production host is ready only when access, services, policy, and end-to-end health all
   pass.

This guide prepares a fresh CentOS server to run a Django project in production
using uWSGI and Nginx.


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

    %wheel ALL=(ALL) NOPASSWD:ALL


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

Enable and start firewall:

.. code-block:: bash

    sudo systemctl enable --now firewalld

Generate SSH Keys (ED25519)
---------------------------

Create the .ssh directory if it doesn't exist and set proper permissions:

.. code-block:: bash

    mkdir -p ~/.ssh
    ls -ld ~/.ssh
    sudo chown -R username:username ~/.ssh
    chmod 700 ~/.ssh

Add your local public key to the server authorized keys:

.. code-block:: bash

    sudo nano ~/.ssh/authorized_keys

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
       IdentityFile ~/.ssh/id_rsa_[project_name]

Install Dependencies
--------------------

.. code-block:: bash
 
    sudo dnf -y install bzip2-devel cairo cairo-devel cryptopp-devel \
    expat-devel gdal gdal-devel libffi-devel libpcap-devel libcurl-devel \
    libxml2-devel ncurses-devel openssl-devel proj proj-devel python3-devel \
    pango pango-devel readline-devel sqlite sqlite-devel tk-devel \
    xz-devel xerces-c-devel zlib-devel gcc python3 python3-pip

If you need Python 3.8.15 specifically, build it from source:

.. code-block:: bash

    cd /tmp/ && wget https://www.python.org/ftp/python/3.8.15/Python-3.8.15.tgz &&
    tar xzf Python-3.8.15.tgz && cd Python-3.8.15 && ./configure --enable-optimizations &&
    make && sudo make altinstall && python3.8 --version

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

Create an environment file:

.. code-block:: bash

    nano /var/www/myproject/.env

Example values:

.. code-block:: text

    DEBUG=False
    SECRET_KEY=change-me
    ALLOWED_HOSTS=example.com,www.example.com
    DATABASE_URL=postgres://user:password@127.0.0.1:5432/dbname

Make sure your Django settings load these values (for example with
``python-decouple`` or ``django-environ``).

Run Django Production Tasks
---------------------------

.. code-block:: bash

    cd /var/www/myproject
    source venv/bin/activate
    python manage.py migrate
    python manage.py collectstatic --noinput
    python manage.py check --deploy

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

Allow HTTP and HTTPS through the firewall:

.. code-block:: bash

    sudo firewall-cmd --permanent --add-service=http
    sudo firewall-cmd --permanent --add-service=https
    sudo firewall-cmd --permanent --add-port=8000/tcp
    sudo firewall-cmd --reload
    sudo firewall-cmd --list-all

Allow Nginx to connect to uWSGI through socket/proxy:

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
    curl -I http://127.0.0.1/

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
