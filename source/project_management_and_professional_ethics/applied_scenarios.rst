.. _pmpe-applied-scenarios:

Applied Project Management and Professional Ethics Scenarios
============================================================

This guide compiles 50 scenario-based case studies and problem sets spanning
the entire curriculum of software project management and engineering ethics.
Each set presents an operational or ethical challenge drawn from real-world
systems development—ranging from university portals and healthcare records to
banking APIs and autonomous surveillance systems.

The solutions synthesize managerial frameworks (:ref:`Triple Constraint <pmpe-fundamentals>`,
:ref:`SMART Criteria <pmpe-fundamentals>`, :ref:`Earned Value Management <pmpe-project-control-cycle>`,
:ref:`Work Breakdown Structure <pmpe-planning-estimation-risk>`, :ref:`PERT/CPM <pmpe-planning-estimation-risk>`,
and :ref:`Thomas-Kilmann Conflict Modes <pmpe-fundamentals>`) with philosophical
and legal doctrines (:ref:`Five Moral Dimensions <pmpe-is-ethics>`, :ref:`Five-Step Ethical Analysis <pmpe-engineering-ethics>`,
:ref:`Candidate Principles <pmpe-engineering-ethics>`, and intellectual property protections).

.. figure:: assets/applied-scenarios-topic-map.svg
   :alt: Thematic architecture map of the 50 applied project management and ethics scenarios, organized across six core pillars: Project Foundations, Governance and Cybernetic Control, Stakeholder Analysis and Economic Feasibility, Network Scheduling and PERT/CPM, Conflict Resolution and Risk Planning, and Computing Ethics, Moral Dimensions, and Legal Conduct.
   :align: center
   :width: 100%
   :class: topic-infographic

   The 50 applied scenarios bridge foundational engineering management, quantitative scheduling, and professional software ethics.

.. contents:: Table of Contents
   :depth: 2
   :local:

---

Domain 1: Project Characteristics, Objectives, and Team Leadership
------------------------------------------------------------------

Set 1: Project Management and Project Characteristics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software company plans to develop an online examination system for a university within
eight months. The system must support student registration, question management,
examination scheduling, and result publication.

**(a) Explain the major characteristics that make this development effort a project rather than a routine operational activity.**

* **Temporary Endeavor with Defined Boundaries:** The initiative has a strict starting date and a predetermined conclusion within eight months, unlike indefinite routine operations.
* **Unique Deliverable:** The online examination platform creates a custom software artifact tailored to the university's specific academic rules, registration workflows, and grading schemas, rather than executing repetitive, standardized tasks.
* **Progressive Elaboration:** The project evolves from broad institutional requirements through detailed architecture, database design, user interface prototypes, and security testing.
* **Cross-Functional Resource Coordination:** It requires temporary mobilization of developers, database administrators, UI/UX designers, testers, university registrars, and faculty representatives.
* **Inherent Uncertainty and Risk:** Novel technical integrations (proctoring, concurrency under peak exam loads, data security) involve uncertainties not present in routine helpdesk or server maintenance.

**(b) Identify the major resources required for the project and explain how effective resource allocation can contribute to successful completion.**

* **Human Resources (Manpower):** Software architects, frontend and backend engineers, database specialists, QA test engineers, security auditors, and university domain coordinators.
* **Technical & Infrastructure Resources:** Cloud computing environments, staging servers, database clusters, load-testing tools, and secure communication channels.
* **Financial & Tooling Resources:** Allocated development budget, software licenses (IDEs, CI/CD pipelines, proctoring SDKs), and contingency reserves.
* **Impact of Effective Allocation:** Leveling workloads prevents developer burnout, avoids critical-path resource contention (e.g., ensuring database engineers are available before backend API construction), and guarantees testing environments are provisioned before user acceptance testing begins.

**(c) During development, the university requests additional examination features without extending the deadline. Analyze how the project manager should manage the competing project objectives of time, cost, and scope.**

* **The Triple Constraint (Iron Triangle):** The project operates within the fixed boundaries of Scope, Time, and Cost, which govern deliverable Quality. Expanding Scope while holding Time (eight months) fixed creates an unsustainable imbalance.
* **Formal Change Control Assessment:** Log the requested features in a formal Change Request (CR) and quantify their impact on developer hours, architectural complexity, and testing effort.
* **Negotiation & Trade-Off Options:**
  1. *Scope Deferral (MoSCoW Prioritization):* Deliver core exam capabilities (registration, testing, results) by the eight-month deadline, categorizing the newly requested features as "Could Have" for Phase 2 release.
  2. *Cost & Resource Adjustment:* Increase the budget to hire specialized external developers or license existing third-party commercial modules.
  3. *Risk of Quality Compromise:* Reject the urge to compress testing schedules or skip security audits, which would compromise exam integrity and data confidentiality.

Set 2: Project Objectives and SMART Criteria
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A university plans to implement a digital attendance system within four months using a budget of BDT 500,000. The system must reduce attendance-recording time and prevent unauthorized attendance submissions.

**(a) Formulate a SMART project objective for the proposed system.**

* *"Design, develop, and deploy an automated RFID and biometric digital attendance system for the university within four months, adhering to the approved budget of BDT 500,000, that reduces classroom attendance recording duration from 15 minutes to under 2 minutes per session and reduces unauthorized proxy attendance records to 0% across all pilot faculties."*

**(b) Identify at least three supporting sub-objectives and explain how each can contribute to achieving the main project objective.**

* **Sub-Objective 1 (Infrastructure & Hardware Integration):** Procure, configure, and install 50 networked RFID/biometric readers across pilot lecture halls within the first 6 weeks.
  * *Contribution:* Provides the physical capture tier necessary to eliminate paper sheets and prevent physical proxy sign-ins.
* **Sub-Objective 2 (Backend Synchronization & Student Portal API):** Develop a secure RESTful API service within 10 weeks capable of recording 2,000 attendance events per minute and integrating with the university SIS database.
  * *Contribution:* Ensures attendance data is securely processed in real time and verified against enrolled student course lists.
* **Sub-Objective 3 (Pilot Validation & User Training):** Conduct user acceptance testing (UAT) with 20 faculty members and 500 students, achieving a minimum 95% user satisfaction rate before campus-wide launch at month four.
  * *Contribution:* Eliminates operational friction, confirms ease of use, and verifies that recording time targets are met during live lectures.

**(c) The management states that the project should be completed quickly and should provide a high-quality system. Analyze why these objectives are insufficiently defined and explain how SMART criteria can improve them.**

* **Deficiencies of Vague Objectives:**
  * *"Quickly"* is subjective and unmeasurable; developers, executives, and faculty will interpret delivery speed differently, preventing baseline schedule creation.
  * *"High-quality"* lacks verifiable acceptance criteria. It fails to define whether quality refers to uptime, sub-second latency, security encryption, or user interface elegance.
* **Improvements via SMART Criteria:**
  * Converts "quickly" into a concrete, calendar-bound deadline (e.g., 120 calendar days / 4 months).
  * Converts "high quality" into testable engineering metrics: 99.9% uptime during lecture hours, API response latency under 300 ms, zero critical vulnerabilities in security penetration tests, and an error rate below 0.1%.

Set 3: Project Resources and Resource Allocation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software company is developing a hospital management system using a limited number of developers, testers, computers, and financial resources. Two modules require the same senior developer during the same period.

**(a) Explain the major categories of project resources and analyze how the project manager should allocate them.**

* **Resource Categories:**
  * *Human Resources (Labor):* Senior software engineers, junior coders, database administrators, UI designers, QA specialists, and medical workflow consultants.
  * *Physical & Capital Resources:* Server hardware, client workstations, medical scanner hardware interfaces, cloud development environments, and office facilities.
  * *Financial Resources:* Approved operational capital, third-party software licensing budgets, and contingency reserves.
  * *Informational & Temporal Resources:* Hospital API documentation, regulatory compliance checklists, and developer calendar hours.
* **Allocation Analysis for Resource Bottleneck:**
  * When two modules demand the same senior developer simultaneously, the manager must evaluate the project network:
  * Allocate the developer first to the module lying on the **Critical Path** (where delay directly pushes back the hospital go-live date).
  * Reschedule or delay the non-critical module within its available **Float (Slack)** without altering the final milestone.
  * Alternatively, split tasks so the senior engineer architects both modules and delegates routine implementation to mid-level engineers under code review supervision.

**(b) During development, a critical developer becomes unavailable for three weeks. The project has a contingency fund for temporary staffing. Explain how the project manager should assess the impact and decide whether to hire temporary support.**

* **Impact Assessment Workflow:**
  1. *Critical Path Check:* Determine whether the unavailable developer's assigned tasks reside on the critical path or have sufficient total float to absorb a 21-day delay.
  2. *Knowledge Domain Specificity:* Evaluate whether the tasks involve highly proprietary logic (where an outside contractor would spend the entire three weeks on onboarding) or standardized engineering (e.g., REST API CRUD endpoints, standard unit tests).
* **Decision Criteria for Hiring:**
  * If tasks are critical-path and modular/standardized, immediately mobilize the contingency budget to contract an experienced temporary developer or external consultant.
  * If tasks require deep proprietary domain knowledge, reallocate internal senior peers to cover critical modules and hire temporary contract staff to backfill routine non-critical tasks.
  * If the tasks have more than 21 days of float, absorb the delay without spending the financial reserve.

**(c) The project manager wants to prevent resource shortages from delaying the project. Explain how resource planning, monitoring, and reallocation can support timely completion.**

* **Resource Planning (Resource Loading & Histograms):** Create a resource-loaded schedule mapping required labor hours per skill against calendar sprints to identify overallocations (e.g., 60-hour workweeks) before kickoff.
* **Resource Monitoring:** Continuously track planned vs. actual labor burn rates through weekly timesheets, sprint burndown charts, and CI/CD velocity metrics to detect under-delivery early.
* **Resource Reallocation & Leveling:** Apply resource leveling techniques—shifting start dates of tasks with positive float, pairing junior engineers with specialists, and redeploying QA engineers into automated test authoring during lull periods.

Set 4: Phases of Project Management
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A bank plans to introduce an online loan-processing system. Before development begins, the bank must establish the project's purpose, determine its feasibility, organize the team, and define the work schedule.

**(a) Explain how the major phases of project management should be applied.**

1. **Initiation:** Define business objectives (e.g., reducing loan approval turnaround from 5 days to 2 hours), establish legal and regulatory compliance boundaries (banking secrecy, credit bureau APIs), conduct technical and economic feasibility, and publish the formal Project Charter.
2. **Planning:** Decompose scope into a Work Breakdown Structure (WBS), construct PERT/CPM schedule networks, estimate financial costs, establish risk registers (e.g., credit data breaches), and define quality baselines.
3. **Execution:** Direct engineering activities, code the underwriting engine and customer portal, provision secure cloud instances, and manage stakeholder communication.
4. **Monitoring & Controlling:** Track Earned Value Management (EVM) metrics, compare progress against baseline schedules, audit code security, manage defect triage, and execute change control when regulatory standards evolve.
5. **Closure:** Conduct formal user acceptance sign-off with compliance and credit risk teams, migrate data to production, archive code repositories, release contract staff, and document lessons learned.

**(b) During implementation, the project manager discovers that development costs are increasing and a key milestone may be missed. Explain which project management activities should be performed to monitor and control the situation.**

* **Variance Analysis & Root Cause Identification:** Calculate Cost Variance (:math:`\text{CV} = \text{EV} - \text{AC}`) and Schedule Variance (:math:`\text{SV} = \text{EV} - \text{PV}`). Investigate whether variance stems from inaccurate initial estimates, technical roadblocks, or unapproved scope creep.
* **Fast-Tracking vs. Crashing Evaluation:**
  * *Fast-Tracking:* Overlap activities originally planned sequentially (e.g., writing automated integration tests concurrently with underwriting API development).
  * *Crashing:* Reallocate internal senior resources or approve controlled overtime on critical-path modules where additional labor yields proportional time savings.
* **Scope Pruning:** Negotiate with bank stakeholders to defer secondary loan product types (e.g., commercial boat loans) and focus strictly on personal and mortgage loan pipelines for the target release.
* **Formal Change & Status Communication:** Publish transparent variance reports to the executive steering committee outlining recovery actions and updated milestone forecasts.

**(c) After deployment, the bank needs to verify that the system meets the agreed objectives and document lessons learned. Explain the importance of project closure and evaluation.**

* **Contractual & Financial Formalization:** Releases project reserves, verifies that all vendor contracts and software licenses are fulfilled, and transitions financial accountability to banking operations.
* **Verification of Value Delivery:** Compares post-deployment metrics against the original business case (e.g., verifying whether automated credit checks actually achieve sub-2-hour decisions with acceptable default rates).
* **Organizational Knowledge Retention (Lessons Learned):** Documents technical challenges (e.g., unexpected latency in legacy credit bureau APIs, bottlenecks in document OCR) to avoid repeating mistakes on future digital banking initiatives.
* **System Handover:** Transitions operational support, runbooks, security keys, and monitoring dashboards to permanent IT operations and cybersecurity teams.

Set 5: The Design Professional
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software design professional is developing a public transport application. The client requests a feature that could expose passengers' travel histories without their knowledge. The feature is technically feasible and commercially attractive, but it raises privacy concerns.

**(a) Explain the professional responsibilities the designer should consider before accepting the request.**

* **Public Interest & Welfare Paramountcy:** As codified in the ACM/IEEE-CS Software Engineering Code of Ethics (Principle 1: Public), software professionals must hold paramount the safety, health, and welfare of the public, overriding client commercial interests.
* **Informed Consent & Information Rights:** Users have a fundamental right to know what personal data is recorded, how long it is stored, who has access, and for what purpose (Laudon's Information Rights dimension). Secret location surveillance violates basic privacy rights.
* **Legal and Regulatory Liabilities:** Exposing passenger transit tracking without transparent consent violates international data protection regulations (e.g., GDPR, CCPA) and domestic consumer protection laws, exposing both the developer and the client to severe liability.

**(b) The design professional must communicate with clients, developers, and affected passengers while meeting technical requirements and professional standards. Analyze how competence, honesty, accountability, and respect for users can guide the professional's decisions.**

* **Competence:** The designer leverages technical expertise to demonstrate why unencrypted or unconsented location logging introduces security attack vectors (stalking, burglary profiling, deanonymization).
* **Honesty:** The professional communicates candidly with the client about legal and reputational risks rather than passively implementing harmful requests.
* **Accountability:** The engineer accepts personal responsibility for artifacts delivered into society, acknowledging that "the client asked for it" is neither an ethical nor a legal defense.
* **Respect for Users:** Honors passenger autonomy by designing systems that default to privacy, collect minimal necessary data, and provide transparent opt-in controls.

**(c) The client pressures the designer to approve the feature without a privacy review. Recommend an appropriate professional response and justify it.**

* **Recommended Response:** Formally decline to approve or deploy the feature without a comprehensive Data Protection Impact Assessment (DPIA) and legal/privacy audit. Present an alternative "Privacy-by-Design" architecture:
  1. Anonymize and aggregate passenger travel trends (e.g., passenger volume per transit line per hour) rather than storing individual passenger location trails.
  2. Provide clear, explicit in-app opt-in toggles with transparent disclosures if individual travel history is required for personal features (e.g., favorite routes, automated fare discounts).
* **Justification:** Protects the client from catastrophic regulatory fines and brand destruction, honors the engineer's professional code of ethics, and safeguards vulnerable passengers from covert physical surveillance.

Set 6: Common Reasons for Project Failure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company begins developing an online shopping system without clearly defining its objectives. Team members lack the required technical skills, communication between departments is poor, and the deadline is unrealistic.

**(a) Analyze three causes of project failure evident in the scenario.**

* **Undefined & Ambiguous Objectives:** Without clear, measurable requirements, developers and business stakeholders work toward conflicting goals, leading to endless rework, disputed acceptance criteria, and massive scope creep.
* **Skills Deficit & Capability Mismatch:** Lacking technical proficiency in required technologies (e.g., distributed caching, high-concurrency database design, payment gateway compliance) guarantees defective architecture, high bug arrival rates, and delivery paralysis.
* **Unrealistic Deadlines & Communication Breakdown:** Imposing an arbitrary deadline without empirical engineering estimation forces teams to bypass automated testing and design reviews. Siloed departments prevent early detection of integration mismatches between inventory, payment, and UI subsystems.

**(b) The project experiences increasing costs, repeated rework, and delayed delivery. Explain how the identified causes can produce these outcomes and recommend appropriate corrective actions.**

* **Causal Linkage:**
  * Unclear requirements mean completed code frequently fails stakeholder expectations, triggering repeated teardowns and rewrites (rework).
  * Skill shortages mean code is written with severe architectural flaws and performance bottlenecks, causing crashes during integration that inflate troubleshooting costs.
  * Late bug discovery exponentially escalates cost of repair compared to finding defects during requirements or design phases.
* **Corrective Actions:**
  1. *Pause and Baseline Scope:* Halt new feature coding for a two-week requirements stabilization period. Create a prioritized backlog using MoSCoW.
  2. *Upskilling & Mentorship:* Pair struggling team members with experienced technical leads, or bring in senior specialists to establish architectural patterns and CI/CD pipelines.
  3. *Re-Estimate with Empirical Schedules:* Build a PERT/CPM network with realistic task durations derived from actual team velocity.

**(c) The management believes that hiring more developers will solve every project problem. Evaluate this belief in the context of the scenario.**

* **Evaluation via Brooks's Law:** Management's belief is demonstrably false and dangerous. According to **Brooks's Law** (*The Mythical Man-Month*): *"Adding manpower to a late software project makes it later."*
* **Underlying Reasons:**
  1. *Onboarding Overhead:* Existing skilled engineers must stop active development to mentor, train, and assist new hires with codebases and tooling.
  2. *Combinatorial Communication Overhead:* Adding :math:`n` people increases communication channels according to the formula :math:`\frac{n(n - 1)}{2}`, drastically escalating coordination friction.
  3. *Amplification of Existing Confusion:* When objectives are already undefined, adding more developers simply produces more uncoordinated, conflicting code faster.

Set 7: Common Reasons for Project Success
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software company successfully delivers a hospital appointment system within the approved budget and schedule. The project team maintained clear objectives, communicated regularly with stakeholders, monitored risks, and tested the system throughout development.

**(a) Analyze the factors that contributed to project success.**

* **Well-Defined, Prioritized Objectives:** Clear boundaries prevented scope volatility and allowed engineering leads to build exact data models and clinical workflows.
* **Continuous Stakeholder Collaboration:** Regular sprint demonstrations with hospital administrative staff, doctors, and patient advocacy representatives ensured usability issues were addressed incrementally.
* **Proactive Risk Management:** Continuous risk register monitoring enabled early detection of third-party integration delays (e.g., hospital EHR and SMS gateway APIs) before they blocked critical milestones.
* **Continuous Quality Assurance:** Implementing automated unit, integration, and user acceptance testing from Sprint 1 prevented defect accumulation, ensuring predictable releases.

**(b) After deployment, the hospital reports that staff can complete appointments more efficiently, but some users find the interface difficult to understand. Explain why meeting schedule and budget targets alone may not establish complete project success.**

* **Process Success vs. Product/Outcome Success:** Delivering on time and within budget (process success) satisfies internal project constraints, but software value ultimately depends on **operational benefit and user adoption** (product success).
* **Usability as a Core Quality Attribute:** If external patients or elderly staff struggle with confusing navigation, accessibility failures, or complex form inputs, appointment booking times may decrease internally while appointment no-show rates or customer support complaints escalate.
* **Total Cost of Ownership:** A system with high interface friction leads to user resistance, low morale, increased training overhead, and post-launch modification requests that erode expected organizational savings.

**(c) Recommend two methods the project manager can use to measure whether the system achieves its intended organizational benefits.**

1. **Quantitative Operational Telemetry & KPI Benchmarking:**
   * Measure the reduction in average appointment booking duration (e.g., target: under 3 minutes).
   * Measure the self-service adoption rate (e.g., percentage of bookings executed through the portal vs. phone calls).
   * Track operational error metrics: missed appointments, duplicate bookings, and helpdesk support ticket volume.
2. **Standardized Usability & Satisfaction Surveys:**
   * Administer the **System Usability Scale (SUS)** or Net Promoter Score (NPS) to both administrative staff and patients within 30 and 90 days post-launch.
   * Conduct contextual user observation sessions to identify UX bottlenecks and drop-off points during online booking flows.

---

Domain 2: Project Life Cycle, Governance, and Control Systems
-------------------------------------------------------------

Set 8: Project Life Cycle
~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A university commissions a campus mobile application. The project begins with a proposal, proceeds through planning and development, and ends with deployment and formal closure.

.. note::

   For the complete animated lifecycle pipeline and stage-gate process, see :ref:`pmpe-project-life-cycle`.

**(a) Explain the major phases of the project life cycle using the given scenario.**

* **Phase 1: Initiation:** University leadership defines the application's vision (campus navigation, event schedules, class alerts, grade viewing), conducts feasibility studies, identifies key stakeholders, and issues the Project Charter.
* **Phase 2: Planning:** Project managers and architects define the WBS, schedule tasks (PERT/CPM), design API contracts, plan authentication integration with student identity databases, and construct risk management plans.
* **Phase 3: Execution:** Mobile engineers build iOS and Android interfaces, backend developers build microservices, and UI/UX designers iterate on student feedback.
* **Phase 4: Monitoring and Controlling:** Track sprint velocity, review build pass rates, verify that API latency targets are met, and control feature requests via formal change evaluation.
* **Phase 5: Closure:** Deploy the application to the Apple App Store and Google Play Store, deliver administrator manuals, conduct user training, transition maintenance runbooks to university IT, and archive project artifacts.

**(b) During the planning phase, the team discovers that integration with the university's existing student portal may be difficult. Explain how identifying this issue early can influence feasibility assessment, scheduling, and budgeting.**

* **Feasibility Assessment:** Allows the team to immediately evaluate whether the legacy portal has viable REST/GraphQL APIs or requires building custom middleware/adapters, preventing mid-project architectural stalls.
* **Scheduling Adjustments:** Enables project leads to add buffer time, schedule API discovery spikes early, and place the integration module on the critical path rather than leaving it as an unverified downstream surprise.
* **Budgeting Allocations:** Authorizes the allocation of contingency funds to procure third-party integration connectors, purchase updated portal database licenses, or hire an external legacy integration specialist before capital is locked.

**(c) After deployment, the university requests a separate maintenance contract. Differentiate project closure from ongoing operational maintenance.**

.. list-table:: Project Closure vs. Ongoing Operational Maintenance
   :header-rows: 1
   :widths: 20 40 40

   * - Aspect
     - Project Closure
     - Ongoing Operational Maintenance
   * - **Nature of Activity**
     - Temporary, finite conclusion of a unique endeavor.
     - Repetitive, permanent operational support.
   * - **Primary Goal**
     - Formally verify deliverables, release project resources, and dissolve the project team.
     - Preserve system uptime, patch security vulnerabilities, update OS dependencies, and fix minor bugs.
   * - **Budget & Accounting**
     - Capital expenditure (CapEx) funded through a fixed project budget.
     - Operational expenditure (OpEx) funded through recurring annual service-level agreements (SLAs).
   * - **Governance**
     - Governed by Project Charter and milestone contracts.
     - Governed by Service Level Agreements (SLAs) and incident-response escalation matrices.

Set 9: Project Control System
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A project lead is managing a nine-month data migration sub-project. Automated tools extract customer records from a legacy database, while data analysts manually cleanse and merge duplicate records. The existing team may be temporarily reassigned during critical IT emergencies, and a contingency fund is available for freelance support.

**(a) Explain the key components of a project control system that should be implemented to monitor progress, resources, costs, quality, and schedule.**

* **Progress Monitoring:** Establish verifiable, objective metrics (e.g., number of legacy tables extracted, customer records cleansed, duplicate clusters resolved) tracked daily against the planned burndown curve.
* **Resource Monitoring:** Maintain resource utilization logs to monitor staff hours spent on migration vs. diverted to operational IT emergencies.
* **Cost Monitoring:** Track financial burn rate, comparing tool license costs, regular analyst salaries, and freelance contractor spending against the approved baseline budget.
* **Quality Assurance Gateways:** Implement automated data validation scripts checking record schema conformance, foreign-key integrity, and duplicate-detection accuracy (e.g., sampling cleansed batches for error rates < 0.05%).
* **Schedule Tracking & Milestone Gates:** Monitor monthly progress milestones (e.g., Month 3: Extraction complete; Month 6: Cleansing complete; Month 8: Validation complete) to catch cumulative slippage early.

**(b) After four months, the project has completed only 30% of the planned data cleansing work. Analyze how the project manager should compare actual performance with planned progress and determine corrective actions.**

* **Variance Analysis:**
  * Planned Progress at Month 4: Expected completion was :math:`\frac{4}{9} \approx 44.4\%` of total work.
  * Actual Progress: Only :math:`30\%` achieved, indicating a substantial Schedule Variance (:math:`\text{SV} < 0`).
  * Velocity Deficit: Work is progressing at roughly two-thirds of the required rate. If unchecked, data cleansing will take over 12 months instead of the allocated 9 months.
* **Corrective Actions:**
  1. *Activate Freelance Contingency Reserve:* Immediately tap the contingency budget to onboard vetted freelance data analysts to boost daily cleansing throughput.
  2. *Refine Automated Cleansing Rules:* Reassign a senior data engineer to write fuzzy-matching algorithms and regex cleansing scripts, converting manual deduplication into semi-automated workflows to dramatically accelerate analyst productivity.
  3. *Ring-Fence Core Staff:* Negotiate with IT operations management to establish a strict ceiling on emergency analyst reassignments, ensuring at least 80% dedicated migration hours.

**(c) Explain how milestone tracking, resource utilization reports, risk monitoring, and contingency planning can help the project lead keep the sub-project on schedule.**

* **Milestone Tracking:** Acts as an objective early warning radar. Missing an intermediate milestone (e.g., Month 4 cleansing gate) exposes delays while several months remain to recover, rather than discovering failure at Month 9.
* **Resource Utilization Reports:** Provide empirical data proving that team reassignments to IT emergencies are directly cannibalizing project velocity, giving the project lead factual justification to request freelance reinforcement.
* **Risk Monitoring:** Continuously tracks risk triggers (e.g., higher-than-expected dirty record rates, analyst turnover), enabling proactive intervention before risks materialize into delivery blockers.
* **Contingency Planning:** Provides pre-approved funds, pre-drafted freelance contracts, and pre-defined fallback workflows, eliminating administrative procurement delays when rapid resource scaling is required.

Set 10: Project Control Cycle
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company is developing a digital payroll system. The project manager establishes a baseline schedule, measures actual progress, discovers delays in payroll calculations, and revises the work plan.

**(a) Explain the major stages of the Project Control Cycle and relate them to the scenario.**

1. **Baseline Establishment:** The project manager publishes the approved work plan, specifying activity durations, dependencies, milestone dates, and cost allocations for all payroll calculation modules.
2. **Measurement of Actual Progress (Data Collection):** Collects verifiable metrics—completed payroll tax calculation formulas, unit test pass rates, code review throughput, and recorded developer hours.
3. **Variance Analysis (Data Processing):** Compares actual deliverables against the baseline plan, identifying that the complex tax deduction engine is 15 days behind schedule.
4. **Decision-Making:** Evaluates corrective strategies (e.g., simplifying edge-case requirements, assigning an expert tax algorithm developer, resequencing downstream UI integration).
5. **Corrective Action & Plan Revision:** Implements the selected decision by revising sprint backlogs, reallocating internal developers, and updating baseline milestone commitments.

**(b) The team reports that 60% of development work is complete, although several important testing activities remain unfinished. Explain why measuring progress only by the amount of code written may produce misleading conclusions.**

* **Invisibility and Deceptive Progress of Software:** Lines of code or self-reported "60% completed" metrics reflect effort expended, not verified business value delivered.
* **The "90% Done" Fallacy:** Code that has not passed automated integration, security, and edge-case testing often conceals severe defects. In payroll systems, a single rounding defect or unverified tax tier formula can invalidate the entire calculation engine.
* **Unfinished Testing Represents Hidden Technical Debt:** Until integration testing, load testing, and end-to-end reconciliation tests are executed, the true completion status is unknown. Rework required to fix defects found late can consume more time than writing the initial code.

**(c) Recommend appropriate control measures to identify deviations early and ensure that corrective actions improve the likelihood of meeting the project objectives.**

* **Definition of Done (DoD) Enforcement:** Require that no task is marked complete until its code is reviewed, unit-tested (e.g., minimum 85% branch coverage), integrated into the main branch, and verified by automated CI builds.
* **Earned Value Management (EVM) Tracking:** Use EVM metrics (CPI, SPI) based strictly on passing acceptance test suites rather than subjective developer estimates.
* **Continuous Integration & Automated Regression:** Run nightly end-to-end regression test suites simulating full payroll runs for 10,000 synthetic employee profiles, generating instant alerts when calculation logic breaks.
* **Milestone Stage-Gate Reviews:** Implement mandatory verification gates where independent finance and compliance stakeholders must inspect demonstrable test outputs before development proceeds to downstream reporting modules.

---

Domain 3: Stakeholder Analysis and Economic Feasibility
-------------------------------------------------------

Set 11: Project Stakeholders
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A university plans to implement an RFID-based attendance system. Students expect convenient attendance recording, teachers want accurate class records, administrators require reports, and IT staff must integrate the system with existing university software.

**(a) Identify the key stakeholders and analyze their respective interests.**

* **Students (Direct External Stakeholders):** Primary interest is fast, frictionless tap-in without queue delays at lecture hall entrances, alongside robust protection of personal location privacy and assurance against erroneous absence markings.
* **Teachers / Faculty (Direct Internal Stakeholders):** Seek automated, tamper-proof class attendance logging that eliminates manual roll calls, prevents proxy attendance, and integrates cleanly with grading rosters.
* **University Administrators / Registrars (Indirect Internal Stakeholders):** Require automated compliance reporting, accreditation audit records, identification of chronically absent students, and streamlined operational workflows.
* **IT Infrastructure & Security Staff (Technical Stakeholders):** Require secure network integration, robust REST APIs connecting RFID readers to the campus SIS, minimal network bandwidth overhead, data encryption at rest and in transit, and maintainable hardware firmware.

**(b) Teachers support the proposed system, but some students oppose the collection of attendance data because of privacy concerns. Explain how the project manager should analyze stakeholder influence, expectations, and potential conflicts.**

* **Power vs. Interest Mapping:**
  * *Administrators & Teachers:* High Power / High Interest (Manage Closely). They govern institutional adoption, academic policy, and operational compliance.
  * *Students:* Low Individual Power / High Collective Interest (Keep Informed and Engaged). If alienated, students can organize protests, boycott the system, or deliberately tamper with RFID scanners.
* **Expectation & Conflict Breakdown:**
  * Teachers expect comprehensive data capture; students fear tracking beyond the classroom (e.g., tracking movement around campus).
  * The conflict stems from a lack of transparent data retention policies and fear of pervasive institutional surveillance.
* **Resolution Strategy:** The manager must facilitate structured dialogue, establishing clear data minimization boundaries: attendance is captured *only* inside the scheduled lecture hall at the scheduled class time, and raw RFID logs are expunged after attendance validation.

**(c) Develop an appropriate stakeholder engagement approach to keep affected groups informed and obtain their feedback throughout the project.**

* **Student Body Engagement:**
  * Publish a transparent Data Privacy Charter explaining that only classroom attendance timestamps are recorded, with zero continuous geolocation tracking.
  * Host open town-hall forums with student council representatives and conduct a pilot test in a small student cohort to gather usability feedback.
* **Faculty Engagement:**
  * Conduct hands-on demonstration workshops showing how the teacher dashboard operates, how manual overrides are handled for forgotten RFID cards, and how attendance exports into the grading portal.
* **IT and Administrative Alignment:**
  * Hold bi-weekly technical integration syncs with campus IT and security engineers.
  * Provide monthly executive steering committee dashboards tracking budget, schedule, and pilot adoption metrics.

Set 12: Tangible and Intangible Costs and Benefits
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A university plans to replace paper-based attendance with an automated system. The expected expenditures include RFID readers, software development, installation, and training. Expected advantages include reduced administrative workload, improved accuracy, and increased student confidence in attendance records.

**(a) Classify the relevant tangible and intangible costs and benefits.**

.. list-table:: Classification of Costs and Benefits for Automated Attendance
   :header-rows: 1
   :widths: 20 40 40

   * - Category
     - Costs
     - Benefits
   * - **Tangible**
       *(Directly measurable in currency or time)*
     - - Procurement of RFID reader hardware
       - Software engineering and vendor development fees
       - Network cabling, mounting, and electrical installation
       - Ongoing hardware maintenance, card replacement, and power
     - - Direct labor savings from eliminating manual paper sheet data entry
       - Elimination of paper sheet printing and physical archiving costs
       - Reduced administrative hours spent resolving attendance disputes
   * - **Intangible**
       *(Qualitative; difficult to assign precise monetary value)*
     - - Initial teacher and student frustration during the learning curve
       - Perceived surveillance anxiety among students
       - Potential temporary classroom disruption during hardware rollout
     - - Enhanced student confidence in institutional fairness and record accuracy
       - Improved academic reputation and modern campus technological image
       - Higher student retention achieved through early identification of struggling, absent students

**(b) The system may also require additional electricity and maintenance, while teachers may save time previously spent recording attendance. Explain how these costs and benefits should be evaluated when assessing project feasibility.**

* **Monetizing Operational Savings:** Calculate teacher time savings into economic equivalents. If 300 teachers each save 10 minutes per day across 150 instructional days, total time saved equals :math:`300 \times \frac{10}{60} \times 150 = 7,500` instructional hours per year, which translates into substantial recaptured productive value.
* **Factoring Ongoing Operational Expenditures (OpEx):** Deduct projected annual electricity consumption, reader repair reserves, network bandwidth, and replacement RFID card issuance costs from the gross annual savings to determine true **Net Annual Savings**.
* **Life-Cycle Cost Modeling:** Ensure feasibility analysis models costs across a 5-year operating lifespan, ensuring capital investment is not evaluated in isolation from recurring operational maintenance.

**(c) The management discovers that some expected benefits cannot be expressed directly in monetary terms. Explain how these intangible benefits can still influence the investment decision.**

* **Strategic Alignment:** Non-monetary benefits—such as compliance with national higher education accreditation standards, fraud prevention, and institutional modernization—frequently outweigh direct cost savings.
* **Multi-Criteria Scoring Models:** Decision-makers use weighted decision matrices where financial return accounts for a defined weight (e.g., 40%), while student satisfaction, data accuracy, and administrative visibility account for the remaining 60%.
* **Risk Avoidance:** Accurate attendance records protect the university from legal and regulatory liabilities in student visa compliance audits and financial aid eligibility disputes.

Set 13: Cost-Benefit Analysis
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company is considering an automated inventory system costing BDT 800,000. The system is expected to save BDT 250,000 annually in labor and error-correction costs, with annual operating expenses of BDT 50,000.

**(a) Explain how the company should compare the costs and benefits before approving the project.**

* **Total Cost of Ownership (TCO) vs. Total Lifetime Benefits:** The company must establish a defined evaluation timeframe (e.g., 4 to 5 years) and aggregate all upfront capital expenditures (CapEx) and recurring operational expenditures (OpEx) against gross operational savings.
* **Net Cash Flow Projection:** Project the net cash flow for each operational year:
  
  .. math::
  
     \text{Net Cash Flow}_t = \text{Gross Annual Savings}_t - \text{Annual Operating Expenses}_t

* **Application of Financial Comparison Metrics:** Compute Simple Payback Period, Net Present Value (NPV) using the corporate cost of capital discount rate, and Return on Investment (ROI) to evaluate whether capital produces a better return than alternate investments.

**(b) Calculate the annual net financial benefit and simple payback period, assuming the annual savings and operating expenses remain constant.**

* **Annual Net Financial Benefit:**
  
  .. math::
  
     \text{Annual Net Benefit} = \text{Annual Savings} - \text{Annual Operating Expenses}
     
     \text{Annual Net Benefit} = \text{BDT } 250,000 - \text{BDT } 50,000 = \text{BDT } 200,000 \text{ per year}

* **Simple Payback Period:**
  
  .. math::
  
     \text{Payback Period} = \frac{\text{Initial Investment}}{\text{Annual Net Benefit}} = \frac{\text{BDT } 800,000}{\text{BDT } 200,000/\text{year}} = 4.0 \text{ years}

**(c) The system is also expected to improve customer satisfaction and reduce employee frustration. Explain how these intangible benefits should be considered alongside the financial calculations.**

* **Tipping Point in Borderline Business Cases:** If a 4-year payback is close to the corporate hurdle threshold, strong intangible benefits (elimination of inventory stock-outs, faster order dispatch, reduced warehouse staff turnover) justify investment approval.
* **Quantification through Proxy Metrics:** Intangible satisfaction can be tracked via reduced customer refund requests, increased repeat orders, and lower warehouse staff recruitment costs.
* **Holistic Scorecard:** Executives evaluate the project on a Balanced Scorecard encompassing Financial Viability, Internal Process Efficiency, and Customer Experience.

Set 14: Ways to Compare Costs and Benefits
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A hospital is evaluating two patient management systems. System A requires a higher initial investment but has lower annual operating costs, while System B is cheaper to purchase but requires more maintenance and manual work.

**(a) Explain how payback period, return on investment (ROI), and net present value (NPV) can help compare the alternatives.**

* **Payback Period:** Measures liquidity and capital recovery speed—how many years until the initial cash outlay is recovered. Useful for hospitals facing cash flow constraints.
* **Return on Investment (ROI):** Measures overall investment profitability as a percentage of initial outlay, allowing easy comparison against alternative hospital capital investments.
* **Net Present Value (NPV):** Discounts future multi-year cash inflows back to present value using a cost-of-capital discount rate (:math:`r`). NPV accounts for the **time value of money** and inflation, making it the most mathematically rigorous criterion:
  
  .. math::
  
     \text{NPV} = \sum_{t=1}^{n} \frac{R_t}{(1 + r)^t} - C_0

**(b) System A is expected to produce net benefits of BDT 300,000 per year for four years after an initial investment of BDT 900,000. Calculate its simple payback period and undiscounted ROI over four years, using total net benefits minus the initial investment as the numerator for ROI.**

* **Simple Payback Period:**
  
  .. math::
  
     \text{Payback Period} = \frac{\text{BDT } 900,000}{\text{BDT } 300,000/\text{year}} = 3.0 \text{ years}

* **Total Net Benefits over 4 Years:**
  
  .. math::
  
     \text{Total Net Benefits} = \text{BDT } 300,000 \times 4 = \text{BDT } 1,200,000

* **Undiscounted ROI over 4 Years:**
  
  .. math::
  
     \text{ROI} = \left(\frac{\text{Total Net Benefits} - \text{Initial Investment}}{\text{Initial Investment}}\right) \times 100\%
     
     \text{ROI} = \left(\frac{\text{BDT } 1,200,000 - \text{BDT } 900,000}{\text{BDT } 900,000}\right) \times 100\% = \left(\frac{\text{BDT } 300,000}{\text{BDT } 900,000}\right) \times 100\% = 33.33\%

**(c) Explain why the management should also consider risk, service quality, and intangible benefits before selecting a system.**

* **Clinical Patient Safety & Service Quality:** In a hospital environment, system reliability directly impacts patient outcomes. A cheaper system (System B) that requires excessive manual data entry increases medical record errors and physician burnout.
* **Vendor Stability and Maintenance Risk:** System B's lower purchase price may conceal high long-term risks: vendor bankruptcy, lack of security updates, and regulatory non-compliance with health data privacy laws.
* **Scalability:** System A's modern architecture may support future integration with diagnostic imaging (PACS) and laboratory information systems (LIS), yielding strategic value far beyond 4-year financial ROI.

---

Domain 4: Project Scheduling, Network Models, and Uncertainty
-------------------------------------------------------------

.. figure:: assets/pert-cpm-critical-path-and-float.svg
   :alt: Animated PERT and Critical Path Method (CPM) Activity-on-Node schedule network diagram, showing forward pass (early start/finish), backward pass (late start/finish), total float calculation, and animated pulse flows along critical zero-float paths versus parallel slack branches.
   :align: center
   :width: 100%
   :class: topic-infographic

   Activity-on-Node (AON) schedule network demonstrating forward and backward passes, total float determination, and zero-slack critical paths.

Set 15: Project Scheduling
~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company is developing a university admission portal. The project includes requirements analysis, interface design, database development, implementation, testing, and deployment.

**(a) Explain how the project manager should break the work into activities, estimate durations, identify dependencies, and prepare a project schedule.**

1. **Work Breakdown Structure (WBS):** Decompose the portal into distinct deliverables (e.g., Student Registration, Application Form, Document Upload, Payment Gateway, Admin Review Dashboard) down to assignable work packages.
2. **Activity Definition:** Translate work packages into actionable engineering tasks with clear start/end boundaries.
3. **Dependency Identification:** Map relationships using Finish-to-Start (FS) logic (e.g., Requirements Analysis must complete before Database Design starts).
4. **Duration Estimation:** Apply estimation techniques (three-point PERT estimation, planning poker, historical team velocity) to determine realistic work days per activity.
5. **Schedule Construction:** Compile the network into a Critical Path Method (CPM) diagram and Gantt chart, assigning calendar dates, resource allocations, and milestone checkpoints.

**(b) Database development can begin after requirements analysis, while interface design can proceed in parallel. Explain how identifying parallel activities can reduce the overall project duration.**

* **Concurrent Engineering:** When tasks do not share data dependencies (Interface Design focuses on user experience and wireframes, while Database Development focuses on schema modeling and relational integrity), scheduling them concurrently compresses the project timeline.
* **Mathematical Schedule Compression:** If Requirements takes 4 days, Interface Design takes 5 days, and Database Development takes 6 days:
  * *Sequential execution:* :math:`4 + 5 + 6 = 15` days.
  * *Parallel execution:* :math:`4 + \max(5, 6) = 4 + 6 = 10` days.
  * Concurrency saves 5 days of total duration without adding new work hours.

**(c) A delay in testing threatens the release date. Explain how the project manager should examine dependencies, resource availability, and schedule flexibility before revising the plan.**

* **Critical Path Evaluation:** Determine whether the delayed testing tasks are on the critical path. If testing has zero float, every day of delay slips the public release date.
* **Fast-Tracking Testing Workflows:** Investigate whether end-to-end testing can be parallelized (e.g., running mobile browser compatibility tests concurrently with payment gateway integration tests rather than sequentially).
* **Resource Crashing:** Reallocate senior developers to immediately reproduce and resolve blocking defects, or deploy automated regression test runners across cloud test grids.
* **Scope Trade-Offs:** Evaluate if non-critical edge cases or secondary applicant workflows can be deferred to a post-release patch, maintaining the public admission opening date.

Set 16: Gantt Chart
~~~~~~~~~~~~~~~~~~~

**Scenario:**
A university plans to develop a student registration system with the following activities:

.. list-table:: Activity Network Data for Student Registration System
   :header-rows: 1
   :widths: 30 35 35

   * - Activity
     - Duration (days)
     - Predecessor(s)
   * - A: Requirements analysis
     - 3
     - —
   * - B: Interface design
     - 4
     - A
   * - C: Database design
     - 5
     - A
   * - D: Implementation
     - 4
     - B, C
   * - E: Testing
     - 3
     - D
   * - F: Deployment
     - 1
     - E

**(a) Construct a Gantt chart showing the start and finish times of each activity, assuming the project begins on Day 1 and activities are scheduled as early as possible.**

* **Schedule Calculations (Early Start Basis):**
  * **Activity A:** Starts Day 1, finishes end of Day 3 (Days 1–3).
  * **Activity B:** Predecessor A finishes Day 3. Starts Day 4, duration 4 days, finishes end of Day 7 (Days 4–7).
  * **Activity C:** Predecessor A finishes Day 3. Starts Day 4, duration 5 days, finishes end of Day 8 (Days 4–8).
  * **Activity D:** Predecessors B and C. Must wait for :math:`\max(\text{Day } 7, \text{Day } 8) = \text{Day } 8`. Starts Day 9, duration 4 days, finishes end of Day 12 (Days 9–12).
  * **Activity E:** Predecessor D finishes Day 12. Starts Day 13, duration 3 days, finishes end of Day 15 (Days 13–15).
  * **Activity F:** Predecessor E finishes Day 15. Starts Day 16, duration 1 day, finishes end of Day 16 (Day 16).

.. list-table:: Early-Start Schedule and Gantt Timeline
   :header-rows: 1
   :widths: 15 15 15 15 40

   * - Activity
     - Duration
     - Start Day
     - Finish Day
     - Calendar Days Active
   * - **A**
     - 3
     - Day 1
     - Day 3
     - [1, 2, 3]
   * - **B**
     - 4
     - Day 4
     - Day 7
     - [4, 5, 6, 7] *(Float = 1 day)*
   * - **C**
     - 5
     - Day 4
     - Day 8
     - [4, 5, 6, 7, 8] *(Critical)*
   * - **D**
     - 4
     - Day 9
     - Day 12
     - [9, 10, 11, 12] *(Critical)*
   * - **E**
     - 3
     - Day 13
     - Day 15
     - [13, 14, 15] *(Critical)*
   * - **F**
     - 1
     - Day 16
     - Day 16
     - [16] *(Critical)*

**(b) Determine the total project duration and identify which activities can proceed in parallel. Explain how the chart helps the project manager coordinate the work.**

* **Total Project Duration:** 16 days.
* **Parallel Activities:** **Activity B (Interface Design)** and **Activity C (Database Design)** both execute concurrently during Days 4, 5, 6, and 7.
* **Coordination Value of the Gantt Chart:**
  * Visually communicates task dependencies, hand-offs, and critical milestones across cross-functional teams.
  * Reveals that Activity B has 1 day of total float (finishes Day 7, while Activity D cannot start until Day 9 due to Activity C). UI designers know they have a 1-day buffer.
  * Shows resource managers exactly when database engineers and developers must transition between modules.

**(c) If database design takes two additional days, analyze the effect on the schedule and explain how the Gantt chart can be used to communicate the revised plan.**

* **Impact Analysis:**
  * Activity C is on the **Critical Path**. Increasing its duration from 5 days to 7 days means it finishes at the end of **Day 10** instead of Day 8.
  * Activity D start date is pushed from Day 9 to **Day 11** (finishing Day 14).
  * Activity E runs Days 15–17.
  * Activity F runs on **Day 18**.
  * The entire project duration slips by exactly **2 days** (from 16 days to 18 days).
  * Activity B's total float expands from 1 day to 3 days (finishing Day 7 while D does not start until Day 11).
* **Communication via Gantt Chart:** The manager updates the visual timeline to clearly demonstrate to stakeholders that the delay originated strictly within Database Design, visually explaining why Implementation and Testing are shifted downstream.

Set 17: PERT Expected Time
~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software project consists of six activities with the following optimistic (:math:`O`), most likely (:math:`M`), and pessimistic (:math:`P`) duration estimates in days:

.. list-table:: Three-Point Duration Estimates
   :header-rows: 1
   :widths: 25 30 15 15 15

   * - Activity
     - Predecessor(s)
     - :math:`O`
     - :math:`M`
     - :math:`P`
   * - A
     - —
     - 2
     - 4
     - 6
   * - B
     - A
     - 3
     - 5
     - 9
   * - C
     - B
     - 1
     - 2
     - 3
   * - D
     - B
     - 6
     - 8
     - 10
   * - E
     - C, D
     - 3
     - 4
     - 6
   * - F
     - E
     - 5
     - 9
     - 12

**(a) Calculate the expected time (:math:`\text{TE}`) for each activity.**

Using the weighted PERT formula:

.. math::

   \text{TE} = \frac{O + 4M + P}{6}

* **Activity A:** :math:`\text{TE}_A = \frac{2 + 4(4) + 6}{6} = \frac{2 + 16 + 6}{6} = \frac{24}{6} = \mathbf{4.00} \text{ days}`
* **Activity B:** :math:`\text{TE}_B = \frac{3 + 4(5) + 9}{6} = \frac{3 + 20 + 9}{6} = \frac{32}{6} = \mathbf{5.33} \text{ days}`
* **Activity C:** :math:`\text{TE}_C = \frac{1 + 4(2) + 3}{6} = \frac{1 + 8 + 3}{6} = \frac{12}{6} = \mathbf{2.00} \text{ days}`
* **Activity D:** :math:`\text{TE}_D = \frac{6 + 4(8) + 10}{6} = \frac{6 + 32 + 10}{6} = \frac{48}{6} = \mathbf{8.00} \text{ days}`
* **Activity E:** :math:`\text{TE}_E = \frac{3 + 4(4) + 6}{6} = \frac{3 + 16 + 6}{6} = \frac{25}{6} = \mathbf{4.17} \text{ days}`
* **Activity F:** :math:`\text{TE}_F = \frac{5 + 4(9) + 12}{6} = \frac{5 + 36 + 12}{6} = \frac{53}{6} = \mathbf{8.83} \text{ days}`

**(b) Construct a PERT network diagram showing all activities and their dependencies. Calculate the earliest start (ES), earliest finish (EF), latest start (LS), and latest finish (LF) for each activity.**

* **Forward Pass (Early Times):**
  * Activity A: :math:`\text{ES} = 0`, :math:`\text{EF} = 0 + 4.00 = 4.00`
  * Activity B: :math:`\text{ES} = 4.00`, :math:`\text{EF} = 4.00 + 5.33 = 9.33`
  * Activity C: :math:`\text{ES} = 9.33`, :math:`\text{EF} = 9.33 + 2.00 = 11.33`
  * Activity D: :math:`\text{ES} = 9.33`, :math:`\text{EF} = 9.33 + 8.00 = 17.33`
  * Activity E: :math:`\text{ES} = \max(\text{EF}_C, \text{EF}_D) = \max(11.33, 17.33) = 17.33`, :math:`\text{EF} = 17.33 + 4.17 = 21.50`
  * Activity F: :math:`\text{ES} = 21.50`, :math:`\text{EF} = 21.50 + 8.83 = 30.33`

* **Backward Pass (Late Times):**
  * Activity F: :math:`\text{LF} = 30.33`, :math:`\text{LS} = 30.33 - 8.83 = 21.50`
  * Activity E: :math:`\text{LF} = \text{LS}_F = 21.50`, :math:`\text{LS} = 21.50 - 4.17 = 17.33`
  * Activity D: :math:`\text{LF} = \text{LS}_E = 17.33`, :math:`\text{LS} = 17.33 - 8.00 = 9.33`
  * Activity C: :math:`\text{LF} = \text{LS}_E = 17.33`, :math:`\text{LS} = 17.33 - 2.00 = 15.33`
  * Activity B: :math:`\text{LF} = \min(\text{LS}_C, \text{LS}_D) = \min(15.33, 9.33) = 9.33`, :math:`\text{LS} = 9.33 - 5.33 = 4.00`
  * Activity A: :math:`\text{LF} = \text{LS}_B = 4.00`, :math:`\text{LS} = 4.00 - 4.00 = 0.00`

.. list-table:: Schedule Network Times and Total Float Table
   :header-rows: 1
   :widths: 15 15 15 15 15 15 10

   * - Activity
     - :math:`\text{TE}`
     - ES
     - EF
     - LS
     - LF
     - Float
   * - **A**
     - 4.00
     - 0.00
     - 4.00
     - 0.00
     - 4.00
     - 0.00
   * - **B**
     - 5.33
     - 4.00
     - 9.33
     - 4.00
     - 9.33
     - 0.00
   * - **C**
     - 2.00
     - 9.33
     - 11.33
     - 15.33
     - 17.33
     - 6.00
   * - **D**
     - 8.00
     - 9.33
     - 17.33
     - 9.33
     - 17.33
     - 0.00
   * - **E**
     - 4.17
     - 17.33
     - 21.50
     - 17.33
     - 21.50
     - 0.00
   * - **F**
     - 8.83
     - 21.50
     - 30.33
     - 21.50
     - 30.33
     - 0.00

**(c) Identify the critical path and critical activities, and calculate the total expected project duration.**

* **Path Durations:**
  * Path 1: :math:`\text{A} \rightarrow \text{B} \rightarrow \text{C} \rightarrow \text{E} \rightarrow \text{F} = 4.00 + 5.33 + 2.00 + 4.17 + 8.83 = 24.33 \text{ days}`
  * Path 2: :math:`\text{A} \rightarrow \text{B} \rightarrow \text{D} \rightarrow \text{E} \rightarrow \text{F} = 4.00 + 5.33 + 8.00 + 4.17 + 8.83 = 30.33 \text{ days}`
* **Critical Path:** **A → B → D → E → F**
* **Critical Activities:** **A, B, D, E, F** (all have :math:`\text{Total Float} = 0`).
* **Non-Critical Activity:** Activity C has a total float of :math:`6.00` days (:math:`15.33 - 9.33`).
* **Total Expected Project Duration:** **30.33 days** (or :math:`30\frac{1}{3}` days).

Set 18: PERT with Parallel Activities
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company is developing a mobile banking application. The project activities have the following duration estimates in days:

.. list-table:: Mobile Banking Duration Estimates
   :header-rows: 1
   :widths: 25 30 15 15 15

   * - Activity
     - Predecessor(s)
     - :math:`O`
     - :math:`M`
     - :math:`P`
   * - A
     - —
     - 1
     - 2
     - 3
   * - B
     - A
     - 2
     - 3
     - 4
   * - C
     - A
     - 3
     - 4
     - 5
   * - D
     - B
     - 2
     - 3
     - 4
   * - E
     - C
     - 4
     - 5
     - 6
   * - F
     - D, E
     - 1
     - 2
     - 3

**(a) Calculate the expected duration of each activity using the PERT formula.**

* **Activity A:** :math:`\text{TE}_A = \frac{1 + 4(2) + 3}{6} = \frac{12}{6} = \mathbf{2.0} \text{ days}`
* **Activity B:** :math:`\text{TE}_B = \frac{2 + 4(3) + 4}{6} = \frac{18}{6} = \mathbf{3.0} \text{ days}`
* **Activity C:** :math:`\text{TE}_C = \frac{3 + 4(4) + 5}{6} = \frac{24}{6} = \mathbf{4.0} \text{ days}`
* **Activity D:** :math:`\text{TE}_D = \frac{2 + 4(3) + 4}{6} = \frac{18}{6} = \mathbf{3.0} \text{ days}`
* **Activity E:** :math:`\text{TE}_E = \frac{4 + 4(5) + 6}{6} = \frac{30}{6} = \mathbf{5.0} \text{ days}`
* **Activity F:** :math:`\text{TE}_F = \frac{1 + 4(2) + 3}{6} = \frac{12}{6} = \mathbf{2.0} \text{ days}`

**(b) Construct the PERT network and calculate the earliest and latest times for all activities. Identify which activities can occur in parallel.**

* **Forward Pass:**
  * Activity A: :math:`\text{ES} = 0`, :math:`\text{EF} = 2.0`
  * Activity B (pred A): :math:`\text{ES} = 2.0`, :math:`\text{EF} = 2.0 + 3.0 = 5.0`
  * Activity C (pred A): :math:`\text{ES} = 2.0`, :math:`\text{EF} = 2.0 + 4.0 = 6.0`
  * Activity D (pred B): :math:`\text{ES} = 5.0`, :math:`\text{EF} = 5.0 + 3.0 = 8.0`
  * Activity E (pred C): :math:`\text{ES} = 6.0`, :math:`\text{EF} = 6.0 + 5.0 = 11.0`
  * Activity F (pred D, E): :math:`\text{ES} = \max(\text{EF}_D, \text{EF}_E) = \max(8.0, 11.0) = 11.0`, :math:`\text{EF} = 11.0 + 2.0 = 13.0`

* **Backward Pass:**
  * Activity F: :math:`\text{LF} = 13.0`, :math:`\text{LS} = 13.0 - 2.0 = 11.0`
  * Activity E: :math:`\text{LF} = \text{LS}_F = 11.0`, :math:`\text{LS} = 11.0 - 5.0 = 6.0`
  * Activity D: :math:`\text{LF} = \text{LS}_F = 11.0`, :math:`\text{LS} = 11.0 - 3.0 = 8.0`
  * Activity C: :math:`\text{LF} = \text{LS}_E = 6.0`, :math:`\text{LS} = 6.0 - 4.0 = 2.0`
  * Activity B: :math:`\text{LF} = \text{LS}_D = 8.0`, :math:`\text{LS} = 8.0 - 3.0 = 5.0`
  * Activity A: :math:`\text{LF} = \min(\text{LS}_B, \text{LS}_C) = \min(5.0, 2.0) = 2.0`, :math:`\text{LS} = 2.0 - 2.0 = 0.0`

* **Parallel Activity Sets:**
  * **B and C** execute in parallel once A completes.
  * **D and E** execute in parallel across different architectural paths.

**(c) Determine the critical path and total project duration. Explain why the longest dependent path determines the earliest possible completion of the project.**

* **Path Durations:**
  * Branch 1 (A → B → D → F): :math:`2.0 + 3.0 + 3.0 + 2.0 = 10.0 \text{ days}` (Float on B and D is :math:`3.0 \text{ days}`)
  * Branch 2 (A → C → E → F): :math:`2.0 + 4.0 + 5.0 + 2.0 = 13.0 \text{ days}` (Float is :math:`0.0 \text{ days}`)
* **Critical Path:** **A → C → E → F** with total duration of **13.0 days**.
* **Project Completion and the Longest Path:**
  * Activity F has Finish-to-Start dependencies on **both** D and E.
  * Even though Branch 1 finishes its work at Day 8, Activity F cannot legally or technically begin until Branch 2 finishes its work at Day 11.
  * Therefore, the longest chain of interdependent activities establishes the absolute minimum mathematical threshold required before all project deliverables converge for final integration.

Set 19: PERT, Float, and Critical Activities
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software development project contains the following activities. All durations are given in days:

.. list-table:: Project Activities with Single-Point Durations
   :header-rows: 1
   :widths: 30 35 35

   * - Activity
     - Predecessor(s)
     - Duration (days)
   * - A
     - —
     - 3
   * - B
     - A
     - 4
   * - C
     - A
     - 6
   * - D
     - B
     - 5
   * - E
     - B
     - 2
   * - F
     - C, E
     - 4
   * - G
     - D, F
     - 2

**(a) Construct the project network and perform the forward pass to calculate ES and EF for every activity.**

* **Forward Pass Calculations:**
  * **A:** :math:`\text{ES} = 0`, :math:`\text{EF} = 0 + 3 = 3`
  * **B (pred A):** :math:`\text{ES} = 3`, :math:`\text{EF} = 3 + 4 = 7`
  * **C (pred A):** :math:`\text{ES} = 3`, :math:`\text{EF} = 3 + 6 = 9`
  * **D (pred B):** :math:`\text{ES} = 7`, :math:`\text{EF} = 7 + 5 = 12`
  * **E (pred B):** :math:`\text{ES} = 7`, :math:`\text{EF} = 7 + 2 = 9`
  * **F (pred C, E):** :math:`\text{ES} = \max(\text{EF}_C, \text{EF}_E) = \max(9, 9) = 9`, :math:`\text{EF} = 9 + 4 = 13`
  * **G (pred D, F):** :math:`\text{ES} = \max(\text{EF}_D, \text{EF}_F) = \max(12, 13) = 13`, :math:`\text{EF} = 13 + 2 = 15`

**(b) Perform the backward pass to calculate LS and LF. Determine the total float of each activity using (TF = LS - ES).**

* **Backward Pass Calculations:**
  * **G:** :math:`\text{LF} = 15`, :math:`\text{LS} = 15 - 2 = 13`
  * **D (successor G):** :math:`\text{LF} = \text{LS}_G = 13`, :math:`\text{LS} = 13 - 5 = 8`
  * **F (successor G):** :math:`\text{LF} = \text{LS}_G = 13`, :math:`\text{LS} = 13 - 4 = 9`
  * **E (successor F):** :math:`\text{LF} = \text{LS}_F = 9`, :math:`\text{LS} = 9 - 2 = 7`
  * **C (successor F):** :math:`\text{LF} = \text{LS}_F = 9`, :math:`\text{LS} = 9 - 6 = 3`
  * **B (successors D, E):** :math:`\text{LF} = \min(\text{LS}_D, \text{LS}_E) = \min(8, 7) = 7`, :math:`\text{LS} = 7 - 4 = 3`
  * **A (successors B, C):** :math:`\text{LF} = \min(\text{LS}_B, \text{LS}_C) = \min(3, 3) = 3`, :math:`\text{LS} = 3 - 3 = 0`

.. list-table:: Complete Schedule Network and Float Table
   :header-rows: 1
   :widths: 14 14 14 14 14 14 16

   * - Activity
     - Duration
     - ES
     - EF
     - LS
     - LF
     - Total Float (LS - ES)
   * - **A**
     - 3
     - 0
     - 3
     - 0
     - 3
     - **0** *(Critical)*
   * - **B**
     - 4
     - 3
     - 7
     - 3
     - 7
     - **0** *(Critical)*
   * - **C**
     - 6
     - 3
     - 9
     - 3
     - 9
     - **0** *(Critical)*
   * - **D**
     - 5
     - 7
     - 12
     - 8
     - 13
     - **1** *(Float)*
   * - **E**
     - 2
     - 7
     - 9
     - 7
     - 9
     - **0** *(Critical)*
   * - **F**
     - 4
     - 9
     - 13
     - 9
     - 13
     - **0** *(Critical)*
   * - **G**
     - 2
     - 13
     - 15
     - 13
     - 15
     - **0** *(Critical)*

**(c) Identify the critical path and explain how float information helps the project manager decide which activities require the closest monitoring.**

* **Critical Paths (Two Convergent Paths):**
  * Path 1: **A → B → E → F → G** (:math:`3 + 4 + 2 + 4 + 2 = 15 \text{ days}`)
  * Path 2: **A → C → F → G** (:math:`3 + 6 + 4 + 2 = 15 \text{ days}`)
* **Total Project Duration:** **15 days**.
* **Role of Float Information in Management:**
  * **Zero Float Focus:** Activities with :math:`\text{TF} = 0` (A, B, C, E, F, G) have zero schedule tolerance. Any delay in any of these tasks immediately slips the project completion date. The manager must monitor these daily.
  * **Resource Leveling & Flexibility:** Activity D has :math:`\text{TF} = 1 \text{ day}`. If a senior developer is temporarily needed on critical Activity E or C, the manager can safely delay Activity D by 1 day without impacting the final deadline.

Set 20: PERT and Project Uncertainty
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software company is developing a cloud-based reporting system. Three activities have the following estimates:

.. list-table:: Activity Duration Estimates under Uncertainty
   :header-rows: 1
   :widths: 25 25 25 25

   * - Activity
     - :math:`O` (days)
     - :math:`M` (days)
     - :math:`P` (days)
   * - A
     - 2
     - 3
     - 10
   * - B
     - 4
     - 5
     - 6
   * - C
     - 3
     - 5
     - 13

**(a) Calculate the expected duration.**

Using :math:`\text{TE} = \frac{O + 4M + P}{6}`:

* **Activity A:** :math:`\text{TE}_A = \frac{2 + 4(3) + 10}{6} = \frac{2 + 12 + 10}{6} = \frac{24}{6} = \mathbf{4.0} \text{ days}`
* **Activity B:** :math:`\text{TE}_B = \frac{4 + 4(5) + 6}{6} = \frac{4 + 20 + 6}{6} = \frac{30}{6} = \mathbf{5.0} \text{ days}`
* **Activity C:** :math:`\text{TE}_C = \frac{3 + 4(5) + 13}{6} = \frac{3 + 20 + 13}{6} = \frac{36}{6} = \mathbf{6.0} \text{ days}`

**(b) Compare the expected durations and variances. Explain which activity has the greatest uncertainty and why the most likely duration alone may not provide sufficient information for scheduling.**

* **Variance Formula:**
  
  .. math::
  
     \sigma^2 = \left(\frac{P - O}{6}\right)^2

* **Variance Calculations:**
  * **Activity A:** :math:`\sigma_A^2 = \left(\frac{10 - 2}{6}\right)^2 = \left(\frac{8}{6}\right)^2 = (1.33)^2 = \mathbf{1.78} \text{ days}^2`
  * **Activity B:** :math:`\sigma_B^2 = \left(\frac{6 - 4}{6}\right)^2 = \left(\frac{2}{6}\right)^2 = (0.33)^2 = \mathbf{0.11} \text{ days}^2`
  * **Activity C:** :math:`\sigma_C^2 = \left(\frac{13 - 3}{6}\right)^2 = \left(\frac{10}{6}\right)^2 = (1.67)^2 = \mathbf{2.78} \text{ days}^2`

* **Uncertainty Analysis:**
  * **Activity C has the greatest uncertainty**, exhibiting the highest variance (2.78) and widest range (:math:`P - O = 10 \text{ days}`).
  * **Limitations of the Most Likely Estimate (:math:`M`):**

    * Both Activity B and Activity C have the **exact same most likely estimate** (:math:`M = 5 \text{ days}`).
    * However, Activity B is tightly constrained and predictable (range: 4 to 6 days; variance: 0.11).
    * Activity C carries severe downside risk (range: 3 to 13 days; variance: 2.78), pushing its true expected time to 6.0 days.
    * Scheduling based solely on :math:`M` ignores fat-tailed distribution risk, systematically guaranteeing late project deliveries.

**(c) Explain how PERT estimates can help a project manager plan for uncertainty and assess the likelihood of schedule delays.**

* **Confidence Interval Calculation:** Summing the variances along the critical path (:math:`\sigma_{\text{proj}}^2 = \sum \sigma_{\text{crit}}^2`) yields the project standard deviation (:math:`\sigma_{\text{proj}} = \sqrt{\sigma_{\text{proj}}^2}`).
* **Probability of On-Time Completion (Z-Score):** Using the standard normal distribution formula:
  
  .. math::
  
     Z = \frac{T_d - T_e}{\sigma_{\text{proj}}}

  where :math:`T_d` is the target contractual deadline and :math:`T_e` is total expected time, managers can calculate the exact statistical probability (e.g., 85% or 95%) of hitting the deadline.
* **Risk Buffer Allocation:** Enables managers to insert calibrated schedule contingency reserves on high-variance tasks (like Activity C) rather than applying arbitrary guesswork buffers.

---

Domain 5: Conflict Resolution, Risk Planning, and Stakeholder Alignment
-----------------------------------------------------------------------

Set 21: Conflict Management
~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software development team is debating database architecture. One group proposes separate user-isolated table clusters to improve isolation, while another recommends a shared schema with foreign keys to simplify data validation and reduce storage costs.

**(a) Classify the conflict as constructive or destructive and justify your answer.**

* **Classification: Constructive Conflict (Task/Cognitive Conflict).**
* **Justification:**
  * The debate focuses strictly on technical architecture, performance trade-offs, security isolation, and data integrity rather than interpersonal animosity.
  * Exploring contrasting architectural paradigms exposes edge cases, storage cost implications, and regulatory compliance requirements before code is written, ultimately improving software quality.

**(b) Identify the likely causes of the conflict and explain how the project manager can resolve it through evidence-based discussion, technical evaluation, and agreed decision criteria.**

* **Causes of Conflict:** Divergent technical priorities—one group prioritizes tenant data isolation and security blast-radius reduction, while the other prioritizes query performance, cross-tenant reporting, and infrastructure budget efficiency.
* **Resolution Process:**
  1. *Define Agreed Decision Criteria:* Align on weighted evaluation dimensions (e.g., security compliance, query latency at 10,000 requests/sec, monthly AWS RDS hosting cost, migration complexity).
  2. *Empirical Prototyping (Spike/Proof of Concept):* Direct each group to build a 3-day benchmark simulating peak concurrent query loads and measuring latency, database connection pooling, and storage overhead.
  3. *Evidence-Based Technical Review:* Convene an architecture review meeting where decisions are made based on benchmark data and regulatory audit standards rather than opinion.

**(c) Explain how constructive conflict can improve system design, while unmanaged destructive conflict may affect team morale and project performance.**

* **Benefits of Constructive Conflict:** Prevents groupthink, forces rigorous vetting of architectural assumptions, uncovers hidden security vulnerabilities, and fosters shared technical ownership.
* **Dangers of Destructive Conflict:** If technical disagreements devolve into personal attacks, passive-aggressive code reviews, or departmental factionalism:
  * Team velocity drops as engineers delay PR approvals.
  * Talented engineers become demoralized and disengage.
  * Critical architectural decisions are avoided or delayed, leading to fragmented, inconsistent codebases.

Set 22: Conflict Resolution Strategies
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
Two departments are competing for a limited project budget. The development department wants additional funding for product features, while the marketing department wants more funding for advertising.

**(a) Analyze the causes of the conflict and explain how the project manager should assess the competing priorities.**

* **Causes of Conflict:** Resource scarcity (fixed capital budget) paired with competing departmental objectives: Engineering measures success by feature completeness and technical robustness, while Marketing measures success by customer acquisition, brand reach, and market entry speed.
* **Assessment Framework:**
  * Map both requests against the corporate project business case and Return on Investment (ROI).
  * Evaluate feature necessity: Are the proposed features essential "Must-Haves" to prevent customer churn, or "Nice-to-Haves" that can wait?
  * Evaluate marketing necessity: Will a feature-rich application succeed if zero prospective customers know it exists?
  * The manager must assess the point of diminishing returns where spending capital on additional code yields less business value than spending it on customer awareness.

**(b) Recommend a suitable conflict-resolution strategy and explain how negotiation, collaboration, and objective project goals can help achieve a constructive outcome.**

* **Recommended Strategy: Collaborating (Win-Win Problem Solving).**
* **Application:**

  * Bring leaders together to analyze customer conversion data.
  * Negotiate a phased budget allocation:

    * *Phase 1 (MVP Launch):* Fund the core high-impact features required for launch, reallocating the remaining funds to a targeted digital marketing campaign to drive initial user acquisition.
    * *Phase 2 (Post-Launch Expansion):* Reinvest early revenue generated from acquired customers into developing the deferred secondary features.

  * By anchoring decisions in shared corporate revenue targets rather than departmental turf wars, both sides achieve their core objectives.

**(c) If neither department accepts the proposed budget allocation, explain how the project manager should proceed without allowing the disagreement to disrupt the project.**

* **Escalation to Executive Governance (Steering Committee):** The project manager must not allow deadlocked departments to paralyze development schedules. Prepare an objective briefing document summarizing both proposals, projected ROI trade-offs, and risk profiles.
* **Formal Decision Binding:** Submit the decision to the Project Sponsor or Chief Executive Officer for a definitive, binding ruling.
* **Document and Align:** Once the executive decision is issued, document the approved budget allocation in the Project Charter, formally communicate the rationale to all parties, and realign work breakdown structures immediately.

Set 23: Integrated Project Planning
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software company plans to introduce a cloud-based inventory system within six months. The project has a fixed budget, a limited development team, and several departments with different expectations.

**(a) Formulate a SMART objective and identify the major project resources and stakeholders.**

* **SMART Objective:** *"Architect, build, and deploy a multi-tenant cloud inventory system within 6 months, staying within the approved budget of $120,000, that automates warehouse stock tracking with 99.9% inventory accuracy and sub-second barcode scan latency, adopted across all 5 regional distribution centers by December 31."*
* **Major Project Resources:** Full-stack developers, cloud infrastructure engineers, database architects, QA testers, warehouse scanning hardware devices, cloud hosting credits (AWS/GCP), and training documentation.
* **Key Stakeholders:** Warehouse operations staff (end users), procurement officers, finance directors, executive project sponsor, external logistics suppliers, and central IT security.

**(b) Explain how the project manager should organize the project life cycle, estimate costs and benefits, and prepare a schedule that includes milestones and dependencies.**

1. **Life Cycle Organization:** Adopt a hybrid approach—establish formal Stage-Gate governance for Initiation, Planning, and Closure, while using Agile iterations (2-week sprints) during Execution and Testing to manage department feedback.
2. **Cost-Benefit Analysis:** Aggregate development labor, cloud hosting, and barcode scanner costs against projected annual savings from eliminating inventory loss, manual audit overtime, and order shipping delays.
3. **Scheduling with Milestones & Dependencies:**
   * Break work into sequential deliverables: *Milestone 1 (Month 1):* Requirements & Architecture Sign-Off; *Milestone 2 (Month 3):* Core Inventory Database & REST API Operational; *Milestone 3 (Month 4.5):* Mobile Scanner App & Web UI Integrated; *Milestone 4 (Month 5.5):* Warehouse Acceptance Testing Complete; *Milestone 5 (Month 6):* Cloud Production Go-Live.

**(c) During development, a key supplier delays the delivery of required hardware. Explain how the project control cycle and contingency planning can help the manager address the delay.**

* **Control Cycle Feedback:** Data collection immediately detects that scanner hardware delivery has slipped by 4 weeks, triggering variance analysis on downstream integration tasks.
* **Contingency Plan Activation:**
  * *Software Mocking / Emulators:* Activate the contingency plan to build software-based barcode scanner emulators and smartphone camera scanner fallbacks, allowing frontend developers and integration testers to continue building without hardware blockers.
  * *Schedule Resequencing:* Shift developer resources toward backend reporting and ERP financial integration tasks that possess positive float and do not require physical hardware.

Set 24: Project Risk and Contingency Planning
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company is migrating customer records from a legacy database to a cloud-based CRM system. The project depends on manual data cleansing, and two experienced analysts may be reassigned during urgent IT incidents.

**(a) Identify the major project risks and analyze their possible effects on schedule, cost, and data quality.**

* **Risk 1: Key Personnel Reassignment (Resource Depletion):**
  * *Probability:* High; *Impact:* High.
  * *Effect:* Halts manual data cleansing, causing schedule slippage and inflating project costs as deadlines extend.
* **Risk 2: Data Corruption / Incomplete Migration:**
  * *Probability:* Medium; *Impact:* Critical.
  * *Effect:* Corrupting customer records, duplicate customer histories, or losing financial transaction logs breaks CRM operations and damages customer trust.
* **Risk 3: Scope Inflation from Dirty Legacy Data:**
  * *Probability:* High; *Impact:* Medium.
  * *Effect:* Uncovering unexpectedly malformed legacy schemas requires developing custom extraction scripts, exceeding initial labor budgets.

**(b) The company has a contingency budget for temporary data processors. Explain how the project manager should determine when to use the reserve and how to monitor its effectiveness.**

* **Reserve Activation Trigger (Early Warning Threshold):** Establish a metric-based trigger—if data cleansing velocity falls more than 15% behind the planned weekly baseline for two consecutive sprints, immediately release the contingency budget to hire pre-vetted temporary data processors.
* **Effectiveness Monitoring:**
  * Track the daily record throughput of temporary hires against their contractor billing rates.
  * Implement automated sample quality audits (e.g., verifying that error rates remain below 0.1% per 1,000 records processed by temporary staff).
  * Cease temporary spending as soon as cleansing progress returns to the planned baseline buffer.

**(c) Recommend suitable risk monitoring and control measures to reduce the likelihood of missing the project deadline.**

* **Weekly Risk Audits:** Review risk trigger indicators at weekly standups (e.g., tracking IT operational incident frequency to anticipate analyst pull-out).
* **Automated Data Validation Scripts:** Build automated data profiling scripts that catch formatting discrepancies and deduplicate records algorithmically, reducing manual workload by 60%.
* **Cross-Training Backup Analysts:** Train junior developers on data cleansing protocols early to provide an immediate internal backfill if senior analysts are temporarily reassigned.

Set 25: Project Success and Stakeholder Satisfaction
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company delivers a payroll system on time and within budget, but employees complain about inaccurate deductions and confusing reports.

**(a) Analyze whether the project can be considered successful by examining schedule, cost, scope, quality, and stakeholder satisfaction.**

* **The Iron Triangle Dimension (Schedule & Cost):** The project succeeded against traditional process constraints by meeting delivery dates and expenditure caps.
* **Scope & Quality Dimension (Severe Failure):** The software failed fundamental quality criteria. Inaccurate payroll deductions represent a critical defect in software correctness and financial integrity.
* **Stakeholder Satisfaction Dimension (Critical Failure):** Employees (primary end users) and HR staff face frustration, confusion, and incorrect financial compensation, destroying trust in the system.
* **Holistic Verdict:** **Project Failure.** A software system that delivers defective output that alienates users cannot be deemed successful simply because it met an arbitrary calendar deadline and budget limit.

**(b) Identify the measures the project manager should have established to evaluate both project performance and the operational benefits of the system.**

* **Process Performance Measures:** Cost Performance Index (CPI), Schedule Performance Index (SPI), defect discovery rates, and milestone slippage.
* **Product Quality & Verification Measures:**
  * *Zero Tolerance for Financial Errors:* 100% automated test coverage across all tax brackets, insurance deductions, and pension calculations.
  * *Parallel Run Validation:* Running the legacy payroll and new payroll systems concurrently for two complete pay cycles, requiring exact penny-for-penny reconciliation before decommissioning the old system.
* **Operational Benefit Measures:** User error rates, time required for HR to generate monthly reports, and employee helpdesk ticket volume post-launch.

**(c) Explain how stakeholder feedback, acceptance testing, and post-implementation evaluation can help determine whether the project achieved its intended objectives.**

* **User Acceptance Testing (UAT):** Engaging actual payroll clerks and employees in testing complex deduction scenarios before production sign-off exposes calculation errors and confusing reports while fixes are cheap.
* **Stakeholder Feedback Loops:** Short survey intervals and open feedback channels during beta trials detect UI confusion and ambiguous report layouts early.
* **Post-Implementation Review (PIR):** A formal review conducted 60 days post-launch evaluates actual business outcomes against initial objectives, identifying necessary corrective hotfixes and documenting lessons learned to prevent future failures.

---

Domain 6: Information Systems Ethics and the Five Moral Dimensions
------------------------------------------------------------------

Set 26: Ethics in Software Engineering
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software company is developing an employee monitoring application. The management requests features that record employees' locations, browsing activity, and working patterns without clearly informing them.

**(a) Analyze the ethical concerns and identify the responsibilities of the software professionals involved.**

* **Ethical Concerns:**
  * *Violation of Autonomy and Privacy:* Covert surveillance strips workers of human dignity, agency, and the fundamental right to control information about their physical location and personal browsing.
  * *Deception and Breach of Trust:* Installing hidden monitoring software creates an atmosphere of deceit, degrading organizational culture and psychological safety.
  * *Data Security and Abuse Risk:* Storing unencrypted continuous location trails and personal web sessions exposes employees to stalking, identity theft, and extortion in the event of a breach.
* **Professional Responsibilities:**
  * *ACM/IEEE-CS Code of Ethics (Principle 1.03):* Software engineers must approve software only if they have a well-grounded belief that it is safe, meets specifications, and does not diminish quality of life or privacy.
  * *Duty of Dissent:* Engineers have a moral responsibility to challenge covert tracking and advocate for transparent, legally compliant monitoring frameworks.

**(b) Explain how transparency, privacy protection, fairness, and accountability should influence the design and deployment of the monitoring system.**

* **Transparency:** All monitoring capabilities must be explicitly documented in a formal Employee Data Policy. Employees must receive clear notifications whenever monitoring is active.
* **Privacy Protection (Data Minimization):** The software must record only metrics strictly relevant to job performance (e.g., aggregate application usage hours during work shifts), strictly excluding private browsing sessions, personal communications, webcam feeds, and off-hours GPS locations.
* **Fairness:** The system must not use opaque algorithms to penalize workers without context (e.g., penalizing an engineer for lack of keystrokes while reading technical documentation or architecture diagrams).
* **Accountability:** Access to monitoring logs must be auditable, role-restricted to senior HR personnel, and subject to regular compliance reviews.

**(c) The company argues that employee monitoring is justified because it may increase productivity. Evaluate this argument by considering both organizational benefits and potential harm to employees.**

* **Organizational Arguments:** Proponents claim surveillance prevents time theft, identifies productivity bottlenecks, protects proprietary company data from exfiltration, and ensures compliance.
* **Countervailing Harm to Employees and Culture:**
  * Pervasive surveillance induces acute psychological stress, anxiety, and burnout.
  * It destroys employee intrinsic motivation and mutual trust, driving talented workers to resign.
  * Workers inevitably spend creative energy finding ways to deceive surveillance software (e.g., mouse jigglers) rather than performing high-value intellectual work.
* **Conclusion:** The marginal, short-term productivity gains of covert monitoring are vastly outweighed by severe long-term employee harm, high turnover, and toxic workplace morale. Proportional, transparent performance management is ethically and managerially superior.

Set 27: Ethical, Social, and Political Issues
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A university introduces a student monitoring platform that records attendance, classroom activity, and online behavior. The university expects improved academic performance, but students worry about privacy, teachers fear excessive surveillance, and parents demand stronger safety measures.

**(a) Analyze the ethical, social, and political concerns associated with the system.**

* **Ethical Concerns:** Invasiveness of tracking online behavior and classroom interactions without explicit informed consent; chilling effect on intellectual curiosity and free speech.
* **Social Concerns:** Degradation of trust between teachers, students, and administration; stigmatization of students flagged by opaque behavioral algorithms; erosion of student self-reliance and personal maturity.
* **Political Concerns:** Concentration of disciplinary power in administrative leadership; lack of due process to appeal automated behavioral infractions; pressure from parent lobbying groups conflicting with adult student legal rights.

**(b) Explain how the university should balance institutional security objectives with student privacy, teacher autonomy, transparency, and fair treatment.**

* **Proportionality Principle:** Balance security and academic goals by limiting data collection strictly to verifiable, non-invasive metrics (e.g., classroom attendance check-ins, LMS assignment submission timestamps).
* **Preserving Teacher Autonomy:** Prohibit the use of classroom monitoring data to micromanage faculty teaching styles, lecture pacing, or academic freedom.
* **Student Privacy Safeguards:** Completely dismantle any tracking of personal browsing, social media activity, or off-campus locations. Implement strict retention limits after which access logs are automatically purged.
* **Due Process Protections:** Mandate that no academic penalty, disciplinary hearing, or scholarship revocation can occur based on automated monitoring flags without human review and a formal right of appeal.

**(c) Recommend measures for consulting affected stakeholders and establishing appropriate policies before the monitoring platform is fully implemented.**

* **Multi-Stakeholder Governance Committee:** Form an oversight panel composed equally of student union delegates, faculty senate representatives, legal counsel, and IT security officers to draft the platform's Acceptable Use Policy.
* **Transparent Privacy Impact Assessment (PIA):** Publish a public audit detailing what data is captured, where it is stored, encryption standards used, and exactly who has decryption authority.
* **Opt-In Pilot Phase:** Run an optional pilot program in a single academic department to evaluate technical flaws, user pushback, and false positive rates before any campus-wide deployment.

Set 28: The Five Moral Dimensions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
An online shopping company collects customer browsing history, purchase behavior, and location data to personalize advertisements. Customers are not clearly informed about the collection and use of this information.

**(a) Analyze the scenario using the five moral dimensions: information rights and obligations, property rights and obligations, accountability and control, system quality, and quality of life.**

1. **Information Rights and Obligations:** Customers have a fundamental right to privacy and informed consent. Secretly harvesting browsing habits and physical locations violates Fair Information Practices (FIP).
2. **Property Rights and Obligations:** Commercial monetization of personal behavioral profiles without fair exchange or licensing treats customer identity as corporate property without authorization.
3. **Accountability and Control:** If user dossiers leak, are sold to predatory third parties, or result in discriminatory pricing, the company provides zero clear mechanisms for audit, liability, or customer recourse.
4. **System Quality and Data Integrity:** Behavioral tracking models can misclassify users based on accidental clicks or shared family devices, resulting in inappropriate targeting, corrupted profile data, and privacy leaks.
5. **Quality of Life:** Constant behavioral tracking creates an invasive consumer experience, normalizes surveillance capitalism, and manipulates vulnerable individuals through targeted algorithmic persuasion.

**(b) Explain how each moral dimension can help identify the responsibilities of the company and the potential consequences for customers and society.**

* **Information Rights:** *Responsibility:* Implement explicit, transparent opt-in consent and provide clear data deletion tools. *Consequence:* Avoids regulatory fines and preserves customer brand trust.
* **Property Rights:** *Responsibility:* Recognize that personal behavioral history belongs to the individual. *Consequence:* Prevents unauthorized commercial data exploitation.
* **Accountability:** *Responsibility:* Name a designated Data Protection Officer (DPO) and establish clear incident liability policies. *Consequence:* Ensures legal recourse and accountability when breaches occur.
* **System Quality:** *Responsibility:* Rigorously audit recommendation algorithms for data accuracy and security vulnerabilities. *Consequence:* Protects users from false classifications and credit/pricing discrimination.
* **Quality of Life:** *Responsibility:* Restrict aggressive ad retargeting and respect quiet digital spaces. *Consequence:* Protects societal well-being from manipulative commercial surveillance.

**(c) Recommend appropriate organizational and technical measures to address the ethical concerns identified in the scenario.**

* **Organizational Measures:**
  * Adopt an unambiguous, transparent Privacy Policy written in plain language rather than opaque legal jargon.
  * Enforce an explicit **Opt-In** model for behavioral tracking and targeted advertising (defaulting to non-tracking).
  * Appoint an independent internal Ethics and Privacy Review Board with veto authority over intrusive ad-tech integrations.
* **Technical Measures:**
  * Build a self-service **Customer Privacy Dashboard** allowing users to view, export, and permanently delete their stored behavioral dossiers.
  * Implement automated **Data Anonymization & Ephemeral Storage**: strip IP addresses and personal identifiers from tracking tables, and automatically purge raw clickstream logs after 30 days.

Set 29: Technology Trends That Raise Ethical Issues
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A retail company adopts artificial intelligence, cloud computing, facial recognition, and large-scale customer analytics to improve its services. The new technologies provide business benefits but also create concerns about privacy, discrimination, data security, and excessive surveillance.

**(a) Analyze how these technology trends raise ethical issues.**

* **Artificial Intelligence & Profiling:** Automated recommendation and pricing models can learn historical societal biases, charging higher prices or denying promotions to customers based on zip code or demographic proxies (algorithmic discrimination).
* **Cloud Computing:** Centralizing millions of biometric and purchasing records on third-party cloud infrastructure increases the blast radius of cybersecurity breaches and transfers customer data to external cloud providers across jurisdictions.
* **Facial Recognition (Biometric Surveillance):** Scanning customers' faces in physical stores strips individuals of their public anonymity, tracking movement without consent and exhibiting higher false-match error rates among minority populations.
* **Large-Scale Customer Analytics:** Aggregating granular browsing, geolocation, and transaction histories enables invasive predictive modeling (e.g., predicting medical conditions or pregnancies from purchase patterns).

**(b) Explain how increased computing power, data aggregation, mobile devices, and advanced analytical tools can change the scale and nature of privacy risks.**

* **From Isolated Records to Omnipresent Dossiers:** Historically, a purchase at a store was a localized, forgotten transaction. Today, plummeting storage costs and data aggregation tools (such as **Non-Obvious Relationship Awareness - NORA**) combine retail purchases, mobile GPS records, credit scores, and social media data into unified dossiers.
* **Autonomous Real-Time Profiling:** Exponentially increasing computing power enables machine learning algorithms to analyze camera feeds in real time, turning routine retail shopping into an active biometric interrogation.
* **Asymmetry of Information Power:** Massive corporations possess complete visibility into individual consumer vulnerabilities, while the consumer has zero visibility into how algorithms manipulate their choices.

**(c) Recommend measures the company should take to ensure that emerging technologies are used responsibly and do not unnecessarily harm customers.**

* **Ban or Heavily Restrict In-Store Biometrics:** Abandon facial recognition for routine marketing. If used strictly for high-security theft prevention, store local mathematical hashes rather than raw biometric images and purge non-matched faces immediately.
* **Algorithmic Fairness Audits:** Conduct regular third-party audits of dynamic pricing engines to mathematically verify that pricing models do not discriminate based on socio-economic, racial, or regional proxies.
* **Zero-Knowledge Architecture & Encryption:** Encrypt all customer analytics data at rest and in transit using customer-controlled keys, preventing third-party cloud vendors or rogue employees from accessing raw data.

---

Domain 7: Ethical Analysis Frameworks and Principles
-----------------------------------------------------

Set 30: Ethical Analysis — Five-Step Method
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software engineer discovers that a proposed hospital application will share patient information with a commercial partner without obtaining appropriate permission. The project manager argues that the arrangement will reduce development costs and generate additional revenue.

**(a) Apply the five-step ethical analysis method to examine the situation.**

1. **Identify and Describe the Facts Clearly:** The hospital application architecture includes a data-sharing pipeline transmitting patient medical records to a commercial entity without patient knowledge or consent. The project manager defends this on cost-saving and commercial revenue grounds.
2. **Define the Conflict and Identify Higher-Order Values:** The conflict pits *Corporate Financial Benefit and Cost Reduction* against *Patient Confidentiality, Informed Consent, Medical Secrecy, and Legal Compliance (HIPAA/GDPR)*.
3. **Identify the Key Stakeholders:** Patients, hospital administration, software engineering team, commercial partner company, healthcare regulators, and the general public.
4. **Identify Reasonable Options:**
   * *Option 1:* Silently implement the commercial pipeline as ordered by management.
   * *Option 2:* Outright refuse, abandon the codebase, and leak the plans to the press.
   * *Option 3:* Formally refuse to implement unconsented sharing, present the severe legal/regulatory penalties, and architect an alternative: share strictly aggregated, anonymized, k-anonymity certified statistical data with explicit institutional board approval.
5. **Identify Potential Consequences:** Option 1 risks catastrophic regulatory fines, loss of hospital licensing, and patient harm. Option 3 protects patient rights, avoids regulatory liability, and provides commercial partner value ethically.

**(b) Identify the relevant facts, ethical issues, stakeholders, possible actions, and consequences that the engineer should consider before making a decision.**

* **Crucial Facts:** Medical data is legally classified as Special Category Data requiring explicit consent; commercial sale without consent breaches medical ethics and international law.
* **Core Ethical Issue:** Unconsented monetization of vulnerable patient health data.
* **Engineer's Stake:** Professional licensing, potential personal legal liability for knowing privacy violations, and duty under the ACM/IEEE Code of Ethics.

**(c) Recommend a course of action and justify it by considering professional responsibilities, patient privacy, organizational interests, and potential harm.**

* **Recommended Course of Action:** Refuse to build or deploy the unconsented data-sharing pipeline. Formally present a written memorandum to the project manager and hospital compliance officer citing privacy statutes (e.g., HIPAA) and the catastrophic financial liabilities of illegal medical data disclosure. Propose the privacy-preserving alternative (fully de-identified, k-anonymized research datasets under a formal Data Transfer Agreement). If management persists, escalate to the hospital's Chief Privacy Officer and legal counsel.
* **Justification:** Software professionals have an overriding moral and legal duty to protect user safety and confidentiality. Protecting patient privacy directly safeguards the organization from devastating lawsuits, criminal sanctions, and total brand destruction.

Set 31: Ethical Analysis — Case Study
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company develops a mobile application that collects users' photos, location histories, and browsing activities. The marketing department proposes selling this information to advertisers without clearly notifying users. One developer objects, while another argues that users accepted the terms and conditions.

**(a) Analyze the ethical dilemma using a systematic ethical analysis approach.**

* **Fact Verification:** The mobile app collects deeply personal artifacts (private photos, GPS tracks, web history). Marketing seeks third-party commercial sale. The legal defense relies on pre-checked or vague terms and conditions.
* **Value Conflict:** Commercial revenue maximization vs. User autonomy, transparency, and the fundamental right to privacy.
* **Evaluation of the "Terms and Conditions" Argument:** Long, convoluted boilerplate terms do not constitute genuine **informed consent**. Hiding the commercial sale of personal photos in legal fine print is deceptive and ethically bankrupt.

**(b) Examine the arguments of both developers and explain how transparency, informed consent, privacy, and proportionality should influence the decision.**

* **Objecting Developer's Stance (Ethically Sound):** Recognizes that secretly harvesting and monetizing private photos and locations violates user trust and basic dignity.
* **Complying Developer's Stance (Flawed Legalism):** Relies on a legal loophole ("they signed the Terms") to bypass moral responsibility. Legal compliance is not synonymous with ethical conduct.
* **Guiding Principles:**
  * *Transparency:* The app must state in plain, prominent language exactly what is shared with advertisers.
  * *Informed Consent:* Data sale must require an explicit, unbundled **opt-in** toggle.
  * *Proportionality:* The data collected must be strictly proportional to app functionality. A utility app has zero legitimate justification to collect personal photo libraries.

**(c) Recommend an ethically responsible solution and explain how the company should communicate its data practices to users.**

* **Ethical Solution:**
  1. Immediately reject the sale of sensitive personal photos and continuous location histories.
  2. Limit advertising data collection strictly to non-identifiable, aggregated in-app behavioral categories.
  3. Require explicit, affirmative opt-in consent before any data is processed for ad personalization.
* **User Communication Strategy:** Implement a "Just-in-Time" privacy notice—when a feature requests data access, display a clean modal explaining why the data is needed, who sees it, and how to revoke permission anytime via app settings.

Set 32: Six Candidate Ethical Principles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software company develops a facial recognition system for a university campus. The system may improve campus security, but it may also identify students incorrectly and store sensitive biometric information.

**(a) Evaluate the proposal using any four of the following candidate ethical principles: autonomy, harm, rights, justice, utility, and common good.**

1. **Autonomy:** Storing biometric faces and tracking students across campus without explicit consent strips individuals of their autonomy, forcing permanent surveillance as a condition of pursuing higher education.
2. **Harm (Non-Maleficence / Least Harm Rule):** If the system exhibits false-positive matches, innocent students face false accusations, wrongful detentions, academic disruption, and severe emotional distress. Storing biometric data creates permanent identity theft harm if the database is breached.
3. **Rights:** Violates the fundamental human right to privacy, freedom of peaceful assembly, and the right to be free from unreasonable institutional surveillance.
4. **Justice:** If facial recognition error rates are significantly higher for racial minorities, women, or international students, the system inflicts an unjust, unequal burden of scrutiny on protected student groups.

**(b) Explain how applying the principles of justice and harm may lead to different considerations when evaluating false identification and unequal error rates among student groups.**

* **Principle of Harm:** Focuses on the aggregate quantum of damage—the severity of suffering experienced by an individual student subjected to wrongful detention, public humiliation, or security interrogation following a false-positive match.
* **Principle of Justice:** Focuses on the **fair distribution** of benefits and burdens. Even if the overall false-positive rate is low (e.g., 1%), if that 1% falls predominantly on minority student populations due to training dataset bias, the system violates fundamental justice by imposing systemic discrimination and institutional prejudice.

**(c) Recommend safeguards that balance campus safety with individual rights and the wider interests of the university community.**

* **Strict Prohibition of Autonomous Disciplinary Action:** Facial recognition matches must never trigger automated security intervention. It can serve only as an investigative aid subject to rigorous human review.
* **Locational Restriction:** Prohibit facial scanning in residential dormitories, dining halls, student health centers, and counseling facilities, restricting cameras strictly to public perimeter gates.
* **Biometric Ephemerality:** Immediately delete facial image captures of unmatched individuals in real time; never build a permanent historical transit log of student movements.
* **Algorithmic Accuracy & Bias Testing:** Require rigorous, independent third-party demographic parity audits before deployment, shutting down the system if error rates diverge across student demographics.

---

Domain 8: Digital Tracking, Responsibility, and Intellectual Property
---------------------------------------------------------------------

.. legacy-anchor:: set-33-how-can-websites-track-users

Set 33: Website Tracking Mechanisms
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
An online retailer displays advertisements based on the products a customer viewed on other websites. The customer is unaware of how the advertisements are personalized.

**(a) Explain how websites can track users through cookies, tracking pixels, browser fingerprinting, and third-party tracking technologies.**

* **Third-Party Cookies:** Small text files placed on a user's browser by an ad-tech domain embedded across thousands of websites. As the user navigates the web, the third-party cookie reports browsing activity back to a centralized tracking server.
* **Tracking Pixels (Web Beacons):** Transparent 1x1 pixel image files embedded in webpages or marketing emails. Loading the pixel sends an HTTP request containing the user's IP address, device type, timestamp, and referring URL to the tracking network.
* **Browser Fingerprinting:** An advanced tracking method that queries the browser for subtle hardware and configuration parameters (screen resolution, installed fonts, GPU renderer, audio API signatures, user-agent). Combining these parameters yields a unique mathematical hash that tracks users across sessions without cookies.
* **Third-Party Analytics SDKs & Scripts:** Embedded JavaScript libraries (e.g., social media share widgets, free font libraries) that execute client-side code to harvest user behavior and link browsing sessions to real-world identities.

**(b) Analyze the privacy implications of combining browsing history, location information, and purchase records to create detailed user profiles.**

* **Deanonymization & Behavioral Dossiers:** Aggregating disparate data points strips away anonymity, allowing data brokers to identify individual users by name, home address, and employer.
* **Predictive Vulnerability Exploitation:** Combining purchase history with late-night web browsing and geolocation can reveal intimate personal secrets: undisclosed medical diagnoses, debt, political affiliations, addictions, or relationship crises.
* **Discriminatory Targeting & Price Gouging:** Retailers use comprehensive profiles to execute dynamic price discrimination, charging higher prices to users perceived to have higher income or urgent need.

**(c) Recommend measures website operators should adopt to provide transparency and protect users' privacy, and explain how users can reduce unwanted tracking.**

* **Measures for Website Operators:**
  * Adopt a strict **Privacy-by-Default** stance: do not fire marketing trackers until the user gives explicit, affirmative opt-in consent via a standardized cookie banner.
  * Eliminate obscure third-party data broker scripts, replacing them with privacy-preserving, first-party aggregate analytics.
  * Clearly disclose all tracking technologies in an accessible, plain-English privacy policy.
* **Measures for Users:**
  * Use privacy-focused browsers with built-in third-party tracker blocking and fingerprinting randomization.
  * Install trusted content-blocking extensions (e.g., uBlock Origin) to block tracking pixels and ad-tech domains.
  * Utilize Private/Incognito browsing windows and virtual private networks (VPNs) to mask IP addresses during sensitive browsing.

Set 34: Cyberbullying and Digital Responsibility
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A student posts a classmate's photograph and personal information on social media without permission. Other students publish insulting comments and repeatedly share the post across different platforms.

**(a) Analyze the ethical and social problems associated with the incident.**

* **Ethical Violations:**
  * Severe breach of privacy and consent through unauthorized publication of private photographs and personal data (doxxing).
  * Direct violation of the Kantian categorical imperative: treating a fellow human being merely as an object of public ridicule and collective cruelty.
* **Social and Psychological Ramifications:**
  * Digital amplification and permanent archiving of abuse can cause catastrophic psychological trauma, depression, academic withdrawal, and suicide risk.
  * Normalization of online mob harassment and toxic digital culture within the academic community.

**(b) Explain the responsibilities of the students involved, the university administration, and the social media platform in preventing further harm and addressing the incident.**

* **Students Involved:** The original poster must immediately delete the content and issue an apology. Bystanders have a moral duty to refrain from sharing or commenting, report the abusive posts, and actively support the victim.
* **University Administration:** Must enforce the Student Code of Conduct, provide immediate psychological counseling and academic accommodation to the victim, conduct a fair disciplinary investigation, and implement digital responsibility education.
* **Social Media Platform:** Must respond rapidly to abuse reports, take down the defamatory posts and personal information under harassment policies, suspend offending accounts, and block hash signatures of the image to prevent re-uploads.

**(c) Recommend appropriate measures to support the affected student, preserve relevant evidence, report abusive content, and prevent similar incidents.**

* **Immediate Support & Protection:** Provide confidential access to campus mental health counselors, academic leave or extensions, and assigned faculty advocates.
* **Evidence Preservation:** Take authenticated screenshots capturing the abusive posts, comments, timestamps, URLs, and user handles before content is altered or deleted.
* **Reporting Protocols:** Submit formal reports to the social media platform's safety center, file a disciplinary complaint with the university judicial board, and contact local cybercrime law enforcement if threats of physical violence or doxxing occurred.
* **Preventive Education:** Integrate digital ethics, media literacy, and anti-cyberbullying modules into student orientation and academic curricula.

Set 35: Intellectual Property Rights
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software development company uses code, images, and interface designs collected from the Internet to reduce the cost of developing a commercial application. The team does not verify ownership or licensing conditions.

**(a) Analyze the ethical and legal concerns associated with this practice.**

* **Legal Concerns:**
  * *Copyright Infringement:* Code, graphic assets, and UI illustrations are protected by copyright law from the moment of creation. Copying them into a commercial product without a valid license constitutes willful copyright infringement.
  * *Injunctions & Statutory Damages:* The company faces severe legal liability, including court-ordered recalls of the software, impounding of profits, and heavy statutory financial damages.
  * *Contamination of Proprietary Code (Copyleft Infection):* If copied code originates from a GPL (General Public License) repository, the company may be legally compelled to open-source its entire commercial codebase.
* **Ethical Concerns:**
  * Violation of the **Ethical "No Free Lunch" Rule**: assuming that because something is on the Internet, it is free to take.
  * Free-riding on the labor and creativity of authors without attribution or compensation, violating intellectual property norms.

**(b) Explain how copyright, patents, and trademarks protect different forms of intellectual property, using suitable software-related examples.**

* **Copyright:** Protects the original *expression* of ideas in source code, documentation, audio, and visual assets (e.g., protects the specific lines of code in the Linux kernel or the graphical art in a mobile game).
* **Patent:** Protects novel, useful, and non-obvious *inventions, algorithms, or functional methods* (e.g., a patented data compression algorithm or an innovative biometric authentication protocol), preventing others from implementing the functional method even if they write original code.
* **Trademark:** Protects *brand identity, logos, and distinctive trade dress* (e.g., the name "Android", the Apple logo, or Microsoft Windows branding), preventing competitors from using confusingly similar names or iconography.

**(c) Recommend a responsible procedure for obtaining, documenting, and using third-party code and digital content in the application.**

1. **Software Bill of Materials (SBOM) & Inventory Audit:** Maintain an automated catalog of every open-source library, code snippet, font, and graphic asset used in the codebase.
2. **Automated License Scanning in CI/CD:** Integrate automated dependency license checkers (e.g., FOSSA, Snyk) into the build pipeline to automatically block prohibited licenses (e.g., AGPL/GPL in closed proprietary apps).
3. **Formal Procurement & Commercial Licensing:** For all third-party media, icons, and UI kits, purchase legitimate commercial licenses and securely archive proof of purchase and license terms.
4. **Attribution & Notice Management:** Automatically compile an in-app "Third-Party Software and Legal Notices" screen satisfying all attribution requirements of MIT, Apache 2.0, and BSD licenses.

Set 36: Three Major Forms of Intellectual Property
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A technology startup develops a new authentication mechanism, creates an original software application, and launches a product under a distinctive brand name.

**(a) Explain how patents, copyrights, and trademarks may protect the different assets.**

* **Patents (The Authentication Mechanism):** If the new authentication mechanism represents a novel, non-obvious, and technically functional process (e.g., a cryptographic handshake protocol or behavioral biometric authentication technique), the startup can file a utility patent granting a 20-year exclusive legal monopoly over the underlying functional method.
* **Copyrights (The Original Software Application):** Automatically protects the original source code, compiled binaries, database schema definitions, user documentation, and graphic design layouts against direct copying, reproduction, or distribution.
* **Trademarks (The Distinctive Brand Name):** Registering the product name, company logo, and brand slogans with trademark authorities grants exclusive rights to use that branding in commerce, preventing competitors from diluting the brand or confusing customers.

**(b) The startup discovers that another company has copied its software code and is using a confusingly similar product name. Analyze which forms of intellectual property protection may be relevant to each issue.**

* **Issue 1: Copied Software Code:**
  * *Relevant Protection:* **Copyright Infringement.**
  * *Action:* The startup can file a copyright infringement lawsuit, issue a DMCA takedown notice to hosting providers, and obtain an injunction requiring the infringer to cease distribution and pay damages for copied code blocks.
* **Issue 2: Confusingly Similar Product Name:**
  * *Relevant Protection:* **Trademark Infringement and Unfair Competition.**
  * *Action:* The startup can issue a cease-and-desist letter and sue for trademark infringement, proving that the competitor's name creates a "likelihood of consumer confusion" in the marketplace.

**(c) Explain why the startup should assess ownership, licensing, and protection requirements before commercializing its product.**

* **Securing Investor Valuation & Capital:** Venture capitalists and acquirers perform rigorous IP due diligence. Unclear IP ownership or unverified open-source contamination destroys company valuation.
* **Preventing "Freedom to Operate" Lawsuits:** Conducting patent and trademark searches early ensures the startup is not unwittingly infringing on pre-existing competitor patents, avoiding catastrophic mid-launch injunctions.
* **Securing Clean Chain of Title:** Ensure all founders, employees, and contract developers sign formal Intellectual Property Assignment Agreements, legally confirming that all created code belongs to the startup entity rather than individual engineers.

---

Domain 9: Societal and Political Dimensions of Technology
---------------------------------------------------------

Set 37: Social Impact of Information Systems
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company introduces an automated recruitment system that screens job applicants using their qualifications, employment history, and recorded interview responses. The system reduces processing time but may disadvantage applicants whose backgrounds differ from those represented in the training data.

**(a) Analyze the potential social impacts.**

* **Perpetuation of Historical Discrimination:** Machine learning models trained on historical hiring data learn to favor demographics historically overrepresented in the company, algorithmically penalizing qualified women, older workers, and racial minorities.
* **Erosion of Social Mobility:** Systemic algorithmic bias creates invisible barriers that lock underrepresented groups out of high-paying career opportunities.
* **Dehumanization of the Hiring Process:** Reducing human character, potential, and lived experience to opaque computer vision facial analysis scores and keyword matching diminishes human dignity.

**(b) Explain how automation can influence employment opportunities, fairness, accessibility, and the distribution of decision-making power.**

* **Employment Opportunities:** Biased algorithmic filtering can instantly discard thousands of viable applicants before any human recruiter ever views their resume.
* **Fairness & Due Process:** Automated systems operate as "black boxes"—rejected applicants receive zero meaningful explanation or recourse to correct misinterpretations.
* **Accessibility:** Video interview analysis algorithms analyzing tone of voice, cadence, and facial expressions unfairly penalize neurodivergent applicants, non-native speakers, or individuals with speech impairments.
* **Distribution of Power:** Shifts institutional power away from experienced human HR professionals to third-party proprietary algorithm vendors.

**(c) Recommend measures to evaluate the system for bias and ensure that applicants have appropriate opportunities to challenge unfair decisions.**

* **Pre-Deployment Demographic Parity Auditing:** Conduct rigorous algorithmic bias audits (e.g., verifying compliance with the EEOC's Four-Fifths Rule across gender, age, and ethnicity cohorts).
* **Human-in-the-Loop Oversight:** Prohibit the system from making final rejection decisions; use automation strictly to score and surface relevant qualifications, requiring human recruiters to review applications before elimination.
* **Explainable AI (XAI) & Feedback:** Provide rejected candidates with clear, transparent summaries of the concrete criteria (e.g., specific missing certifications or years of experience) that influenced the score.
* **Formal Appeal & Alternative Evaluation Channels:** Establish an accessible mechanism allowing candidates to appeal an automated score and request an in-person or alternative human review.

Set 38: Political Dimensions of Information Systems
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A government agency plans to introduce a centralized digital identity platform that allows several departments to access citizens' identity information. Supporters argue that it will improve public services, while critics fear surveillance and misuse of personal information.

**(a) Analyze the political concerns associated with the proposal.**

* **Consolidation of Total State Surveillance:** Centralizing tax, health, criminal, electoral, and financial records into a single identity token gives the state unprecedented capacity to monitor and track citizen lives.
* **Chilling Effect on Dissent and Civil Liberties:** Authoritarian administrations can weaponize centralized identity systems to freeze bank accounts, revoke travel rights, or deny social benefits to political opponents, activists, and journalists.
* **Mission Creep:** Platforms introduced for benign administrative efficiency inevitably expand into law enforcement surveillance, border policing, and commercial data monetization.

**(b) Explain how information access, institutional power, public accountability, and citizens' rights may be affected by the system.**

* **Institutional Power Imbalance:** Radically concentrates power in government ministries while reducing citizen agency and transparency.
* **Vulnerability of Citizens' Rights:** A single database error or security identity theft event can disenfranchise a citizen from all public services—healthcare, voting, pensions, and banking—simultaneously.
* **Public Accountability Deficits:** Without strict oversight, government agencies operate surveillance systems behind classified state-security exemptions, avoiding parliamentary or judicial scrutiny.

**(c) Recommend governance and oversight mechanisms that can help balance administrative efficiency with civil liberties and public trust.**

* **Independent Citizen Privacy Ombudsman:** Establish an autonomous, non-partisan oversight commission with subpoena power to audit government data access logs and investigate citizen complaints.
* **Cryptographic Decentralization & Purpose Limitation:** Architect the platform so data remains federated across departments rather than pooled in a monolithic warehouse. Enforce cryptographic tokenization where health ministries cannot view tax data, and police cannot query databases without a signed judicial warrant.
* **Strict Legislative Safeguards:** Pass comprehensive digital identity statutes legally prohibiting private-sector data sharing, commercial monetization, or warrantless surveillance, backed by strict criminal penalties for official misuse.

---

Domain 10: Advanced Applied Scheduling and Governance
------------------------------------------------------

Set 39: Project Control and Gantt Scheduling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company plans to launch a digital payment application. The activities and estimated durations are shown below:

.. list-table:: Digital Payment Application Schedule Network
   :header-rows: 1
   :widths: 20 40 20 20

   * - Activity
     - Description
     - Duration (days)
     - Predecessor(s)
   * - A
     - Requirements analysis
     - 4
     - —
   * - B
     - Interface design
     - 3
     - A
   * - C
     - Database design
     - 5
     - A
   * - D
     - Payment module development
     - 6
     - B, C
   * - E
     - Security testing
     - 4
     - D
   * - F
     - Deployment
     - 2
     - E

**(a) Construct a Gantt chart using early-start scheduling and determine the planned completion time.**

* **Early-Start Schedule Breakdown:**
  * **Activity A (Days 1–4):** Starts Day 1, finishes end of Day 4 (Duration: 4 days).
  * **Activity B (Days 5–7):** Starts Day 5, finishes end of Day 7 (Duration: 3 days).
  * **Activity C (Days 5–9):** Starts Day 5, finishes end of Day 9 (Duration: 5 days).
  * **Activity D (Days 10–15):** Must wait for :math:`\max(\text{EF}_B, \text{EF}_C) = \max(7, 9) = \text{Day } 9`. Starts Day 10, finishes end of Day 15 (Duration: 6 days).
  * **Activity E (Days 16–19):** Starts Day 16, finishes end of Day 19 (Duration: 4 days).
  * **Activity F (Days 20–21):** Starts Day 20, finishes end of Day 21 (Duration: 2 days).
* **Planned Project Completion Time:** **21 days**.

**(b) After the first month, the database design activity is delayed by two days. Explain how the project manager should compare actual progress with the baseline schedule and determine whether the completion date is affected.**

* **Critical Path Analysis:**
  * Path 1 (A → B → D → E → F): :math:`4 + 3 + 6 + 4 + 2 = 19 \text{ days}` (Activity B has 2 days of float).
  * Path 2 (A → C → D → E → F): :math:`4 + 5 + 6 + 4 + 2 = 21 \text{ days}` (Critical Path).
* **Impact of Delay:**
  * Activity C is on the **Critical Path** (:math:`\text{Float} = 0`).
  * A 2-day delay in Activity C (duration expanding from 5 to 7 days, finishing Day 11) pushes the start of Activity D from Day 10 to Day 12.
  * Because Activity C has zero float, this delay cascades directly downstream through D, E, and F, slipping the final project completion date from Day 21 to **Day 23**.
  * Total project duration is delayed by exactly **2 days**.

**(c) Recommend appropriate control actions if the delay threatens the planned release date.**

* **Schedule Crashing on Downstream Critical Tasks:** Crash downstream critical tasks that possess cost-effective labor elasticity—such as adding senior developers or authorizing overtime on Activity D (Payment Module Development) or Activity E (Security Testing) to recover the 2 lost days.
* **Fast-Tracking:** Overlap Activity D and Activity E by beginning security testing on completed payment sub-modules concurrently with final development rather than waiting for 100% code completion.
* **Review Activity B Resources:** Since Activity B finished on Day 7, reallocate the interface designers to assist in preparing UI test assets to accelerate testing.

Set 40: PERT and Critical Path Analysis
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software company plans to develop an online booking system. The following activity estimates are given in days:

.. list-table:: Online Booking System Duration Estimates
   :header-rows: 1
   :widths: 25 30 15 15 15

   * - Activity
     - Predecessor(s)
     - :math:`O`
     - :math:`M`
     - :math:`P`
   * - A
     - —
     - 2
     - 3
     - 4
   * - B
     - A
     - 3
     - 4
     - 5
   * - C
     - A
     - 2
     - 4
     - 6
   * - D
     - B
     - 4
     - 5
     - 6
   * - E
     - B, C
     - 3
     - 5
     - 7
   * - F
     - D, E
     - 2
     - 3
     - 4

**(a) Calculate the expected time for every activity using the PERT formula.**

* **Activity A:** :math:`\text{TE}_A = \frac{2 + 4(3) + 4}{6} = \frac{18}{6} = \mathbf{3.0} \text{ days}`
* **Activity B:** :math:`\text{TE}_B = \frac{3 + 4(4) + 5}{6} = \frac{24}{6} = \mathbf{4.0} \text{ days}`
* **Activity C:** :math:`\text{TE}_C = \frac{2 + 4(4) + 6}{6} = \frac{24}{6} = \mathbf{4.0} \text{ days}`
* **Activity D:** :math:`\text{TE}_D = \frac{4 + 4(5) + 6}{6} = \frac{30}{6} = \mathbf{5.0} \text{ days}`
* **Activity E:** :math:`\text{TE}_E = \frac{3 + 4(5) + 7}{6} = \frac{30}{6} = \mathbf{5.0} \text{ days}`
* **Activity F:** :math:`\text{TE}_F = \frac{2 + 4(3) + 4}{6} = \frac{18}{6} = \mathbf{3.0} \text{ days}`

**(b) Construct the PERT network and calculate ES, EF, LS, and LF for each activity.**

* **Forward Pass (Early Times):**
  * **A:** :math:`\text{ES} = 0`, :math:`\text{EF} = 0 + 3 = 3`
  * **B (pred A):** :math:`\text{ES} = 3`, :math:`\text{EF} = 3 + 4 = 7`
  * **C (pred A):** :math:`\text{ES} = 3`, :math:`\text{EF} = 3 + 4 = 7`
  * **D (pred B):** :math:`\text{ES} = 7`, :math:`\text{EF} = 7 + 5 = 12`
  * **E (pred B, C):** :math:`\text{ES} = \max(\text{EF}_B, \text{EF}_C) = \max(7, 7) = 7`, :math:`\text{EF} = 7 + 5 = 12`
  * **F (pred D, E):** :math:`\text{ES} = \max(\text{EF}_D, \text{EF}_E) = \max(12, 12) = 12`, :math:`\text{EF} = 12 + 3 = 15`

* **Backward Pass (Late Times):**
  * **F:** :math:`\text{LF} = 15`, :math:`\text{LS} = 15 - 3 = 12`
  * **E (successor F):** :math:`\text{LF} = 12`, :math:`\text{LS} = 12 - 5 = 7`
  * **D (successor F):** :math:`\text{LF} = 12`, :math:`\text{LS} = 12 - 5 = 7`
  * **C (successor E):** :math:`\text{LF} = 7`, :math:`\text{LS} = 7 - 4 = 3`
  * **B (successors D, E):** :math:`\text{LF} = \min(\text{LS}_D, \text{LS}_E) = \min(7, 7) = 7`, :math:`\text{LS} = 7 - 4 = 3`
  * **A (successors B, C):** :math:`\text{LF} = \min(\text{LS}_B, \text{LS}_C) = \min(3, 3) = 3`, :math:`\text{LS} = 3 - 3 = 0`

**(c) Determine the critical path, critical activities, and total expected project duration. Explain how the result can help the project manager prioritize monitoring activities.**

* **Path Durations:**
  * Path 1: :math:`\text{A} \rightarrow \text{B} \rightarrow \text{D} \rightarrow \text{F} = 3 + 4 + 5 + 3 = 15 \text{ days}`
  * Path 2: :math:`\text{A} \rightarrow \text{B} \rightarrow \text{E} \rightarrow \text{F} = 3 + 4 + 5 + 3 = 15 \text{ days}`
  * Path 3: :math:`\text{A} \rightarrow \text{C} \rightarrow \text{E} \rightarrow \text{F} = 3 + 4 + 5 + 3 = 15 \text{ days}`
* **Critical Path Determination:** **All three paths are Critical Paths!**
* **Total Expected Project Duration:** **15 days**.
* **Float Analysis:** Every single activity in the project (:math:`\text{A, B, C, D, E, F}`) has a **Total Float of 0**.
* **Management Implication:** This is a **highly critical, zero-slack project network**. The project manager cannot prioritize one task over another because a delay in *any* single activity will inevitably push back the overall launch date. The manager must monitor every work stream daily and secure contingency staffing across the board.

Set 41: Project Failure and Recovery
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A software company is developing a digital banking system. Requirements are frequently misunderstood, project estimates are unrealistic, and important security testing is postponed until the final month.

**(a) Analyze the major causes of potential project failure.**

* **Requirements Ambiguity & Volatility:** Misunderstood specifications indicate poor stakeholder elicitation and lack of formal sign-off, resulting in architectural rework.
* **Unrealistic Estimation:** Setting arbitrary deadlines without empirical team velocity forces corner-cutting.
* **Postponing Security Testing ("Big Bang" Testing):** Deferring security penetration and compliance testing to the final month is a catastrophic antipattern. Security flaws uncovered late often demand fundamental architectural rewrites (e.g., authentication protocol changes, schema re-encryption) that cannot be completed within a month.

**(b) The project is now behind schedule and has exceeded its approved budget. Explain how the project manager should reassess scope, resources, schedule, risks, and quality before preparing a recovery plan.**

* **Scope Triage (MoSCoW):** Descope non-essential banking features (e.g., promotional reward points, foreign exchange converters) and concentrate strictly on core regulatory account transfers and authentication.
* **Quality & Security Baseline:** Refuse to compromise on security audits. Conduct an immediate security scan of existing modules to identify foundational vulnerabilities.
* **Schedule Re-Baselining:** Discard the invalid initial schedule and build an empirical PERT/CPM schedule based on actual defect fix rates and developer velocity.
* **Risk Re-Assessment:** Identify catastrophic risks (e.g., failing regulatory banking inspection) and establish contingency buffers.

**(c) Recommend measures that can prevent similar problems in future projects and explain how lessons learned should be documented.**

* **Shift-Left Security & Testing:** Integrate automated security scanning (SAST/DAST) and continuous integration test suites into daily commits from Sprint 1.
* **Formal Lessons Learned Repository:** Conduct a blameless post-mortem with developers, QA, and business analysts. Document root causes, estimation variances, and corrective actions in an accessible corporate knowledge base to inform future project charters.

Set 42: Project Feasibility and Cost-Benefit Comparison
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A university is deciding whether to develop its own attendance application or purchase an existing commercial product. The custom solution requires higher initial development costs, while the commercial product involves recurring subscription fees and customization limitations.

**(a) Explain how the university should compare the alternatives.**

* **Build vs. Buy Evaluation:** Compare Total Cost of Ownership (TCO) across a 5-year operating horizon, evaluating upfront capital expenditure (CapEx) against recurring operational subscription fees (OpEx).
* **Strategic Alignment:** Assess whether attendance tracking is a unique strategic differentiator requiring bespoke tailoring or a standardized administrative utility easily satisfied by commercial off-the-shelf (COTS) software.
* **Integration Feasibility:** Evaluate whether the commercial product's APIs support seamless integration with the university's legacy SIS without expensive middleware.

**(b) Identify the tangible and intangible costs and benefits associated with both options. Explain how payback period, ROI, or NPV could support the decision.**

* **Custom In-House Build:**
  * *Tangible:* High upfront developer salaries (CapEx), low recurring server hosting fees (OpEx).
  * *Intangible:* Complete architectural control, perfect fit with university rules, zero vendor lock-in.
* **Commercial SaaS Purchase:**
  * *Tangible:* Low initial setup fee, high recurring annual per-student subscription fees.
  * *Intangible:* Immediate deployment speed, vendor-managed security patches, but frustration from customization limitations.
* **Financial Decision Support:** Calculate **NPV** for both options over 5 years. If the present value of 5 years of commercial subscription fees exceeds the initial build cost plus hosting, in-house development is financially superior.

**(c) Recommend additional factors the university should examine before making the final investment decision, including stakeholder requirements, privacy, integration, and long-term maintenance.**

* **Data Sovereignty and Privacy:** Storing sensitive student biometric and location data in a commercial vendor's cloud may violate student privacy policies or national data residency laws.
* **Long-Term Support Vulnerability:** In-house development introduces key-person risk if the lead developer graduates or resigns; commercial software guarantees ongoing vendor SLAs.
* **Upgrade and Scaling Costs:** Evaluate how each option behaves as student enrollment expands by 20% over five years.

---

Domain 11: Applied Ethics and Stakeholder Negotiations
------------------------------------------------------

Set 43: Stakeholder Conflict and Project Objectives
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A hospital plans to introduce an electronic patient record system. Doctors want rapid access to patient histories, administrators prioritize cost reduction, and patients demand stronger privacy protection.

**(a) Analyze the stakeholder interests and identify potential conflicts.**

* **Doctors:** Need rapid, unhindered emergency record access with minimal login friction or multi-step authentication delays during clinical care.
* **Administrators:** Seek lower infrastructure and licensing costs, streamlined billing integration, and minimal legal liability.
* **Patients:** Demand strict medical confidentiality, detailed audit logging, and zero unauthorized sharing of sensitive diagnoses.
* **Conflicts:** Fast emergency access (Doctors) conflicts with rigorous multi-factor authentication and role-based access control (Patients/Privacy). Budget cutting (Administrators) conflicts with implementing advanced cryptographic privacy safeguards and redundant high-speed infrastructure.

**(b) Formulate a SMART objective for the project that reflects measurable improvements in record access while maintaining appropriate privacy safeguards.**

* *"Deploy a secure, role-based Electronic Health Record (EHR) system across all hospital departments within 9 months, achieving emergency patient chart retrieval in under 2 seconds, full HIPAA/GDPR regulatory encryption compliance, zero unauthorized record breaches, and an automated break-glass emergency access protocol audited within 24 hours."*

**(c) Explain how the project manager can negotiate competing priorities and monitor whether the final system satisfies the agreed objectives.**

* **Negotiation via "Break-Glass" Protocols:** Satisfy doctors' emergency speed needs and patients' privacy rights by implementing single-tap biometric logins paired with a "Break-Glass" emergency override that grants instantaneous access during life-threatening crises while generating an immutable security audit alert for compliance review.
* **Objective Verification:** Track metrics during UAT—record retrieval latency, cryptographic access audit pass rates, and administrative billing accuracy.

Set 44: Ethical Decision-Making and Candidate Principles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A social networking company develops an algorithm that recommends content to maximize user engagement. Internal testing reveals that the algorithm may promote humiliating posts about individual students and intensify cyberbullying.

**(a) Apply any four of the six candidate ethical principles—autonomy, harm, rights, justice, utility, and common good—to evaluate the company's decision to deploy the algorithm.**

1. **Harm (Least Harm Principle):** Deploying an algorithm known to amplify humiliating content directly inflicts psychological trauma, depression, and self-harm on vulnerable students, violating the duty of non-maleficence.
2. **Rights-Based Ethics:** Violates the fundamental human right of individuals to personal safety, psychological well-being, and freedom from targeted harassment and defamation.
3. **Common Good:** Degrades the digital social environment into a hostile space, poisoning public discourse and eroding community mental health solely for private commercial engagement metrics.
4. **Utilitarianism (Greatest Net Utility):** The short-term commercial utility (advertising clicks for the company) is vastly outweighed by the widespread emotional suffering and social harm inflicted on hundreds of victimized students.

**(b) Explain how the company should balance the benefits of personalized content against potential harm to users and the wider community.**

* **Ethical Safety as an Inviolable Constraint:** Content personalization must operate within the boundaries of public safety. Engagement metrics cannot serve as an optimization target if the content involves harassment, hate speech, or non-consensual personal degradation.
* **Demoting Virality of Hostile Content:** Algorithmic architectures must incorporate content toxicity classifiers that automatically down-rank and suppress humiliating posts, eliminating financial incentives for engagement generated through cruelty.

**(c) Recommend changes to the algorithm, reporting mechanisms, and content moderation policies that could reduce the ethical risks.**

* **Algorithmic Down-Ranking:** Retrain the recommendation model to optimize for *well-being and constructive interaction* rather than raw clicks, aggressively down-ranking content flagged for personal insults or targeted bullying.
* **Rapid-Response Reporting Mechanisms:** Provide a prominent, one-tap "Report Cyberbullying" button that prioritizes victim reports for human moderation review within 15 minutes.
* **Ephemeral Flagging & Protective Quarantine:** Automatically quarantine posts undergoing viral harassment spikes until human safety moderators verify compliance.

Set 45: Website Tracking and Intellectual Property
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A marketing company operates a website that tracks visitors through cookies and third-party analytics. It also uses photographs and software components from other websites without verifying their licenses.

**(a) Analyze the privacy and intellectual property concerns associated with the company's practices.**

* **Privacy Violations:** Secretly monitoring visitor behavior, generating behavioral profiles, and transmitting tracking data to third-party ad brokers without transparent disclosure violates GDPR, CCPA, and basic consumer privacy rights.
* **Intellectual Property Infringement:** Stealing commercial photographs and proprietary JavaScript components from external websites constitutes willful copyright infringement, exposing the company to statutory damages and commercial lawsuits.

**(b) Explain how user consent, transparent privacy notices, data minimization, copyright, and appropriate licensing can address the identified issues.**

* **Informed Consent & Privacy Notices:** Deploy a clear, unbundled consent banner enabling visitors to accept or reject tracking cookies before any analytics scripts fire.
* **Data Minimization:** Track only aggregate, anonymous page visit counts rather than individual user profiles and IP addresses.
* **Copyright Compliance & Licensing:** Immediately remove all unlicensed photos and scripts. Procure commercial stock image licenses and adopt verified open-source libraries governed by permissive licenses (MIT/Apache 2.0) with proper attribution.

**(c) Develop a set of practical recommendations for the company to improve its compliance and ethical responsibility.**

1. Conduct an immediate **Intellectual Property & Code Audit** to purge all pirated media and unlicensed software libraries.
2. Implement an automated **Dependency License Checker** in CI/CD pipelines to block unlicensed code commits.
3. Replace intrusive third-party cross-site trackers with privacy-preserving, first-party web analytics (e.g., Plausible or self-hosted Matomo).
4. Appoint an internal Compliance Lead to maintain legal notices and handle user data deletion requests.

Set 46: Project Life Cycle, Scheduling, and Control
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A government agency plans to introduce a digital document management system within ten months. The project requires requirements analysis, interface design, database development, migration, testing, and deployment.

**(a) Explain how the project life cycle and project management phases should be applied.**

* **Initiation (Month 1):** Publish the Project Charter, identify ministry stakeholders, assess security classification requirements, and establish legal document retention policies.
* **Planning (Months 2–3):** Construct the WBS, build the PERT/CPM schedule, plan legacy data extraction pipelines, and establish a security risk management register.
* **Execution (Months 4–7):** Code the document indexing engine, build accessible web interfaces, and configure secure storage backends.
* **Monitoring & Controlling (Continuous Months 2–10):** Monitor EVM metrics (CPI, SPI), track migration throughput, and audit security test results.
* **Closure (Months 9–10):** Execute user acceptance testing across government departments, deploy to production, train civil servants, and formalize operational handover.

**(b) Develop a suitable scheduling and control approach using milestones, a Gantt chart, resource allocation, and regular progress reviews. Explain how the project manager should respond if migration takes longer than planned.**

* **Milestone Schedule:**
  * *M1 (End Month 3):* Architecture & Schema Approved.
  * *M2 (End Month 6):* Core Indexing Engine Complete.
  * *M3 (End Month 7.5):* Legacy Document Migration Complete.
  * *M4 (End Month 9):* Security Audit & UAT Signed Off.
  * *M5 (End Month 10):* Agency Production Go-Live.
* **Corrective Response to Migration Delay:**
  * If migration slips, evaluate its float. Because document migration feeds directly into system-wide testing, it is on the critical path.
  * Immediately scale up automated cloud OCR extraction pipelines and reallocate backend developers to write multi-threaded migration scripts to accelerate throughput and recover lost time.

**(c) Identify the major risks that may affect project completion and explain how contingency planning and stakeholder communication can reduce their impact.**

* **Key Risks:** Corrupted or unreadable legacy documents, scope inflation from evolving public-sector regulations, and user resistance from government staff accustomed to physical paper files.
* **Mitigation & Contingency:** Maintain a 15% financial and schedule contingency reserve; engage department heads early through weekly progress demonstrations to ensure cultural buy-in and user adoption.

---

Domain 12: Comprehensive Capstone Scenarios
-------------------------------------------

Set 47: Integrated Ethics Case Study
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A university plans to introduce a smart campus platform that records student attendance, tracks campus entry through RFID, and analyzes online learning activities. Administrators expect improved security and academic performance, while students and teachers raise concerns about privacy, excessive monitoring, and possible misuse of collected information.

**(a) Analyze the ethical, social, and political concerns and apply the five moral dimensions to the case.**

* **Ethical, Social, and Political Analysis:**
  * *Ethical:* Strips students and faculty of personal privacy, forcing them into a pervasive digital panopticon without genuine consent.
  * *Social:* Normalizes constant institutional surveillance, degrades mutual trust between students and educators, and treats adult learners like suspects.
  * *Political:* Concentrates disciplinary authority in centralized administration, creating an asymmetric power balance with zero due process.
* **Application of the Five Moral Dimensions:**
  1. *Information Rights:* Unconsented recording of campus entry timestamps and online habits violates student information autonomy.
  2. *Property Rights:* Student behavioral and learning habit data is institutionalized and monetized without clear ownership boundaries.
  3. *Accountability & Control:* Lack of clarity on who is accountable if RFID logs leak or are abused by stalkers or unauthorized personnel.
  4. *System Quality:* Misclassifications by automated engagement algorithms can unfairly flag students for academic probation.
  5. *Quality of Life:* Constant campus surveillance induces severe stress, inhibits free expression, and destroys spontaneous campus life.

**(b) Apply the five-step ethical analysis method to recommend how the university should evaluate the proposed monitoring system before deployment.**

1. **Facts:** The proposed platform unifies physical entry tracking, classroom attendance, and digital learning activity into a single institutional database.
2. **Values Conflict:** Campus Security & Administrative Efficiency vs. Fundamental Privacy, Academic Freedom, and Student Dignity.
3. **Stakeholders:** Students, faculty, administration, campus security, parents, and IT staff.
4. **Options:** (1) Full deployment; (2) Complete cancellation; (3) Proportional, Privacy-Preserving Redesign (retain localized classroom attendance, eliminate continuous RFID movement tracking, and use LMS analytics strictly for aggregated pedagogical improvement).
5. **Consequences:** Option 3 protects campus safety while preserving privacy, earning broad stakeholder support.

**(c) Explain how the candidate ethical principles of autonomy, harm, justice, and common good can guide the university in developing an acceptable policy.**

* **Autonomy:** Mandate explicit student consent and provide clear visibility into all recorded data.
* **Harm:** Eliminate continuous physical geolocation tracking to prevent data leaks and stalking risks.
* **Justice:** Ensure automated attendance and analytics do not disproportionately penalize disadvantaged students who lack reliable personal devices.
* **Common Good:** Design campus technology to foster a vibrant, trusting intellectual community rather than an environment of paranoia.

Set 48: Integrated Project Planning and PERT
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company plans to migrate customer information from an old CRM database to a new cloud platform. The project must be completed within six months, and the team has limited resources.

Activity duration estimates in days:

.. list-table:: CRM Migration Activity Estimates
   :header-rows: 1
   :widths: 25 30 15 15 15

   * - Activity
     - Predecessor(s)
     - :math:`O`
     - :math:`M`
     - :math:`P`
   * - A: Data assessment
     - —
     - 2
     - 3
     - 4
   * - B: Extraction
     - A
     - 3
     - 4
     - 5
   * - C: Cleansing design
     - A
     - 2
     - 3
     - 4
   * - D: Data cleansing
     - B, C
     - 4
     - 6
     - 8
   * - E: Validation
     - D
     - 2
     - 3
     - 4
   * - F: Migration
     - E
     - 1
     - 2
     - 3

**(a) Formulate a SMART objective and identify the major resources, stakeholders, and project risks.**

* **SMART Objective:** *"Migrate 500,000 customer records from the legacy on-premise CRM to the cloud CRM within 6 months, staying within the $75,000 budget, achieving 99.99% data reconciliation accuracy, zero data loss, and under 4 hours of cutover system downtime."*
* **Major Resources:** Cloud migration engineers, database administrators, automated ETL software licenses, temporary cloud staging storage, and validation test scripts.
* **Stakeholders:** Sales representatives, customer support leads, compliance officers, and IT infrastructure managers.
* **Key Risks:** Legacy schema inconsistencies, data loss during extraction, cutover downtime overruns, and resource reassignments.

**(b) Calculate TE for each activity, construct the PERT network, and determine ES, EF, LS, and LF.**

* **Expected Times (:math:`\text{TE} = \frac{O + 4M + P}{6}`):**
  * **A:** :math:`\frac{2 + 4(3) + 4}{6} = \frac{18}{6} = \mathbf{3.0} \text{ days}`
  * **B:** :math:`\frac{3 + 4(4) + 5}{6} = \frac{24}{6} = \mathbf{4.0} \text{ days}`
  * **C:** :math:`\frac{2 + 4(3) + 4}{6} = \frac{18}{6} = \mathbf{3.0} \text{ days}`
  * **D:** :math:`\frac{4 + 4(6) + 8}{6} = \frac{36}{6} = \mathbf{6.0} \text{ days}`
  * **E:** :math:`\frac{2 + 4(3) + 4}{6} = \frac{18}{6} = \mathbf{3.0} \text{ days}`
  * **F:** :math:`\frac{1 + 4(2) + 3}{6} = \frac{12}{6} = \mathbf{2.0} \text{ days}`

* **Network Schedule Times:**
  * **A:** :math:`\text{ES} = 0, \text{EF} = 3; \quad \text{LS} = 0, \text{LF} = 3 \quad (\text{Float} = 0)`
  * **B (pred A):** :math:`\text{ES} = 3, \text{EF} = 7; \quad \text{LS} = 3, \text{LF} = 7 \quad (\text{Float} = 0)`
  * **C (pred A):** :math:`\text{ES} = 3, \text{EF} = 6; \quad \text{LS} = 4, \text{LF} = 7 \quad (\text{Float} = 1.0)`
  * **D (pred B, C):** :math:`\text{ES} = \max(7, 6) = 7, \text{EF} = 13; \quad \text{LS} = 7, \text{LF} = 13 \quad (\text{Float} = 0)`
  * **E (pred D):** :math:`\text{ES} = 13, \text{EF} = 16; \quad \text{LS} = 13, \text{LF} = 16 \quad (\text{Float} = 0)`
  * **F (pred E):** :math:`\text{ES} = 16, \text{EF} = 18; \quad \text{LS} = 16, \text{LF} = 18 \quad (\text{Float} = 0)`

**(c) Identify the critical path and explain how the project manager can use the network and project control system to monitor the migration and respond to delays.**

* **Critical Path:** **A → B → D → E → F**
* **Total Project Expected Duration:** **18.0 days**.
* **Activity Float:** Activity C has 1 day of float (:math:`\text{TF} = 1.0`).
* **Control Application:** The project manager must prioritize Extraction (B) and Cleansing (D) above all else. If Cleansing Design (C) slips by 1 day, it does not delay the project. If Extraction (B) slips by even 1 day, the entire migration schedule is delayed unless crashed.

Set 49: Integrated Conflict, Ethics, and Project Management
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A company is developing an employee productivity monitoring system. The HR department wants detailed activity tracking, the IT team recommends minimizing collected data, and senior management demands deployment within three months.

**(a) Analyze the conflict between the departments and recommend a constructive resolution strategy.**

* **Analysis of Conflict:** HR prioritizes granular managerial oversight; IT prioritizes data privacy, security compliance, and network bandwidth; Senior Management prioritizes aggressive delivery speed.
* **Resolution Strategy (Collaborating):** Facilitate a joint architecture workshop. Adopt a **Privacy-by-Design** compromise: track objective, high-level project milestones and aggregate active working hours, while strictly rejecting keystroke logging, webcam spying, and private URL tracking. This satisfies HR's productivity oversight, respects IT's security constraints, and slashes engineering complexity to easily meet management's 3-month launch window.

**(b) Explain how the project manager should establish a SMART objective, identify stakeholders, estimate the required resources, and prepare a schedule that accounts for privacy reviews and testing.**

* **SMART Objective:** *"Develop and deploy an aggregated employee work-management dashboard within 3 months, staying within the $50,000 budget, achieving full GDPR workplace compliance, zero capture of personal communication data, and passing formal security audits by Day 75."*
* **Schedule Integration:** Reserve weeks 9 and 10 explicitly for Independent Privacy Impact Assessments (DPIA) and security penetration testing before broad rollout.

**(c) Apply the five moral dimensions and any two candidate ethical principles to assess whether the proposed monitoring system should be deployed in its current form.**

* **Five Moral Dimensions Evaluation:** The system violates *Information Rights* (intrusive surveillance), damages *Quality of Life* (workplace paranoia), introduces *Accountability* risks (potential data leaks), and lacks *System Quality* (keystroke counts do not reflect intellectual output).
* **Candidate Principles:**
  * *Kant's Categorical Imperative:* If every enterprise secretly monitored every keystroke, all workplace trust and dignity would collapse.
  * *Golden Rule:* Executives and managers would not tolerate secret keystroke logging on their own laptops.
* **Verdict:** The system must **not** be deployed in its invasive form; it must be refactored into a transparent, aggregated work-management system.

Set 50: Comprehensive Project Management and Software Ethics Case
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario:**
A university plans to implement a cloud-based student information system within eight months and a fixed budget. The system will manage admissions, attendance, examination results, and student payments. Several departments have different expectations, the internal IT team has limited availability, and the management wants measurable improvements in administrative efficiency.

Activity duration estimates in days:

.. list-table:: Student Information System Activity Network
   :header-rows: 1
   :widths: 30 30 15 15 15

   * - Activity
     - Predecessor(s)
     - :math:`O`
     - :math:`M`
     - :math:`P`
   * - A: Requirements analysis
     - —
     - 2
     - 4
     - 6
   * - B: System design
     - A
     - 3
     - 4
     - 5
   * - C: Database development
     - A
     - 2
     - 5
     - 8
   * - D: Application development
     - B, C
     - 4
     - 6
     - 8
   * - E: System testing
     - D
     - 2
     - 3
     - 4
   * - F: Deployment
     - E
     - 1
     - 2
     - 3

**(a) Formulate a SMART project objective and analyze the project characteristics, major resources, stakeholders, and potential causes of project failure.**

* **SMART Objective:** *"Design, construct, and deploy a secure, cloud-hosted Student Information System within 8 months, adhering strictly to the $150,000 budget, that unifies admissions, attendance, grading, and tuition payments with 99.9% uptime, sub-second response times, and zero security vulnerabilities across 15,000 enrolled students."*
* **Project Characteristics:** Defined temporary lifespan (8 months), unique educational software deliverable, cross-departmental coordination, high technical complexity.
* **Key Stakeholders:** University registrars, faculty deans, finance officers, students, internal IT staff, and external payment processors.
* **Potential Causes of Failure:** Incomplete requirements from competing departments, overallocation of the limited internal IT team, unmanaged scope inflation, and postponing security audits.

**(b) Calculate TE for each activity, construct the PERT diagram, determine ES, EF, LS, and LF, and identify the critical path and total expected duration. Explain how a Gantt chart and project control cycle can support the project manager in monitoring the work.**

* **Expected Times (:math:`\text{TE} = \frac{O + 4M + P}{6}`):**
  * **A (Reqs):** :math:`\frac{2 + 4(4) + 6}{6} = \frac{24}{6} = \mathbf{4.0} \text{ days}`
  * **B (Design):** :math:`\frac{3 + 4(4) + 5}{6} = \frac{24}{6} = \mathbf{4.0} \text{ days}`
  * **C (Database):** :math:`\frac{2 + 4(5) + 8}{6} = \frac{30}{6} = \mathbf{5.0} \text{ days}`
  * **D (App Dev):** :math:`\frac{4 + 4(6) + 8}{6} = \frac{36}{6} = \mathbf{6.0} \text{ days}`
  * **E (Testing):** :math:`\frac{2 + 4(3) + 4}{6} = \frac{18}{6} = \mathbf{3.0} \text{ days}`
  * **F (Deploy):** :math:`\frac{1 + 4(2) + 3}{6} = \frac{12}{6} = \mathbf{2.0} \text{ days}`

* **Network Schedule Times:**
  * **A:** :math:`\text{ES} = 0, \text{EF} = 4; \quad \text{LS} = 0, \text{LF} = 4 \quad (\text{Float} = 0)`
  * **B (pred A):** :math:`\text{ES} = 4, \text{EF} = 8; \quad \text{LS} = 5, \text{LF} = 9 \quad (\text{Float} = 1.0)`
  * **C (pred A):** :math:`\text{ES} = 4, \text{EF} = 9; \quad \text{LS} = 4, \text{LF} = 9 \quad (\text{Float} = 0)`
  * **D (pred B, C):** :math:`\text{ES} = \max(8, 9) = 9, \text{EF} = 15; \quad \text{LS} = 9, \text{LF} = 15 \quad (\text{Float} = 0)`
  * **E (pred D):** :math:`\text{ES} = 15, \text{EF} = 18; \quad \text{LS} = 15, \text{LF} = 18 \quad (\text{Float} = 0)`
  * **F (pred E):** :math:`\text{ES} = 18, \text{EF} = 20; \quad \text{LS} = 18, \text{LF} = 20 \quad (\text{Float} = 0)`

* **Critical Path:** **A → C → D → E → F**
* **Total Expected Duration:** **20.0 days**.
* **Float:** Activity B has 1.0 day of total float.
* **Monitoring Integration:** The Gantt chart visually communicates milestone dependencies, while the Project Control Cycle compares EVM metrics against this 20-day critical path, detecting database bottlenecks early to allow timely resource leveling.

**(c) After development begins, the university requests additional student tracking features. Some proposed features involve collecting student location and online activity data, while the development team discovers that a requested interface includes copyrighted images without permission. Analyze the project management, social, political, privacy, and intellectual property issues. Apply the five-step ethical analysis method and recommend an appropriate course of action.**

* **Multi-Dimensional Issue Analysis:**
  * *Project Management:* Adding location tracking mid-development constitutes severe scope creep, jeopardizing the fixed 8-month deadline and budget.
  * *Privacy & Social:* Secretly tracking student locations and web sessions violates student autonomy and basic information rights, creating an oppressive institutional surveillance environment.
  * *Political:* Concentration of monitoring power without student consent risks campus-wide protests and student union boycotts.
  * *Intellectual Property:* Embedding copyrighted images without commercial licenses exposes the university to copyright lawsuits and statutory fines.
* **Application of the Five-Step Ethical Method:**
  1. *Identify Facts:* Mid-project requests introduce unconsented student surveillance and copyright infringement into the software build.
  2. *Define Conflict & Values:* Institutional Control & Cost Savings vs. Student Privacy, Legal Compliance, and Intellectual Property Law.
  3. *Identify Stakeholders:* Students, faculty, developers, administration, copyright holders, and university legal counsel.
  4. *Identify Options:* (1) Blindly implement all requests; (2) Reject all requests and stall development; (3) Propose a principled, managed compromise: formally reject covert tracking via scope change control, license legitimate graphic assets, and implement privacy-preserving attendance check-ins.
  5. *Evaluate Consequences:* Option 3 prevents legal liability, protects student rights, avoids copyright litigation, and preserves the delivery deadline.
* **Recommended Course of Action:**
  1. Formally refuse to implement covert location and browsing surveillance, citing national privacy regulations and student rights.
  2. Purge all unlicensed images from the UI repository, replacing them with properly licensed commercial assets or open-source graphics.
  3. Log the additional requested features as formal Change Requests, requiring institutional ethics board approval and extra budget/schedule allocations before any consideration for Phase 2 releases.

---

Related Topics
--------------

- :doc:`index` — Overview and recommended reading order for Project Management and Professional Ethics.
- :doc:`fundamentals` — Software project characteristics, SMART criteria, and team conflict management.
- :doc:`project_life_cycle` — Process groups, feasibility analysis, and project closure.
- :doc:`project_control_cycle` — Cybernetic feedback loops, EVM calculations, and variance analysis.
- :doc:`planning_estimation_and_risk` — WBS decomposition, CBA, PERT/CPM networks, and decision trees.
- :doc:`information_systems_ethics` — Laudon's Calm Pond model, five moral dimensions, and tracking technologies.
- :doc:`engineering_ethics_and_conduct` — The 5-step ethical analysis framework, candidate principles, and codes of conduct.

References
----------

- Hughes, B., & Cotterell, M. *Software Project Management*. McGraw-Hill.
- Project Management Institute. *A Guide to the Project Management Body of Knowledge (PMBOK Guide)*.
- Laudon, K. C., & Laudon, J. P. *Management Information Systems: Managing the Digital Firm*. Pearson.
- Martin, M. W., & Schinzinger, R. *Ethics in Engineering*. McGraw-Hill.
- Brooks, F. P. *The Mythical Man-Month: Essays on Software Engineering*. Addison-Wesley.
- Association for Computing Machinery. *ACM Code of Ethics and Professional Conduct*.
