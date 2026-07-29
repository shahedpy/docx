How the Internet Actually Works
===============================

When you open a website, several systems coordinate within milliseconds.
The process is not magic, it is layered engineering.

Visual Summary
--------------

.. figure:: assets/internet-request-flow.svg
   :alt: High-level web request flow from URL entry through DNS, connection setup, HTTP, application processing, and browser rendering
   :align: center
   :width: 100%

   How a browser request moves through the main Internet layers before the page is rendered.

High-level flow
---------------

1. You enter a URL.
2. DNS resolves the domain to an IP address.
3. The browser connects using TCP/IP.
4. The browser sends an HTTP request.
5. Servers process application logic and data.
6. A CDN may serve cached assets closer to you.
7. The response is returned and rendered.

Client–Server Communication
---------------------------

The browser or mobile application is the client. It initiates a request and
renders the response. The server receives that request, applies application
logic, accesses shared data or services when needed, and sends the result back.
This client–server boundary is the basis of most web applications. See
:doc:`../backend/system_design` for the design considerations behind this
model.

Why this matters
----------------

- Better debugging of latency, errors, and outages.
- Stronger architecture decisions around caching and scaling.
- More reliable and secure system design.

Next topics
-----------

Continue with URL, DNS, TCP/IP, HTTP, server lifecycle, and CDN pages in this section.
