.. _domain-name-system-dns:

Domain Name System (DNS)
========================

Overview
--------

The **Domain Name System (DNS)** is a distributed database of names and
records. Address records let a client look up an IPv4 or IPv6 address for a
hostname. Other records describe aliases, mail routing, delegation, and policy.
Unless a command shows a live lookup, this page uses documentation addresses
such as ``192.0.2.1`` and ``2001:db8::1`` in examples.

Key Point: The Internet's Phonebook
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

DNS acts like the **internet's phonebook**. Just as people use phonebooks or
contact lists to look up a person's name to find their phone number, computers
use DNS to look up addresses for a website or service. A name can have
multiple addresses, and operators can update its records when a service moves.

.. figure:: assets/dns-name-to-address.svg
   :alt: A browser knows a domain name and must resolve it to an IP address before reaching the server.
   :align: center
   :width: 100%
   :class: topic-infographic

   The browser needs a numeric destination address before it can connect.

.. legacy-anchor:: how-dns-works-resolution-lifecycle

DNS Resolution Lifecycle
------------------------

When a user visits a website, a four-step sequence resolves the domain name into
an IP address:

1. **User Types Domain in Browser**:
   The user enters a domain name (e.g., ``example.com``) into their web browser.
   The browser and operating system first check their local memory caches to see
   if an unexpired IP mapping is already available.

2. **Device Queries the DNS Resolver**:
   If the record is not in local cache, the client device sends a DNS query to a
   **DNS Recursive Resolver** (usually managed by the user's Internet Service
   Provider or a public resolver like Cloudflare ``1.1.1.1`` or Google
   ``8.8.8.8``).

3. **Resolver Queries the DNS Hierarchy**:
   If the resolver does not have the record cached, it queries the hierarchical
   DNS naming infrastructure in three distinct stages:

   * **Root Server (``.``)**: Directs the resolver to the appropriate
     **Top-Level Domain (TLD)** nameserver based on the domain suffix (e.g.,
     ``.com``).
   * **TLD Server (e.g., ``.com``)**: Directs the resolver to the
     **Authoritative Nameserver** responsible for that specific domain.
   * **Authoritative Server**: Contains the authoritative zone file for the
     domain and returns the requested record (such as an ``A`` or ``AAAA``
     address record).

4. **IP Address Returned and Website Loads**:
   The resolver caches the IP address according to the record's **Time to Live
   (TTL)** and returns it to the client. The browser uses a returned address
   to contact the web server via TCP for HTTP/1.1 or HTTP/2, or via QUIC for
   HTTP/3. See :ref:`tcp-vs-udp` for the delivery behavior of the transports.

.. figure:: assets/dns-resolution-chain.svg
   :alt: A recursive resolver queries root, TLD, and authoritative nameservers in order after a cache miss.
   :align: center
   :width: 100%
   :class: topic-infographic

   Each referral tells the resolver which nameserver to query next.

The Four DNS Server Types
-------------------------

Resolving an uncached domain involves four specialized server roles working
together:

.. list-table::
   :header-rows: 1
   :widths: 25 35 40

   * - Server Type
     - Role & Responsibility
     - Analogy
   * - **DNS Recursive Resolver**
     - Receives queries from clients, manages caching, and queries external
       nameservers on behalf of the client.
     - The librarian tasked with finding a specific book in a large library.
   * - **Root Nameserver**
     - The top layer of the DNS hierarchy. Translates root requests by
       referring the resolver to the appropriate TLD nameserver.
     - The index or floor directory that points to different book sections.
   * - **TLD Nameserver**
     - Manages records for specific domain extensions (e.g., ``.com``,
       ``.org``, ``.net``, or ccTLDs like ``.bd``, ``.uk``).
     - A specific bookcase containing all books in one category.
   * - **Authoritative Nameserver**
     - The definitive source of truth for a domain's records. Holds the final
       DNS zone files configured by domain administrators.
     - The specific book and page containing the desired information.

Domain Name Hierarchy
---------------------

Domain names follow a tree-structured hierarchical namespace read from right to
left:

.. code-block:: text

   . (Root Zone)
   └── com (Top-Level Domain - TLD)
       └── example (Second-Level Domain - SLD)
           └── www (Subdomain)

* **Root Domain (``.``)**: Represented implicitly by the trailing dot (e.g.,
  ``www.example.com.``). Operated globally across 13 root server IP clusters.
* **Top-Level Domain (TLD)**: The rightmost label, such as generic TLDs
  (``.com``, ``.org``, ``.net``, ``.edu``) or country code TLDs (``.bd``,
  ``.uk``).
* **Second-Level Domain (SLD)**: The unique domain registered by an organization
  or individual (e.g., ``example`` in ``example.com``).
* **Subdomain**: A prefix defined under the second-level domain to route specific
  services (e.g., ``www``, ``api``, or ``mail``).

Domains, Zones, and Delegation Hierarchy
----------------------------------------

.. figure:: assets/dns-zone-delegation-hierarchy.svg
   :alt: DNS Domains, Zones, and Nameserver Delegation Hierarchy showing Root Nameserver delegating .com to Verisign via NS records, which in turn delegates example.com to authoritative nameservers hosting A, AAAA, CNAME, ALIAS, MX, and TXT records.
   :align: center
   :width: 100%
   :class: topic-infographic

   DNS delegation partitions authority across independent administrative zones using NS records.

Domains vs. Zones
~~~~~~~~~~~~~~~~~

While frequently used interchangeably in informal discussion, **domain** and **zone** have precise technical distinctions in RFC 1034/1035:

* **Domain**: An entire subtree of the global DNS namespace. For example, the domain ``example.com`` encompasses all subdomains beneath it, such as ``api.example.com``, ``dev.api.example.com``, and ``mail.example.com``.
* **Zone**: An administrative boundary or partition of a domain managed by a single administrative entity. A single zone contains the resource records for the domain names that have not been delegated further down the tree.

Delegation via NS Records
~~~~~~~~~~~~~~~~~~~~~~~~~

Delegation is the administrative handoff of authority from a parent zone to a child zone:

1. **Root Zone Delegation**: ICANN/IANA manages the root zone (``.``) and delegates management of top-level domains like ``.com`` to registry operators (e.g., Verisign) by publishing ``NS`` (Nameserver) records for ``com.`` in the root zone file.
2. **TLD Delegation**: The ``.com`` registry nameservers delegate individual second-level domains (e.g., ``example.com``) to third-party authoritative nameservers (such as Route 53 or Cloudflare) by publishing ``NS`` records pointing to those nameservers.
3. **Sub-Zone Delegation**: If an enterprise wants its engineering team to manage ``dev.example.com`` independently, the primary zone file for ``example.com`` adds ``NS`` records for ``dev`` pointing to the engineering department's dedicated nameservers.

.. _dns-caching-layers:

Caching Layers
--------------

.. figure:: assets/dns-resolver-cache.svg
   :alt: The resolver answers a repeat query from its cache while the record remains valid.
   :align: center
   :width: 100%
   :class: topic-infographic

   A cache hit reuses the stored address until the record expires.

To minimize external network queries and reduce latency, DNS responses are
cached at multiple layers:

* **Browser or application:** A client may cache DNS answers locally.
* **Operating system:** A local resolver such as ``systemd-resolved`` or
  ``mDNSResponder`` may serve cached answers to applications on the device.
* **Recursive resolver:** A router that runs a caching resolver, an ISP
  resolver, or a public resolver can reuse answers across clients according
  to each record's **TTL (Time to Live)**.

A shorter TTL lets caches reuse an answer for less time, so they can observe a
changed authoritative answer sooner after the old cached answer expires. It also
increases query volume. A longer TTL reduces repeated queries but can keep an old
answer in caches longer. TTL does not force a record change to propagate; caches
may apply their own policies.

Resolvers also cache negative answers such as ``NXDOMAIN``. A name created
shortly after a failed lookup may still return the earlier negative answer
until it expires. Clearing the device cache leaves the recursive resolver's
copy in place. DNS caching occurs during name resolution. The
:ref:`browser HTTP cache <http-browser-cache>` stores the responses retrieved
after resolution. See `RFC 2308 <https://www.rfc-editor.org/rfc/rfc2308.html>`__
for negative caching.

Common DNS Records
------------------

DNS stores more than host-to-address mappings. A domain's zone can contain
several record types, each answering a different kind of query:

.. figure:: assets/dns-record-roles.svg
   :alt: A DNS zone maps A and AAAA records to IPv4 and IPv6 addresses, a CNAME
         from www.example.com to example.com, an MX record to a mail exchanger,
         and TXT data to verification or policy use. Each answer has its own TTL.
   :align: center
   :width: 100%
   :class: topic-infographic

   DNS records publish different kinds of data for web addressing, aliases,
   mail routing, and domain metadata.

.. list-table:: Common DNS record types
   :header-rows: 1
   :widths: 15 45 40

   * - Type
     - Purpose
     - Example use
   * - ``A``
     - Maps a hostname to an IPv4 address.
     - ``www.example.com`` to ``192.0.2.20``.
   * - ``AAAA``
     - Maps a hostname to an IPv6 address.
     - ``www.example.com`` to ``2001:db8::20``.
   * - ``CNAME``
     - Makes one hostname an alias of another canonical DNS name.
     - ``www.example.com`` aliases ``example.com``.
   * - ``MX``
     - Lists mail exchangers for a domain, with priority values.
     - Mail delivery routing for ``example.com``.
   * - ``TXT``
     - Stores human-readable or machine-readable text data.
     - Domain ownership validation, SPF, DKIM, and DMARC.
   * - ``NS``
     - Identifies the authoritative nameservers for a zone.
     - Delegation from a parent zone to nameservers.
   * - ``SOA``
     - Stores start-of-authority metadata, including serials and refresh timers.
     - Zone transfers and replication between primary and secondary servers.

.. note::

   A ``CNAME`` record points to another domain name, never directly to an IP
   address. According to DNS standards, a ``CNAME`` record cannot coexist with
   other records (such as ``MX`` or ``TXT``) at the same owner name.

Inspecting and Querying DNS
---------------------------

Inspect DNS records and diagnose propagation using standard command-line tools:

Using ``dig``
~~~~~~~~~~~~~

``dig`` (Domain Information Grok) provides detailed query metrics, TTL values,
and response flags:

.. code-block:: console

   # Query the IPv4 address (A record)
   dig example.com A

   # Query the IPv6 address (AAAA record)
   dig example.com AAAA

   # Query mail server configuration (MX records)
   dig example.com MX

   # Query TXT records (SPF, verification strings)
   dig example.com TXT

   # Query a specific nameserver directly (bypassing local resolver)
   dig @8.8.8.8 example.com A

Using ``nslookup``
~~~~~~~~~~~~~~~~~~

``nslookup`` is cross-platform and available by default on Linux, macOS, and
Windows:

.. code-block:: console

   nslookup example.com
   nslookup -type=mx example.com

Simple Lookup Summary
---------------------

.. code-block:: text

   User types: example.com
   ├── 1. Browser/OS check local cache
   ├── 2. Cache miss -> Query Recursive Resolver (ISP / 1.1.1.1)
   ├── 3. Resolver queries:
   │      ├── Root Server (.) -> returns .com TLD referral
   │      ├── TLD Server (.com) -> returns Authoritative Server referral
   │      └── Authoritative Server -> returns A record (192.0.2.20)
   └── 4. Resolver returns 192.0.2.20 -> Browser establishes connection -> Website loads

The ``192.0.2.0/24`` address range used above is reserved for documentation
purposes (RFC 5737). For protocol wire formats and record specifications, refer
to `RFC 1035 <https://www.rfc-editor.org/rfc/rfc1035.html>`__ and `RFC 3596
<https://www.rfc-editor.org/rfc/rfc3596.html>`__.

Related Topics
--------------

* :doc:`Internet Request Lifecycle <how_the_internet_works>`
* :doc:`Uniform Resource Locators (URL) <url>`
* :doc:`IP Addressing and Subnetting <ip>`
* :doc:`TCP/IP Protocol Suite and Data Transmission <tcp_ip>`
* :doc:`Hypertext Transfer Protocol (HTTP) <http>`
* :doc:`Server Request Lifecycle <server_request_lifecycle>`
* :doc:`Secure Shell (SSH) and Network Device Management <ssh>`
