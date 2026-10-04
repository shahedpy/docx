======
DevOps
======

.. figure:: assets/devops.svg
   :alt: Four illustrated stages move from Plan and Code through Build and Test,
         Release and Deploy, then Operate and Monitor. Production feedback returns
         to the next plan.
   :align: center
   :width: 100%
   :class: topic-infographic

   A shared delivery loop carries changes into production and brings operational
   feedback back to planning.

DevOps combines development and operations practices to improve delivery speed,
service reliability, and collaboration across the software lifecycle.

DevOps = culture + practices + automation + continuous feedback.

This section covers core DevOps domains including infrastructure, automation,
continuous integration and delivery, orchestration, and monitoring.

Learning Roadmap
----------------

Use this sequence for a practical DevOps learning path:

1. Start with :doc:`Git <../git/index>` and
   :doc:`networking <../networking/index>`, then learn Linux files,
   permissions, processes, and services in :doc:`linux/index`.
2. Use :doc:`development_workflow` to connect version control, CI/CD, and
   repeatable releases. Add shell or Python automation when a task repeats.
3. Package an application with :doc:`docker` and learn reverse proxy setup
   with :doc:`nginx`.
4. Apply those concepts in the :doc:`ubuntu` or :doc:`centos` server
   preparation guide, then learn :doc:`aws/index` for cloud infrastructure.
5. Verify deployments with :doc:`server_health_checks` and work through
   targeted troubleshooting and backup guides as needed.

Kubernetes, infrastructure as code, and deeper observability are useful next
topics after the deployment and health-check basics; this section currently
covers them as concepts rather than complete tutorials.

.. toctree::
    :maxdepth: 2
    :caption: DevOps Topics

    linux/index
    development_workflow
    docker
    nginx
    ubuntu
    centos
    aws/index
    server_health_checks
    troubleshoot-nginx-public-ip-firewall
    sftp
    github
    tools
