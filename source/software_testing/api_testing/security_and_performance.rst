Security and Performance
========================

API security and performance checks need explicit test identities, test data,
workload limits, and expected outcomes. Use an isolated environment with
permission to exercise it, especially for tests that create load or probe
access controls.

Authentication and Authorization Checks
----------------------------------------

Authentication proves which identity made a request. Authorization decides
whether that identity may perform the requested operation on the selected
resource. Test both decisions, including object and tenant boundaries.

.. list-table:: Access-control test cases
   :header-rows: 1
   :widths: 32 32 36

   * - Case
     - Example request condition
     - Expected evidence
   * - Missing credential
     - Call a protected operation without a token or API key.
     - Contract-defined authentication response; protected data is absent.
   * - Invalid or expired credential
     - Use a malformed token, expired token, or revoked key.
     - Access is denied and no protected state changes.
   * - Authenticated but disallowed
     - Use a valid identity without the required role or scope.
     - The caller cannot perform the operation or learn protected values.
   * - Wrong resource owner
     - Use one user's credential to read or update another user's object.
     - The object-level policy is enforced consistently across endpoints.
   * - Cross-tenant access
     - Use a valid tenant identity with another tenant's identifier.
     - No cross-tenant data is returned or changed.
   * - Credential exposure
     - Trigger a validation error or server error.
     - Logs and responses do not reveal tokens, secrets, or sensitive fields.

The exact status code and error body come from the API contract. See
:doc:`../../authentication/index` for authentication and token concepts and
:doc:`../../backend/web_security_threats` for common API security risks,
including broken access control and injection.

Security Test Areas
-------------------

For each relevant endpoint, consider:

* **Input handling:** Reject malformed, out-of-range, unexpected, or
  over-sized values according to the contract; verify errors do not expose
  implementation details.
* **Access control:** Check role, ownership, tenant, and scope boundaries for
  reads, writes, exports, and administrative operations.
* **Transport:** Verify production API traffic uses HTTPS and certificates
  are valid. See :doc:`../../networking/http`.
* **Sensitive data:** Confirm secrets and personal data are not returned,
  logged, or included in error messages without a documented reason.
* **Abuse controls:** Check rate limits and request-size limits at documented
  thresholds; see :doc:`advanced_scenarios` and
  :doc:`../../system_analysis_and_design/rate_limiting`.

Performance Test Plan
---------------------

Set the service target, workload, environment, and duration before a run.
Record request mix, data volume, concurrency or arrival rate, ramp-up, and
the version under test so results can be compared fairly.

.. list-table:: API performance measurements
   :header-rows: 1
   :widths: 23 43 34

   * - Measure
     - What it tells you
     - Record
   * - Latency
     - Time for an API operation to complete.
     - p50, p95, and p99 with the workload and timeout.
   * - Throughput
     - Successfully completed requests or transactions per unit time.
     - Successful requests per second and the request mix.
   * - Error rate
     - Portion of attempted requests that fail.
     - Status classes, timeouts, and assertion failures.
   * - Saturation
     - How close a constrained resource is to capacity.
     - CPU, memory, database pools, queues, and dependency limits where
       available.

Use different test shapes for different questions:

* **Baseline/load:** Does expected traffic meet the service objective?
* **Stress:** How does the API fail and recover beyond expected capacity?
* **Spike:** What happens when traffic rises or falls abruptly?
* **Soak:** Does behavior degrade during sustained traffic?

An average latency alone can hide slow requests or failures. Report
percentiles alongside throughput and error rate, and correlate client results
with server-side measurements. For workload modeling and broader system
performance guidance, see :doc:`../system_testing`.

Related Topics
--------------

- :doc:`../../authentication/index` — authentication and token behavior.
- :doc:`../../backend/web_security_threats` — web and API security controls.
- :doc:`../../system_analysis_and_design/rate_limiting` — rate-limiting
  algorithms and response behavior.
