Nginx Web Server
================

Overview
--------

Nginx is a high-performance, open-source web server that can also be used as a reverse proxy, load balancer, and HTTP cache. It's known for its stability, rich feature set, simple configuration, and low resource consumption.

Installation
------------

Install on CentOS/RHEL
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo dnf install nginx -y

Remove Nginx
~~~~~~~~~~~~

.. code-block:: bash

   sudo dnf remove nginx -y

Basic Commands
--------------

Check Version
~~~~~~~~~~~~~

.. code-block:: bash

   nginx -v

Verify Configuration
~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo nginx -t

Check Current Configuration
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo nginx -T

Start, Stop, and Restart
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   sudo systemctl start nginx
   sudo systemctl stop nginx
   sudo systemctl restart nginx
   sudo systemctl enable nginx

Configuration
-------------

Basic Configuration
~~~~~~~~~~~~~~~~~~~

.. code-block:: nginx

   server {
     listen 80;
     server_name _;

     location / {
       # Your configuration here
     }
   }

Django/Python Application with uWSGI
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: nginx

   upstream app_name {
     server unix:/opt/project_name/uwsgi/uwsgi.sock;
   }

   server {
     listen 80;
     server_name example.com;

     access_log /opt/project_name/logs/access.log;
     error_log /opt/project_name/logs/error.log;

     charset utf-8;
     client_max_body_size 60M;

     location /static {
       alias /opt/project_name/static;
     }

     location /media {
       alias /opt/project_name/media;
     }

     location / {
       uwsgi_pass app_name;
       include uwsgi_params;
       uwsgi_read_timeout 300s;
       uwsgi_send_timeout 300s;
     }
   }

SSL Configuration
~~~~~~~~~~~~~~~~~

.. code-block:: nginx

   server {
     listen 443 ssl http2;
     server_name example.com;

     ssl_certificate /path/to/certificate.crt;
     ssl_certificate_key /path/to/private.key;

     ssl_protocols TLSv1.2 TLSv1.3;
     ssl_ciphers HIGH:!aNULL:!MD5;

     # Your other configuration
   }

Logging
-------

View Access Logs
~~~~~~~~~~~~~~~~

.. code-block:: bash

   cat /var/log/nginx/access.log

Monitor Access Logs in Real-time
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   tail -f /var/log/nginx/access.log

View Error Logs
~~~~~~~~~~~~~~~

.. code-block:: bash

   cat /var/log/nginx/error.log

Custom Log Paths
~~~~~~~~~~~~~~~~

.. code-block:: nginx

   server {
     access_log /opt/project/logs/access.log;
     error_log /opt/project/logs/error.log;
   }

Common Use Cases
----------------

Reverse Proxy
~~~~~~~~~~~~~

.. code-block:: nginx

   location / {
     proxy_pass http://backend_server:8000;
     proxy_set_header Host $host;
     proxy_set_header X-Real-IP $remote_addr;
     proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
     proxy_set_header X-Forwarded-Proto $scheme;
   }

Load Balancing
~~~~~~~~~~~~~~

.. code-block:: nginx

   upstream backend {
     server backend1.example.com;
     server backend2.example.com;
     server backend3.example.com;
   }

   server {
     location / {
       proxy_pass http://backend;
     }
   }

Static File Serving
~~~~~~~~~~~~~~~~~~~

.. code-block:: nginx

   location /static {
     alias /var/www/static;
     expires 30d;
     add_header Cache-Control "public, immutable";
   }

Troubleshooting
---------------

Test Configuration
~~~~~~~~~~~~~~~~~~

Always test configuration before reloading:

.. code-block:: bash

   sudo nginx -t

Reload Configuration
~~~~~~~~~~~~~~~~~~~~

After making changes:

.. code-block:: bash

   sudo systemctl reload nginx

Check Status
~~~~~~~~~~~~

.. code-block:: bash

   sudo systemctl status nginx

Performance Optimization
------------------------

Worker Processes
~~~~~~~~~~~~~~~~

.. code-block:: nginx

   worker_processes auto;
   worker_connections 1024;

Caching
~~~~~~~

.. code-block:: nginx

   proxy_cache_path /var/cache/nginx levels=1:2 keys_zone=my_cache:10m max_size=1g;

   server {
     location / {
       proxy_cache my_cache;
       proxy_cache_valid 200 60m;
     }
   }

Compression
~~~~~~~~~~~

.. code-block:: nginx

   gzip on;
   gzip_vary on;
   gzip_min_length 1024;
   gzip_types text/plain text/css text/xml text/javascript application/javascript application/json;

Security Best Practices
-----------------------

Rate Limiting
~~~~~~~~~~~~~

.. code-block:: nginx

   limit_req_zone $binary_remote_addr zone=mylimit:10m rate=10r/s;

   server {
     location / {
       limit_req zone=mylimit burst=20;
     }
   }

Hide Nginx Version
~~~~~~~~~~~~~~~~~~

.. code-block:: nginx

   server_tokens off;

Restrict Methods
~~~~~~~~~~~~~~~~

.. code-block:: nginx

   if ($request_method !~ ^(GET|POST|HEAD)$ ) {
     return 405;
   }

Related Resources
-----------------

* `Official Nginx Documentation <https://nginx.org/en/docs/>`_
* :doc:`setup` - Server setup guide
* :doc:`server` - Server management overview
