Server Health Check Operations
==============================

Server health checks help confirm that the operating system, runtime services,
application process, and dependencies are functioning as expected.


System Overview
---------------

.. figure:: assets/server-health-check-operations-topic-map.svg
   :alt: A server health console collects system overview, memory and storage, and networking checks
         around the same symptom. CPU, process, service, RAM, disk, inode, I/O, interface, DNS,
         route, and socket evidence help locate the bottleneck. These are parallel diagnostic areas,
         not yes/no branches.
   :align: center
   :width: 100%
   :class: topic-infographic

   Correlate measurements before deciding what to change.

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
