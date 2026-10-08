Cloud Computing Fundamentals
============================

Cloud computing provides on-demand access to computing, networking, storage,
databases, and managed services through a provider's APIs. The provider
operates part of the stack; the customer still designs access, application
behavior, data protection, and recovery.

Service Models
--------------

.. list-table:: Common cloud service models
   :header-rows: 1
   :widths: 25 37 38

   * - Model
     - Provider commonly manages
     - Customer commonly manages
   * - Infrastructure as a Service (IaaS)
     - Physical facilities, hardware, and virtualization.
     - Guest operating system, software, identity, data, and network policy.
   * - Platform as a Service (PaaS)
     - Infrastructure plus more of the operating system and runtime.
     - Application code, data, identity, configuration, and permitted network paths.
   * - Software as a Service (SaaS)
     - The application and its underlying platform.
     - Users, access, data handling, configuration, and client devices.

The exact split depends on the service. A managed database may handle host
patching and backups, while the customer still selects retention, access,
encryption, network exposure, and restore tests. Confirm responsibility in the
service's current documentation and agreement.

Deployment Models and Building Blocks
--------------------------------------

Public cloud runs on a provider's shared platform with tenant isolation.
Private cloud dedicates a cloud environment to one organization. Hybrid
architectures connect cloud services with on-premises systems. A workload
may span more than one provider, but portability adds identity, network,
data, and operating costs.

The common building blocks are:

* **Regions and zones:** geographic locations and separate failure domains.
  Multi-zone placement helps with some local failures; it does not replace
  region-level recovery planning.
* **Identity and access:** human users, workload identities, roles, and
  short-lived credentials control management and data-plane access.
* **Compute:** virtual machines, application platforms, functions, and
  container services provide different levels of control and operations.
* **Networking:** virtual networks, subnets, routes, name resolution,
  firewalls, and private connectivity define reachability.
* **Storage and data:** block, file, object, relational, and NoSQL services
  differ in access patterns, consistency, durability, and recovery.
* **Management:** resource groups or projects, policy, tags, budgets, logs,
  and monitoring make changes and ownership visible.

Design for Responsibility and Cost
----------------------------------

Before deploying a workload, identify its owner, data classification, entry
points, identities, service dependencies, availability targets, recovery
objectives, and budget. Use a managed service when its supported behavior
meets the requirement and reduces operational work; keep direct control when
the workload needs operating-system access or a specific runtime.

Do not treat a provider's availability claim as the application's recovery
plan. Deploying across zones, enabling a backup, or replicating data may add
cost and may still require application-level failover and a tested restore.
Estimate service, storage, network transfer, logging, and support costs; set
budgets and review usage after deployment.

Provider Guides
---------------

This project keeps provider-neutral concepts here and places service-specific
guides beside them:

* :doc:`Microsoft Azure <azure>`
* :doc:`Amazon Web Services <../aws/index>`

For Azure, start with identity, subscriptions, resource groups, and networking
before provisioning a workload. For AWS, use the existing service guide as
the provider-specific entry point.

.. toctree::
   :hidden:

   azure

Related Topics
--------------

* :doc:`Kubernetes <../kubernetes/index>`
* :doc:`Terraform <../terraform>`
* :doc:`Backup and Disaster Recovery <../backup_recovery>`
* :doc:`Networking Fundamentals <../../networking/index>`

References
----------

* `Microsoft Azure Fundamentals study guide <https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-900>`__
* `Microsoft Azure shared responsibility and Zero Trust <https://learn.microsoft.com/en-us/azure/security/fundamentals/zero-trust>`__
