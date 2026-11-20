Tools and Automation
====================

Choose a tool based on the kind of feedback needed and how the tests will be
maintained. A graphical client is useful for exploration; repeatable
collections, scripts, and command-line runs help move stable checks into CI.

Tool Selection
--------------

.. list-table:: Common API testing tools
   :header-rows: 1
   :widths: 22 40 38

   * - Tool
     - Useful for
     - Consider when
   * - ``curl``
     - Sending a request and inspecting its response from a terminal.
     - You need a small reproducible check or want to isolate the HTTP
       exchange.
   * - Postman
     - Exploring requests, organizing collections, and writing response
       assertions.
     - The team benefits from a shared GUI and reusable request examples.
   * - Postman CLI
     - Running Postman collections from a terminal or CI pipeline.
     - Tests need a repeatable run with command-line feedback.
   * - Newman
     - Running Postman collection exports in the v2.1 JSON format.
     - An existing project already relies on Newman; it cannot run Postman
       v12 and later collection v3 files.
   * - REST Assured
     - Writing API checks as Java tests.
     - API checks belong beside a Java application's automated test suite.
   * - JMeter or k6
     - Generating load and measuring service behavior under a workload.
     - The objective is capacity or performance evidence rather than
       single-request functional checks.

Tool features and formats change. For current Postman command-line behavior,
see the official `Postman CLI overview
<https://learning.postman.com/docs/postman-cli/postman-cli-overview>`__ and
its `Newman migration guide
<https://learning.postman.com/docs/reference/newman-cli/migrate-to-postman-cli>`__.

Postman Essentials
------------------

Postman lets a tester build HTTP requests, save related requests in a
collection, vary request values with variables, and assert properties of a
response. Collections are useful as a shared record of repeatable examples;
they should still be reviewed and maintained like code.

.. figure:: assets/postman-collection-run.svg
   :alt: A repeatable Postman collection run moves from grouped request cases
         through a target environment and response assertions into a runner
         and a redacted result report.
   :align: center
   :width: 100%
   :class: topic-infographic

   Keep requests, environment inputs, assertions, execution, and reports
   connected in one repeatable run.

Typical collection organization:

* Group related requests by resource or user workflow.
* Use a base URL variable so the same cases can target an isolated test
  environment.
* Keep credentials out of exported collections and checked-in environment
  files. Supply them through a secret store supported by the runner.
* Keep each request's test data independent, or clean up created data after
  the run.
* Use pre-request scripts only for setup that belongs to that request, such
  as generating a unique identifier.
* Use response scripts for assertions, not as a substitute for contract
  documentation.

Response Test Script
~~~~~~~~~~~~~~~~~~~~

This example checks a create response against a hypothetical contract. Change
the expected status, field names, and types to match the API being tested.

.. code-block:: javascript

   pm.test("user is created", function () {
     pm.response.to.have.status(201);

     const user = pm.response.json();
     pm.expect(user.id).to.be.a("string");
     pm.expect(user.email).to.eql("asha@example.test");
   });

For Postman's script model and current examples, see
`Write scripts to test API response data
<https://learning.postman.com/docs/tests-and-scripts/write-scripts/test-scripts>`__.

Run Collections from the Command Line
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Postman's current command-line tool can run collections locally and in CI.
The exact collection and environment identifiers depend on whether the
project uses a cloud workspace or files in version control:

.. code-block:: console

   postman collection run <collection> --environment <environment>

Newman remains useful for existing v2.1 JSON collection exports:

.. code-block:: console

   newman run collection.json --environment test-environment.json

Postman documents the current CLI as its recommended command-line tool.
Newman does not support collection v3 files used by Postman v12 and later.
Choose one runner for a project, pin its runtime version in CI, and review
the official migration notes before changing an established pipeline.

In CI, fail the job when an assertion fails, retain a concise report, and
redact authorization headers, cookies, tokens, and personal data. Avoid
putting secrets directly in a shell command, collection export, or build log.

Related Topics
--------------

- :doc:`../test_automation` — organize repeatable checks and CI feedback.
- :doc:`../../backend/api` — API clients, documentation formats, and tools.
- :doc:`../system_testing` — performance workload design and evidence.
