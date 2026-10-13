.. _release-testing:

Release Testing
===============

Release testing evaluates a complete release candidate against its agreed
requirements and release risks. It provides evidence for a release decision;
it does not guarantee that the product is defect-free.

Prepare a Release Test Cycle
----------------------------

Before execution, identify the candidate build and define the scope. Use the
approved requirements, user workflows, defect history and change list to
choose what needs testing.

1. Record the candidate version, deployment package and configuration.
2. Trace important requirements and changes to planned tests.
3. Prioritize critical user scenarios, integrations and high-risk changes.
4. Prepare a production-like environment, representative data and supported
   configuration matrix.
5. Agree on entry criteria, exit criteria and who can accept residual risk.
6. Preserve test results, defects and environment details with the candidate.

The test scope should account for the changes in the candidate and the paths
that those changes could affect. Include regression coverage for important
existing behavior, not only the new feature.

Evaluate the Candidate
----------------------

Select activities that match the product and the release risk. A release cycle
may include:

- **Requirements-based testing** to check that the specified behavior is
  present and correct.
- **Scenario testing** to exercise complete tasks in realistic sequences.
- **Regression testing** to detect unintended changes to established
  behavior.
- **Compatibility testing** across supported platforms, browsers, devices or
  integrations.
- **Installation and upgrade testing** to check fresh installs, migrations,
  rollback procedures and retained data where applicable.
- **Performance and reliability checks** against stated service targets and
  operating conditions.
- **Exploratory testing** to investigate risky areas that scripted cases may
  not cover.
- **User acceptance testing** when designated users or representatives must
  assess fitness for their work.

Alpha and beta programs can collect feedback from selected or broader user
groups. They complement controlled release testing; participation alone does
not show that defined requirements or release criteria have passed.

Make a Release Decision
-----------------------

Compare the evidence with the exit criteria agreed before the test cycle. A
release review should consider:

- Results for critical requirements and user workflows.
- Open defects by severity, affected users and available workarounds.
- Completion of required security, compatibility and operational checks.
- Test coverage gaps, blocked tests and limitations in the environment.
- Rollback, monitoring and support readiness where relevant.
- The owner who accepts each unresolved risk.

The outcome may be to release, hold the candidate, or release with explicitly
accepted conditions. Record the rationale, evidence, known issues and risk
owners so the decision can be reviewed later. Do not use a pass percentage by
itself as a release gate; a small number of failed critical cases can outweigh
many passing low-risk cases.

For execution measures and test-process controls, see
:doc:`test_management`. For whole-system performance, reliability and
recovery evaluation, see :doc:`system_testing`.

Related Topics
--------------

- :doc:`testing_fundamentals` — test cases, expected results and test
  selection.
- :doc:`test_management` — plans, metrics, exit criteria and reporting.
- :doc:`system_testing` — evaluation of the complete integrated product.
- :doc:`test_automation` — repeatable checks that can run with each candidate.
