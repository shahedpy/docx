API Testing Interview Practice
==============================

These questions focus on test design and failure analysis. For API
fundamentals, REST constraints, and HTTP method semantics, use
:doc:`../../backend/api_interview_questions`.

How would you test a create endpoint?
-------------------------------------

Start from the published contract. Check a valid request, required and
optional fields, types and boundaries, duplicate behavior, authentication
and permissions, response status and schema, and the persisted result. Then
verify rejected requests do not create partial data and that test data can
be cleaned up.

Does a 2xx response prove that an API works?
--------------------------------------------

No. A 2xx status reports an HTTP outcome, but the test should also verify the
documented response shape and values, headers, and resulting state. For an
asynchronous operation, acceptance does not prove the work completed.

How do you test a paginated endpoint?
-------------------------------------

Use enough stable data to span multiple pages. Check page size, ordering,
filters, continuation links or cursors, and the final page. Detect repeated
or missing records, and test invalid limits and empty results.

What should happen after a POST times out?
------------------------------------------

First determine whether the server might have completed the operation even
though the client did not receive the response. Do not blindly repeat a
non-idempotent write. Test the API's documented idempotency or status-check
mechanism and verify that a retry cannot create a duplicate effect.

How do you test authorization?
------------------------------

Use identities with different roles, scopes, ownership, and tenant
membership. Attempt both allowed and denied reads and writes, including
requests with another user's object identifier. Verify that denial does not
disclose protected data or change state.

How do you investigate an unexpected 5xx response?
--------------------------------------------------

Capture the operation, sanitized request details, response status and body,
request or trace ID, timestamp, and environment. Reproduce with controlled
data, compare dependency and service signals, and check whether the failure
leaked internal details. Keep the report free of credentials and personal
data.

Practical Scenario: User API
----------------------------

Given a contract for ``POST /v1/users`` and
``GET /v1/users/{id}``, outline cases for:

* A valid create and a subsequent read of the created user.
* Missing required fields, invalid formats, and boundary values.
* Duplicate email behavior.
* Missing credentials, insufficient permission, and cross-user access.
* A server or database failure during creation.
* Repeating a request after a client timeout.

For each case, state the request, expected status and body, expected state
change, and cleanup step. A complete answer distinguishes what the client
observes from what the server persisted.

Practical Scenario: Rate-Limited Search
---------------------------------------

For a search endpoint with a documented quota, test normal requests, the
quota boundary, an excess request, reset behavior, and recovery after the
limit. Check response headers and ensure that parallel clients do not cause
one identity to consume another identity's quota unless the contract defines
a shared limit.

Related Topics
--------------

- :doc:`test_design_and_validation` — choose cases and define response and
  state assertions.
- :doc:`security_and_performance` — access boundaries and load evidence.
- :doc:`../../backend/api_interview_questions` — API and HTTP interview
  fundamentals.
