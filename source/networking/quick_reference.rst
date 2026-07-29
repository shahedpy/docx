Quick Reference
===============

Visual Summary
--------------

.. figure:: assets/http-quick-reference-map.svg
   :alt: HTTP method intent map and status code category map for quick API reference
   :align: center
   :width: 100%

   A compact map of common HTTP verbs and status code categories.

HTTP Verbs
----------

- GET : Retrieve data from the server.
- POST : Send data to the server to create a resource.
- PUT : Send data to the server to update or replace a resource.
- PATCH : Send data to the server to update a resource partially.
- DELETE : Delete a resource on the server.
- TRACE : Returns the full HTTP request received by the server (diagnostics).
- OPTIONS : Returns the HTTP methods supported by the server for the requested URL.
- CONNECT : Converts the request connection to a transparent TCP/IP tunnel (used for proxies/TLS).
- PURGE : Invalidate a cached resource (used by some caches/CDNs).
- LOCK : Lock a resource for exclusive use by the client (WebDAV).
- UNLOCK : Unlock a previously locked resource (WebDAV).
- MKCOL : Create a new collection resource (WebDAV).
- COPY : Copy the resource identified by the Request-URI to the destination URI.

HTTP Status Codes (categories)
------------------------------

- 1xx : Informational
- 2xx : Success
- 3xx : Redirection
- 4xx : Client Errors
- 5xx : Server Errors

Quick tips
----------

- Use appropriate verbs: `GET` for safe reads, `POST`/`PUT`/`PATCH` for writes.
- Return meaningful status codes: `200`/`201` for success, `400` for bad request, `401`/`403` for auth, `404` for not found, `500` for server errors.

Acknowledgement
---------------
Based on the API quick reference cheat sheet.
