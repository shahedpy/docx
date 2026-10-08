CI/CD Fundamentals, Jenkins, and GitHub Actions
===============================================

Continuous integration (CI) frequently integrates reviewed code and runs
repeatable checks. Continuous delivery keeps a release ready for a human or
policy-controlled promotion. Continuous deployment automatically releases
eligible changes to production after required checks pass. The right level of
automation depends on release risk, approval requirements, and recovery
readiness.

Design a Useful Pipeline
------------------------

A pipeline should make a change reproducible and reveal failures while they
are still easy to fix. A common sequence is:

1. Check out the reviewed source revision.
2. Install pinned or locked tool and application dependencies.
3. Run formatting, static analysis, tests, and security checks.
4. Build one versioned artifact, such as a container image.
5. Scan and publish that artifact to a controlled registry.
6. Deploy the same artifact to a test environment and verify health.
7. Promote the artifact through approvals or policy gates, then observe the
   production rollout and retain a rollback path.

Keep deployment credentials out of pull-request jobs that execute
untrusted code. Use short-lived identities where supported, least-privilege
permissions, protected deployment environments, and auditable approvals.
Avoid rebuilding a different artifact for production after testing; promote
the exact artifact whose checks passed.

Jenkins Overview and Installation
---------------------------------

Jenkins is an automation server that runs jobs on a controller and agents.
Pipeline code can be stored as a ``Jenkinsfile`` alongside the application.
The controller manages scheduling and credentials; agents execute build
workloads. Keep untrusted or resource-intensive builds on isolated agents
and limit who can configure jobs or access credentials.

Install a supported Jenkins release using the
`official installation guide <https://www.jenkins.io/doc/book/installing/>`__.
The required Java runtime and package commands depend on the Jenkins release
and operating system, so check the current compatibility matrix before
installation. After installation:

1. Complete the initial setup and create a named administrator account.
2. Install only required, maintained plugins from an approved source.
3. Configure the public URL, controller security, backup, and update process.
4. Add credentials through Jenkins' credential store with the narrowest
   scope needed by the job.
5. Register controlled agents and label them by toolchain or trust boundary.
6. Connect a multibranch pipeline to a repository and protect its
   ``Jenkinsfile`` through review.

Do not expose the controller's administrative interface to the public
internet without a strong authentication and network protection design.
Restrict script approval and plugin installation; both can grant code
execution on the controller or agents.

Build a Declarative Jenkins Pipeline
------------------------------------

Store a pipeline in a file named ``Jenkinsfile`` at the repository root:

.. code-block:: groovy

   pipeline {
       agent any

       options {
           timeout(time: 20, unit: 'MINUTES')
       }

       stages {
           stage('Build') {
               steps {
                   sh 'make build'
               }
           }
           stage('Test') {
               steps {
                   sh 'make test'
               }
           }
           stage('Package') {
               steps {
                   sh 'make package'
               }
           }
       }
   }

Replace the ``make`` commands with commands supported by the project. Add a
deploy stage only after defining the target environment, identity, approval,
health verification, and rollback behavior. Declarative and Scripted
Pipelines differ in syntax; start with Declarative Pipeline for a constrained
structure and use Jenkins' built-in syntax help for plugin-specific steps.

GitHub Actions Workflow
-----------------------

GitHub Actions runs workflows defined in YAML under
``.github/workflows/``. The following example runs standard-library Python
tests on pushes to ``main`` and pull requests:

.. code-block:: yaml

   name: Python CI

   on:
     push:
       branches: [main]
     pull_request:

   permissions:
     contents: read

   jobs:
     test:
       runs-on: ubuntu-latest
       steps:
         - name: Check out source
           uses: actions/checkout@v7
         - name: Set up Python
           uses: actions/setup-python@v7
           with:
             python-version: "3.x"
         - name: Run tests
           run: python -m unittest discover -s tests

Create the workflow only when the project has the referenced test directory,
or replace the test command with the project's supported validation step.
Security checks can run alongside these tests; see
:doc:`DevSecOps and Software Supply Chain Security <../security>` for
examples and release policy.
The major-version action tags follow the current official releases. For
production supply-chain controls, pin third-party actions to reviewed
full-length commit SHAs and update them deliberately.

Use GitHub Environments for deployment approvals, branch restrictions, and
environment-scoped secrets. Give each workflow the smallest ``permissions``
block it needs. Avoid ``pull_request_target`` for jobs that check out and run
untrusted pull-request code with privileged secrets.

Verification and Recovery
-------------------------

For each pipeline, verify that a failed check blocks promotion, that artifact
identity is traceable to the source revision, and that logs omit credentials.
Test cancellation, timeout, retry, and concurrent-run behavior. Keep
deployment health checks separate from a successful build result. Document
how to roll back the service or redeploy the last known-good artifact.

Related Topics
--------------

* :doc:`Git <../../git/index>`
* :doc:`GitHub Collaboration <../github>`
* :doc:`Docker <../docker>`
* :doc:`Kubernetes <../kubernetes/index>`
* :doc:`GitOps <gitops>`
* :doc:`DevSecOps and Software Supply Chain Security <../security>`

References
----------

* `Jenkins Pipeline documentation <https://www.jenkins.io/doc/book/pipeline/>`__
* `Jenkins Pipeline as Code <https://www.jenkins.io/doc/book/pipeline/pipeline-as-code/>`__
* `GitHub Actions quickstart <https://docs.github.com/en/actions/get-started/quickstart>`__
* `GitHub Actions workflow syntax <https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions>`__
* `GitHub Actions deployment environments <https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments>`__
