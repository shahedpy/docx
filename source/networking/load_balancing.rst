Load Balancing and Reverse Proxies
==================================

Load balancers and reverse proxies sit in front of backend services. They
receive client traffic first, then decide where each request should go. API
gateways can occupy the same front layer when exposing APIs.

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

A load balancer can improve availability and capacity by distributing traffic
across multiple healthy backend servers. The load balancer and shared
dependencies also need their own availability plan.

.. figure:: assets/load-balancer-traffic-distribution.svg
   :alt: Animated 3-step example of load balancing: a single server saturates,
         a load balancer distributes traffic across three servers, and
         configured health checks stop selecting an unhealthy server for new
         requests. Detection delay and disruption depend on configuration.
   :align: center
   :width: 100%
   :class: topic-infographic

   How a load balancer can improve availability by distributing traffic and
   excluding unhealthy instances.

.. _core-mechanics-how-load-balancers-prevent-downtime:

.. legacy-anchor:: how-load-balancers-reduce-downtime

Load Balancing and Availability
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Single-server bottleneck:** When all client requests converge on one
   server, a traffic surge can exhaust CPU, memory, network, or connection
   capacity. Queues grow, latency rises, and requests may time out or receive
   an error such as HTTP ``503 Service Unavailable``.

2. **Traffic distribution across servers:** A load balancer spreads eligible
   connections or requests across backend instances. This can increase the
   tier's aggregate capacity, but actual throughput depends on request cost,
   shared dependencies, and other bottlenecks.

3. **Health checks and failover:** A load balancer can probe backends at
   configured intervals using an HTTP endpoint or a transport connection
   check. After configured failure thresholds, it can stop selecting an
   unhealthy instance for new traffic. Detection takes time and existing
   connections may still fail, so health checks reduce impact but do not
   guarantee zero downtime. A recovered instance returns to service according
   to the configured success criteria.

Common responsibilities:

- Spread requests across app instances.
- Remove unhealthy servers from rotation.
- Support rolling deployments with health checks and connection draining; a
  load balancer alone does not guarantee zero downtime.
- Terminate TLS before forwarding traffic internally.

Layer 4 and Layer 7 balancing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The layer describes what information a load balancer uses to route traffic.
The exact features depend on the product and configuration.

.. list-table:: Layer 4 and Layer 7 load balancing
   :header-rows: 1
   :widths: 19 39 42

   * - Aspect
     - Layer 4
     - Layer 7
   * - Routing input
     - Network addresses, ports, and transport protocol such as TCP or UDP.
     - Application request details such as HTTP host, path, headers, or
       cookies.
   * - Typical use
     - Distribute connections when content-based routing is not needed.
     - Route HTTP requests by host or path, or apply request-level rules.
   * - Trade-off
     - Usually does less request inspection; it cannot choose a backend from
       HTTP paths it does not inspect.
     - Can apply richer rules but must process application protocol details.

Common balancing strategies
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Load-balancing algorithm trade-offs
   :header-rows: 1
   :widths: 22 39 39

   * - Strategy
     - Useful when
     - Limitation
   * - Round robin
     - Servers have similar capacity and requests have similar cost.
     - Does not account for current server load or request duration.
   * - Least connections
     - Requests last for different amounts of time and active connections are
       a useful load signal.
     - Connection count may not reflect CPU use or the work still running.
   * - Weighted round robin
     - Servers have different configured capacities.
     - Static weights need adjustment if actual capacity or load changes.
   * - Hash-based routing (including consistent hashing)
     - A stable mapping by client or resource key is useful for affinity or
       cache locality.
     - Hot keys remain hot; consistent hashing reduces but does not eliminate
       key movement when membership changes.

Choose using observed request cost, instance capacity, and failure behavior.
Affinity can reduce cache misses for some workloads, but it is not a substitute
for shared session state; see the :ref:`stateless application guidance
<load-balancing-stateless-applications>`.

.. _load-balancing-stateless-applications:

Session State and Stateless Architecture: The "Disappearing Cart" Problem
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When scaling an application horizontally behind a load balancer, developers
often encounter the classic **"disappearing shopping cart"** bug: a user adds an
item to their cart, but after refreshing the page, the cart appears empty—only
to reappear again several refreshes later.

.. container:: infographic-desktop-layout

   .. figure:: assets/load-balancer-session-persistence.svg
      :alt: A client sends cart requests through a round-robin load balancer to three servers. Only Server 1 has the cart in local memory, so requests to Servers 2 and 3 return an empty cart until traffic reaches Server 1 again.
      :align: center
      :width: 100%
      :class: topic-infographic

      Round-robin requests expose that the session exists only in Server 1's process memory.

.. container:: infographic-mobile-layout

   .. figure:: assets/load-balancer-session-persistence-mobile.svg
      :alt: A client sends cart requests through a round-robin load balancer to three servers. Only Server 1 has the cart in local memory, so requests to Servers 2 and 3 return an empty cart until traffic reaches Server 1 again.
      :align: center
      :width: 100%
      :class: topic-infographic

      Round-robin requests expose that the session exists only in Server 1's process memory.

.. legacy-anchor:: why-the-cart-keeps-disappearing

Session Loss Across Backend Servers
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In a multi-server deployment without a shared session cache or sticky routing:

1. **Initial Add-to-Cart (Turn 1)**: The client (e.g., Tony) connects to
   ``shop.example.com``. The load balancer routes the request to **Server 1**.
   The application creates a session and stores the cart items (``1 bike``) in
   Server 1's local process memory (RAM).
2. **First Refresh (Turn 2)**: The browser sends a new request (``GET /cart``).
   The load balancer's round-robin algorithm directs the request to the next
   available instance: **Server 2**. Because Server 2 runs in an isolated
   process with its own RAM address space, it has no record of Tony's session.
   It creates a blank session and renders an **empty cart**.
3. **Second Refresh (Turn 3)**: The next request routes to **Server 3**. Server
   3 also lacks the session in its local RAM and renders an **empty cart**.
4. **Third Refresh (Turn 4)**: The round-robin cycle returns to **Server 1**.
   Server 1 finds the original cart in its local RAM and returns **Cart: 1 bike**.

To the end user, their data appears to mysteriously vanish and reappear at random.

Diagnostic Analysis: Common Misconceptions
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When diagnosing this behavior in production:

- **A. "The cache is serving an old copy" (Incorrect):** A stale cache would
  return an outdated item count or stale price, but it would not oscillate
  deterministically between full and completely empty across consecutive page
  refreshes in a fixed rotational cycle.
- **B. "The cart is saved in one server's memory" (Correct Root Cause):** Each
  backend instance operates with its own isolated memory heap. Because state was
  stored in local RAM rather than an external shared store, only the specific
  node that accepted the initial write possesses the data.
- **C. "A database copy is lagging behind" (Incorrect):** Database replication
  lag causes a transient delay between primary writes and replica reads; once
  replicated, reads remain consistent. It does not produce a periodic 1-in-3
  visibility cycle.
- **D. "The load balancer is dropping requests" (Incorrect):** Dropped or failed
  requests result in network disconnects, TCP timeouts, or HTTP 502/504 Bad
  Gateway errors, rather than successful HTTP 200 responses rendering an empty
  HTML/JSON payload.

.. container:: infographic-desktop-layout

   .. figure:: assets/load-balancer-session-diagnosis.svg
      :alt: Comparison of stale cache, process-local session state, database replication lag, and dropped requests. Only process-local session state explains an empty cart that reappears as requests rotate back to the server that stored it.
      :align: center
      :width: 100%
      :class: topic-infographic

      The repeating backend rotation is a clue that distinguishes local session state from cache, database, or request failures.

.. container:: infographic-mobile-layout

   .. figure:: assets/load-balancer-session-diagnosis-mobile.svg
      :alt: Comparison of stale cache, process-local session state, database replication lag, and dropped requests. Only process-local session state explains an empty cart that reappears as requests rotate back to the server that stored it.
      :align: center
      :width: 100%
      :class: topic-infographic

      The repeating backend rotation is a clue that distinguishes local session state from cache, database, or request failures.

Architectural Solutions
^^^^^^^^^^^^^^^^^^^^^^^

Two primary architectural patterns resolve this issue:

Pattern 1: Stateless Application Servers + Shared Session Store (Recommended)
   The industry best practice is to make all application instances completely
   **stateless**. Application servers do not store user session data in local
   process memory. Instead, sessions are persisted in a centralized,
   low-latency distributed cache such as **Redis** or **Memcached**:

   * When Tony adds an item, Server 1 writes the cart to Redis under a shared
     session key (e.g., ``session:s_tony``).
   * When subsequent requests route to Server 2 or Server 3, each server queries
     Redis using the session cookie and retrieves the exact same cart data.
   * *Advantages:* Application instances can be replaced independently, and
     an application-server failure does not by itself erase shared session
     data. The session store still needs its own availability and recovery
     design.

Pattern 2: Sticky Sessions / Session Affinity (Alternative)
   The load balancer can be configured to bind a client to a specific backend
   instance using an HTTP cookie (e.g., ``Set-Cookie: SERVERID=s1``) or client
   IP hashing. Subsequent requests from that client always bypass round-robin
   distribution and route directly to the designated server.

   * *Trade-offs:* Sticky sessions introduce significant operational drawbacks:
     traffic can become unevenly distributed ("hot spotting") if power users
     congregate on one node; if that node crashes, all pinned sessions are
     permanently lost; and rolling deployments or autoscaling events break
     active user affinity.

.. container:: infographic-desktop-layout

   .. figure:: assets/load-balancer-session-solutions.svg
      :alt: Comparison of session handling patterns. Stateless application instances can read and write a shared Redis session record, while session affinity pins the client to one backend and can skew traffic or lose local sessions on failure.
      :align: center
      :width: 100%
      :class: topic-infographic

      Shared session storage keeps application instances interchangeable; affinity is an alternative with availability and balancing trade-offs.

.. container:: infographic-mobile-layout

   .. figure:: assets/load-balancer-session-solutions-mobile.svg
      :alt: Comparison of session handling patterns. Stateless application instances can read and write a shared Redis session record, while session affinity pins the client to one backend and can skew traffic or lose local sessions on failure.
      :align: center
      :width: 100%
      :class: topic-infographic

      Shared session storage keeps application instances interchangeable; affinity is an alternative with availability and balancing trade-offs.

Reverse Proxy
-------------

A reverse proxy receives client requests and forwards them to backend services
on the client's behalf. To the client, the reverse proxy looks like the server.

Reverse proxies are commonly used for:

- Routing requests by hostname or path.
- Hiding internal service addresses.
- Terminating TLS before forwarding requests to an upstream service.
- Compressing responses.
- Caching public content.
- Rewriting request paths or headers.
- Applying security headers and request limits.

Load Balancers, Reverse Proxies, and API Gateways
-------------------------------------------------

These names describe different responsibilities, but they are not mutually
exclusive product categories.

.. list-table:: Compare the front-layer responsibilities
   :header-rows: 1
   :widths: 22 39 39

   * - Component
     - Primary responsibility
     - Common functions
   * - Load balancer
     - Distribute traffic across instances of a service.
     - Select healthy instances and balance connections or requests. A load
       balancer can work at Layer 4 or Layer 7.
   * - Reverse proxy
     - Receive requests for backend services and forward them on the clients'
       behalf.
     - Host or path routing, TLS termination, response caching or compression,
       and request or header rewriting.
   * - API gateway
     - Provide a managed front door for one or more APIs and their backend
       services.
     - API route selection, authentication and authorization policies,
       throttling, monitoring, and, in some products, request aggregation.

An HTTP Layer 7 load balancer commonly also acts as a reverse proxy. An API
gateway usually uses reverse-proxy behavior and may also balance traffic across
instances. A Layer 4 load balancer can distribute TCP or UDP connections without
inspecting HTTP requests. The exact feature set depends on the product and
configuration. For API concepts and the API gateway role, see
:doc:`../backend/api`.

.. legacy-anchor:: how-they-work-together

Combined Proxy, Load Balancer, and Gateway Roles
------------------------------------------------

One tool such as Nginx, HAProxy, Caddy, or a cloud service may combine reverse
proxy and load-balancing functions. API gateway products may combine those
functions with API-specific policies as well.

.. code-block:: text

   Client
     -> Reverse proxy, load balancer, or API gateway
     -> Healthy backend instance
     -> Response returns through the same front layer

Use a reverse proxy for controlled ingress and forwarding, a load balancer to
spread traffic across service instances, and an API gateway to manage an API
entry point and shared API policies. Choose based on the responsibilities the
system needs; a single component may cover more than one role.
