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

Session State and Stateless Architecture: The "Disappearing Cart" Problem
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When scaling an application horizontally behind a load balancer, developers
often encounter the classic **"disappearing shopping cart"** bug: a user adds an
item to their cart, but after refreshing the page, the cart appears empty—only
to reappear again several refreshes later.

.. figure:: assets/load-balancer-session-persistence.svg
   :alt: Animated technical infographic illustrating why in-memory sessions disappear behind a round-robin load balancer: (1) Client Tony adds a bike to his cart on Server 1, but subsequent round-robin refreshes route to Server 2 and Server 3 where process RAM has no session, causing the cart to disappear and only reappear when routed back to Server 1, (2) engineering diagnostic analyzing why option B (in-memory state) is the root cause while cache, database lag, and dropped requests are incorrect, and (3) production architectural solutions comparing stateless servers with a shared Redis session store against sticky sessions.
   :align: center
   :width: 100%
   :class: topic-infographic

   Why in-memory sessions fail behind a load balancer, the diagnostic breakdown, and the stateless solution using a shared session store.

Why the Cart Keeps Disappearing
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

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

When diagnosing this behavior in engineering interviews or production troubleshooting:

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
   * *Advantages:* Linear horizontal scalability, seamless zero-downtime
     deployments, and complete fault tolerance (if any server crashes, no user
     sessions are lost).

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
