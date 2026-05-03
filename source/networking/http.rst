HTTP: The Language of the Web
=============================

HTTP is the application-layer protocol used by browsers and servers to exchange resources.

Request-response model
----------------------

1. Client sends an HTTP request.
2. Server processes request and generates response.
3. Client receives status, headers, and body.

Common status codes
-------------------

- ``200``: success
- ``301`` or ``302``: redirect
- ``404``: resource not found
- ``500``: internal server error

HTTP vs HTTPS
-------------

- **HTTP** sends data in plaintext.
- **HTTPS** is HTTP over TLS, encrypting data in transit.

Minimal example
---------------

.. code-block:: http

   GET /index.html HTTP/1.1
   Host: example.com

   HTTP/1.1 200 OK
   Content-Type: text/html
