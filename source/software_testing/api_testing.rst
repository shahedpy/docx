.. _api-testing:

API Testing
===========

API testing checks an application's interface by sending requests and
comparing the responses and resulting state with the documented contract. It
can be performed manually while exploring an endpoint or automated as a
repeatable integration or contract check.

For HTTP message structure and status-code definitions, see
:doc:`../networking/http`. For API resource and method design, see
:doc:`../backend/rest_api_design_patterns`. This page focuses on designing
and running tests against those contracts.

Request Structure
-----------------

An HTTP API request is made up of a method, URL, headers and, when the
operation requires input, a body. The URL may also contain path and query
parameters.

.. list-table:: Parts of an API request
   :header-rows: 1
   :widths: 22 38 40

   * - Part
     - Example
     - Check
   * - Method and endpoint
     - ``GET /v1/users/123``
     - The operation and resource match the API contract.
   * - Path and query parameters
     - ``/v1/users/123?include=profile``
     - Required identifiers, filters and pagination values are accepted and
       validated.
   * - Headers
     - ``Accept: application/json``
     - Authentication, content negotiation and other required metadata use
       the documented names and formats.
   * - Request body
     - JSON containing fields for a new user
     - Required fields, types, ranges and nesting are handled as documented.

Example request using ``curl``:

.. code-block:: bash

   API_BASE_URL=https://api.example.test

   curl --include \
     --request POST \
     "$API_BASE_URL/v1/users" \
     --header "Accept: application/json" \
     --header "Content-Type: application/json" \
     --data '{"name":"Asha","email":"asha@example.test"}'

The reserved ``.test`` domain keeps the example separate from a real service.
Replace it with the base URL for an isolated test environment. Supply any
required credential through the API's documented mechanism; never put a real
token in a checked-in command or test report.

Choose Cases by Operation
-------------------------

Use the method semantics in :doc:`../backend/rest_api_design_patterns` to
select assertions for each operation. Check both the response and the state
the operation is supposed to change.

.. list-table:: Operation-specific test focus
   :header-rows: 1
   :widths: 19 39 42

   * - Operation
     - Useful cases
     - Evidence to check
   * - ``GET`` — read
     - Existing ID, unknown ID, filters and pagination boundaries
     - Returned fields and values match the selected records; the request
       does not change resource state.
   * - ``POST`` — create
     - Valid input, missing required field, invalid type and duplicate data
     - The response identifies the created resource as documented; exactly one
       record is created for one successful request.
   * - ``PUT`` / ``PATCH`` — replace or update
     - Valid change, boundary values, omitted fields and invalid transitions
     - Requested fields change as specified; unrelated fields remain correct.
   * - ``DELETE`` — remove
     - Existing ID, unknown ID and repeated request
     - The response follows the contract and subsequent reads show the
       expected state.

Include cases for unauthenticated requests, authenticated users without the
required permission, malformed input, boundary values, and unavailable or
conflicting resources where those conditions apply. Use a disposable test
environment and synthetic data for operations that create, update or delete
records.

Check the Response
------------------

Compare each response with the contract instead of treating any successful
HTTP response as sufficient.

.. list-table:: Common API response assertions
   :header-rows: 1
   :widths: 30 70

   * - Check
     - Example expectation
   * - Status code
     - A successful read may return ``200``; a create commonly returns
       ``201``; an accepted asynchronous operation may return ``202``; and an
       operation with no response representation may return ``204``. The
       documented contract determines the expected code.
   * - Invalid input
     - The API rejects malformed or semantically invalid input with its
       documented client-error response (often ``400`` or ``422``).
   * - Authentication and access
     - Missing or invalid credentials are rejected (commonly ``401``); a
       caller who is authenticated but lacks permission is denied (commonly
       ``403``).
   * - Resource and state errors
     - Unknown resources and conflicting state produce the documented
       responses (commonly ``404`` and ``409``).
   * - Headers
     - ``Content-Type`` matches the returned representation; required
       caching, request-ID or rate-limit headers follow the contract.
   * - Body
     - The representation has the expected shape, field types, values and
       error details. Do not attempt to parse a body when the response is
       defined to have none, such as ``204``.
   * - Resulting state
     - Successful writes change state as intended; rejected requests do not
       partially apply changes.
   * - Response time
     - The measured latency meets the service target for the specified test
       load; record the percentile and conditions used.
   * - Server errors
     - Unexpected failures produce a controlled ``5xx`` response without
       exposing stack traces, secrets or internal implementation details.

Status-code meanings are summarized in :doc:`../networking/http`. APIs may
choose different codes for validation failures, so assert the published
contract rather than assuming every API uses the same convention.

Example Test Cases
------------------

The following cases assume an API contract for ``/v1/users``. Adapt the
expected values and codes to the service being tested.

.. list-table:: User API test cases
   :header-rows: 1
   :widths: 15 34 51

   * - Case
     - Request
     - Expected result
   * - Read an existing user
     - ``GET /v1/users/123``
     - The documented success code is returned and the response contains the
       expected ID and user fields.
   * - Create a user
     - ``POST /v1/users`` with valid JSON
     - The documented create response is returned and one user with the
       submitted values exists.
   * - Reject an invalid user
     - ``POST /v1/users`` with a missing or invalid field
     - The documented validation error is returned and no user is created.
   * - Deny an unauthorized request
     - Request a protected resource without valid authentication
     - The documented authentication error is returned and protected data is
       not disclosed.
   * - Delete a user
     - ``DELETE /v1/users/123``
     - The documented delete response is returned and a subsequent read
       confirms the expected state.

API Testing Workflow
--------------------

1. Read the API documentation and record the method, endpoint, parameters,
   authentication requirements, request schema and expected responses.
2. Select an isolated test environment and prepare known test data. Record how
   to reset or remove data created by the test.
3. Write positive, negative and boundary cases. Include permission checks and
   state changes for write operations.
4. Send the request and capture the status, relevant headers, body and
   correlation or request ID. Redact credentials and personal data from
   reports.
5. Compare the response and resulting state with the expected contract. A
   status code alone does not prove that the returned data is correct.
6. Clean up test data and make recurring regression checks repeatable.

For automated checks, use explicit assertions and keep each test's data
independent. Set a timeout for requests. Retry only transient failures when
the operation is safe to repeat or protected by an idempotency mechanism; do
not retry validation or authentication failures without changing the request.
For automation planning and Python or Django test commands, see
:doc:`test_automation`.

Related Topics
--------------

- :doc:`integration_testing` — test interactions and interface contracts.
- :doc:`../networking/http` — HTTP methods, message structure and status codes.
- :doc:`../backend/api` — API fundamentals, tools and documentation formats.
- :doc:`../backend/rest_api_design_patterns` — API resource and method design.
