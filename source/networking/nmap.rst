.. _nmap-host-and-service-discovery:

Discover Hosts and Services with Nmap
=====================================

.. figure:: assets/nmap-host-and-service-discovery.svg
   :alt: Nmap checks a defined network scope, probes selected ports on a host,
         and reports observed port states and likely services. The sample
         addresses and output are illustrative.
   :align: center
   :width: 100%
   :class: topic-infographic

   Host discovery and port scanning answer different questions; service
   detection adds a best-effort identification step.

Use Nmap to inventory hosts and inspect network services during an authorized
assessment. Scans send traffic to their targets and may be logged or blocked.
Confirm the approved systems, address range, scan window, and permitted
techniques before scanning.

Host discovery
--------------

The ``-sn`` option asks Nmap to discover responding hosts without running a
port scan:

.. code-block:: console

   nmap -sn 192.0.2.0/24

The ``192.0.2.0/24`` network is reserved for documentation, so this example
illustrates command syntax and is not expected to discover live devices. Use
only a network range explicitly included in your authorization. Discovery
probes vary by network and privileges; a host that does not answer may still
be present.

Inspect selected ports and services
------------------------------------

After confirming the target is in scope, use ``-p`` to select ports and
``-sV`` to ask Nmap to identify services listening on open ports:

.. code-block:: console

   nmap -sV -p 22,80,443 192.0.2.10

This address is also reserved for documentation. The result below is
illustrative; it was not produced by scanning a live host:

.. code-block:: text

   PORT    STATE    SERVICE
   22/tcp  open     ssh
   80/tcp  open     http
   443/tcp filtered https

Port states describe what the scanner could observe from its network
location:

* **open**: An application is accepting connections or packets on that port.
* **closed**: The target responded, but no application is listening there.
* **filtered**: A filter or network condition prevented Nmap from deciding
  whether the port is open or closed.

Service names and versions are best-effort identifications based on responses
to probes. They do not establish that a service is safe, vulnerable, or
configured correctly. The same port may appear differently from another
network because routing and filtering affect what a scanner can observe.

Related Topics
--------------

* See :doc:`Network Ports and Sockets <ports>` for port ranges and local
  listener diagnostics.
* See :doc:`Internet Protocol and IP Addressing <ip>` for IPv4 networks and
  routes.
* See :doc:`Difference Between Ping and Curl <ping_vs_curl>` for reachability
  and application-level checks.
* For assessment planning and verification, see :doc:`Vulnerability Assessment
  and Penetration Testing <../devops/vapt>`.

Nmap's official guides explain
`host discovery <https://nmap.org/book/man-host-discovery.html>`_ and
`service and version detection
<https://nmap.org/book/man-version-detection.html>`_.
