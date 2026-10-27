Load Balancing and Reverse Proxies
==================================

Load balancers and reverse proxies sit in front of backend services. They
receive client traffic first, then decide where each request should go.

.. figure:: assets/load-balancer-reverse-proxy-flow.svg
   :alt: Clients connect to a front layer that terminates TLS, routes by host or path, and chooses a
         healthy backend. Backend A and B access a shared state service when needed. The diagram
         distinguishes request ingress, backend selection, and shared data relationships.
   :align: center
   :width: 100%
   :class: topic-infographic

   A reverse proxy routes requests; a load balancer distributes them.

Load Balancer
-------------

A load balancer distributes incoming traffic across multiple backend servers.
This improves reliability because one unhealthy or overloaded server does not
have to handle every request.

.. figure:: assets/load-balancer-traffic-distribution.svg
   :alt: Animated 3-step explanation of load balancing: (1) Single server taking every request suffers resource exhaustion, high latency, and crashes under heavy traffic, (2) a load balancer at yourapp.com distributes incoming requests across healthy Server 1, Server 2, and Server 3, and (3) automated health checks every 30s detect a dead Server 3, removing it from rotation and routing traffic seamlessly to Server 1 and Server 2 without user downtime.
   :align: center
   :width: 100%
   :class: topic-infographic

   How a load balancer ensures high availability: single-server failure mode, traffic distribution across worker nodes, and automated health checks bypassing dead instances.

Core Mechanics: How Load Balancers Prevent Downtime
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Single Server Bottleneck (Single Point of Failure)**:
   When all client requests converge on a single monolithic server, surge
   traffic quickly exhausts available TCP connection queues, CPU compute, and
   memory buffers. Response times climb from milliseconds to seconds ("Slow"),
   and the host eventually crashes under load ("dies"), returning HTTP 503
   Service Unavailable errors to users.

2. **Traffic Distribution Across Servers**:
   A load balancer acts as a reverse proxy entry point (e.g., ``yourapp.com``)
   that terminates or intercepts client connections and spreads incoming
   requests across a horizontal pool of backend compute instances (Server 1,
   Server 2, Server 3). This prevents any single machine from becoming a
   bottleneck and allows aggregate throughput to scale linearly with demand.

3. **Active Health Checks and Automatic Failover**:
   The load balancer continuously monitors the health of every backend node by
   sending periodic probes (e.g., active HTTP ``GET /health`` or TCP connection
   checks every 30 seconds). If a server crashes or fails to respond within a
   configured timeout window (Server 3), the load balancer immediately evicts
   it from the active routing pool. Subsequent client requests are seamlessly
   forwarded to healthy instances (Server 1 and Server 2), delivering zero
   downtime to end users. When the failing server recovers and passes consecutive
   health checks, it is automatically reintegrated into the active rotation.

Common responsibilities:

- Spread requests across app instances.
- Remove unhealthy servers from rotation.
- Support zero-downtime deployments.
- Terminate TLS before forwarding traffic internally.

Common balancing strategies:

- **Round robin** sends requests to servers in order.
- **Least connections** sends traffic to the server with the fewest active
  connections.
- **Weighted routing** sends more traffic to larger or healthier servers.
- **IP hash** maps client IP addresses to specific backend instances for
  pseudo-sticky session affinity.

Load balancing works best when application instances are stateless. Shared
sessions, uploaded files, and other state should be stored in a shared system
(such as Redis or object storage) or the routing strategy must deliberately
account for that state.

Reverse Proxy
-------------

A reverse proxy receives client requests and forwards them to backend services
on the client's behalf. To the client, the reverse proxy looks like the server.

Reverse proxies are commonly used for:

- Routing requests by hostname or path.
- Hiding internal service addresses.
- Compressing responses.
- Caching public content.
- Applying security headers and request limits.

How They Work Together
----------------------

In small systems, one tool such as Nginx, HAProxy, Caddy, or a cloud load
balancer may act as both reverse proxy and load balancer.

.. code-block:: text

   Client
     -> Reverse proxy or load balancer
     -> Healthy backend instance
     -> Response returns through the same front layer

Use a reverse proxy when you need controlled request routing. Use load
balancing when you need to spread traffic across multiple servers.
