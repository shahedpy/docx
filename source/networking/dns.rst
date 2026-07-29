DNS: The Internet's Phone Book
==============================

DNS (Domain Name System) maps human-readable domains to IP addresses.

Visual Summary
--------------

.. figure:: assets/dns-resolution-chain.svg
   :alt: DNS resolver cache check followed by root, TLD, authoritative nameserver, returned record, and cached answer
   :align: center
   :width: 100%

   How a resolver finds and caches the IP address for a domain name.

Resolution path
---------------

If a local DNS resolver does not already have a cached answer, lookup usually follows this chain:

1. Resolver queries a root nameserver.
2. Root directs it to a TLD nameserver (for example, ``.com``).
3. TLD directs it to the domain's authoritative nameserver.
4. Authoritative nameserver returns the record (such as ``A`` or ``AAAA``).

Caching behavior
----------------

- Browsers, OS, and resolvers all cache DNS responses.
- Cached answers reduce latency and external DNS traffic.
- DNS records have TTL values that control cache lifetime.

Simple example
--------------

.. code-block:: text

   google.com -> ?
   Resolver checks cache
   Cache miss -> Root -> TLD -> Authoritative DNS
   Result -> 142.250.80.46
