System Analysis
===============

System analysis turns a problem into a shared description of who needs the
system, what it must do, and which constraints matter. Its output should help
a team decide what to build and how to check that it works. Revisit the
analysis when feedback changes the problem or exposes a missing assumption.

Understand the problem
----------------------

Write a short problem statement before naming a framework or database:

- **Stakeholders:** Identify users, operators, maintainers, and external
  systems. Record who can clarify a rule or approve a trade-off.
- **Current Workflow:** Describe the current workflow and the pain it causes.
- **Expected Outcome:** State the observable improvement and how it will
  be measured.
- **System Boundary:** List what the proposed system owns, what remains
  outside it, and which other systems it must interact with.

For example, a clinic may need patients to book appointments without staff
re-entering requests. Before designing a booking service, clarify whether the
clinic or an external calendar owns available slots and who may cancel a
booking.

Requirements engineering
------------------------

Gather needs through stakeholder conversations, workflow observation, existing
documents, and examples of real cases. Resolve conflicting statements, then
record each requirement with its source, priority, and a way to verify it.
Review the draft with the people who will use and operate the system. A
requirement is still an assumption until the right stakeholder confirms it.

A useful sequence is:

1. Identify stakeholders and the decisions each can make.
2. Capture normal, exceptional, and failure scenarios.
3. Define scope and business rules, including permissions and data ownership.
4. Prioritize requirements by value, risk, and dependency.
5. Agree on acceptance criteria and track changes as the team learns.

Functional and non-functional requirements
-------------------------------------------

**Functional requirements** describe behavior: what the system must allow or
produce. For example, “A patient can cancel a booking until 24 hours before
the appointment.” State the actor, action, condition, and expected result.

**Non-functional requirements** describe required qualities or constraints.
For example, “During clinic hours, 95% of availability searches complete within
two seconds under the agreed peak workload.” Specify the operation, measure,
workload, and measurement period. Availability, accessibility, security,
privacy, and recovery needs also belong here when they affect the design.

Avoid “the system should be fast” or “the system should be secure” without a
testable meaning. Some requirements cross both categories: “Only clinicians
can edit their schedules” specifies access behavior and contributes to a
security goal.

Feasibility analysis
--------------------

Check the main risks before committing to a design:

- **Technical:** Can the required integrations, data migration, performance,
  and security controls be delivered with available skills and technology?
- **Operational:** Can people adopt, support, monitor, and recover the system?
- **Economic and schedule:** Do the expected benefits justify build and
  operating costs within the available time?
- **Legal and policy:** Are data use, retention, accessibility, and other
  obligations understood by the people responsible for them?

Use a small prototype, data sample, or workflow trial to test the riskiest
assumption. Record the result and the remaining uncertainty. Feasibility is a
decision with evidence, not a promise that every risk has disappeared.

From requirements to design
---------------------------

Keep a simple chain from each important requirement to its model or design
decision and its verification method. For the booking example:

.. list-table:: Trace a requirement into implementation work
   :header-rows: 1
   :widths: 30 35 35

   * - Requirement
     - Design question
     - Verification
   * - Prevent double booking of a slot.
     - Which store owns the slot, and how are concurrent reservations handled?
     - Submit competing bookings and confirm that only one succeeds.
   * - Allow cancellation until the cutoff.
     - Where is the cutoff rule enforced, including timezone handling?
     - Test a request before, at, and after the cutoff.

Continue with the :doc:`Software Requirements Specification
<software_requirements_specification>` to record testable obligations and
traceability, then :doc:`modeling <modeling>` to express boundaries and domain
relationships (including :ref:`Use Case Diagrams <use-case-diagram>` for
behavioral scope and :ref:`Class Diagrams <class-diagram>` for domain entities)
and :doc:`System Design <system_design>` for architecture and detailed
trade-offs. For delivery process choices, see
:doc:`SDLC models <../software_engineering/sdlc_models>`.
