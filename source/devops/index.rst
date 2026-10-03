======
DevOps
======

.. figure:: assets/devops.svg
   :alt: An infinity loop joins development and operations through Plan, Code, Build, Test,
         Release, Deploy, Operate, and Monitor. Matching illustrated callouts describe each stage.
         Monitoring informs the next planning cycle.
   :align: center
   :width: 100%
   :class: topic-infographic

   Operational feedback returns to planning so the next change improves speed and reliability.

DevOps combines development and operations practices to improve delivery speed,
service reliability, and collaboration across the software lifecycle.

DevOps = culture + practices + automation + continuous feedback.

This section covers core DevOps domains including infrastructure, automation,
continuous integration and delivery, orchestration, and monitoring.

Learning Roadmap
----------------

Use this sequence for a practical DevOps learning path:

1. Linux commands, filesystem layout, permissions, processes, and networking
   basics.
2. Shell scripting for repeatable local and server automation.
3. Git and GitHub for collaboration, branching, pull requests, and release
   history.
4. CI/CD with tools such as GitHub Actions, GitLab CI, or Jenkins.
5. Docker for packaging applications and their runtime dependencies.
6. Kubernetes for orchestration, scaling, service discovery, and rollout
   control.
7. Configuration management with tools such as Ansible.
8. Infrastructure as code with Terraform or a cloud-native equivalent.
9. Cloud fundamentals across compute, storage, networking, IAM, and managed
   databases.
10. Python or another scripting language for custom automation and operational
    tooling.
11. Observability with logs, metrics, traces, dashboards, and alerts.

.. toctree::
    :maxdepth: 2
    :caption: DevOps Topics

    linux/index
    nginx
    troubleshoot-nginx-public-ip-firewall
    centos
    ubuntu
    aws/index
    server_health_checks
    docker
    development_workflow
    github
    sftp
    tools
