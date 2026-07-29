What Happens on the Server
==========================

When a request reaches infrastructure, multiple layers may participate before a response is returned.

Visual Summary
--------------

.. figure:: assets/server-request-lifecycle.svg
   :alt: Request path through edge or load balancer, web server, application logic, cache, database, response building, and observability
   :align: center
   :width: 100%

   The server-side layers that process a request and produce a response.

Typical path
------------

1. Edge or load balancer receives request.
2. Web server forwards to application layer.
3. Application executes business logic.
4. Cache and database queries are performed when needed.
5. Response is built, possibly compressed and cached.
6. Response is returned to the client.

Why this is important
---------------------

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
