URLs: Scheme, host, path, and query
===================================

A URL (Uniform Resource Locator) tells the browser what to request and where to request it from.

.. figure:: assets/url-breakdown-and-request-start.svg
   :alt: URL parts broken into scheme, host, path, and query, followed by browser parsing, DNS lookup, connection setup, and HTTP request
   :align: center
   :width: 100%
   :class: topic-infographic

   How URL parts guide the browser from parsing to the first HTTP request.

URL structure
-------------

Example:

.. code-block:: text

   https://example.com/path?q=1

Parts:

- **Protocol (scheme)**: ``https``
- **Domain (host)**: ``example.com``
- **Path**: ``/path``
- **Query string**: ``q=1``

What happens after typing a URL
-------------------------------

1. Browser parses the URL.
2. Browser checks cache and policy rules.
3. DNS lookup begins for the domain.
4. Connection setup starts to resolved IP.
5. HTTP request is sent for the target resource.

Key point
---------

Browsers do not talk to domain names directly on the network layer.
They resolve domains to IP addresses first.

Top-level domains
-----------------
- .com - Commercial
- .net - Network
- .edu - Educational
- .org - Organization
- .mil - Military
- .gov - Government
- .info - Information
- .infra - Infrastructure
- .int - International
- .mobi - Mobile
- .travel - Travel
- .jobs - Jobs
- .ca - Canada
- .coop - Cooperative
