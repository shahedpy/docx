Microsoft Azure Fundamentals and Deployment
===========================================

Azure is Microsoft's cloud platform. Its services are organized under
Microsoft Entra identity, management groups, subscriptions, resource groups,
and individual resources. This page introduces the main service families and
a safe way to plan a first deployment. Service names and regional features
change, so check the linked Microsoft Learn documentation before provisioning.

Azure Identity and Security Models
----------------------------------

The cloud security boundary is shared. Microsoft protects its facilities and
platform; the customer remains responsible for identities, data,
applications, configuration, and much of the network policy. The division
changes between IaaS, PaaS, and SaaS. See
:doc:`Cloud Computing Fundamentals <index>` for a provider-neutral overview.

Microsoft Entra ID manages identities. Azure role-based access control (RBAC)
authorizes a security principal, such as a user, group, service principal,
or managed identity, to perform actions at a scope. Common scopes are
management group, subscription, resource group, and resource. Grant the
narrowest role at the narrowest practical scope and use groups for team
access.

Use managed identities for supported workload-to-Azure access instead of
storing long-lived credentials in application settings. Protect secrets in a
secret store such as Azure Key Vault, restrict public network access, encrypt
data, enable audit logs, and review resource configuration with policy and
monitoring tools. A virtual machine still requires operating-system patching
and workload security; a managed service shifts some of that work to the
provider.

Compute Services
----------------

.. list-table:: Azure compute choices
   :header-rows: 1
   :widths: 24 38 38

   * - Service family
     - Choose it when
     - Operational responsibility
   * - Virtual Machines
     - You need control over a guest operating system or a workload that expects a server.
     - Patch and secure the guest, size and monitor it, and manage its disks and network access.
   * - Virtual Machine Scale Sets
     - A group of similar virtual machines must scale or be updated together.
     - Define a compatible image, scaling rules, health checks, and rollout strategy.
   * - App Service
     - A supported web application or API fits a managed application platform.
     - Manage code, configuration, identity, data, and deployment slots or other rollout controls.
   * - Azure Functions
     - Event-driven code can run as functions without an always-on server process.
     - Design triggers, timeouts, identity, dependencies, and observability.
   * - Azure Kubernetes Service (AKS)
     - The team needs the Kubernetes API and accepts the platform's operational model.
     - Manage workloads, access, policy, add-ons, node pools, and application reliability.

VMs provide the most operating-system control and therefore retain more
customer operations work. Serverless and application platforms reduce host
management but do not remove application, data, security, or monitoring
responsibility.

Storage and Database Services
-----------------------------

* **Blob Storage** stores objects such as uploads, archives, and static assets.
  Choose access tiers, retention, versioning, and recovery protection for the
  data's use and sensitivity.
* **Azure Files** provides managed file shares for supported SMB or NFS
  workloads.
* **Managed Disks** provide block storage for virtual machines.
* **Queue Storage** provides message queues for simple asynchronous work;
  compare its delivery and ordering behavior with other messaging services.
* **Azure SQL Database** is a managed relational database service. The
  platform handles much of the host patching and maintenance; teams still
  design schema, access, capacity, retention, and restore validation.
* **Azure Database for PostgreSQL** offers a managed PostgreSQL service for
  applications that use PostgreSQL interfaces and behavior.
* **Azure Cosmos DB** provides managed NoSQL data models for workloads that
  need its particular distribution and query characteristics.

Do not select a database only by its managed status. Check data shape,
transactions, consistency, latency, backup retention, regional recovery,
service limits, and migration cost.

Networking and Management
-------------------------

An Azure Virtual Network (VNet) is a regional private network with an address
space divided into subnets. Plan non-overlapping CIDR ranges before connecting
it to an office network or another VNet. A Network Security Group (NSG)
filters inbound and outbound traffic at a subnet or network interface. Route
tables, peering, VPN or ExpressRoute, DNS, load balancers, Application
Gateway, and private endpoints support different connectivity patterns.

Management scopes provide ownership and policy boundaries:

* Use **management groups** to apply governance across subscriptions.
* Use **subscriptions** for billing and access boundaries.
* Use **resource groups** to manage related resources through a shared
  lifecycle.
* Use **tags** for owner, environment, cost center, and data classification;
  tags do not grant permissions or enforce policy by themselves.
* Use **Azure Policy** for supported configuration guardrails and **Azure
  Monitor** for metrics, logs, alerts, and diagnostic data.

Manage infrastructure through the Azure portal, Azure CLI, PowerShell,
Bicep/ARM templates, or Terraform. Keep deployment definitions in version
control and review changes before applying them.

Plan a Practical Deployment
---------------------------

For an isolated lab, sign in with the Azure CLI and confirm the active
subscription before creating resources:

.. code-block:: bash

   az login
   az account show --output table
   az group list --output table

Choose a dedicated subscription or resource group, region, naming convention,
budget, owner, and expiry date. Create a resource group only after confirming
the subscription and region:

.. code-block:: bash

   RESOURCE_GROUP=rg-devops-lab
   REGION=eastus
   az group create --name "$RESOURCE_GROUP" --location "$REGION"
   az group show --name "$RESOURCE_GROUP" --output table

The resource group itself is a management container; services deployed into
it may incur charges. Review the resulting resource plan, quota, and estimated
cost before provisioning compute, databases, or network gateways. Delete a
lab only after checking its contents and retaining any data that must survive.

Example Scenarios
-----------------

**Small public web application:** deploy the web tier on App Service, keep the
database in a managed service, use managed identity for service access, put
TLS and custom-domain settings at the supported edge, and send health and
application telemetry to Azure Monitor. Use a private network path for the
database when the selected service and application topology support it.

**Lift-and-shift application:** place VMs in planned subnets, expose only
required ports through NSGs, administer through a controlled management path,
store data on managed disks or a suitable managed database, and document OS
patching, backup, restore, and failover responsibilities.

**Containerized service:** decide whether AKS is justified by Kubernetes
requirements. If not, compare a managed app or container platform. For AKS,
plan identity, network policy, node pools, persistent data, upgrades, and
on-call ownership before creating the cluster; see
:doc:`Kubernetes <../kubernetes/index>`.

Related Topics
--------------

* :doc:`Provider-neutral Cloud Fundamentals <index>`
* :doc:`Azure Networking Fundamentals <../../networking/index>`
* :doc:`Infrastructure as Code with Terraform <../terraform>`
* :doc:`Backup and Disaster Recovery <../backup_recovery>`

References
----------

* `Azure fundamentals study guide <https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-900>`__
* `Azure role-based access control <https://learn.microsoft.com/en-us/azure/role-based-access-control/overview>`__
* `Azure Virtual Network concepts and best practices <https://learn.microsoft.com/en-us/azure/virtual-network/concepts-and-best-practices>`__
* `Azure virtual machines overview <https://learn.microsoft.com/en-us/azure/virtual-machines/overview>`__
* `Azure Storage overview and security <https://learn.microsoft.com/en-us/azure/storage/common/secure-storage>`__
* `Azure SQL Database overview <https://learn.microsoft.com/en-us/azure/azure-sql/database/sql-database-paas-overview>`__
* `Azure Monitor documentation <https://learn.microsoft.com/en-us/azure/azure-monitor/>`__
