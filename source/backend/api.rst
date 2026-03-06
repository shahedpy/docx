API
---

What is API?
API stands for Application Programming Interface. It is a set of rules and protocols that allows one piece of software to interact with another. APIs define the methods and data formats that applications can use to communicate with each other. This enables different systems to exchange information and functionality seamlessly.



Best Practices for API Design

Resource based design (not action based)

bad
.. code-block:: http
    :linenos:
    
    GET /getUsers
    POST /createUser
    GET /getUser/{id}
    PUT /updateUser/{id}
    DELETE /deleteUser/{id}

good
.. code-block:: http
    :linenos:
    
    GET /users
    POST /users
    GET /users/{id}
    PUT /users/{id}
    DELETE /users/{id}

Proper http methods

============ ==============
Method       Meaning       
============ ==============
GET          Retrieve data
POST         Create new resource
PUT          Update existing resource
PATCH        Partially update existing resource
DELETE       Remove resource
============ ==============

if you post for everything -> you are wrong

Correct Status Codes

Don't return 200 for everything, use the correct status codes to indicate the result of the request.

Status Code    Meaning
-----------    -------------
200 OK         The request was successful.
201 Created    A new resource was successfully created.
204 No Content The request was successful but there is no content to return.
400 Bad Request The request was invalid or cannot be processed.
401 Unauthorized The client must authenticate itself to get the requested response.
403 Forbidden    The client does not have access rights to the content.
404 Not Found   The server can not find the requested resource.
500 Internal Server Error The server has encountered a situation it doesn't know how to handle.

Use consistent naming conventions
Use consistent naming conventions for your API endpoints, parameters, and data formats. This makes it easier for developers to understand and use your API.

Consistent url structure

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

Hierarchy should reflect resource relationships

Versioning Strategy


.. list-table::
   :header-rows: 1
   :widths: 25 35 20 20

   * - Versioning Strategy
     - Example URL
     - Pros
     - Cons
   * - URI Versioning
     - ``/api/v1/products``
     - ✅ Simple, easy to manage
     - ❌ Bloats the URL, not RESTful
   * - Query Parameter Versioning
     - ``/api/products?version=1``
     - ✅ Easy to implement
     - ❌ Not widely adopted
   * - Header Versioning
     - ``Accept: application/vnd.company.v1+json``
     - ✅ Clean URLs, more RESTful
     - ❌ Harder to test in browsers
   * - Content-Negotiation Versioning
     - ``Content-Type: application/vnd.company.v2+json``
     - ✅ Good for enterprise APIs
     - ❌ Complex for small projects


You must version APIs.

Options:
URL Versioning: (Simple and clear)

.. code-block:: http
    :linenos:
    
    /api/v1/products
    /api/v2/products

Pagination

Never return 10,000 records.

Use:

.. code-block:: http
    :linenos:
    
    GET /products?page=1&limit=20

or cursor-based pagination (more efficient for large datasets):

.. code-block:: http
    :linenos:
    
    GET /products?cursor=abc123&limit=20

Without pagination -> your API won't scale and will lead to performance issues.

Standardize Response Format

Be consistent.

Example:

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

Error Example:

.. code-block:: json
    :linenos:
    
    {
        "status": "error",
        "data": null,
        "message": "Product not found"
    }

Authentication and Security

Minimum:
- Use HTTPS to encrypt data in transit.
- JWT (JSON Web Tokens) for stateless authentication.
- OAuth 2.0 for third-party integrations.
- Implement rate limiting to prevent abuse.
- Validate and sanitize all inputs to prevent SQL injection and other attacks.

