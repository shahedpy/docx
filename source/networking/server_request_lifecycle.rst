.. _what-happens-on-the-server:

Server Request Lifecycle
========================

When a request reaches infrastructure, multiple layers may participate before a response is returned.

.. figure:: assets/server-request-lifecycle.svg
   :alt: An edge or load balancer forwards dynamic traffic to a web server and application. The web
         server can serve static assets directly. Application logic checks authentication, applies
         domain rules, and accesses cache or database as needed. A response returns through the
         serving path while logs and metrics span all components.
   :align: center
   :width: 100%
   :class: topic-infographic

   Data access is a branch of application work; the response returns to the client.

Typical path
------------

1. Edge or load balancer receives request.
2. Web server forwards to application layer.
3. Application executes business logic.
4. Cache and database queries are performed when needed.
5. Response is built, possibly compressed and cached.
6. Response is returned to the client.

.. legacy-anchor:: why-this-is-important

Scaling and Troubleshooting Implications
----------------------------------------

- Horizontal scaling usually means many app instances, not one machine.
- Effective caching can prevent expensive repeated database reads.
- Observability at each layer is needed for reliable troubleshooting.

Flow sketch
-----------

.. code-block:: text

   client request
   -> web server or gateway
   -> app server (logic)
   -> cache or database
   -> response

Related Topics
--------------

- For the architectural breakdown of web, database, proxy, and other specialized server roles, see :doc:`server_types`.
- For distributing ingress requests across backend server pools, see :doc:`load_balancing`.
