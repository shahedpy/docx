============
DevOps Tools
============

.. figure:: assets/devops-tools-topic-map.svg
   :alt: Two Small DevOps Diagnostic Tools showing tmux session, tmux panes, Speedtest CLI, Diagnosis
   :align: center
   :width: 100%
   :class: topic-infographic

   tmux protects the workflow; speed tests provide one signal when investigating connectivity.

Tool Categories
---------------

Use tools by responsibility rather than by popularity:

- **Terminal workflow** - ``tmux`` keeps long-running sessions alive and makes
  multi-pane server work easier to manage.
- **Version control** - Git and hosted platforms such as GitHub or GitLab keep
  code history, reviews, and releases traceable.
- **CI/CD** - GitHub Actions, GitLab CI, Jenkins, or similar systems run tests,
  checks, builds, and deployments automatically.
- **Containers** - Docker packages an application with its runtime
  dependencies.
- **Orchestration** - Kubernetes schedules containers, restarts failed
  workloads, exposes services, and supports rolling updates.
- **Configuration management** - Ansible applies repeatable server and package
  configuration.
- **Infrastructure as code** - Terraform records infrastructure changes in
  reviewable files.
- **Cloud platforms** - AWS, Azure, and Google Cloud provide managed compute,
  storage, networking, databases, and identity services.
- **Observability** - Prometheus, Grafana, OpenTelemetry, Sentry, or a hosted
  monitoring platform help diagnose failures and capacity pressure.

TMUX
----

To install TMUX, you can use the following command:

.. code-block:: bash

    sudo dnf install tmux

Once installed, you can start a new TMUX session by running:

.. code-block:: bash

    tmux

Or you can create a named session:

.. code-block:: bash

    tmux new -s my_session

To detach from the session, press ``Ctrl + b`` followed by ``d``. To reattach to the session, use:

.. code-block:: bash

    tmux attach -t my_session

To list all TMUX sessions, use:

.. code-block:: bash

    tmux ls

To kill a TMUX session, use:

.. code-block:: bash

    tmux kill-session -t my_session

Speedtest CLI
-------------


Use the following steps to install the Ookla Speedtest CLI binary on Linux.

.. code-block:: bash

	sudo yum install wget -y
	cd /tmp
	wget https://install.speedtest.net/app/cli/ookla-speedtest-1.2.0-linux-x86_64.tgz
	tar -xvf ookla-speedtest-1.2.0-linux-x86_64.tgz
	sudo mv speedtest /usr/local/bin/

Run the default internet speed test.

.. code-block:: bash

	speedtest

Run a speed test against a specific server.

.. code-block:: bash

	speedtest -s SERVER_ID

List nearby and available Speedtest servers.

.. code-block:: bash

	speedtest -L
