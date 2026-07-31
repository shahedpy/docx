AWS
===

Visual Summary
--------------

.. figure:: assets/aws-topic-map.svg
   :alt: A Small AWS Application Stack showing Networking and delivery, Compute, Storage and data, Security and operations
   :align: center
   :width: 100%
   :class: topic-infographic

   IAM and observability apply across every layer rather than living at one edge of the system.

This section groups AWS services by the job they perform. Detailed command
references are included only where the documentation contains an actionable
workflow.

Compute and Containers
----------------------

- **EC2** runs virtual machines with control over the operating system and
  network configuration.
- **Lambda** runs event-driven code without managing servers.
- **Lightsail** bundles compute, storage, and networking for simpler workloads.
- :doc:`ECS <ecs>` runs and manages containers using EC2 or Fargate.

Storage and Databases
---------------------

- :doc:`S3 <s3>` provides object storage.
- **EBS** provides persistent block storage for EC2 instances.
- **EFS** provides shared file storage that multiple instances can mount.
- **RDS** manages relational databases, backups, patching, and scaling.
- **DynamoDB** provides a managed NoSQL database.

Networking and Delivery
-----------------------

- **VPC** isolates resources in a configurable virtual network.
- **Elastic Load Balancing** distributes traffic across targets.
- **Route 53** provides managed DNS and traffic routing.

Security and Operations
-----------------------

- **IAM** controls identities, roles, policies, and permissions.
- **CloudWatch** collects metrics and logs and supports alarms and dashboards.
- **CloudTrail** records account activity for auditing.
- **Secrets Manager** stores and rotates application secrets.

.. toctree::
   :maxdepth: 2
   :caption: AWS Guides

   s3
   ecs
