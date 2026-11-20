Advanced API Scenarios
======================

These scenarios extend the basic operation and response checks with behavior
that crosses versions, requests, dependencies, or time. Use the service
contract to set expected results, then verify both the response and the
resulting state.

Versioning and Backward Compatibility
-------------------------------------

For every supported API version, keep a small set of representative
regression cases. Verify that:

* Existing clients continue to receive the fields and semantics they rely on.
* New optional fields do not break older clients that ignore them.
* A new version implements its documented changes without silently changing
  the old version.
* Deprecation and removal dates, headers, or migration instructions match the
  published policy.

The API's versioning strategy belongs with
:doc:`../../backend/rest_api_design_patterns`; this page focuses on testing
compatibility behavior.

Pagination and Collection Boundaries
------------------------------------

Use a dataset large enough to cross more than one page. Verify:

* Page size or limit is honored, including minimum, maximum, and invalid
  values.
* The next-page link or cursor reaches the next slice and eventually ends.
* Records are not skipped or duplicated when the collection is stable.
* Filters and sort order remain consistent across page requests.
* Empty results, a cursor for a deleted item, and changed data follow the
  documented behavior.

Pagination styles and API design tradeoffs are covered in
:doc:`../../backend/rest_api_design_patterns`.

Rate Limits and Throttling
--------------------------

Test below, at, and above the documented quota with an identified test
client. Check that accepted requests work, excess requests are rejected or
delayed as documented, and any rate-limit or retry headers are coherent.
Verify the reset interval and that a client can resume after the limit window.
Do not generate uncontrolled traffic against a shared or production service.

See :doc:`../../system_analysis_and_design/rate_limiting` for algorithm and
architecture details.

Caching and Conditional Requests
--------------------------------

Where the API supports caching, verify that cache directives match the
sensitivity and freshness requirements. For conditional requests, check that
a matching validator can return the documented not-modified response and
that a changed resource returns a fresh representation. Confirm that private
or user-specific data is not served across identities.

For HTTP cache semantics and API cache headers, see
:doc:`../../networking/http` and
:doc:`../../backend/rest_api_design_patterns`.

Asynchronous Operations
-----------------------

An asynchronous operation may accept work before the result is ready. A
typical contract returns an acceptance response and a job or status URL; the
client later checks that URL or receives a completion event.

Test the lifecycle:

1. Submit valid work and confirm the response identifies the accepted job.
2. Check the job's pending, running, completed, and failed states as
   applicable.
3. Verify the final result and ensure it is available only to an authorized
   caller.
4. Exercise timeout, cancellation, duplicate submission, and retry behavior
   according to the contract.

Do not assume that a successful acceptance response means the background
operation completed successfully.

Webhook Delivery
----------------

Use a test receiver and synthetic events. Verify signature or secret
validation, payload shape, delivery retries, duplicate delivery handling,
and the documented response when the receiver is unavailable. If ordering is
promised, test ordering; if it is not promised, make the consumer resilient
to out-of-order events.

Webhooks are introduced in :doc:`../../backend/api`; delivery setup and
replay depend on the provider and should use an isolated endpoint.

Data-Driven Scenarios and Error Responses
-----------------------------------------

Run parameterized cases for equivalent valid, invalid, boundary, and
permission inputs when this improves coverage. Keep test rows independent,
record the input that failed, and avoid placing secrets or sensitive data in
reports.

For errors, verify that the status and machine-readable fields match the
contract, messages are useful to callers, and internal traces or credentials
are not exposed. Check that a rejected write did not partially change state.

Related Topics
--------------

- :doc:`test_design_and_validation` — operation-level cases and assertions.
- :doc:`security_and_performance` — access checks and workload evidence.
- :doc:`../../networking/http` — HTTP headers, caching, and status codes.
