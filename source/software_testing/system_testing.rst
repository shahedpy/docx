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

.. _system-test-plan-structure:

System Test Plan Structure
~~~~~~~~~~~~~~~~~~~~~~~~~~

A formal system test plan coordinates resources, technical scope, and decision
criteria:

.. list-table:: Core elements of a system test plan
   :class: wrapped-table
   :header-rows: 1
   :widths: 22 78

   * - Element
     - Content and purpose
   * - Scope
     - Explicitly defines in-scope features (e.g. meal rules, allergy exclusions,
       substitutions, order counts) and excluded areas.
   * - Test basis
     - Approved requirements specifications, user tasks, change requests and
       regulatory mandates.
   * - Approach
     - Risk-based prioritization, testing levels, workload models, automation
       strategy and regression coverage.
   * - Roles and responsibilities
     - Testers execute procedures; domain experts clarify business rules;
       the product owner/sponsor retains final acceptance sign-off authority.
   * - Entry criteria
     - Stable identified build, complete integration test results, verified
       environment baseline and prepared test data.
   * - Exit criteria
     - 100% of critical tests pass, agreed requirements coverage achieved,
       zero open blocking/critical defects, and residual risks meet agreed thresholds.
   * - Reporting
     - Test execution status, defect breakdown by severity, environment deviations
       and release recommendation.
   * - Contingencies
     - Fallback procedures if environment or dependencies fail (e.g., restoring
       a verified database snapshot).

.. _risk-based-prioritization:

Risk-Based Prioritization of Testing Areas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When testing time or resources are constrained, prioritize testing areas based
on the severity of failure impact:

.. list-table:: Risk-to-priority hierarchy
   :class: wrapped-table
   :header-rows: 1
   :widths: 15 25 60

   * - Priority
     - Area / Concern
     - Rationale and impact
   * - **Priority 1**
     - Life safety and health protection (e.g., allergy exclusions)
     - Highest risk: failures can cause severe physical harm, illness or legal liability.
   * - **Priority 2**
     - Governance and access control (e.g., substitution approval)
     - High risk: unauthorized bypasses compromise regulatory compliance and safety rules.
   * - **Priority 3**
     - Core operational accuracy (e.g., meal count calculations)
     - Medium risk: calculation errors disrupt operations, waste budget or leave users unserved.
   * - **Priority 4**
     - Cosmetic and UI styling (e.g., menu colors)
     - Lower risk: styling errors rarely disrupt functional execution, unless contrast impedes readability.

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
   * - Sanity
     - Does a focused change or fix behave as expected in the affected area?
     - Key paths around the changed component pass before broader testing
   * - Functional
     - Does behavior meet the stated functional requirements?
     - Correct outcomes for valid, invalid and boundary inputs
   * - End-to-end
     - Does a complete user workflow produce the required outcome?
     - Observed result for a submitted order, payment and confirmation
   * - Non-functional
     - Does the system meet its stated quality requirements?
     - Measured performance, usability, compatibility or reliability evidence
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

Functional testing evaluates behavior against functional requirements. See
the `ISTQB definition of functional testing
<https://glossary.istqb.org/en_US/term/functional-testing>`__. Non-functional
testing evaluates applicable quality requirements, such as performance,
usability, reliability or compatibility; see the `ISTQB definition of
non-functional testing
<https://glossary.istqb.org/en_US/term/non-functional-testing>`__. These are
test types that can be applied at different test levels. Define measurable
criteria for the property under test; performance details and workload
evidence are covered below.

A **smoke test** checks a broad, shallow set of essential behavior to gain
confidence that the build is ready for planned testing. A **sanity test** is
often used for a narrower check of an affected area after a change or fix.
Teams use *sanity testing* inconsistently, so define its scope and pass
criteria. Passing either check is a gate to further testing, not evidence
that the whole system has been verified.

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
       throughput from all completed requests:
       $$\text{Throughput} = \frac{\text{Successful Requests}}{\text{Duration in seconds}}$$
   * - Error rate
     - Failed requests divided by attempted requests, multiplied by 100%:
       $$\text{Error Rate} = \frac{\text{Failed Requests}}{\text{Attempted Requests}} \times 100\%$$
   * - Concurrency
     - Users or tasks active at the same time.
   * - Utilization
     - Resource use or busy time relative to capacity; record CPU, memory,
       network, database pools and queues as relevant.

Use load tests for expected demand, stress tests to explore overload and
recovery, and stability tests for sustained operation.

.. admonition:: Worked example — load, stress and stability test design

   A live sports-commentary streaming service supports 2,000 concurrent listeners.
   Normal use mix: 70% audio listening, 20% match-page refreshes, 10% comments.

   .. list-table:: Load, stress and stability test specifications
      :class: wrapped-table
      :header-rows: 1
      :widths: 18 27 25 30

      * - Test Type
        - Workload & Duration
        - Key Measurements
        - Expected Result
      * - **Load**
        - 2,000 concurrent users for 30 min (70/20/10 mix)
        - p95 latency, error rate, throughput
        - p95 < 2.0s; error rate < 1.0%; stable throughput.
      * - **Stress**
        - Ramp beyond capacity (3,000–4,000 users)
        - Error handling, breaking point, recovery time
        - Overload rejected safely (HTTP 429/503); recovers within 3 minutes of normal load.
      * - **Stability (Soak)**
        - Continuous 2,000-user load for 10 hours
        - Memory usage, thread counts, open handles
        - Memory remains steady without monotonic growth; zero resource leaks.

   *Release readiness verdict if memory keeps rising:* **Hold or reject release.**
   Even if the 30-minute load test passes, a steadily growing memory trend in
   the 10-hour stability run signals a memory leak that will crash production
   during prolonged operations.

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
producing useful gains.

.. admonition:: Worked example — video platform throughput and scalability analysis

   A video-learning platform has service targets: at least **14 successful requests/s**,
   **p95 < 2.5 seconds**, and **errors < 1%**.
   In a 20-minute test, 18,000 requests were attempted and 17,640 succeeded; p95 was 2.2s.
   Separate tests achieved 150 requests/s with 1 server, 285 with 2 servers, and 330 with 4 servers.

   **1. Performance metrics:**

   - Duration: $20 \times 60 = 1,200$ seconds.
   - Successful throughput: $\frac{17,640}{1,200} = 14.7 \text{ req/s}$ (Target $\ge 14$: **Pass**).
   - Failed requests: $18,000 - 17,640 = 360$.
   - Error rate: $\frac{360}{18,000} \times 100 = 2.0\%$ (Target $< 1\%$: **FAIL**).
   - p95 latency: $2.2 \text{ seconds}$ (Target $< 2.5\text{s}$: **Pass**).
   - *Verdict:* The candidate fails combined performance criteria because errors exceed the limit.

   **2. Scalability analysis:**

   .. math::

      \text{Scaling from 1 to 2 servers:} \quad \frac{285 - 150}{150} \times 100 = 90.0\% \text{ improvement}

   .. math::

      \text{Scaling from 2 to 4 servers:} \quad \frac{330 - 285}{285} \times 100 \approx 15.79\% \text{ improvement}

   Doubling hardware from 2 to 4 servers yields only a **15.79%** gain compared to
   a **90%** gain when scaling from 1 to 2 servers. This indicates severe diminishing
   returns and reveals an underlying bottleneck (such as database locking or network saturation).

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

   A = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} \times 100\%

.. admonition:: Worked example 1 — municipal water monitoring service

   A water-monitoring service records **8 failures in 960 operating hours**
   and requires **24 hours of restoration** (repair downtime separate from operating time).

   .. math::

      \text{Failure rate } \lambda = \frac{8}{960} \approx 0.00833 \text{ failures/hour}

   .. math::

      \text{MTBF} = \frac{960}{8} = 120 \text{ hours}

   .. math::

      \text{MTTR} = \frac{24}{8} = 3 \text{ hours}

   .. math::

      \text{Availability} = \frac{120}{120 + 3} \times 100 = \frac{120}{123} \times 100 \approx 97.56\%

.. admonition:: Worked example 2 — hospital appointment booking system

   A hospital booking system records **6 failures in 600 operating hours**
   and requires **12 hours of total restoration time**.

   .. math::

      \text{Failure rate } \lambda = \frac{6}{600} = 0.01 \text{ failures/hour}

   .. math::

      \text{MTBF} = \frac{600}{6} = 100 \text{ hours}

   .. math::

      \text{MTTR} = \frac{12}{6} = 2 \text{ hours}

   .. math::

      \text{Availability} = \frac{100}{100 + 2} \times 100 = \frac{100}{102} \times 100 \approx 98.04\%

**Critical limitations of reliability estimates:**

1. **Small sample size:** 6 to 8 failures provide a narrow statistical sample,
   producing wide confidence intervals.
2. **Workload representativeness:** Tests frequently over-exercise visible screens
   (e.g., dashboards) and under-exercise background ingestion or sensor processing.
3. **Operational reality:** Passing user-interface tests alone does not prove that
   continuous background data collection is reliable under production stress.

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
