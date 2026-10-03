ECS
===

.. figure:: assets/ecs-topic-map.svg
   :alt: A task definition describes the container image, resources, ports, environment, and task
         IAM role. ECS service uses the definition to maintain desired task count on Fargate or EC2
         capacity. A load balancer routes client requests to healthy running tasks; the registry
         supplies images independently.
   :align: center
   :width: 100%
   :class: topic-infographic

   The service maintains task count; the load balancer routes to healthy tasks.

Amazon Elastic Container Service (ECS) is used to run and manage containers on
AWS.

Common Topics
-------------

- Clusters
- Task definitions
- Services
- Fargate launch type
- EC2 launch type
- Load balancer integration
- IAM roles for tasks
