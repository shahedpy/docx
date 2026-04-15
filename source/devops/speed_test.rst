Speedtest CLI
=============

Install Speedtest CLI
---------------------

Use the following steps to install the Ookla Speedtest CLI binary on Linux.

.. code-block:: bash

	sudo yum install wget -y
	cd /tmp
	wget https://install.speedtest.net/app/cli/ookla-speedtest-1.2.0-linux-x86_64.tgz
	tar -xvf ookla-speedtest-1.2.0-linux-x86_64.tgz
	sudo mv speedtest /usr/local/bin/

Run A Speed Test
----------------

Run the default internet speed test.

.. code-block:: bash

	speedtest

Run a speed test against a specific server.

.. code-block:: bash

	speedtest -s <SERVER_ID>

List Available Test Servers
---------------------------

List nearby and available Speedtest servers.

.. code-block:: bash

	speedtest -L
