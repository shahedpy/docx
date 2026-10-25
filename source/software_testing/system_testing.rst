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
Read :doc:`integration_testing` first for component interactions and
:ref:`test-environment` for environment baselines.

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
   :class: wrapped-table
   :header-rows: 1
   :widths: 22 38 35

   * - Test type
     - Question
     - Example evidence
   * - Basic or smoke
     - Is the build ready for deeper testing?
     - Installation, startup, configuration and one critical transaction pass
   * - Functional and end-to-end
     - Does a complete user workflow produce the required outcome?
     - Observed result for a submitted order, payment and confirmation
   * - Performance
     - Does the system meet response-time and resource targets?
     - Latency percentiles, throughput and resource use under a stated load
   * - Robustness
     - Are abnormal inputs and dependency failures handled safely?
     - Controlled error, preserved data and safe retry after a timeout
   * - Interoperability
     - Can connected systems exchange and correctly interpret data?
     - Agreed date formats, units and error semantics across versions
   * - Load
     - Does expected or peak workload remain within its limits?
     - Error rate and response times at the planned concurrent-user count
   * - Stress
     - How does the system behave beyond normal capacity?
     - Degradation, rejected work and recovery after overload
   * - Endurance, stability or soak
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
   * - Regression
     - Did a change damage previously working behavior?
     - Results for affected dependencies and critical existing workflows
   * - Documentation
     - Can readers complete tasks using the delivered instructions?
     - Executed installation steps, runbooks and API examples

Performance, stress and endurance tests need a defined workload and
environment. A result without those conditions cannot be compared reliably
with another run.

.. list-table:: Risk-to-test selection matrix
   :class: wrapped-table
   :header-rows: 1
   :widths: 30 25 45

   * - Risk
     - Primary test
     - Expected evidence
   * - Peak-hour user demand
     - Load testing
     - Target compliance (latency and error limits)
   * - Unknown overload behavior
     - Stress testing
     - Breaking point, failure mode and recovery
   * - Memory rises overnight
     - Stability (soak) testing
     - Long-run resource trend and leak detection
   * - Frequent service failure
     - Reliability testing
     - Failure measures (MTBF, MTTR, availability)
   * - Patch affects existing features
     - Regression testing
     - Baseline comparison against known behavior
   * - Incorrect operator procedures
     - Documentation testing
     - Usability and execution defect identification
   * - Mandatory legal or compliance control
     - Regulatory testing
     - Auditable evidence and requirement traceability

.. _performance-workload-model:

Performance Workload and Evidence
---------------------------------

Define the workload before measuring performance: concurrent users or
request arrival rate, transaction mix, think time between actions, data
volume, ramp-up and duration. For example, use 70% searches, 20% updates
and 10% reports, ramping to the target demand over 15 minutes. Active user
count alone does not specify requests per second.

.. list-table:: Performance measurements
   :class: wrapped-table
   :header-rows: 1
   :widths: 28 72

   * - Measure
     - Interpretation
   * - Response time
     - Elapsed time from request to completed response; report percentiles
       such as p95, not just the average.
   * - Throughput
     - Completed transactions per unit time; distinguish successful
       throughput from all completed requests.
   * - Error rate
     - Failed requests divided by attempted requests, multiplied by 100%.
   * - Concurrency
     - Users or tasks active at the same time.
   * - Utilization
     - Resource use or busy time relative to capacity; record CPU, memory,
       network, database pools and queues as relevant.

Use load tests for expected demand, stress tests to explore overload and
recovery, and stability tests for sustained operation. In a stress report,
identify the knee where latency rises sharply, the workload where agreed
limits first fail, the failure mode and recovery after removing stress.
During a soak test, compare early and late behavior and track memory,
handles, pools, queues and log growth.

.. list-table:: Performance and scalability compared
   :class: wrapped-table
   :header-rows: 1
   :widths: 25 38 37

   * - Question
     - Performance testing
     - Scalability testing
   * - Focus
     - One defined workload
     - Growth across several scales
   * - Main evidence
     - Latency, throughput and error rate
     - Capacity curve and scaling efficiency
   * - Tester decision
     - Does the system meet stated targets?
     - Where does growth become inefficient or saturate?

A **bottleneck** limits overall performance. Correlate latency and throughput
with resource and dependency measurements; slow responses alone do not prove
which component is responsible. For scalability, compare multiple workload,
data-size or resource configurations and record where adding capacity stops
producing useful gains. See :ref:`release-performance-evidence` for a worked
release decision using these measurements.

.. _regression-testing:

Regression Testing and Retesting
--------------------------------

**Retesting** (confirmation testing) reruns a failing case after a fix to
check that the original defect is resolved. **Regression testing** checks
whether the change damaged behavior that previously worked.

Review the change, map affected dependencies, select critical workflows and
known defect cases, then compare results with the expected behavior. A
patient-ID validation fix may require registration, search, billing and API
import checks. When the full suite cannot run, prioritize high-impact paths
and report excluded coverage. Regression applies at every relevant test
level, including unit and integration tests.

Documentation and Regulatory Evidence
-------------------------------------

For documentation testing, follow the installation guide in a clean supported
environment, ask a representative user to complete a documented task,
exercise an operator recovery runbook and run API examples against the
release build. Report missing prerequisites, obsolete menu names, incorrect
parameters and unclear steps as reproducible defects.

For applicable regulatory or standards obligations, preserve the chain from
the obligation to its product control, test case, result and auditable
evidence. Record build identity, environment, approvals and the disposition
of defects. A passing test supports the mapped obligation within its scope;
it does not by itself establish compliance with every applicable obligation.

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

   \hat{\lambda} = \frac{F}{T}

Here, ``F`` is the observed failure count and ``T`` is total operating time.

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

**Worked example:** A service operates for 800 hours, experiences five
failures and takes 10 hours in total to restore after those failures.
Observed failure rate is ``5 / 800 = 0.00625`` failures per hour, MTBF is
``800 / 5 = 160`` hours, and MTTR is ``10 / 5 = 2`` hours. Estimated
availability is ``160 / (160 + 2) × 100 = 98.77%``. Here operating time
excludes repair downtime. Five failures are a small sample, and a different
usage profile may produce different results.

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

.. admonition:: Worked example — digital wallet release evaluation

   A digital wallet must support 5,000 peak users. Performance tests show that
   response time slows sharply above 4,200 users, memory rises continuously
   during overnight soak runs, and a recent patch altered fee calculations.
   Support staff are following an outdated recovery guide, and financial
   regulations require tamper-evident transaction logs.

   ====================  ======================================================
   Test activity         Stimulus and expected evidence
   ====================  ======================================================
   Load & stress         5,000 users — find knee at 4,200 and report overload
                         failure mode and recovery behavior.
   Stability (soak)      Long-running representative workload — document memory
                         growth, handles and thread leak trends.
   Regression            Compare fee calculations across all account tiers
                         against previous baselines.
   Documentation         Execute current operator recovery guide in clean
                         environment and report outdated steps as defects.
   Regulatory            Validate that transaction logs are tamper-evident,
                         continuous and auditable.
   Decision              **Reject the candidate.** It fails required 5,000-user
                         capacity, leaks memory under sustained load, and has
                         unresolved compliance and operational risks.
   ====================  ======================================================

Related Topics
--------------

- :doc:`integration_testing` — testing interactions before evaluating the
  complete system.
- :doc:`release_testing` — using system-level evidence to assess a release
  candidate.
- :doc:`software_quality` — quality attributes and the meaning of reliability.
- :doc:`test_management` — planning, monitoring and reporting test work.
