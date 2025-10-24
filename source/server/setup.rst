Server Setup Guide
==================

This comprehensive guide covers the complete server setup process from initial access to production deployment.

Prerequisites
-------------

* SSH key for server access
* Root or sudo privileges
* Basic Linux command knowledge

Initial Server Access
---------------------

Access the Server
~~~~~~~~~~~~~~~~~

.. code-block:: bash

   chmod 400 file_name.pem
   ssh -i path-to-your-key.pem ec2-user@your-server-ip

Set Timezone
~~~~~~~~~~~~

.. code-block:: bash

   date
   timedatectl list-timezones | grep Dhaka
   sudo timedatectl set-timezone Asia/Dhaka
   timedatectl

System Configuration
--------------------

Install Essential Software
~~~~~~~~~~~~~~~~~~~~~~~~~~

**CentOS 9 / RHEL 9:**

.. code-block:: bash

   sudo dnf -y upgrade &&
   sudo dnf -y update &&
   sudo dnf -y groupinstall "Development Tools" && 
   sudo dnf -y install epel-release nano wget git nginx gcc cmake && 
   sudo systemctl enable --now nginx

**CentOS 7:**

.. code-block:: bash

   sudo yum -y upgrade &&
   sudo yum -y update &&
   sudo yum -y groupinstall "Development Tools" && 
   sudo yum -y install epel-release nano wget git nginx gcc cmake
   sudo systemctl enable --now nginx

Configure PowerTools
~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo dnf config-manager --set-enabled powertools
   sudo dnf config-manager --set-enabled crb

Swap Memory Configuration
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   # Create swap file
   sudo fallocate -l 4G /swapfile
   sudo chmod 600 /swapfile
   sudo mkswap /swapfile
   sudo swapon /swapfile

   # Make it permanent
   echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab

Development Tools
-----------------

Install Development Libraries
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo dnf -y install bzip2-devel cairo cairo-devel cryptopp-devel \
   expat-devel gdal gdal-devel libffi-devel libpcap-devel libcurl-devel \
   libxml2-devel ncurses-devel openssl-devel proj proj-devel python3-devel \
   pango pango-devel readline-devel sqlite-devel tk-devel \
   xz-devel xerces-c-devel zlib-devel

   export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH

Python Installation
~~~~~~~~~~~~~~~~~~~

**Install Python 3.8:**

.. code-block:: bash

   cd /tmp
   wget https://www.python.org/ftp/python/3.8.15/Python-3.8.15.tgz
   tar -xzf Python-3.8.15.tgz
   cd Python-3.8.15
   ./configure --enable-optimizations
   make -j$(nproc)
   sudo make altinstall

PostgreSQL Installation
~~~~~~~~~~~~~~~~~~~~~~~

**Install PostgreSQL 15:**

.. code-block:: bash

   sudo dnf install -y https://download.postgresql.org/pub/repos/yum/reporpms/EL-9-x86_64/pgdg-redhat-repo-latest.noarch.rpm
   sudo dnf -qy module disable postgresql
   sudo dnf install -y postgresql15-server postgresql15-contrib
   sudo /usr/pgsql-15/bin/postgresql-15-setup initdb
   sudo systemctl enable --now postgresql-15

**Change PostgreSQL Password:**

.. code-block:: bash

   sudo -u postgres psql
   ALTER USER postgres PASSWORD 'your_password';
   \q

Directory Setup
---------------

Configure /opt Directory
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo chown -R ec2-user:nginx /opt && sudo chmod -R 777 /opt && sudo chmod g+s /opt

Create Backup and Scripts Folders
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   mkdir /opt/backups && mkdir /opt/scripts

SSH Key Configuration
~~~~~~~~~~~~~~~~~~~~~

**Add Local SSH to Server:**

.. code-block:: bash

   sudo nano .ssh/authorized_keys

**Generate Server SSH Keys:**

.. code-block:: bash

   # RSA
   ssh-keygen -t rsa -b 4096

   # ED25519 (recommended)
   ssh-keygen -t ed25519 -C "your_email@example.com"

Project Setup
-------------

Clone and Configure Project
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   cd /opt/
   git clone -b <branchname> <remote-repo-url>
   mv <old_name> <new_name>
   python3.8 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

Create Database
~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo -u postgres psql
   CREATE DATABASE dbname;
   CREATE USER dbuser WITH PASSWORD 'password';
   GRANT ALL PRIVILEGES ON DATABASE dbname TO dbuser;
   \q

Configure Application
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   cp examples/local_settings.example CONFIG/local_settings.py
   nano CONFIG/local_settings.py

**Update settings:**

* Set ``DEBUG = False``
* Add allowed hosts
* Configure database credentials

Create Logs Directory
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   mkdir logs

Run Migrations
~~~~~~~~~~~~~~

.. code-block:: bash

   python manage.py migrate

Collect Static Files
~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   python manage.py collectstatic

Test Local Server
~~~~~~~~~~~~~~~~~

.. code-block:: bash

   python manage.py runserver

uWSGI Configuration
-------------------

Install and Configure uWSGI
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   pip install uwsgi
   mkdir uwsgi
   cp examples/uwsgi.example uwsgi/uwsgi.ini
   nano uwsgi/uwsgi.ini

**Example uwsgi.ini:**

.. code-block:: ini

   [uwsgi]
   chdir = /opt/project_name
   module = CONFIG.wsgi:application
   home = /opt/project_name/venv
   master = true
   processes = 4
   socket = /opt/project_name/uwsgi/uwsgi.sock
   chmod-socket = 666
   vacuum = true
   die-on-term = true

Test uWSGI
~~~~~~~~~~

.. code-block:: bash

   uwsgi --ini uwsgi/uwsgi.ini

Systemd Service Configuration
------------------------------

Create Service File
~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo cp examples/service.example /etc/systemd/system/[project_name].service
   sudo nano /etc/systemd/system/[project_name].service

**Example service file:**

.. code-block:: ini

   [Unit]
   Description=Project Name uWSGI Service
   After=network.target

   [Service]
   User=ec2-user
   Group=nginx
   WorkingDirectory=/opt/project_name
   Environment="PATH=/opt/project_name/venv/bin"
   ExecStart=/opt/project_name/venv/bin/uwsgi --ini /opt/project_name/uwsgi/uwsgi.ini

   [Install]
   WantedBy=multi-user.target

Enable and Start Service
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo systemctl enable --now [project_name].service
   sudo systemctl status [project_name].service
   sudo systemctl daemon-reload

Nginx Configuration
-------------------

Configure Nginx
~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo cp examples/nginx.example /etc/nginx/conf.d/[project_name].conf
   sudo nano /etc/nginx/conf.d/[project_name].conf

Test and Reload
~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo nginx -t
   sudo systemctl reload nginx

SELinux Configuration
---------------------

Modify SELinux Config
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo nano /etc/selinux/config

Change ``SELINUX=enforcing`` to ``SELINUX=permissive``

SSL Certificate Setup
---------------------

Install Certbot
~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo dnf install snapd -y
   sudo systemctl enable --now snapd.socket
   sudo ln -s /var/lib/snapd/snap /snap
   sudo snap install core
   sudo snap install --classic certbot
   sudo ln -s /snap/bin/certbot /usr/bin/certbot

Generate SSL Certificate
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo certbot --nginx

Domain Configuration
--------------------

1. Map domain in domain provider
2. Configure domain in ``allowed_hosts`` in ``local_settings.py``
3. Configure domain in Nginx conf file

Final Steps
-----------

Reboot System
~~~~~~~~~~~~~

.. code-block:: bash

   sudo reboot

Verify Services
~~~~~~~~~~~~~~~

After reboot, check all services:

.. code-block:: bash

   sudo systemctl status nginx
   sudo systemctl status [project_name].service
   sudo systemctl status postgresql-15

Monitoring and Maintenance
---------------------------

Monitor Memory
~~~~~~~~~~~~~~

.. code-block:: bash

   free -h
   sudo dnf install htop -y
   htop

Check Logs
~~~~~~~~~~

.. code-block:: bash

   tail -f /opt/project_name/logs/error.log
   tail -f /var/log/nginx/error.log

Troubleshooting
---------------

Common Issues
~~~~~~~~~~~~~

**Service won't start:**

.. code-block:: bash

   sudo journalctl -u [project_name].service -f

**Nginx configuration errors:**

.. code-block:: bash

   sudo nginx -t
   tail -f /var/log/nginx/error.log

**Permission issues:**

.. code-block:: bash

   sudo chown -R ec2-user:nginx /opt/project_name
   sudo chmod -R 755 /opt/project_name

Related Documentation
---------------------

* :doc:`nginx` - Nginx configuration guide
* :doc:`server` - Server management overview
* :doc:`../devops/devops` - DevOps practices
