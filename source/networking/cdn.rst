CDNs: Why the Internet Feels Fast
=================================

A CDN (Content Delivery Network) is a distributed network of edge servers that cache and serve content close to users.

CDNs are especially useful for static content such as images, videos, CSS,
JavaScript, fonts, and downloadable files. They reduce the distance between a
user and the serving location, which lowers latency and reduces work for the
origin server. Dynamic requests may also be routed through a CDN, but caching
them requires careful cache-control and privacy rules.

Visual Summary
--------------

.. figure:: assets/cdn-cache-decision-flow.svg
   :alt: User request routes to the nearest CDN edge, returns immediately on cache hit, or fetches and stores content from origin on cache miss
   :align: center
   :width: 100%

   How a CDN edge decides between serving cached content and fetching from origin.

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
- Reduced bandwidth and request load at the origin server.

Example
-------

.. code-block:: text

   User in Mumbai requests image
   Edge node (Mumbai) cache hit
   Served in 12 ms
   Origin server not contacted
