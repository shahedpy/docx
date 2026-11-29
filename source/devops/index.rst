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
Security practices belong throughout that lifecycle. See
:doc:`DevSecOps and Software Supply Chain Security <security>` for the controls
that connect application code, dependencies, build artifacts, deployment, and
runtime operations. Use :doc:`Vulnerability Assessment and Penetration Testing
<vapt>` to assess a deployed system and track confirmed findings to a fix.

.. _devops-fundamentals:

DevOps Responsibilities
------------------------

DevOps is a way for product, development, security, and operations teams to
share responsibility for delivering and running software. A DevOps engineer
helps make that work repeatable. The role does not replace developers, system
administrators, security specialists, or service owners.

.. list-table:: Responsibilities commonly shared with a DevOps engineer
   :header-rows: 1

   * - Responsibility
     - Typical work
   * - Delivery systems
     - Maintain build, test, release, and deployment automation.
   * - Infrastructure
     - Provision and update compute, networks, storage, and cloud resources as code.
   * - Reliability
     - Define health signals, respond to incidents, and reduce repeated failure.
   * - Security
     - Apply least privilege, protect secrets, patch systems, and add security checks to delivery.
   * - Collaboration
     - Make operational needs visible during planning and share useful runbooks and feedback.

The exact role varies with team size and system design. Small teams may share
these tasks across developers and administrators; larger teams may have
platform engineering, site reliability engineering, or security teams that
own particular capabilities.

DevOps Lifecycle
----------------

The lifecycle is a feedback loop. The diagram above groups the work into four
visual stages; these activities expand into the following practical sequence:

.. list-table:: Activities in a continuous delivery lifecycle
   :header-rows: 1
   :widths: 15 45 40

   * - Activity
     - Purpose
     - Useful evidence
   * - Plan
     - Agree on the user need, constraints, risks, and acceptance criteria.
     - Prioritized work and a release plan.
   * - Code
     - Change version-controlled source, infrastructure, and configuration.
     - Reviewed commits and traceable decisions.
   * - Build
     - Turn source into a versioned artifact.
     - Reproducible build output and dependency metadata.
   * - Test
     - Check behavior, compatibility, security, and operational requirements.
     - Automated results and review findings.
   * - Release
     - Identify an approved artifact and its change record.
     - Version, approvals, and release notes.
   * - Deploy
     - Move the artifact into an environment with a safe rollout strategy.
     - Deployment status, health checks, and rollback path.
   * - Operate
     - Keep the service and its dependencies available and recoverable.
     - Runbooks, incident records, and service objectives.
   * - Monitor
     - Collect signals, detect user-visible problems, and inform the next plan.
     - Metrics, logs, traces, and actionable alerts.

Teams can automate repeated work, but automation does not remove review,
ownership, or recovery planning. For life-cycle methods and Agile practices,
see :doc:`Software Development Life Cycle Models
<../software_engineering/sdlc_models>`.

Real-World Practices
--------------------

Use these patterns to connect the lifecycle to everyday operations:

* **A web-service change:** review a small Git change, run tests in CI, build
  one immutable image, deploy it gradually, and check error rate and latency
  before increasing traffic.
* **A failed release:** pause rollout when health checks fail, preserve logs
  and traces, return to the last known-good artifact, and record the cause and
  follow-up work.
* **A new environment:** declare its network, identity, compute, and storage
  in version control; review the plan; provision it; then apply configuration
  management and verify the service.
* **A recurring manual task:** first document inputs and expected results,
  then automate the task with a suitable script or tool and add a safe failure
  path.

These practices work with Agile, staged, or mixed delivery models. The useful
common ground is short feedback, clear ownership, tested changes, and an
operational path for failures.

.. _devops-change-from-commit-to-incident:

One service change through the DevOps lifecycle
-----------------------------------------------

For an internal API, follow one configuration change from a pull request to
production, then walk through a failure with the team. Each part of the
toolchain has a specific responsibility.

.. list-table::
   :header-rows: 1
   :class: wrapped-table

   * - Part of the toolchain
     - What it does in the example
   * - :doc:`CI/CD <delivery/cicd>` and :doc:`containers <docker>`
     - Run checks, package the API once, and record the resulting image digest.
   * - :doc:`Infrastructure as code <terraform>` and :doc:`secret management <security>`
     - Define the environment and give the workload permission to read specific
       secrets at runtime. Store references in configuration and values in the secret store.
   * - :doc:`Orchestration <kubernetes/index>` and :doc:`GitOps <delivery/gitops>`
     - Reconcile the approved deployment configuration and roll out the new image
       to healthy replicas. Revert the desired revision to roll back.
   * - :doc:`Load balancing <../networking/load_balancing>` and :doc:`auto scaling <aws/elastic_load_balancing_and_auto_scaling>`
     - Route requests to healthy replicas and change available capacity as demand changes.
   * - :doc:`Observability <observability>`
     - Compare latency and errors by release version. Use a trace to find the
       failing dependency and its logs to explain the specific failure.

If a release breaches its rollout threshold, pause the rollout and restore the
previous version through the normal deployment path. Record the timeline and
add an actionable follow-up such as a check for the configuration that failed.

Learning Roadmap
----------------

Use this sequence to build the skills in dependency order. Security applies
through every stage; it is not a final pipeline gate.

1. Learn programming, Python, and shell fundamentals in
   :doc:`Languages and Core Concepts <../programming/index>` and
   :doc:`Bash Scripting <linux/bash_scripting>`.
2. Learn Linux users, filesystems, processes, services, and storage, then
   study :doc:`networking <../networking/index>` before managing remote
   systems. Learn :doc:`Nginx <nginx/index>` web serving and reverse
   proxying before deploying web services. Explore hypervisors and private cloud
   infrastructure in
   :doc:`Virtualization and Proxmox VE <virtualization/index>`.
3. Use :doc:`Git <../git/index>` and :doc:`GitHub Collaboration <../git/github>` for
   reviewed, traceable changes.
4. Compare provider-neutral :doc:`cloud fundamentals <cloud/index>` with
   :doc:`AWS <aws/index>` and :doc:`Azure <cloud/azure>` services, including
   their identity and network boundaries.
5. Package an application with :doc:`Docker <docker>`. Learn
   :doc:`Kubernetes <kubernetes/index>` after you understand container images
   and when a single host or managed application platform no longer fits.
6. Make infrastructure repeatable with :doc:`Terraform <terraform>` and
   configure existing hosts with :doc:`Ansible <ansible>`.
7. Automate checks and releases with :doc:`CI/CD <delivery/cicd>`. Add the
   :doc:`DevSecOps controls <security>` that fit the application and its risk;
   practice :doc:`VAPT <vapt>` after learning those controls;
   use :doc:`GitOps <delivery/gitops>` when a controller should reconcile
   cluster configuration from Git.
8. Operate services with :doc:`observability <observability>`,
   :doc:`server health checks <server_health_checks>`, and
   :doc:`backup and recovery <backup_recovery>` plans. Practice incident
   response and follow-up work as part of normal operations.
9. Support production machine learning and generative AI workloads with
   :doc:`Machine Learning and MLOps Fundamentals <machine_learning_for_devops>`,
   covering GPU cluster batch training, checkpointing, VRAM sizing, and 24/7
   autoscaled inference services.

Small workloads may need only Linux, Git, a CI pipeline, a container, and
basic monitoring. Add platforms and automation when they solve a real
operational problem.

For external roadmaps, tutorials, and operational case studies that complement
this sequence, see :doc:`DevOps Learning Repositories <learning_resources>`.

.. toctree::
   :maxdepth: 1
   :caption: Linux and Server Administration

   linux/index
   ubuntu
   centos
   sftp

.. toctree::
   :maxdepth: 1
   :caption: Virtualization and Hypervisors

   virtualization/index

.. toctree::
   :maxdepth: 1
   :caption: Web Servers and Reverse Proxies

   nginx/index
   nginx/upstream_resilience
   nginx/routing_and_static_content
   nginx/tls_and_access_control
   nginx/capacity_and_observability
   nginx/caching
   nginx/deployment
   troubleshoot_nginx_public_ip_firewall

.. toctree::
   :maxdepth: 1
   :caption: Cloud and Infrastructure as Code

   cloud/index
   aws/index
   terraform
   ansible

.. toctree::
   :maxdepth: 1
   :caption: Containers and Orchestration

   docker
   kubernetes/index

.. toctree::
   :maxdepth: 1
   :caption: Continuous Delivery and Automation

   development_workflow
   delivery/index

.. toctree::
   :maxdepth: 1
   :caption: Operations, Reliability, and Security

   security
   vapt
   observability
   backup_recovery
   server_health_checks
   machine_learning_for_devops
   tools

.. toctree::
   :maxdepth: 1
   :caption: DevOps Learning Resources

   learning_resources
