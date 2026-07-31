Server Health Check Operations
==============================

Visual Summary
--------------

.. figure:: assets/server-health-check-operations-topic-map.svg
   :alt: Server Health Triage showing Health symptom, System overview, Memory and storage, Network, Decision
   :align: center
   :width: 100%
   :class: topic-infographic

   Correlate checks across CPU, memory, disk, network, and service logs before changing the
   server.

Server health checks help confirm that the operating system, runtime services,
application process, and dependencies are functioning as expected.


System Overview
---------------

Start with a quick snapshot of the server state.

.. code-block:: bash

	uptime

	top -bn1 | grep "Cpu(s)"


Memory and Storage
------------------

Check whether memory or disk usage is approaching capacity.

.. code-block:: bash

	free -h

	df -h


Network Checks
---------------

Verify connectivity and inspect network throughput when needed.

.. code-block:: bash

	iftop -n

	ping -c 4 google.com
