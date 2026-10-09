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

Common DNS records
------------------

DNS stores more than host-to-address mappings. A domain's zone can contain
several record types, each answering a different kind of query:

.. list-table:: Common DNS record types
   :header-rows: 1

   * - Type
     - Purpose
     - Example use
   * - ``A``
     - Maps a name to an IPv4 address.
     - ``www.example.com`` to ``192.0.2.20``.
   * - ``AAAA``
     - Maps a name to an IPv6 address.
     - ``www.example.com`` to ``2001:db8::20``.
   * - ``CNAME``
     - Makes one name an alias of another DNS name.
     - ``www.example.com`` aliases ``example.com``.
   * - ``MX``
     - Lists mail exchangers for a domain, with preference values.
     - Mail delivery for ``example.com``.
   * - ``TXT``
     - Stores text data associated with a name.
     - Domain ownership checks and email sender policies such as SPF.
   * - ``NS``
     - Identifies the authoritative name servers for a zone.
     - Delegation from a parent zone to ``example.com`` name servers.
   * - ``SOA``
     - Stores a zone's start-of-authority metadata, including its serial and
       timers.
     - Zone transfers and secondary-server refresh behavior.

A ``CNAME`` target is another DNS name, not an IP address. At a given owner
name, a CNAME generally cannot coexist with other ordinary data records.
Records at an alias target are resolved separately, so an alias can require
additional lookups. The ``MX`` preference is numeric: lower values are tried
before higher values. A DNS ``TXT`` record is just text storage; the consuming
standard defines how that text is interpreted.

The **TTL** (time to live) is the number of seconds a resolver may cache a
record. A shorter TTL can make changes eligible to be seen sooner after caches
expire, but it also increases query traffic. Lowering a TTL immediately before
a change does not clear copies that were already cached under the old value.

Inspecting records
------------------

Use ``dig`` to query a resolver or ask an authoritative server directly:

.. code-block:: console

   dig example.com A
   dig example.com AAAA
   dig example.com MX
   dig example.com TXT
   dig @ns1.example.net example.com SOA

The answer section shows returned data and TTL; ``SERVER`` identifies the
resolver that answered. A missing answer does not by itself distinguish an
absent record from delegation, DNSSEC, or network problems. Compare with the
authoritative server and inspect the response status when diagnosing a lookup.

Simple example
--------------

.. code-block:: text

   example.com A -> ?
   Resolver checks cache
   Cache miss -> Root -> TLD -> Authoritative DNS
   Result -> 192.0.2.20

The ``192.0.2.0/24`` range is reserved for documentation and is not a real
service address. For the wire formats and common record definitions, see
`RFC 1035 <https://www.rfc-editor.org/rfc/rfc1035.html>`__ and the IPv6 DNS
extensions in `RFC 3596 <https://www.rfc-editor.org/rfc/rfc3596.html>`__.
