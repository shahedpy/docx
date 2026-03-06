API
===

What Is an API?
---------------

API stands for Application Programming Interface. It defines rules and formats
that allow different software systems to communicate with each other.


API Design Best Practices
-------------------------

Resource-Based Endpoints
~~~~~~~~~~~~~~~~~~~~~~~~

Prefer resources over action-oriented naming.

Bad:

.. code-block:: http
     :linenos:

     GET /getUsers
     POST /createUser
     GET /getUser/{id}
     PUT /updateUser/{id}
     DELETE /deleteUser/{id}

Good:

.. code-block:: http
     :linenos:

     GET /users
     POST /users
     GET /users/{id}
     PUT /users/{id}
     DELETE /users/{id}

Use Proper HTTP Methods
~~~~~~~~~~~~~~~~~~~~~~~

================ =====================================================
Method           Purpose
================ =====================================================
GET              Retrieve data
POST             Create a new resource
PUT              Replace or update an existing resource
PATCH            Partially update an existing resource
DELETE           Remove a resource
================ =====================================================

Use Correct Status Codes
~~~~~~~~~~~~~~~~~~~~~~~~

Do not always return ``200``. Choose a status code that matches the outcome.

========================= ================================================
Status Code               Meaning
========================= ================================================
200 OK                    Request was successful
201 Created               Resource was created successfully
204 No Content            Request was successful, no response body
400 Bad Request           Request is invalid or cannot be processed
401 Unauthorized          Authentication is required
403 Forbidden             Authenticated, but not allowed
404 Not Found             Requested resource does not exist
500 Internal Server Error Unexpected server-side failure
========================= ================================================

Consistent Naming and URL Structure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use predictable naming for endpoints, parameters, and payloads.

Good:

.. code-block:: http
     :linenos:

     /users
     /users/{id}
     /users/{id}/posts
     /users/{id}/comments

Bad:

.. code-block:: http
     :linenos:

     /getUserData
     /createNewUser
     /updateUserInfo
     /deleteUserAccount
     /fetchCommentsForPost

URL hierarchy should reflect resource relationships.

Versioning Strategy
~~~~~~~~~~~~~~~~~~~

Version APIs from the beginning.

.. list-table::
     :header-rows: 1
     :widths: 28 32 20 20

     * - Strategy
         - Example
         - Pros
         - Cons
     * - URI Versioning
         - ``/api/v1/products``
         - Simple and explicit
         - URL can become noisy over time
     * - Query Parameter Versioning
         - ``/api/products?version=1``
         - Easy to implement
         - Less common in public APIs
     * - Header Versioning
         - ``Accept: application/vnd.company.v1+json``
         - Clean URLs
         - Harder to test manually
     * - Content-Negotiation Versioning
         - ``Content-Type: application/vnd.company.v2+json``
         - Flexible for enterprise systems
         - More complex to implement

Common example:

.. code-block:: http
     :linenos:

     /api/v1/products
     /api/v2/products

Pagination
~~~~~~~~~~

Avoid returning very large result sets in one response.

Offset-based pagination:

.. code-block:: http
     :linenos:

     GET /products?page=1&limit=20

Cursor-based pagination (preferred for large datasets):

.. code-block:: http
     :linenos:

     GET /products?cursor=abc123&limit=20

Standard Response Format
~~~~~~~~~~~~~~~~~~~~~~~~

Keep response structure consistent across success and error cases.

Success example:

.. code-block:: json
     :linenos:

     {
         "status": "success",
         "data": {
             "id": 1,
             "name": "Product Name",
             "price": 19.99
         },
         "message": null
     }

Error example:

.. code-block:: json
     :linenos:

     {
         "status": "error",
         "data": null,
         "message": "Product not found"
     }

Authentication and Security
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Minimum baseline:

- Use HTTPS to protect data in transit.
- Use JWT for stateless authentication where appropriate.
- Use OAuth 2.0 for third-party integrations.
- Apply rate limiting to prevent abuse.
- Validate and sanitize input to reduce injection and parsing risks.

