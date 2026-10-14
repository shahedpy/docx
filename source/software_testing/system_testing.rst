.. _system-testing:

System Testing
===============

System testing evaluates a complete, integrated system against its functional
and quality requirements. It checks behavior across components and external
dependencies in an environment that represents intended use. A passing unit or
integration suite does not establish that the complete product is ready.
Use the :doc:`Software Requirements Specification
<../system_analysis_and_design/software_requirements_specification>` as a
source for testable obligations and traceability.

Plan System Tests
-----------------

Start with user workflows, system requirements, operational constraints and
known risks. For each test, record the expected result and the evidence that
will demonstrate it.

1. Define the system boundary, supported configurations and test objectives.
2. Select high-risk workflows and quality attributes to evaluate.
3. Prepare representative data, dependencies and environment settings.
4. Define entry conditions, exit conditions and measurements before execution.
5. Run tests, record observations and link failures to reproducible evidence.
6. Summarize coverage, unresolved risks and limitations of the test environment.

The environment should resemble production where practical, especially for
network behavior, storage, identity, configuration and workload. Record any
differences that could affect the results.

System Test Types
-----------------

Choose test types from the product's requirements and risks. A test type is a
purpose, not a separate phase that every project must run in full.

.. list-table:: Common system test types
   :header-rows: 1
   :widths: 22 38 35

   * - Test type
     - Question
     - Example evidence
   * - Functional and end-to-end
     - Does a complete user workflow produce the required outcome?
     - Observed result for a submitted order, payment and confirmation
   * - Performance
     - Does the system meet response-time and resource targets?
     - Latency percentiles, throughput and resource use under a stated load
   * - Load
     - Does expected or peak workload remain within its limits?
     - Error rate and response times at the planned concurrent-user count
   * - Stress
     - How does the system behave beyond normal capacity?
     - Degradation, rejected work and recovery after overload
   * - Endurance
     - Does behavior remain acceptable during sustained operation?
     - Resource trends, error rate and data integrity during a long run
   * - Scalability
     - Does capacity improve as resources or instances are added?
     - Throughput and latency across documented configurations
   * - Recovery and reliability
     - Does the system continue or recover correctly after failures?
     - Recovery time, lost work and consistency after a dependency outage
   * - Compatibility
     - Does the product work across supported platforms and integrations?
     - Results for the documented browser, device, operating system or API set
   * - Regulatory or standards-based
     - Does the product satisfy applicable controls and obligations?
     - Traceable results for each applicable requirement

Performance, stress and endurance tests need a defined workload and
environment. A result without those conditions cannot be compared reliably
with another run.

.. _reliability-testing:

Reliability Testing and Metrics
-------------------------------

Reliability testing observes whether a system continues to provide correct
service over time and how it behaves when faults occur. Include normal
operation, realistic workloads, dependency failures and recovery behavior.
Record the operating conditions because reliability depends on the usage
profile and environment.

For a constant failure rate ``λ``, an exponential model estimates the
probability of operating without failure for time ``t`` as:

.. math::

   R(t) = e^{-\lambda t}

This model assumes a constant failure rate; it may not fit systems whose risk
changes with age, workload or operating conditions.

For a repairable system, teams often estimate these operational measures from
observed data:

.. math::

   \text{MTBF} = \frac{\text{total operating time}}{\text{number of failures}}

.. math::

   \text{MTTR} = \frac{\text{total repair time}}{\text{number of repairs}}

When downtime is dominated by repair, a simple steady-state availability
estimate is:

.. math::

   A = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}

Treat these as summaries of observed behavior, not guarantees about future
operation. State the observation period, failure definition and exclusions
alongside any reported value.

Report Results
--------------

A useful system test report lets another person understand what was checked,
under which conditions, and what remains uncertain. Include:

- Build, configuration, environment and test data identifiers.
- Requirements and risks covered, including tests that were skipped.
- Workload, duration and relevant measurements.
- Failures, defects, severity and reproducible steps.
- Recovery behavior and data integrity after injected failures.
- Unresolved risks, environment differences and recommended follow-up.

Do not treat a test pass as proof that no defects exist. Testing provides
evidence for a decision within the scope and conditions that were exercised.

Related Topics
--------------

- :doc:`integration_testing` — testing interactions before evaluating the
  complete system.
- :doc:`release_testing` — using system-level evidence to assess a release
  candidate.
- :doc:`software_quality` — quality attributes and the meaning of reliability.
- :doc:`test_management` — planning, monitoring and reporting test work.
