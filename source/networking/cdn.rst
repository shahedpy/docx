Content Delivery Networks (CDNs)
================================

A CDN (Content Delivery Network) is a distributed network of edge servers that cache and serve content close to users.

CDNs are especially useful for static content such as images, videos, CSS,
JavaScript, fonts, and downloadable files. They reduce the distance between a
user and the serving location, which lowers latency and reduces work for the
origin server. Dynamic requests may also be routed through a CDN, but caching
them requires careful cache-control and privacy rules.

.. figure:: assets/cdn-cache-decision-flow.svg
   :alt: A browser requests content from a CDN edge. If a usable fresh entry is present, the edge
         returns it directly. On a miss, the edge fetches from the origin and may store the response
         when policy permits. Both cases return content to the client; not every response is
         cacheable.
   :align: center
   :width: 100%
   :class: topic-infographic

   A fresh reusable cache entry avoids the origin round trip.

.. legacy-anchor:: how-cdn-delivery-works

CDN Delivery Lifecycle
----------------------

1. User requests an asset.
2. Request is routed to a nearby edge location.
3. A fresh entry permitted by the cache policy is returned directly.
4. On a miss or stale entry, the edge fetches or revalidates with the origin,
   then stores the response only when policy permits. Private responses need
   explicit controls to avoid sharing user data.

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
