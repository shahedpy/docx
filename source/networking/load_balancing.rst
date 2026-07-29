Load Balancing And Reverse Proxies
==================================

Load balancers and reverse proxies sit in front of backend services. They
receive client traffic first, then decide where each request should go.

Visual Summary
--------------

.. figure:: assets/load-balancer-reverse-proxy-flow.svg
   :alt: Client traffic enters a reverse proxy or load balancer, health checks select healthy application instances, and shared systems hold state
   :align: center
   :width: 100%

   How a front layer routes requests to healthy backend instances while shared systems keep state outside the app servers.

Load Balancer
-------------

A load balancer distributes incoming traffic across multiple backend servers.
This improves reliability because one unhealthy or overloaded server does not
have to handle every request.

The load balancer is the entry point for a pool of application servers. It
usually performs health checks, removes failing instances from rotation, and
forwards each request to a healthy instance. The application can then scale
horizontally by adding more instances behind the balancer.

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

Load balancing works best when application instances are stateless. Shared
sessions, uploaded files, and other state should be stored in a shared system
or the routing strategy must deliberately account for that state.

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
