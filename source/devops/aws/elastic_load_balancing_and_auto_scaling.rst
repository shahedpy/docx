.. _aws-elastic-load-balancing-auto-scaling:

Elastic Load Balancing and EC2 Auto Scaling
===========================================

Amazon Elastic Load Balancing (ELB) distributes incoming traffic across
registered targets. Amazon EC2 Auto Scaling maintains a configured number of
EC2 instances and can change that capacity in response to demand. Together,
they support resilient application deployments across Availability Zones.

This guide covers Application Load Balancers (ALBs), Network Load Balancers
(NLBs), EC2 Auto Scaling groups, and the main scaling policies. For general
load-balancing concepts, see :doc:`load balancing and reverse proxies
<../../networking/load_balancing>`.

Choose a Load Balancer
----------------------

ELB accepts client connections through a **listener** and forwards traffic to
registered targets in a **target group**. A target group also defines the
protocol, port, and health checks used for its targets.

.. list-table:: Choose between an Application Load Balancer and a Network Load Balancer
   :header-rows: 1
   :widths: 20 40 40

   * - Load balancer
     - Use it for
     - Main routing behavior
   * - Application Load Balancer (ALB)
     - HTTP and HTTPS applications, APIs, and web services
     - Layer 7 routing by host, path, and other HTTP request attributes; TLS can terminate at the listener
   * - Network Load Balancer (NLB)
     - TCP, TLS, UDP, or QUIC workloads that need transport-level handling
     - Layer 4 connection routing; can provide static IP addresses, including optional Elastic IP addresses per enabled Availability Zone

Use an ALB when routing decisions depend on HTTP requests, such as directing
``api.example.com`` and ``www.example.com`` to different target groups. Use an
NLB when clients need a transport-level endpoint, high connection performance,
or fixed IP addresses. Confirm protocol, address, and security requirements
before choosing a type.

Cross-zone routing also affects how targets share traffic. ALBs enable
cross-zone load balancing at the load balancer level by default, though it can
be disabled for a target group. NLBs have cross-zone load balancing disabled
by default; with it disabled, each load balancer node routes only to targets
in its Availability Zone. Check the setting when planning per-zone capacity
and failover.

Both types perform health checks for targets in their target groups. Configure
the check to exercise the service that should receive traffic, and allow the
network rules to permit connections on the listener and health-check ports.
When a load balancer has an associated security group, allow it to reach the
target security group. ELB normally stops routing to an unhealthy target, but
target health checks alone do not guarantee application recovery; design and
monitor the recovery path as well.

EC2 Auto Scaling Groups
-----------------------

An EC2 Auto Scaling group (ASG) launches instances from a launch template and
keeps capacity within configured minimum, desired, and maximum limits. When a
target group is attached, the group registers new instances and deregisters
instances being removed. Enable ELB health checks on the ASG if it should
replace instances that the load balancer reports as unhealthy. Without that
setting, the group primarily relies on EC2 instance health checks.

An ASG can spread its instances across the Availability Zones selected for its
subnets. Configure capacity for the failure scenario you need to tolerate: a
group with just enough instances for normal traffic may not have enough
remaining capacity after an instance or an entire zone becomes unavailable.

.. figure:: assets/elastic-load-balancing-auto-scaling.svg
   :alt: Client requests flow through an Application Load Balancer to healthy EC2 targets in two Availability
         Zones, while an unhealthy target is excluded. When ELB health checks are enabled on the
         Auto Scaling group, the group can replace the instance; the replacement must pass its
         initial target health checks before becoming eligible for traffic.
   :align: center
   :width: 100%
   :class: topic-infographic

   ALB example: ELB removes unhealthy targets from routing; an integrated Auto Scaling group can replace them.

.. note::

   An EC2 Auto Scaling group changes EC2 instance capacity. For ECS services,
   scaling the number of running tasks is a separate concern from scaling the
   EC2 capacity underneath them. See :doc:`ECS <ecs>` for the container
   service context.

Scaling Policies
----------------

Choose a metric that reflects the workload's bottleneck and set bounds that
match the capacity the application can use.

Target tracking
   Set a target value for a metric, such as average CPU utilization or ALB
   requests per target. EC2 Auto Scaling adds or removes instances to keep the
   metric near the target. AWS recommends target tracking as a sufficient
   starting point for most workloads.

Step scaling
   Respond to a CloudWatch alarm by changing capacity according to how far the
   metric exceeds its thresholds. Use it when different levels of demand call
   for different capacity adjustments. Define scale-out and scale-in behavior
   carefully to avoid reacting too quickly to brief metric changes.

Scaling should leave time for an instance to start, pass health checks, and
begin serving requests. Configure instance warm-up and target deregistration
behavior so new instances are not counted as ready too early and removed
instances can finish in-flight work where supported.

Multi-AZ High Availability
--------------------------

For a typical web application that runs on EC2:

1. Place the load balancer across multiple Availability Zones. An ALB requires
   at least two enabled Availability Zones.
2. Put application instances in private subnets across those zones. Allow
   inbound application traffic to the instances from the load balancer, rather
   than opening the application port to all clients.
3. Create an ASG across the same zones and attach the load balancer target
   group. Enable load balancer health checks if failed application health
   should cause instance replacement.
4. Set minimum, desired, and maximum capacity so that healthy zones can serve
   the required load after a failure. Check that subnet addresses and account
   quotas can support the maximum capacity.
5. Add a scaling policy and monitor load balancer target health, request count,
   latency, instance capacity, and ASG activity in CloudWatch.

If private subnets need outbound internet access, their route tables must use a
NAT design appropriate to the availability and cost requirements. With zonal
NAT gateways, placing one in each Availability Zone and routing that zone's
private subnets through it avoids dependence on a NAT gateway in another zone.
See the AWS documentation for current NAT Gateway options and pricing.

Remember that a load balancer and an ASG solve different parts of the problem:
the load balancer directs connections to registered targets, while the ASG
launches or terminates EC2 instances. CloudWatch metrics and alarms help
operators see whether either part is unhealthy or at capacity.

Related Topics
--------------

- :doc:`ECS <ecs>`
- :doc:`AWS service overview <index>`
- :doc:`Load balancing and reverse proxies <../../networking/load_balancing>`

Official AWS References
-----------------------

- `How Elastic Load Balancing works <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/how-elastic-load-balancing-works.html>`_
- `Dynamic scaling for Amazon EC2 Auto Scaling <https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scale-based-on-demand.html>`_
- `Use Elastic Load Balancing with an Auto Scaling group <https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-load-balancer.html>`_
- `NAT Gateway basics <https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-basics.html>`_
