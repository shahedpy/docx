
REST API Design Patterns Worth Knowing
======================================

Visual Summary
--------------

.. figure:: assets/rest-api-design-patterns-worth-knowing-topic-map.svg
   :alt: A Predictable REST Contract showing Resource URL, HTTP method, Request controls, Result, Status code
   :align: center
   :width: 100%
   :class: topic-infographic

   A client should be able to predict endpoint behavior from the contract alone.

Good API design is about making things predictable, scalable, secure, and easy for developers to use.

1. Use Nouns, Not Verbs
-----------------------

Your endpoint paths should describe resources, not actions. HTTP methods already define the action.

**Bad:**

.. code-block:: text

   /getUsers
   /createPost

**Good:**

.. code-block:: text

   /users
   /posts

Best Practices:

* Use plural nouns consistently (``/users`` instead of ``/user`` for collections).
* Nest resources logically (``/users/{id}/posts``).
* Let HTTP methods act as the verbs.

2. Version Your API from Day One
--------------------------------

Start versioning immediately to avoid breaking existing clients later.

Example:

.. code-block:: text

   /v1/users

Best Practices:

* Use URL-based versioning when possible.
* Never modify a published endpoint in a breaking way.
* Introduce a new version instead.
* Deprecate older versions before removing them.

3. Use HTTP Methods Correctly
-----------------------------

Each HTTP method has a specific purpose.

+---------+----------------------------------+
| Method  | Purpose                          |
+=========+==================================+
| GET     | Retrieve data                    |
+---------+----------------------------------+
| POST    | Create a new resource            |
+---------+----------------------------------+
| PUT     | Replace an entire resource       |
+---------+----------------------------------+
| PATCH   | Update specific fields           |
+---------+----------------------------------+
| DELETE  | Remove a resource                |
+---------+----------------------------------+

Guidelines:

* GET must never modify server state.
* POST should return ``201 Created`` when successful.
* PATCH updates partial fields.
* PUT replaces the full resource.

4. Consistent Error Responses
-----------------------------

Every error response should follow the same structure.

Example:

.. code-block:: json

   {
     "status": "error",
     "code": "USER_NOT_FOUND",
     "message": "User not found",
     "requestId": "abc123"
   }

Best Practices:

* Always include status, message, and error code.
* Include a request ID for debugging.
* Never return ``200 OK`` when an operation failed.

5. Paginate Every List Endpoint
-------------------------------

Returning unlimited records does not scale.

Recommended Response:

.. code-block:: json

   {
     "data": [
       {
         "id": 1,
         "name": "Example"
       }
     ],
     "totalCount": 500,
     "nextCursor": "xyz",
     "hasMore": true
   }

Best Practices:

* Prefer cursor-based pagination for large datasets.
* Return pagination metadata.
* Enforce maximum page sizes.
* Default page size should typically be between 20 and 50 items.

6. Design for Idempotency
-------------------------

An idempotent request produces the same result whether executed once or multiple times.

Naturally Idempotent Methods:

* GET
* PUT
* DELETE

Non-Idempotent Methods:

* POST
* PATCH

Best Practices:

* Use idempotency keys for payments and order creation.
* Store results for a limited duration.
* Return cached responses for duplicate retries.

For the detailed payment flow, storage fields, and concurrency safeguards, see
:ref:`backend-idempotency`.

7. Rate Limiting Is Not Optional
--------------------------------

Protect public APIs from abuse and excessive traffic.

Best Practices:

* Return ``429 Too Many Requests`` when limits are exceeded.
* Include ``Retry-After`` headers.
* Expose rate limit information through headers.
* Apply limits per endpoint according to computational cost.
* Implement rate limiting at the gateway level when possible.

8. Use Status Codes Properly
----------------------------

HTTP status codes are a shared language between APIs and consumers.

Common Status Codes:

+------+------------------------------------------+
| Code | Meaning                                  |
+======+==========================================+
| 200  | Successful request                       |
+------+------------------------------------------+
| 201  | Resource created                         |
+------+------------------------------------------+
| 204  | No content returned                      |
+------+------------------------------------------+
| 401  | Authentication required                  |
+------+------------------------------------------+
| 403  | Access forbidden                         |
+------+------------------------------------------+
| 422  | Validation error                         |
+------+------------------------------------------+
| 429  | Too many requests                        |
+------+------------------------------------------+

Guidelines:

* Use ``201 Created`` after successful resource creation.
* Use ``204 No Content`` after successful deletion when no body is returned.
* Use ``401`` for missing or invalid authentication.
* Use ``403`` when authentication succeeds but access is denied.
* Use ``422`` for validation failures.

9. Authentication vs Authorization
----------------------------------

Authentication answers:

   Who are you?

Authorization answers:

   What are you allowed to do?

Best Practices:

* Protect endpoints with JWTs, session tokens, or equivalent mechanisms.
* Use role-based access control (RBAC).
* Always verify authorization after authentication.
* Prevent users from accessing resources they do not own.

10. Validate All Input at the API Boundary
-------------------------------------------

Never trust values received from a client. Validate input before applying
business logic or writing to a database.

Validate at least:

* Required fields.
* Data types and allowed values.
* Email, URL, phone-number, and other format constraints.
* Minimum and maximum lengths or numeric ranges.
* Business rules, such as whether a requested transition is allowed.

Return a structured client error that identifies the invalid fields without
revealing internal implementation details.

.. code-block:: json

   {
     "status": "error",
     "code": "VALIDATION_ERROR",
     "message": "The request contains invalid fields.",
     "fields": {
       "email": "Enter a valid email address.",
       "age": "Age must be greater than 0."
     }
   }

11. Secure the API
------------------

Protect data in transit and limit access to sensitive operations.

* Use HTTPS for every environment that handles real data.
* Choose an authentication scheme appropriate to the client, such as API
  keys, bearer tokens, OAuth 2.0, or OpenID Connect.
* Apply authorization checks after authentication, including object-level
  access checks.
* Rate-limit public and high-cost endpoints.
* Avoid returning secrets or unnecessary internal fields in responses.

12. Wrap Responses in an Envelope
---------------------------------

Use a consistent outer response structure across the API.

Example:

.. code-block:: json

   {
     "success": true,
     "data": {
       "id": 1
     },
     "metadata": {
       "requestId": "abc123"
     }
   }

Benefits:

* Predictable responses.
* Easier frontend integration.
* Cleaner pagination and metadata handling.
* Reduced debugging effort.

13. Provide Clear API Documentation
-----------------------------------

Document each endpoint so consumers can understand and test the API without
reading its implementation. Include:

* The endpoint and supported HTTP methods.
* Authentication requirements.
* Parameters, request-body fields, and validation rules.
* Successful and failed response examples.
* Status codes and pagination or rate-limit behavior.

OpenAPI/Swagger specifications can generate interactive documentation,
client libraries, and contract tests from the same API description.

Summary
-------

Follow these principles to build APIs that are:

* Consistent
* Predictable
* Scalable
* Secure
* Well documented
* Easy to maintain

Well-designed APIs reduce integration friction and provide a better developer experience for everyone.
