Network Automation and a Python Lab
===================================

Network automation uses scripts, APIs, or configuration-management tools to
inspect or change network devices and services consistently. Begin with
read-only inventory and validation. Apply configuration only after reviewing
the target, change, backup, and recovery path.

Choose the Automation Interface
-------------------------------

Prefer a supported management API or standard protocol when the device
provides one. A vendor CLI over SSH may be needed for older equipment; use a
maintained library or an automation tool with a device-specific collection
rather than embedding command strings throughout an application.

.. list-table:: Common network automation approaches
   :header-rows: 1
   :widths: 24 38 38

   * - Approach
     - Suitable for
     - Checks to plan
   * - HTTP API
     - Cloud networks, controllers, and network appliances with a supported API.
     - Authentication scope, pagination, rate limits, and API version.
   * - SSH and a device library
     - Device platforms that expose configuration through a command line.
     - Platform version, command mode, timeouts, prompt handling, and rollback.
   * - Ansible network collections
     - Repeatable inventory-based configuration across supported platforms.
     - Collection compatibility, connection method, check mode, and diffs.
   * - Python standard library
     - Address calculations, DNS checks, socket tests, and small read-only tools.
     - Input validation, timeouts, exception handling, and output format.

Protect credentials with a secret store or a restricted environment. Use a
dedicated automation identity with the minimum required access. Never place a
password or private key in a script, inventory committed to Git, or shell
history.

Build an Isolated Networking Lab
--------------------------------

This Linux lab creates three network namespaces connected through a router
namespace. All addresses are documentation-only private ranges, and the
topology is isolated from the host's normal interfaces. The commands require
``iproute2`` and ``sudo``; run them only on a development machine where you
can safely create temporary namespaces.

Create namespaces and two virtual Ethernet links:

.. code-block:: bash

   sudo ip netns add lab-client
   sudo ip netns add lab-router
   sudo ip netns add lab-server
   sudo ip link add lab-c0 type veth peer name lab-r0
   sudo ip link add lab-s0 type veth peer name lab-r1
   sudo ip link set lab-c0 netns lab-client
   sudo ip link set lab-r0 netns lab-router
   sudo ip link set lab-s0 netns lab-server
   sudo ip link set lab-r1 netns lab-router

Bring up loopback and link interfaces, then assign addresses and routes:

.. code-block:: bash

   sudo ip -n lab-client link set lo up
   sudo ip -n lab-router link set lo up
   sudo ip -n lab-server link set lo up
   sudo ip -n lab-client link set lab-c0 up
   sudo ip -n lab-router link set lab-r0 up
   sudo ip -n lab-router link set lab-r1 up
   sudo ip -n lab-server link set lab-s0 up
   sudo ip -n lab-client address add 10.10.1.2/24 dev lab-c0
   sudo ip -n lab-router address add 10.10.1.1/24 dev lab-r0
   sudo ip -n lab-router address add 10.10.2.1/24 dev lab-r1
   sudo ip -n lab-server address add 10.10.2.2/24 dev lab-s0
   sudo ip -n lab-client route add default via 10.10.1.1
   sudo ip -n lab-server route add default via 10.10.2.1
   sudo ip netns exec lab-router sysctl -w net.ipv4.ip_forward=1

Inspect the resulting addresses and routes:

.. code-block:: bash

   sudo ip -n lab-client address
   sudo ip -n lab-client route
   sudo ip -n lab-router route
   sudo ip -n lab-server route
   sudo ip netns exec lab-client ping -c 2 10.10.2.2

Start an HTTP server inside the server namespace from a second terminal:

.. code-block:: bash

   sudo ip netns exec lab-server python3 -m http.server 8080 --bind 10.10.2.2

Request it from the client namespace:

.. code-block:: bash

   sudo ip netns exec lab-client curl --fail http://10.10.2.2:8080/

If ``tcpdump`` is installed, observe the traffic on the router's client-facing
link while making another request:

.. code-block:: bash

   sudo ip netns exec lab-router tcpdump -ni lab-r0 tcp port 8080

Stop the HTTP server with ``Ctrl+C`` before deleting the namespaces. Remove
only the lab namespaces created by these instructions:

.. code-block:: bash

   sudo ip netns delete lab-client
   sudo ip netns delete lab-router
   sudo ip netns delete lab-server

Python Networking Exercises
---------------------------

Python's standard library is sufficient for several useful read-only
exercises. It complements the language guide in
:doc:`Programming Fundamentals <../programming/python>`.

Check a CIDR range and count its addresses with ``ipaddress``:

.. code-block:: python

   import ipaddress

   network = ipaddress.ip_network("192.0.2.0/24")
   print("network:", network.network_address)
   print("broadcast:", network.broadcast_address)
   print("usable host count:", network.num_addresses - 2)

Resolve a hostname and attempt a bounded TCP connection. This checks DNS and
TCP reachability only; it does not complete a TLS handshake or validate an
HTTP response:

.. code-block:: python

   import socket

   host = "example.com"
   addresses = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
   for family, socktype, protocol, _, address in addresses:
       print(address)

   with socket.create_connection((host, 443), timeout=3) as connection:
       print("TCP connected to", connection.getpeername())

Run either exercise from a Python virtual environment. For a device lab,
extend the same ideas only after defining the device API, authentication
method, command safety, and expected result. Validate read-only inventory
first, then test changes on a disposable lab device before a production
change window.

Related Topics
--------------

* :doc:`OSI Model <osi_model>`
* :doc:`TCP/IP <tcp_ip>`
* :doc:`Networking Quick Reference <quick_reference>`
* :doc:`Bash Scripting and Task Automation <../devops/linux/bash_scripting>`
* :doc:`Ansible <../devops/ansible>`

References
----------

* `Python ``ipaddress`` documentation <https://docs.python.org/3/library/ipaddress.html>`__
* `Python ``socket`` documentation <https://docs.python.org/3/library/socket.html>`__
* `Ansible network automation guide <https://docs.ansible.com/ansible/latest/network/>`__
