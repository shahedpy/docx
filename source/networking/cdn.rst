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

.. _networking-edge-computing:

Edge Computing
--------------

Edge computing runs programmable application logic directly on globally
distributed edge servers close to users, rather than only caching static files.

Common edge computing workloads include:

- Validating authentication tokens or session cookies before forwarding traffic.
- Executing geographic redirects, URL rewrites, and feature-flag routing.
- Running A/B tests and lightweight response personalization.
- Rate limiting, bot filtering, and pre-processing IoT or telemetry payloads.

Examples include **Cloudflare Workers**, **AWS Lambda@Edge**, **CloudFront
Functions**, and **Fastly Compute**. Running logic at the edge eliminates
round-trips to a central origin server for lightweight decisions, though edge
runtimes typically impose stricter CPU, memory, and execution-time budgets and
must still reach central or replicated data stores when strong consistency is
required.

DNS vs. CDN vs. Edge Computing
------------------------------

Before and during a request, DNS, CDNs, and edge compute layers solve different
problems:

.. list-table:: Comparing DNS, CDN, and Edge Computing
   :header-rows: 1
   :widths: 18 30 28 24

   * - Layer
     - Primary Role
     - Typical Workloads
     - Representative Tools
   * - **DNS**
     - Resolves domain names to IP addresses (cached by TTL).
     - Hostname lookup, health-checked failover, geo-DNS routing.
     - Amazon Route 53, Cloudflare DNS, CoreDNS
   * - **CDN**
     - Caches and delivers static and cacheable responses near users.
     - Images, video segments, JS/CSS bundles, public cacheable APIs.
     - Cloudflare, Akamai, AWS CloudFront, Fastly
   * - **Edge Computing**
     - Executes custom code at edge PoPs near the user.
     - Auth checks, redirects, A/B testing, personalization, IoT filtering.
     - Cloudflare Workers, AWS Lambda@Edge, Fastly Compute

Related Topics
--------------

- :doc:`Domain Name System (DNS) <dns>`
- :doc:`Caching Strategies and Architecture <../system_analysis_and_design/caching>`
- :doc:`System Design Core Concepts <../system_analysis_and_design/system_design_concepts>`
