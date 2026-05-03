CDNs: Why the Internet Feels Fast
=================================

A CDN (Content Delivery Network) is a distributed network of edge servers that cache and serve content close to users.

How CDN delivery works
----------------------

1. User requests an asset.
2. Request is routed to a nearby edge location.
3. If cached, edge returns content immediately (cache hit).
4. If not cached, edge fetches from origin and stores it (cache miss).

Benefits
--------

- Lower latency by reducing geographic distance.
- Better availability during traffic spikes.
- Additional resilience against some volumetric attacks.

Example
-------

.. code-block:: text

   User in Mumbai requests image
   Edge node (Mumbai) cache hit
   Served in 12 ms
   Origin server not contacted
