Troubleshoot Nginx Public IP Connection Blocked by firewalld
============================================================

Overview
--------

This guide covers troubleshooting network connectivity issues when a web application
hosted behind Nginx and uWSGI works locally and over the Local Area Network (LAN), but
fails to load via the public IP address due to server-side firewall configurations.

Visual Summary
--------------

.. figure:: assets/nginx-public-ip-troubleshooting-flow.svg
   :alt: An external client connects to public port 8601. The router forwards traffic to LAN server
         192.168.1.161:8601. firewalld blocks the incoming request, so it never reaches Nginx, the
         uWSGI socket, or Django. Those downstream components work only after the correct firewall
         policy permits traffic.
   :align: center
   :width: 100%
   :class: topic-infographic

   The reported failure stops at the server firewall, before Nginx.

Problem
-------

An application is deployed on a local server. Local and LAN requests succeed, but external requests to the public IP address on port ``8601`` fail with a connection timeout or connection refused error, despite router port forwarding being correctly configured.

Environment
-----------

* **Server LAN IP:** ``192.168.1.161``
* **Public IP:** ``203.0.113.10`` (documentation example; replace it)
* **Application/Nginx Port:** ``8601``
* **Web Server:** Nginx
* **Application Server:** uWSGI (listening on socket ``/opt/TPL-PORTFOLIO/uwsgi/uwsgi.sock``)
* **Backend Framework:** Django
* **Router Configuration:** External TCP port ``8601`` is forwarded to ``192.168.1.161:8601``
* **Firewall System:** ``firewalld`` with nftables backend (no ``ufw``)

Symptoms
--------

1. Nginx is verified to be listening on port ``8601``:

   .. code-block:: bash

      sudo ss -lntp | grep 8601

2. Local access works and returns the expected HTTP response or redirect, confirming Nginx, uWSGI, and Django are functioning:

   .. code-block:: bash

      curl -v http://127.0.0.1:8601/

3. LAN access from another machine on the same network succeeds:

   .. code-block:: bash

      curl -v http://192.168.1.161:8601/

4. WAN access to the public IP fails to connect:

   .. code-block:: bash

      curl -v http://203.0.113.10:8601/

Diagnosis
---------

1. **Check for UFW:** UFW is not installed on this system:

   .. code-block:: bash

      sudo ufw status verbose

   Returns:

   .. code-block:: text

      sudo: ufw: command not found

2. **Check iptables:** Running standard iptables checks shows default ACCEPT rules, which can falsely suggest that the firewall is completely open:

   .. code-block:: bash

      sudo iptables -L -n -v

3. **Check nftables & firewalld:** Listing the actual ruleset reveals that ``firewalld`` is using ``nftables`` under the hood:

   .. code-block:: bash

      sudo nft list ruleset

   Inspecting the active zone rules shows that while common services (such as SSH, HTTP, HTTPS, and Cockpit on port 9090) are permitted, TCP port ``8601`` is missing from the allowed ports list:

   .. code-block:: bash

      sudo firewall-cmd --zone=public --list-ports

Root Cause
----------

The router port forwarding and Nginx binding configuration are fully operational. The root cause is that **firewalld** is silently blocking incoming TCP connections on port ``8601`` because the port has not been added to the active zone's allowed ports.

Solution
--------

First run ``sudo firewall-cmd --get-active-zones`` and identify the zone for
the receiving interface. The example below assumes it is ``public``; substitute
the actual zone. Exposing the port allows external clients to reach the service.

1. Add TCP port ``8601`` permanently to the public zone:

   .. code-block:: bash

      sudo firewall-cmd --zone=public --add-port=8601/tcp --permanent

2. Reload the firewalld configuration to apply changes:

   .. code-block:: bash

      sudo firewall-cmd --reload

Verification
------------

1. Verify that port ``8601/tcp`` is now allowed in the public zone:

   .. code-block:: bash

      sudo firewall-cmd --zone=public --list-ports

   Example output:

   .. code-block:: text

      8601/tcp

2. Verify that the rule is reflected in the active nftables ruleset:

   .. code-block:: bash

      sudo nft list ruleset | grep 8601

3. Confirm that the application is now accessible externally using the public IP:

   .. code-block:: bash

      curl -v http://203.0.113.10:8601/

Useful Commands
---------------

Diagnostics
~~~~~~~~~~~

* **Verify Nginx configuration syntax:**

  .. code-block:: bash

     sudo nginx -t

* **Check Nginx service status:**

  .. code-block:: bash

     sudo systemctl status nginx

* **Confirm Nginx listening status and port binding:**

  .. code-block:: bash

     sudo ss -lntp | grep 8601

Testing Connectivity
~~~~~~~~~~~~~~~~~~~~

* **Test local loopback connectivity:**

  .. code-block:: bash

     curl -v http://127.0.0.1:8601/

* **Test LAN IP connectivity:**

  .. code-block:: bash

     curl -v http://192.168.1.161:8601/

Firewall Inquiries
~~~~~~~~~~~~~~~~~~

* **View legacy iptables chain configurations:**

  .. code-block:: bash

     sudo iptables -L -n -v

* **Inspect active nftables rulesets:**

  .. code-block:: bash

     sudo nft list ruleset

* **Identify active firewalld zones:**

  .. code-block:: bash

     sudo firewall-cmd --get-active-zones

* **List complete configurations for all zones:**

  .. code-block:: bash

     sudo firewall-cmd --list-all

* **List allowed ports in the public zone:**

  .. code-block:: bash

     sudo firewall-cmd --zone=public --list-ports

Packet Capture
~~~~~~~~~~~~~~

* **Inspect incoming TCP packets on the application port:**

  .. code-block:: bash

     sudo tcpdump -ni any tcp port 8601

Interpreting Tests
------------------

* **Localhost fails:** The issue is inside the server. Investigate the Nginx server block, uWSGI socket configurations, or the application process itself.
* **Localhost works, LAN IP fails:** The application is bound to localhost (``127.0.0.1``) rather than ``0.0.0.0`` (all interfaces), or a local server firewall is blocking LAN access.
* **LAN works, Public IP fails:** The server-side firewall (e.g. ``firewalld``), router port forwarding, external WAN IP binding, Carrier-Grade NAT (CGNAT), or ISP ingress restrictions are blocking external traffic.
* **tcpdump yields no packets:** Packets sent from the external client are not reaching the server network interface. Double-check router port forwarding configurations, WAN IP status, or upstream ISP blocking.
* **Django "400 Bad Request" occurs:** Connection is successful, but the incoming Host header does not match Django's configuration. Ensure the domain or public IP is listed under ``ALLOWED_HOSTS`` in the Django settings file.

Key Lesson
----------

Legacy firewall commands like ``iptables -L`` may report open or permissive policies even when a modern firewall daemon like ``firewalld`` (backed by ``nftables``) is actively blocking ports. Always query the active firewall management layer (e.g. ``firewall-cmd``) or list the live ruleset with ``nft list ruleset`` to discover the true state of network access policies.
