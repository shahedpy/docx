Uniform Resource Locators (URL)
===============================

A URL (Uniform Resource Locator) tells the browser what to request and where to request it from.

.. figure:: assets/url-breakdown-and-request-start.svg
   :alt: A URL is divided into scheme, host, port, path, query, and fragment. Scheme and port select
         the connection, the host is used for DNS, path and query form the HTTP request target, and
         the fragment is handled locally after retrieval rather than sent to the server.
   :align: center
   :width: 100%
   :class: topic-infographic

   The fragment stays in the browser; the path and query identify the request.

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

.. legacy-anchor:: what-happens-after-typing-a-url

Browser URL Request Lifecycle
-----------------------------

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
- .arpa - Internet infrastructure
- .int - International
- .mobi - Mobile
- .travel - Travel
- .jobs - Jobs
- .ca - Canada
- .coop - Cooperative
