.. _pmpe-project-control-cycle:

Project Control Cycle and Performance Tracking
==============================================

The **Project Control Cycle** is a continuous, closed-loop feedback mechanism
used by engineering leaders to monitor, analyze, and regulate software project
execution. Without systematic control, software development drifts toward schedule
delays, budget overruns, and unmanaged technical debt.

.. figure:: assets/project-control-cycle.svg
   :alt: A five-phase closed-loop cycle: work in the real world is measured through data collection, evaluated via data processing and variance analysis, guided by decision-making, and adjusted through corrective actions that feed back into the project environment.
   :align: center
   :width: 100%
   :class: topic-infographic

   The Project Control Cycle functions as a closed-loop cybernetic system regulating software delivery.

Theory of the Control Cycle
---------------------------

In systems theory and software project management, control is a **cybernetic
closed loop**:

1. You cannot control what you cannot measure.
2. Measurement without comparative analysis produces noise rather than insight.
3. Analysis without executive intervention is passive observation.
4. Corrective intervention without subsequent measurement creates chaotic
   side-effects.

Phases of the Project Control Cycle
-----------------------------------

The cycle operates across five continuous phases:

Phase 1: Real World (Project Environment)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This is the concrete operational reality of the engineering project:

- Software engineers writing code, reviewing pull requests, and debugging.
- CI/CD build pipelines compiling containers and running automated tests.
- Infrastructure resources, third-party API dependencies, and database schemas.
- External events such as team sickness, upstream API breaking changes, or
  sudden customer requests.

Phase 2: Data Collection
~~~~~~~~~~~~~~~~~~~~~~~~

The team collects raw performance metrics from verifiable technical sources
rather than relying on subjective status statements ("it's 90% done"):

- **Code Repositories:** Git commit frequency, PR review turnaround times,
  churn rate (lines added vs. deleted), and branch lifetimes.
- **Issue Tracking:** Completed user stories, story points burned, bug arrival
  rate, and open blocker tickets.
- **Build & Test Automation:** Test suite pass rates, code coverage trends,
  and deployment failure rates.
- **Resource Expenditure:** Actual developer hours spent against task estimates
  and cloud infrastructure billing.

Phase 3: Data Processing and Variance Analysis
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Collected data is processed and compared against the baseline project plan.
Raw numbers are converted into actionable trends using formal variance analysis.

Earned Value Management (EVM)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

**Earned Value Management (EVM)** is the industry-standard methodology for
integrating scope, schedule, and cost performance:

.. list-table:: Core Earned Value Management metrics
   :header-rows: 1
   :widths: 20 30 50

   * - Metric
     - Formula
     - Interpretation
   * - **Planned Value (PV)**
     - Baseline Budget × % Planned
     - The authorized budget assigned to scheduled work up to the current date.
   * - **Earned Value (EV)**
     - Baseline Budget × % Completed
     - The budgeted value of work actually completed by the team.
   * - **Actual Cost (AC)**
     - Recorded Expenditure
     - Total actual cost incurred to complete the current work.
   * - **Cost Variance (CV)**
     - :math:`\text{CV} = \text{EV} - \text{AC}`
     - Positive (:math:`> 0`) indicates under budget; negative (:math:`< 0`)
       indicates over budget.
   * - **Schedule Variance (SV)**
     - :math:`\text{SV} = \text{EV} - \text{PV}`
     - Positive (:math:`> 0`) indicates ahead of schedule; negative (:math:`< 0`)
       indicates behind schedule.
   * - **Cost Performance Index (CPI)**
     - :math:`\text{CPI} = \frac{\text{EV}}{\text{AC}}`
     - :math:`\text{CPI} \ge 1.0` means good cost efficiency; :math:`< 1.0` means
       spending more than planned for value delivered.
   * - **Schedule Performance Index (SPI)**
     - :math:`\text{SPI} = \frac{\text{EV}}{\text{PV}}`
     - :math:`\text{SPI} \ge 1.0` means progressing faster than scheduled;
       :math:`< 1.0` means progressing slower than planned.

.. admonition:: EVM Calculation Example

   A 4-week software milestone has a total budget of $40,000. At the end of
   Week 2:
   
   - Planned work was 50% (:math:`\text{PV} = \$20,000`).
   - The team actually finished 40% of the deliverable (:math:`\text{EV} = \$16,000`).
   - The team spent $22,000 in developer salaries and cloud resources (:math:`\text{AC} = \$22,000`).
   
   **Analysis:**
   
   - :math:`\text{SV} = 16,000 - 20,000 = -\$4,000` (Behind schedule)
   - :math:`\text{CV} = 16,000 - 22,000 = -\$6,000` (Over budget)
   - :math:`\text{SPI} = \frac{16,000}{20,000} = 0.80` (Progressing at 80% of planned speed)
   - :math:`\text{CPI} = \frac{16,000}{22,000} \approx 0.73` (Getting 73 cents of value for each dollar spent)

Phase 4: Decision-Making and Planning
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When variance is detected, project leaders perform **root-cause diagnosis**
before deciding on an intervention:

1. **Is the deviation a planning error or an execution problem?**

   - Did the team underestimate the complexity of an unfamiliar library?
   - Or did team members encounter unexpected infrastructure instability?

2. **Is the deviation localized or systemic?**

   - Did one challenging integration task slip, or is overall velocity dropping?

3. **What trade-offs exist?**

   - Can non-critical features be dropped to protect the release date?
   - Would adding another senior engineer accelerate work, or trigger Brooks's
     Law?

Phase 5: Corrective Actions and Intervention
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Decisions are translated into concrete interventions applied directly back into
the Real World:

- **Resource Rebalancing:** Pair an experienced engineer with a blocked junior
  developer; relieve engineers of administrative meetings.
- **Scope Adjustment:** Move optional "Could have" user stories from the current
  milestone to the backlog.
- **Technical Refactoring:** Replace a buggy, slow third-party library with an
  in-house microservice or managed cloud component.
- **Schedule Renegotiation:** Present objective EVM data to stakeholders early
  to agree on a revised milestone date before crisis point.

Managing Scope Creep and Change Control
---------------------------------------

**Scope creep** is the gradual, uncontrolled expansion of project scope without
adjustments to time, cost, or resources. It is one of the leading causes of
software project failure.

The Change Control Workflow
~~~~~~~~~~~~~~~~~~~~~~~~~~~

To prevent uncontrolled drift, all modifications must pass through a formal
**Change Control Procedure**:

.. list-table:: Steps of the Change Control Procedure
   :header-rows: 1
   :widths: 15 35 50

   * - Step
     - Action
     - Output
   * - **1. Request**
     - Stakeholder submits a written Change Request (CR) specifying the desired
       behavior.
     - Documented Change Request form with business justification.
   * - **2. Assessment**
     - Engineering team conducts impact analysis (estimated hours, architectural
       risk, test burden).
     - Impact Assessment Report (Hours, Cost, Schedule shift, Security risks).
   * - **3. Decision**
     - Change Control Board (CCB) reviews the request and chooses: Approve,
       Reject, Defer.
     - Formal decision signed off by the business sponsor and technical lead.
   * - **4. Replanning**
     - If approved, update the WBS, schedule baseline, and budget.
     - Revised Project Baseline.
   * - **5. Execution**
     - Work is scheduled into upcoming sprints; regression tests verify system
       integrity.
     - Verified working feature meeting updated acceptance criteria.

Key Engineering Tracking Metrics
--------------------------------

Modern Agile and DevOps software teams complement EVM with engineering-focused
flow metrics:

- **Lead Time:** Time from when a feature request is created to when it runs in
  production.
- **Cycle Time:** Time from when an engineer starts actively coding a task to
  when it passes QA.
- **WIP (Work In Progress) Limits:** Capping the number of tickets concurrently
  in progress to prevent multitasking bottlenecks.
- **Defect Escape Rate:** The percentage of bugs discovered in production
  compared to those caught during internal testing.

Related Topics
--------------

- :doc:`work_breakdown_structure` — Hierarchical tree decomposition, divide-and-conquer strategy, 100% rule, and parallel team execution.
- :doc:`fundamentals` — The Triple Constraint and project success factors.
- :doc:`three_phases_of_project_management` — Classical tripartite model from LESSON 1: Planning, Scheduling, and Controlling.
- :doc:`project_life_cycle` — Process groups and Stage-Gate governance reviews.
- :doc:`planning_estimation_and_risk` — Work Breakdown Structures and PERT/CPM scheduling.
- :doc:`engineering_ethics_and_conduct` — Professional responsibility and accountability in reporting.
- :doc:`applied_scenarios` — 50 applied scenario-based case studies and problem sets.
- :doc:`../software_testing/test_management` — Execution metrics, test pass rates, and defect tracking.

References
----------

- Project Management Institute. *Practice Standard for Earned Value Management*.
- DeMarco, T. *Controlling Software Projects: Management, Measurement and Estimation*. Yourdon Press.
- Hughes, B., & Cotterell, M. *Software Project Management*. McGraw-Hill.
