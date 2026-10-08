Data Management, Backup, and Disaster Recovery
==============================================

Data management covers how information is created, classified, stored,
protected, retained, recovered, and retired. A backup strategy makes those
decisions testable. A disaster recovery plan describes how the service and
its data return after a larger failure.

Storage and Data Services
-------------------------

Choose a storage service based on the application's access pattern and
recovery needs:

* **Block storage** provides volumes for virtual machines, databases, and
  other systems that need a disk interface.
* **File storage** exposes a shared namespace through a file protocol.
* **Object storage** holds named objects accessed through an API, often for
  uploads, static assets, and backups.
* **Relational databases** provide schemas, queries, and transactions for
  related records.
* **NoSQL databases** provide document, key-value, wide-column, or graph
  models with service-specific access and consistency behavior.
* **Queues and event services** retain messages or events for asynchronous
  processing; their retention and replay policies are part of data recovery.

Record the owner, data classification, location, retention period, encryption
requirements, access path, and deletion rules for each important dataset.
See :doc:`Database Concepts <../system_analysis_and_design/database>` and
:doc:`Cloud Computing Fundamentals <cloud/index>` for service selection.

Backup Strategy
---------------

Select backup frequency and retention from business recovery objectives:

* **Recovery point objective (RPO):** the maximum acceptable amount of data
  loss measured in time.
* **Recovery time objective (RTO):** the maximum acceptable time to restore
  the service to an agreed operating level.
* **Retention:** how long restore points are kept and which legal or
  operational deletion rules apply.

Common methods include full, incremental, and differential backups, native
database dumps, filesystem or volume snapshots, and object versioning.
Snapshots and replicas are useful for some recovery paths but may share the
same account, region, credentials, or deletion failure as the source. Keep a
separate protected copy for risks that those methods do not cover.

For important data, keep multiple copies on separate failure domains, with at
least one copy protected from routine modification or deletion. Encrypt
backups in transit and at rest, restrict restore and delete permissions,
monitor job results, and document key ownership. Choose retention based on
recovery and compliance requirements rather than keeping everything forever.

Practical Backup and Recovery
-----------------------------

Use a repeatable procedure:

1. Inventory the dataset, owner, dependencies, size, and acceptable RPO/RTO.
2. Select an application-consistent method and a protected destination.
3. Schedule backups with enough capacity and monitor both success and
   freshness.
4. Verify integrity with the storage service's supported checks or a
   checksum when appropriate.
5. Restore into an isolated environment and verify the data and application,
   not just the presence of a file.
6. Record restore duration, failures, credentials or approvals needed, and
   corrective actions; repeat the exercise on a defined schedule.

For PostgreSQL, use the canonical
:doc:`backup and restore guide <../postgres/index>` and test a restored
database. The existing :doc:`SFTP Backup <sftp>` and
:doc:`Rsync <linux/rsync>` pages cover specific file-transfer workflows;
file synchronization alone is not a backup unless retention and recovery are
also defined.

Application-level Backups
-------------------------

An application backup may need a coordinated copy of:

* Database records and schema or migration state.
* User uploads, generated files, and object-store metadata.
* Configuration needed to recreate the service, with secrets stored and
  restored through a separate protected process.
* Queue or event data when replaying messages would not recreate the same
  behavior safely.
* Encryption keys or references to the system that manages them.

Choose a consistent cut across components. A database dump taken at one point
and a files copy taken much later can associate a record with a missing file.
Use native application or database consistency mechanisms, immutable object
versions, write coordination, or a documented quiesce window. Keep personal
or regulated data out of less-protected test restores unless it has been
sanitized.

Disaster Recovery Planning
--------------------------

Write a concise recovery plan that names:

* The service owner, incident lead, technical responders, and communication
  path.
* The failure scenarios and recovery order for identity, network, compute,
  databases, storage, and external dependencies.
* The target RTO/RPO and the acceptable degraded service mode.
* Backup locations, restore permissions, encryption-key access, and evidence
  needed to declare recovery complete.
* DNS, certificates, secrets, service accounts, and provider or vendor
  dependencies that need separate action.
* The rollback, failback, data reconciliation, and customer update steps.

Test the plan with a table-top exercise and a technical restore or failover in
a safe environment. A multi-region deployment without tested data recovery
and operator access is not a complete disaster recovery plan.

Data Migration and Mobility
---------------------------

Before a platform or provider migration, inventory schemas, file formats,
identities, network paths, application dependencies, retention rules, and
data residency constraints. Rehearse the migration with a representative
copy and record transfer time, validation results, and rollback limits.

A controlled migration usually includes:

1. Define the source of truth and a change freeze or synchronization method.
2. Export or replicate data with encryption and least-privilege access.
3. Load the target and validate counts, checksums, schema, permissions, and
   application behavior.
4. Cut over clients using the planned endpoint or DNS change.
5. Observe errors and data drift; keep the source recoverable until acceptance.
6. Close the old service only after the owner approves retention and deletion.

Portability includes identity, networking, observability, backups, and
operational tooling as well as application binaries. Containers can make an
application runtime more consistent, but they do not automatically make
database formats, persistent volumes, cloud identities, or managed services
portable.

Related Topics
--------------

* :doc:`Linux System Administration <linux/system_administration>`
* :doc:`PostgreSQL Operations <../postgres/index>`
* :doc:`SFTP Backup <sftp>`
* :doc:`Rsync <linux/rsync>`
* :doc:`Cloud Computing Fundamentals <cloud/index>`
* :doc:`Observability <observability>`
