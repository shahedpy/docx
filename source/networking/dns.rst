DNS: The Internet's Phone Book
==============================

DNS (Domain Name System) maps human-readable domains to IP addresses.

.. figure:: assets/dns-resolution-chain.svg
   :alt: A client asks a recursive resolver for a DNS record. A valid cache entry can answer
         immediately. Otherwise, the resolver separately queries root for a TLD referral, TLD for an
         authoritative referral, and the authoritative server for the record. The resolver caches
         the answer according to TTL and replies to the client.
   :align: center
   :width: 100%
   :class: topic-infographic

   On a cache miss, the resolver makes each query and follows referrals.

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
