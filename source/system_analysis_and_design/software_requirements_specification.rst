.. _software-requirements-specification:

Software Requirements Specification (SRS)
=========================================

A software requirements specification (SRS) states the behavior, interfaces,
data, quality targets, and constraints that a software system must satisfy. It
defines **what can be verified** before a team commits to **how to implement
it**. An SRS may be a versioned document or a maintained set of linked
requirements; its level of formality depends on the project and its obligations.

Start with :doc:`system analysis <system_analysis>` to identify the problem,
stakeholders, and system boundary. Use this guide to turn the findings into a
reviewable specification, then continue to :doc:`system modeling <modeling>`
(formalizing functional scope with :ref:`Use Case Diagrams <use-case-diagram>`
and structural contracts with :ref:`Class Diagrams <class-diagram>`) and
:doc:`system design <system_design>`.

Purpose and place in the life cycle
-----------------------------------

An SRS gives stakeholders a shared scope, gives designers explicit constraints,
and gives testers a basis for evidence. It also makes change impact visible:
when a requirement changes, its dependent design decisions and tests can be
reviewed. Requirements work continues through delivery; an approved version is
a baseline for change control, not a claim that learning has ended. See
:doc:`SDLC models <../software_engineering/sdlc_models>` for sequential and
iterative ways to revisit requirements.

Related documents answer different questions. Their names and boundaries vary
by organization, so agree on ownership before maintaining several artifacts.

.. list-table:: Relationships Between Common Documents
   :header-rows: 1
   :widths: 16 41 43

   * - Artifact
     - Main question
     - Typical content
   * - BRD (business requirements document)
     - Why is the business changing?
     - Business goals, outcomes, scope, policies, and sponsors.
   * - PRD (product requirements document)
     - What product experience and outcomes are intended?
     - Users, problems, feature priorities, and product success measures.
   * - SRS
     - What must this software do, and how will compliance be checked?
     - Identified functional, quality, interface, data, and constraint
       requirements with verification methods.
   * - System design documentation
     - How will the solution meet those requirements?
     - Components, APIs, schemas, deployment choices, and trade-offs.

Standards and quality of a specification
----------------------------------------

`ISO/IEC/IEEE 29148:2018 <https://www.iso.org/standard/72089.html>`__ describes
requirements engineering processes, characteristics of good requirements, and
requirements-related information items. It complements software life cycle
processes in `ISO/IEC/IEEE 12207 <https://www.iso.org/standard/90219.html>`__
and systems processes in ISO/IEC/IEEE 15288. The published 29148:2018 edition
remains current while a revision is in development. It is a reference for
tailoring the work, not a requirement to copy one universal document outline.
`ISO/IEC 25010:2023 <https://www.iso.org/standard/78176.html>`__ supplies a
product quality model that can help identify quality requirements; a named
quality category still needs a measurable project-specific target.

A useful SRS is **correct** relative to confirmed stakeholder needs,
**complete enough** for its agreed scope, **consistent** across sections,
**unambiguous**, **feasible**, **verifiable**, **prioritized**, **modifiable**,
and **traceable**. Review these properties with the people who own the need;
good formatting cannot compensate for an incorrect requirement.

Stakeholders and requirements work
----------------------------------

.. list-table:: Typical responsibilities
   :header-rows: 1
   :widths: 24 76

   * - Stakeholder
     - Contribution
   * - Sponsor or product owner
     - Confirms business goal, scope, priority, and acceptance authority.
   * - Users and operations staff
     - Describe real workflows, exceptions, data, support, and recovery needs.
   * - Analyst or product team
     - Elicits, reconciles, records, and maintains requirements and sources.
   * - Architect and developers
     - Check feasibility, interface boundaries, and design consequences.
   * - Testers and security/privacy specialists
     - Challenge ambiguity; define verification evidence and applicable controls.

Elicit needs using interviews, observation, existing forms and reports, sample
data, prototypes, and incident history. Analyze conflicts, missing exceptions,
permissions, terminology, and the system boundary. Record each requirement's
source, owner, rationale, priority, status, and proposed verification method.
Review the result with affected stakeholders; a user request and a confirmed
requirement are not automatically the same thing.

Specify the requirements
------------------------

**Functional requirements** state observable behavior. Name the actor,
trigger, precondition if needed, and result. **Non-functional requirements**
state measurable quality or operational properties under defined conditions.
Security often has both: an access decision is functional behavior, while a
measured audit or availability target is a quality requirement. The examples
below use a Django REST reporting service backed by a relational database.

.. list-table:: Testable requirement examples
   :header-rows: 1
   :widths: 17 55 28
   :class: wrapped-table

   * - ID and type
     - Requirement
     - Verification
   * - ``FR-001`` — functional
     - Given an authenticated project member, ``POST /api/reports/`` with a
       valid project ID, title, and reporting period shall create one report
       in ``draft`` state and return its ID with HTTP ``201``. A user outside
       that project shall receive ``403`` and create no report.
     - API test checks response and persisted row; invalid project membership
       is rejected without a new row.
   * - ``FR-002`` — functional
     - Only a project manager shall be able to approve a draft report; on
       approval, the API shall store the approver ID and UTC timestamp and
       change the state to ``approved``.
     - Role and state transition tests inspect response and database values.
   * - ``NFR-001`` — performance
     - For a 30-day report list of up to 10,000 reports, at 50 concurrent
       authenticated users on the agreed reference environment, at least 95%
       of successful ``GET /api/reports/`` requests shall finish within two
       seconds during a ten-minute steady-state test.
     - Load-test report records dataset, environment, p95 latency, and errors.
   * - ``NFR-002`` — recovery
     - After loss of the primary database, the service shall be restorable
       within four hours with no more than one hour of committed data loss,
       using the documented backup procedure.
     - Timed restore exercise records recovery time and data-loss window.

For interfaces, specify clients and external systems, authentication, request
and response formats, errors, versioning, and ownership. For example, define
whether ``POST /api/reports/`` accepts JSON, which fields are required, and
what ``400``, ``403``, and ``404`` mean. Keep endpoint details in the
:doc:`API contract <../backend/api>` when that is the canonical source, and
link its version from the SRS rather than maintaining two conflicting copies.

For data, identify entities, ownership, validation, retention, migration,
privacy, and consistency rules. A report may belong to exactly one project;
its reporting period may not end before it starts. State these as requirements
before choosing Django models or database constraints. See :doc:`modeling
<modeling>` for an ERD and :doc:`SQL <../sql/index>` for implementation concepts.

**Business rules** express domain policy, such as “Only a project manager may
approve a report.” **System constraints** limit the solution, such as a
required identity provider or hosting region. Label the source and owner of
each rule or constraint. Record **assumptions and dependencies** separately:
for example, “The identity provider returns a stable user ID” is an assumption
to validate, while “The identity provider must be available for sign-in” is an
external dependency. Do not quietly present an unresolved assumption as an
approved requirement.

Write, prioritize, and validate
-------------------------------

Give each requirement a stable ID and one principal obligation. Use “shall”
for a binding requirement; define terms such as “active project” in a glossary.
Avoid subjective words such as “fast,” “easy,” and “secure” without conditions
and measures. Include units, boundary cases, failures, and a feasible way to
verify the statement. Keep implementation choices out unless they are genuine
constraints. For example:

.. list-table:: Improve an ambiguous statement
   :header-rows: 1
   :widths: 32 68

   * - Weak
     - Testable
   * - “Reports should load quickly.”
     - ``NFR-001`` defines the operation, dataset, concurrency, environment,
       percentile, threshold, and measurement period.

Prioritize by value, risk, cost, and dependencies; record the decision maker
and release target. A simple ``Must / Should / Could / Won't in this release``
scheme works when its meanings are agreed. Validate the SRS through walkthroughs
with users, developers, testers, and operators; inspect examples and edge cases,
check conflicts, and obtain the agreed approval. Recheck affected requirements
after changes instead of treating the first sign-off as permanent.

Acceptance criteria and traceability
-------------------------------------

An **acceptance criterion** is a concrete condition for accepting a feature or
requirement. It can be expressed as a scenario, example, threshold, or review
check. It should agree with the requirement and its system boundary. For
``FR-002``: “Given a draft report and a manager of its project, when that
manager approves it, the report becomes approved and stores that manager's ID
and the approval time. A member without that role receives ``403`` and the
report remains a draft.” A test case then specifies fixtures and assertions.

A requirements traceability matrix (RTM) links a stakeholder need to its SRS
requirement, design or implementation location, and test evidence. Trace in
both directions: every important need should be covered, and every requirement
should have a justified source and verification. The matrix is a change-impact
tool, not a substitute for the requirement text.

.. figure:: assets/srs-traceability.svg
   :alt: Vertical chain from a manager's approval need to SRS requirement FR-002, an acceptance scenario, and test evidence. Arrows show how each level traces to the next.
   :align: center
   :width: 100%
   :class: topic-infographic

   Follow one need through a requirement and acceptance scenario to a test.

.. list-table:: Example RTM extract
   :header-rows: 1
   :widths: 21 19 29 31

   * - Need/source
     - SRS ID
     - Design or implementation
     - Verification evidence
   * - Manager approves reports
     - ``FR-002``
     - Approval API and state transition
     - ``TC-014`` role and transition test
   * - Report list latency target
     - ``NFR-001``
     - Query/index and pagination design
     - ``PT-003`` load-test result
   * - Recover reports after database loss
     - ``NFR-002``
     - Backup and restore runbook
     - ``DR-002`` restore exercise

When ``FR-002`` changes, review its acceptance criteria, authorization design,
API behavior, and ``TC-014`` together. See :doc:`test management
<../software_testing/test_management>` and :doc:`system testing
<../software_testing/system_testing>` for turning requirements into test work.

Suggested SRS structure
-----------------------

Tailor this outline to the product and contract. Do not add sections with no
useful content.

1. **Document control:** title, owner, version, status, reviewers, change log.
2. **Introduction:** purpose, audience, scope, definitions, and references.
3. **Context:** users, system boundary, workflows, assumptions, dependencies.
4. **Requirements:** functional, quality, business rules, constraints, data,
   and external interfaces, each with IDs and verification methods.
5. **Acceptance and traceability:** criteria, RTM or linked records, and
   approval or change-control process.
6. **Appendices:** glossary, supporting examples, and unresolved questions.

For a small project, begin with a compact template and expand only the parts
that reveal important decisions:

.. code-block:: text

   Software Requirements Specification: <system name>
   Version / status / owner: <version, draft or approved, owner>
   Purpose and scope: <problem, users, in scope, out of scope>
   Stakeholders and approval: <roles and decision makers>
   Context: <system boundary, assumptions, dependencies>
   FR-001: <actor, condition, observable behavior, verification>
   NFR-001: <quality target, workload, environment, verification>
   Interfaces and data: <contract links, entities, validation, retention>
   Business rules and constraints: <rule, source, owner>
   Acceptance and traceability: <criteria, need IDs, test IDs>
   Open questions / change history: <decision needed, owner, revision>

Practical example: project reporting system
-------------------------------------------

This compact SRS excerpt is a teaching example, not a complete production
contract. The team uses Django, a REST API, and PostgreSQL. Those choices are
implementation context; the required behavior remains reviewable separately.

**Purpose and scope.** Project members create monthly progress reports;
project managers approve them. The service stores drafts and approvals and
provides a filtered report list. Payroll, scheduling, and PDF export are out of
scope for this release.

**Users and boundary.** Members and managers authenticate through an external
identity provider. The reporting service owns report records and approval
history. The product owner approves scope; managers confirm approval rules;
operations owns restore evidence.

**Requirements.** ``FR-001`` creates a draft report for a member of its
project. ``FR-002`` restricts approval to project managers and records who
approved it and when. ``NFR-001`` sets the list latency target under a defined
load; ``NFR-002`` sets restore objectives. The full normative statements and
verification methods appear in the table above; the IDs avoid maintaining a
second copy of their wording.

**Interfaces and data.** The client sends JSON to ``POST /api/reports/`` and
reads reports through ``GET /api/reports/``. An approval operation is exposed
through an authenticated project-scoped API endpoint whose exact URL and error
schema are recorded in the API contract. Each report has a project ID, author
ID, title, period, status, and optional approver ID and UTC approval time.
The database must preserve a report's project ownership and audit fields.

**Assumption and dependency.** The external identity provider is expected to
return stable user IDs; confirm this before finalizing the user mapping. Sign-in
depends on that provider's availability. A retention period and privacy review
remain open decisions, so this excerpt is not ready for final approval.

**Acceptance and evidence.** The ``FR-002`` scenario above is an acceptance
criterion. The RTM links it to ``TC-014``. A release review also needs
``PT-003`` and ``DR-002`` evidence for the two quality targets.

Common mistakes and review checklist
------------------------------------

- Do not copy a feature wish list into an SRS without scope, conditions, and
  verification. Resolve conflicting stakeholder statements first.
- Do not combine unrelated obligations under one ID or let identical rules
  drift across the SRS, API contract, and design notes.
- Do not mistake a proposed framework or database for a stakeholder need.
  Record mandated technology as a sourced constraint if it truly is one.
- Do not write a quality target without workload, environment, and measurement
  method; a number alone is rarely testable.
- Do not omit error paths, permissions, retention, migrations, or external
  dependency failures from the review.
- Keep requirement IDs stable, record revisions, and update linked tests when
  behavior changes.

The SRS captures the agreed obligations; :doc:`system analysis
<system_analysis>` establishes why they matter, :doc:`modeling <modeling>`
explores relationships and boundaries, :doc:`system design <system_design>`
chooses a solution, and :doc:`software testing
<../software_testing/index>` gathers evidence that the delivered system meets
them.
