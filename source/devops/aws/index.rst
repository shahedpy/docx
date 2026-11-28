AWS
===

.. figure:: assets/aws-topic-map.svg
   :alt: DNS and CDN lead to a public load balancer. A VPC boundary contains private application
         compute and its database. Application roles can access S3 object storage. IAM, secrets,
         logging, metrics, and backups apply across the workload; the sketch is illustrative rather
         than a required AWS architecture.
   :align: center
   :width: 100%
   :class: topic-infographic

   An example web workload separates public entry points from private runtime.

This section groups AWS services by the job they perform. Detailed command
references are included only where the documentation contains an actionable
workflow.

Learning Roadmap
----------------

Learn AWS in layers:

1. **Accounts and IAM** - Users, roles, policies, least privilege, MFA, and
   billing alerts.
2. **Networking** - VPCs, subnets, route tables, security groups, NAT, and
   :doc:`Elastic Load Balancing <elastic_load_balancing_and_auto_scaling>`.
3. **Compute** - EC2, Lambda, ECS/Fargate, EC2 Auto Scaling, and when each
   runtime model fits.
4. **Storage** - S3 for objects, EBS for instance block storage, and EFS for
   shared files.
5. **Databases** - RDS for relational workloads and DynamoDB for key-value or
   document-style access patterns.
6. **Delivery** - Route 53 and CloudFront for DNS and edge delivery; see
   :doc:`Elastic Load Balancing and EC2 Auto Scaling
   <elastic_load_balancing_and_auto_scaling>` for traffic distribution and
   elastic EC2 capacity.
7. **Messaging and events** - SQS, SNS, and EventBridge for asynchronous
   systems.
8. **Security operations** - KMS, Secrets Manager, CloudTrail, and AWS Config.
9. **Observability** - CloudWatch metrics, logs, alarms, and dashboards.
10. **Infrastructure as code** - Terraform, CloudFormation, or CDK for
    repeatable environments.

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
- :doc:`Elastic Load Balancing and EC2 Auto Scaling
  <elastic_load_balancing_and_auto_scaling>` distributes traffic across
  targets and adjusts EC2 capacity.
- **Route 53** provides managed DNS and traffic routing.
- **CloudFront** caches and delivers content through edge locations.

Messaging and Integration
-------------------------

- **SQS** queues messages so producers and consumers can work independently.
- **SNS** broadcasts notifications to subscribers.
- **EventBridge** routes events between AWS services, applications, and SaaS
  integrations.
- **API Gateway** exposes managed HTTP and WebSocket APIs in front of services
  such as Lambda or private backends.

Security and Operations
-----------------------

- **IAM** controls identities, roles, policies, and permissions.
- **KMS** manages encryption keys.
- **CloudWatch** collects metrics and logs and supports alarms and dashboards.
- **CloudTrail** records account activity for auditing.
- **Secrets Manager** stores and rotates application secrets.

For supply-chain controls, workload identity, and security across the release
lifecycle, see :doc:`DevSecOps and Software Supply Chain Security
<../security>`.

Managed AI Inference
--------------------

See :doc:`Amazon Bedrock <../../ai/amazon_bedrock>` for managed model inference,
IAM permissions, and regional routing from AWS applications.

.. toctree::
   :maxdepth: 2
   :caption: AWS Guides

   s3
   ecs
   elastic_load_balancing_and_auto_scaling
