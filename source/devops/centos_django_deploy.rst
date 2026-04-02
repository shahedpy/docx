CentOS Server Preparation for Django Deployment
===============================================

This guide prepares a fresh CentOS server to run a Django project in production
using Gunicorn and Nginx.

Prerequisites
-------------

1. A CentOS server (CentOS Stream/RHEL-compatible workflow).
2. A non-root user with sudo access.
3. A domain name pointed to your server (optional but recommended).

Access the Server
-----------------

Set permissions on your SSH private key and connect to the server:

.. code-block:: bash

    chmod 400 file_name.pem
    ssh -i path-to-your-key.pem ec2-user@your-server-ip

Generate SSH Keys (ED25519)
---------------------------

Generate a dedicated SSH key on the server and add it to the SSH agent:

.. code-block:: bash

    ssh-keygen -t ed25519 -a 100 -C "shahed@aws-server" -f ~/.ssh/id_ed25519_[project_name]
    eval "$(ssh-agent -s)"
    ssh-add ~/.ssh/id_ed25519_[project_name]
    nano ~/.ssh/config

Optional: add your local public key to the server authorized keys:

.. code-block:: bash

    nano ~/.ssh/authorized_keys

Initial System Setup
--------------------

Update packages:

.. code-block:: bash

    sudo dnf -y update

Install base tools:

.. code-block:: bash

    sudo dnf -y install git curl wget nano firewalld policycoreutils-python-utils

Enable and start firewall:

.. code-block:: bash

    sudo systemctl enable --now firewalld

Optional: Passwordless Sudo
---------------------------

Open the sudoers file safely:

.. code-block:: bash

    sudo EDITOR=nano visudo

Add this line at the bottom (replace ``username``):

.. code-block:: text

    username ALL=(ALL) NOPASSWD: ALL

Create a Django App User
------------------------

Create a dedicated system user for running the application:

.. code-block:: bash

    sudo useradd --system --create-home --shell /bin/bash django

Prepare app directories:

.. code-block:: bash

    sudo mkdir -p /var/www/myproject
    sudo chown -R django:django /var/www/myproject

Install Python and Build Dependencies
-------------------------------------

.. code-block:: bash

    sudo dnf -y install python3 python3-pip python3-devel gcc

If your project uses PostgreSQL client libraries, also install:

.. code-block:: bash

    sudo dnf -y install postgresql-devel

Deploy Project Code
-------------------

Switch to your app user:

.. code-block:: bash

    sudo -iu django

Clone and enter project directory:

.. code-block:: bash

    cd /var/www/myproject
    git clone <your_repo_url> .

Create virtual environment and install dependencies:

.. code-block:: bash

    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
    pip install gunicorn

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

Configure Gunicorn Service
--------------------------

Create a systemd unit file:

.. code-block:: bash

    sudo nano /etc/systemd/system/gunicorn.service

Use this template (replace ``myproject`` and ``config.wsgi``):

.. code-block:: ini

    [Unit]
    Description=Gunicorn daemon for Django project
    After=network.target

    [Service]
    User=django
    Group=nginx
    WorkingDirectory=/var/www/myproject
    EnvironmentFile=/var/www/myproject/.env
    ExecStart=/var/www/myproject/venv/bin/gunicorn \
        --workers 3 \
        --bind unix:/run/gunicorn.sock \
        config.wsgi:application

    [Install]
    WantedBy=multi-user.target

Enable and start Gunicorn:

.. code-block:: bash

    sudo systemctl daemon-reload
    sudo systemctl enable --now gunicorn
    sudo systemctl status gunicorn

Install and Configure Nginx
---------------------------

Install Nginx:

.. code-block:: bash

    sudo dnf -y install nginx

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
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            proxy_pass http://unix:/run/gunicorn.sock;
        }
    }

Test and start Nginx:

.. code-block:: bash

    sudo nginx -t
    sudo systemctl enable --now nginx

Firewall and SELinux
--------------------

Allow HTTP/HTTPS:

.. code-block:: bash

    sudo firewall-cmd --permanent --add-service=http
    sudo firewall-cmd --permanent --add-service=https
    sudo firewall-cmd --reload

Allow Nginx to connect to Gunicorn through socket/proxy:

.. code-block:: bash

    sudo setsebool -P httpd_can_network_connect 1

HTTPS with Let's Encrypt (Recommended)
--------------------------------------

Install Certbot for Nginx:

.. code-block:: bash

    sudo dnf -y install certbot python3-certbot-nginx

Issue certificate:

.. code-block:: bash

    sudo certbot --nginx -d example.com -d www.example.com

Final Verification
------------------

1. Confirm services are running:

.. code-block:: bash

    sudo systemctl status gunicorn
    sudo systemctl status nginx

2. Open your domain in a browser.
3. Check logs if needed:

.. code-block:: bash

    sudo journalctl -u gunicorn -f
    sudo tail -f /var/log/nginx/error.log