.. _ci-cd-fundamentals-jenkins-and-github-actions:

CI/CD Fundamentals and Release Engineering
==========================================

Build a repeatable path from a reviewed source change to a verified release.
This guide covers CI/CD concepts, Jenkins, GitHub Actions, GitLab CI/CD,
artifact promotion, deployment strategies, and recovery. Choose the level of
automation according to release risk, approval requirements, and recovery
readiness.

Start with :doc:`Git branches and collaboration <../../git/index>` and
:doc:`automated testing <../../software_testing/test_automation>`. The examples
below require a repository with runnable tests and a runner with the stated
toolchain. Deployment also requires an environment, a scoped identity, and
application-specific health checks.

.. contents:: On this page
   :local:
   :depth: 2

CI, Delivery, and Deployment
----------------------------

.. list-table:: Automation Boundaries
   :header-rows: 1
   :class: wrapped-table
   :widths: 24 46 30

   * - Practice
     - Result
     - Production release
   * - Continuous integration (CI)
     - Small changes integrate frequently; automated builds and checks give
       feedback on the shared codebase.
     - Not required for CI.
   * - Continuous delivery
     - A validated release remains ready to deploy on demand.
     - A separate release decision may include human approval.
   * - Continuous deployment
     - Every eligible change that passes the required gates is released.
     - Automated without a separate human approval for each release.

CI/CD can shorten feedback and release cycles, expose integration defects
earlier, improve collaboration, and reduce errors from repeated manual work.
It does not eliminate defects: weak tests or unsafe automation can propagate
mistakes faster. Track failure rates and recovery as well as pipeline speed.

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

A **CI pipeline** covers source validation, build, and test work; deployment
is an additional delivery stage. Pull-request checks can run before merge,
and branch checks can run after merge. Production is an environment to deploy
to, not a branch that every CI pipeline must merge into.

Build Artifacts and Versioning
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A build artifact is an output retained from a build: a JAR, Python wheel,
static-site bundle, container image, or test report. Some artifacts are
deployable packages; reports are evidence rather than deployable software.
Store releases in a controlled artifact repository or registry with retention
long enough to support investigation and recovery.

Use :ref:`development-workflow-semantic-versioning` for release compatibility,
and associate each build with its source commit, pipeline run, and checksum
or image digest. A Git tag identifies source; it does not by itself prove
which artifact was built or tested. See :doc:`Git tags <../../git/index>`.

A unique artifact identifier such as ``build-42-a1b2c3d`` tracks a build, but a
container tag can still be moved unless the registry prevents it. Deploy by
verified digest when exact identity matters. Retagging ``latest`` neither
rebuilds nor validates an image. Keep deployment configuration outside the
package so the same tested bytes can move between environments.

.. _customer-environment-releases:

Deploying across customer environments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/customer-environment-releases.svg
   :alt: A tested container digest is shared by staging and customer production.
         Each environment supplies its own configuration and identity. Health
         checks and telemetry inform production rollout decisions.
   :align: center
   :width: 100%
   :class: topic-infographic

   The release identifies the same image across environments. Each environment
   owns its runtime configuration and access.

Build the :doc:`Docker image <../docker>` in CI with pinned dependencies and
record its digest. In delivery, promote that digest to staging and customer
production. Provision the runtime and private networking through
:doc:`infrastructure as code <../terraform>`. Keep endpoints, secret
references, and workload identity in environment-specific deployment
configuration. Choose a runtime that fits the customer's support and isolation
requirements, such as a managed container service on :doc:`AWS <../aws/index>`
or :doc:`Kubernetes <../kubernetes/index>`.

Before sending production traffic, verify readiness and exercise a real
workflow with a scoped test identity. Use :doc:`logs, metrics, traces, and
alerts <../observability>` to compare the rollout with its service objectives.
Keep the previous deployment configuration and image digest available for
recovery. Rehearse data migration recovery separately, because a
`Kubernetes Deployment rollback
<https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#rolling-back-a-deployment>`__
restores a previous Pod template revision. Document the rollback trigger and
who owns the release, alert response, and handover.

Tests and Release Gates
~~~~~~~~~~~~~~~~~~~~~~~

Run fast unit tests early, then integration and end-to-end tests where their
dependencies are available. JUnit, pytest, Jest, and Mocha are examples of
test frameworks; the pipeline invokes the project's chosen suite and treats
its exit status as a gate. Test doubles can reduce external calls in unit
tests, but do not replace integration checks against real interfaces.

Use :ref:`test-driven-development` when writing behavior through a failing
test, an implementation, and refactoring. CI continuously runs those tests;
it does not require the team to use TDD. For complete examples, see
:doc:`unit and component testing <../../software_testing/unit_and_component_testing>`.
Moving useful checks earlier is often called **shift-left testing**. Keep
required checks blocking and retain reports even when tests fail.

CI/CD Tools and Configuration
-----------------------------

.. list-table:: Pipeline platforms
   :header-rows: 1
   :class: wrapped-table
   :widths: 24 36 40

   * - Platform
     - Configuration and execution
     - Integration considerations
   * - Jenkins
     - ``Jenkinsfile``; controller and agents.
     - Extensible automation server; operate and maintain plugins and agents.
   * - GitHub Actions
     - ``.github/workflows/*.yml``; hosted or self-hosted runners.
     - GitHub events, pull requests, environments, and reusable workflows.
   * - GitLab CI/CD
     - ``.gitlab-ci.yml`` by default; GitLab Runners.
     - GitLab merge requests, stages, job dependencies, and environments.
   * - CircleCI and Travis CI
     - Repository configuration and provider-managed execution options.
     - Check supported operating systems, repository integrations, and
       runner models for the selected service.
   * - Azure Pipelines
     - YAML pipelines and hosted or self-hosted agents.
     - Integrates with Azure DevOps and external repositories; can target
       multiple clouds and on-premises systems.
   * - AWS CodePipeline
     - Managed release stages connected to action providers.
     - Commonly orchestrates builds through CodeBuild and deployments through
       AWS or other supported providers.

GitHub Actions uses events and jobs linked by ``needs``; GitLab uses pipeline
and job rules, stages, and optional ``needs`` dependencies. Both support
container-based jobs with suitable runners. Their event, permission, and
artifact syntax differs; do not copy YAML between them without translation.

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

Jenkins Triggers and Multibranch Pipelines
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Trigger a job manually with **Build Now**, through a configured repository
webhook, or on a schedule. A webhook must reach the configured Jenkins
integration; a Git commit alone does not invoke an unconfigured server.
``pollSCM`` checks for source changes periodically, while ``cron`` schedules
runs regardless of changes.

For example, add this directive inside the existing ``pipeline`` block for
one daily run during the 04:00 hour in Jenkins' configured time zone:

.. code-block:: groovy

   triggers {
       cron('H 4 * * *')
   }

``H`` spreads jobs across a stable hashed minute. A **multibranch pipeline**
discovers branches containing a ``Jenkinsfile`` and creates branch jobs;
pull-request discovery depends on the repository integration. Use branch
conditions such as ``when { branch 'main' }`` for release stages, together
with access controls. A branch-name check alone is not a security boundary.
See :ref:`git-trunk-based-development` for a frequent-integration workflow.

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
             python-version: "3.13"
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

.. _cicd-github-pages-frontend:

Automated GitHub Pages Deployment for Modern Frontend Stacks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Modern client-side web frameworks and build engines (such as Vite, Tailwind CSS v4,
and Lightning CSS) rely on compiled, platform-specific native binaries (e.g., Rust- or
C-compiled executables) rather than pure JavaScript dependencies. When projects are
developed locally across differing developer operating systems (such as macOS on Apple
Silicon or Windows) and deployed to Linux CI runners (such as ``ubuntu-latest``),
package lockfiles generated on local workstations can omit required Linux-specific
optional native packages.

The following production GitHub Actions workflow provides automated building and
deployment to GitHub Pages with least-privilege security permissions, deployment
concurrency serialization, and explicit platform-targeted native binary resolution:

.. figure:: assets/github-pages-frontend-ci-pipeline.svg
   :alt: Multi-stage pipeline diagram illustrating GitHub Pages deployment for modern frontend stacks, showing push triggers, concurrency serialization, Node setup, optional Linux binary resolution for Rollup, Lightning CSS, and Tailwind Oxide, production build, artifact upload, and deployment through OpenID Connect.
   :align: center
   :width: 100%
   :class: topic-infographic

   Automated GitHub Pages deployment pipeline with cross-platform native binary resolution.

.. code-block:: yaml

   name: Deploy to GitHub Pages

   on:
     push:
       branches:
         - main
     workflow_dispatch:

   permissions:
     contents: read
     pages: write
     id-token: write

   concurrency:
     group: pages
     cancel-in-progress: true

   jobs:
     build:
       runs-on: ubuntu-latest
       steps:
         - name: Checkout
           uses: actions/checkout@v4

         - name: Setup Node.js
           uses: actions/setup-node@v4
           with:
             node-version: 20
             cache: npm

         - name: Install dependencies
           run: npm install --include=optional

         - name: Ensure Rollup Linux binary
           if: runner.os == 'Linux'
           run: npm install --no-save @rollup/rollup-linux-x64-gnu@$(node -p "require('./node_modules/rollup/package.json').version")

         - name: Ensure Lightning CSS Linux binary
           if: runner.os == 'Linux'
           run: npm install --no-save lightningcss-linux-x64-gnu@$(node -p "require('./node_modules/lightningcss/package.json').version")

         - name: Ensure Tailwind Oxide Linux binary
           if: runner.os == 'Linux'
           run: npm install --no-save @tailwindcss/oxide-linux-x64-gnu@$(node -p "require('./node_modules/@tailwindcss/oxide/package.json').version")

         - name: Build
           run: npm run build

         - name: Setup Pages
           uses: actions/configure-pages@v5

         - name: Upload artifact
           uses: actions/upload-pages-artifact@v3
           with:
             path: dist

     deploy:
       environment:
         name: github-pages
         url: ${{ steps.deployment.outputs.page_url }}
       needs: build
       runs-on: ubuntu-latest
       steps:
         - name: Deploy to GitHub Pages
           id: deployment
           uses: actions/deploy-pages@v4

Key Architectural and Operational Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Least-Privilege Security Scoping**:
   Instead of using broad administrative repository tokens, the workflow declares
   minimal required permissions:

   * ``contents: read``: Grants read-only access to check out repository code.
   * ``pages: write``: Authorizes publishing built assets to GitHub Pages.
   * ``id-token: write``: Requests an OpenID Connect (OIDC) JSON Web Token (JWT),
     allowing GitHub Pages deployment actions to authenticate securely without
     managing long-lived personal access tokens (PATs).

2. **Concurrency Serialization & Race Condition Prevention**:
   Setting ``concurrency.group: pages`` with ``cancel-in-progress: true`` prevents
   competing concurrent deployment runs. If developers push rapid successive commits
   to ``main``, any queued or in-flight stale builds are immediately canceled in
   favor of the latest commit, preventing out-of-order asset overwrites.

3. **Cross-Platform Native Binary Resolution**:
   Modern bundlers and CSS tooling utilize compiled native engines:

   * Rollup relies on platform-specific packages such as ``@rollup/rollup-linux-x64-gnu``.
   * Lightning CSS uses prebuilt Rust native binaries (``lightningcss-linux-x64-gnu``).
   * Tailwind CSS v4 relies on the Rust-based Oxide parsing engine (``@tailwindcss/oxide-linux-x64-gnu``).

   When developers run ``npm install`` on macOS (such as Apple Silicon ``darwin-arm64``)
   or Windows, the resulting lockfile records binaries matching the local operating system.
   On an ``ubuntu-latest`` runner, standard ``npm ci`` or ``npm install`` may fail with
   missing module or missing GLIBC library errors.
   The workflow circumvents this by:

   * Passing ``--include=optional`` to ensure optional platform packages are considered.
   * Querying the installed package version dynamically using ``node -p`` (e.g.
     ``require('./node_modules/rollup/package.json').version``) and fetching the exact
     matching Linux x64 binary with ``--no-save`` to avoid modifying ``package.json``
     or ``package-lock.json``.

4. **Multi-Job Pipeline Separation (Build vs. Deploy)**:
   Separating the workflow into ``build`` and ``deploy`` jobs with an explicit ``needs: build``
   dependency enforces the deployment pipeline gate. If dependency resolution, linting, or
   compilation fails in the ``build`` job, the ``deploy`` job never runs.
   The ``deploy`` job binds directly to the ``github-pages`` environment, surfacing the live
   deployment URL in the GitHub repository UI via ``${{ steps.deployment.outputs.page_url }}``.

Production Configuration Checklist
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Before activating this workflow, verify the following repository settings:

- **Enable GitHub Actions Pages Source**:
  Navigate to **Settings → Pages → Build and deployment → Source** and select
  **GitHub Actions** (rather than *Deploy from a branch*).
- **Configure Base Path for Subpath Hosting**:
  If the repository is hosted at ``https://<username>.github.io/<repo-name>/`` rather than
  a custom apex domain, update the bundler base path (e.g., in ``vite.config.ts``):

  .. code-block:: ts

     import { defineConfig } from 'vite';

     export default defineConfig({
       base: process.env.GITHUB_PAGES ? '/<repo-name>/' : '/',
     });

- **Single-Page Application (SPA) Routing Fallback**:
  GitHub Pages serves static files directly. For client-side routers (such as React Router,
  Vue Router, or SvelteKit SPA mode), visiting nested routes directly (e.g. ``/dashboard``)
  returns a 404 HTTP status. Add a lightweight ``404.html`` in your ``public/`` directory
  that redirects queries back to ``index.html`` with preserved path parameters.

GitLab Pipeline Triggers
------------------------

Save the following as ``.gitlab-ci.yml`` for a repository containing
standard-library Python tests under ``tests/``. It requires a GitLab Runner
with a container-capable executor and access to the specified Python image.
It validates merge requests, default-branch pushes, and configured schedules:

.. code-block:: yaml

   workflow:
     rules:
       - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
       - if: '$CI_PIPELINE_SOURCE == "push" && $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
       - if: '$CI_PIPELINE_SOURCE == "schedule"'
       - when: never

   stages: [test]

   unit_tests:
     stage: test
     image: python:3.13-slim
     script:
       - python -m unittest discover -s tests

Create the schedule separately in GitLab. These rules intentionally omit
feature-branch push pipelines and tag pipelines; a feature branch is tested
through its merge request. This avoids running both a branch and merge-request
pipeline for the same feature push. GitLab's ``trigger`` keyword starts
downstream pipelines; ``trigger: event: push`` is not event-filter syntax.
Validate changes with GitLab's CI Lint and inspect the resulting pipeline.

Runners and Build Environments
------------------------------

A runner or Jenkins agent executes a job. A **self-hosted runner** is managed
by the team, which controls its hardware, tools, network access, updates, and
cleanup. It can reach private services, but requires capacity planning and
isolation between jobs with different trust levels. Do not execute untrusted
fork code on a persistent runner that can access production resources.

An **ephemeral environment** is created for a job and discarded afterward.
It reduces leftover state and can scale with demand, at the cost of startup
time and provisioning work. Hosted runners, disposable Jenkins agents, and
Kubernetes Jobs can provide this model when configured appropriately;
not every self-hosted runner is ephemeral.

Containerized jobs standardize user-space tools. Pin a maintained image and
record its digest; a container shares a host kernel and does not by itself
provide a complete security boundary. Publish needed logs and reports before
destroying the environment. Compare runner responsibilities in the
`GitHub runner documentation <https://docs.github.com/en/actions/concepts/runners/self-hosted-runners>`__.

Dependencies, Caching, and Parallel Execution
---------------------------------------------

Use the package manager's lock file and a controlled toolchain. For an npm
project with a committed, matching ``package-lock.json`` and an installed
Node.js/npm toolchain, install from the project root with:

.. code-block:: bash

   npm ci

``npm ci`` performs a clean install and fails when the lock file disagrees
with ``package.json``. It is not a cache command. Similarly, ``pip freeze``
lists installed Python packages; it does not configure a CI cache.

A **cache** accelerates rebuilding and may be evicted; an **artifact** preserves
a result for downstream jobs, release, or investigation. Key caches by the
operating system, relevant tool versions, and dependency-file hash. Treat
restored caches as an optimization, always run the install step, and never
put credentials in them. Keep untrusted jobs from poisoning caches consumed
by privileged jobs.

For a Python project with pinned dependencies in ``requirements.txt``, the
following steps can replace the setup step in the GitHub example, before the
test step and after checkout:

.. code-block:: yaml

   - name: Set up Python and dependency cache
     uses: actions/setup-python@v7
     with:
       python-version: "3.13"
       cache: pip
       cache-dependency-path: requirements.txt
   - name: Install dependencies
     run: python -m pip install -r requirements.txt

Measure queue time, dependency installation, build time, and individual test
durations before optimizing. Run independent jobs in parallel, use a matrix
for supported runtimes, or shard tests across workers. Each worker needs
isolated data and report paths. Keep dependencies explicit so deployment
cannot start before required jobs finish.

In a :ref:`monorepo <git-monorepos>`, changes to a shared library, lock file,
or build configuration may affect many services. Select work from a dependency
graph, not just edited directories; run broader checks when the impact is
uncertain. Small maintained images, reusable downloads, and cancellation of
obsolete test runs can reduce latency. Never cancel a production mutation
without understanding its partial state.

Configuration, Secrets, and Pipeline Security
---------------------------------------------

Separate ordinary settings from credentials. For example, a GitHub workflow
can define a non-secret setting at workflow, job, or step scope:

.. code-block:: yaml

   env:
     NODE_ENV: production

Inject a secret only into the step that needs it. This fragment assumes the
repository defines ``scripts/check_database.py`` and the protected test
environment supplies the secret:

.. code-block:: yaml

   - name: Check test database connectivity
     env:
       DATABASE_PASSWORD: ${{ secrets.DB_PASSWORD }}
     run: python scripts/check_database.py

An environment variable is a delivery mechanism, not a secret vault. Avoid
printing the environment, shell tracing, and credentials in command arguments.
Do not commit a populated ``.env`` file. Use platform secrets or a managed
store, and prefer short-lived federated credentials for cloud access.

Keep the full control set in :doc:`DevSecOps and Software Supply Chain
Security <../security>`: least privilege and RBAC, protected workflow changes,
secret rotation, provenance, artifact verification, and scoped release
identities. Its **Security Test Types** section distinguishes SAST, dependency
analysis, and DAST. Static checks run without executing the application;
dynamic checks need a running, authorized test target. No scanner alone
establishes that a release is safe.

Staging and Approval Stages
---------------------------

Staging rehearses deployment with production-like configuration, topology,
and dependencies. Use synthetic or sanitized data and separate credentials.
It cannot reproduce every production load or failure mode. Promote the same
artifact through development/test, staging, and production as appropriate;
not every team needs a separate permanent environment for each name.

Verify migrations, smoke tests, key user journeys, and release health in
staging. Run performance and authorized dynamic security checks where the
environment supports meaningful results. Require an approval to identify
the exact artifact, target, evidence, and recovery plan.

Jenkins provides an ``input`` step; GitHub provides environment protection
rules. In GitLab, use a manual job with ``allow_failure: false`` when it must
block later stages, and restrict it with a protected environment where
available. ``when: manual`` alone can define an optional job rather than a
mandatory approval. Check platform/plan support and who can bypass gates.
Serialize deployment jobs per target to prevent competing releases.

Infrastructure as Code in CI/CD
-------------------------------

Version infrastructure definitions alongside their review history. Use
:doc:`Terraform <../terraform>` for the canonical initialization, validation,
plan-review, and state guidance, and :doc:`Ansible <../ansible>` for host
configuration. CloudFormation is another option for AWS infrastructure.

In a pipeline, validate on changes, generate a plan with a controlled identity,
review the proposed mutations, and apply the approved plan in a protected job.
Protect saved plans and state because they may contain secrets. Serialize
applies for shared state and use backend locking where supported. Regenerate
and review a stale plan instead of applying a newly generated plan under an
old approval. Syntax validation does not prove a change is safe or test its
effects on running services. Verify infrastructure and application health
after an apply.

Deployment Strategies and Progressive Delivery
----------------------------------------------

.. list-table:: Choosing a rollout strategy
   :header-rows: 1
   :class: wrapped-table
   :widths: 24 38 38

   * - Method
     - How traffic moves
     - Main constraint
   * - Rolling update
     - Replace instances in batches while others serve requests.
     - Old and new versions coexist; readiness and spare capacity matter.
   * - Blue-green
     - Prepare a second environment, verify it, then switch traffic.
     - Requires extra capacity and compatible shared data; keep the old
       environment available during the recovery window.
   * - Canary
     - Expose a limited traffic share or user cohort before expanding.
     - Needs routing control, useful telemetry, and clear stop criteria.

**Progressive delivery** uses staged exposure and measured evidence to decide
whether to continue. For example, route 5% of requests to a canary, observe a
defined window, then expand only if error rate, latency, and business checks
meet the release criteria. Insufficient traffic or missing telemetry should
pause the decision. A traffic percentage is not necessarily a stable user
cohort; use explicit targeting when session consistency matters.

.. figure:: assets/canary-release-gates.svg
   :alt: A router sends an illustrative 90 percent of requests to the stable
         version and 10 percent to a candidate. Animated dashes show direction,
         not request counts. Health signals from both versions guide expansion,
         pausing, or safe recovery.
   :align: center
   :width: 100%
   :class: topic-infographic

   Compare the canary with the stable baseline before increasing exposure.
   The traffic split is an example, not a required starting percentage.

For blue-green delivery, deploy green beside live blue, verify green through
a preview route, switch the configured router or Service, and observe before
retiring blue. A plain Kubernetes Ingress routing to green does not implement
the whole procedure or portable weighted traffic splitting.

Use :ref:`architecture-feature-flag` to separate code deployment from feature
exposure. Test both flag states, assign an owner and expiry, and remove flags
after rollout. Disabling a feature cannot undo data already written.

A **service mesh** manages service-to-service communication. A mesh such as
Istio can support weighted routing and telemetry for a canary; authentication
and authorization require their own configured policies. A mesh does not
replace the pipeline or automatically provide a complete zero-trust design.
See `Istio traffic management <https://istio.io/latest/docs/concepts/traffic-management/>`__
and `Argo Rollouts concepts <https://argo-rollouts.readthedocs.io/en/stable/concepts/>`__
for traffic management and rollout-controller responsibilities.

Availability and Immutable Deployments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Zero downtime is an operational objective, not a guarantee from choosing
Kubernetes or a rollout strategy. Check readiness, capacity during replacement,
connection draining, graceful shutdown, session state, compatible APIs, and
database changes. Exercise long-lived connections and background workers as
well as HTTP health endpoints.

An **immutable deployment** replaces running instances with a new versioned
image instead of updating their application files in place. Keep persistent
data outside disposable instances and retain the previous artifact. Immutable
images improve repeatability; they do not make databases immutable or remove
the need for schema compatibility. See :doc:`Docker <../docker>` and
:doc:`Kubernetes applications <../kubernetes/applications>`.

Release Trains
~~~~~~~~~~~~~~

A release train ships eligible changes on a fixed cadence, for example every
two weeks. Changes that miss the readiness cutoff wait for a later train.
Keep CI running on each change, hide incomplete work with appropriate flags,
and define an expedited path for urgent fixes. A predictable schedule helps
coordination but does not itself lower deployment risk.

Database Migrations During Delivery
-----------------------------------

Treat schema and data changes as a separate release concern. Tools such as
Flyway, Liquibase, and Django migrations record migration history; their
availability of undo operations varies by tool, edition, and migration type.
An application rollback does not automatically restore deleted data or undo
a migration.

1. Commit and review migrations, including lock duration and data volume.
2. Test both an empty database and an upgrade from a representative previous
   schema using isolated data.
3. Prefer **expand and contract**: add compatible schema, deploy code that
   works during coexistence, backfill and verify, then remove old schema only
   after the rollback window closes.
4. Run migrations through one controlled job with a scoped database identity;
   avoid racing migrations from every application replica.
5. Verify schema history, application reads/writes, and backfill completion.

Plan for partial failure and a tested backup/restore path before destructive
changes. Decide whether recovery means a compatible code rollback, a forward
fix, or a restore with an explicit data-loss window. Keep credentials out of
command lines and logs. See :doc:`Django migration commands
<../../backend/django/commands/index>` and :doc:`backup and recovery
<../backup_recovery>` for the existing operational guidance.

Observability and Resilience Experiments
----------------------------------------

Record the source revision, artifact digest, run ID, target environment, and
deployment time together. Track job duration, queue time, cache hits, flaky
tests, and failure stage for the pipeline. For the deployed application,
compare errors, latency, saturation, and important user outcomes against a
baseline. Correlate logs, metrics, and traces using release identifiers; see
:doc:`Observability <../observability>` for the canonical telemetry guidance.

**Chaos engineering** tests a resilience hypothesis through controlled fault
injection. An optional pre-production stage might interrupt a dependency and
verify bounded errors and recovery. Define scope, expected steady state,
duration, blast radius, stop thresholds, cleanup, and an accountable operator
before running it. Do not attach uncontrolled fault injection to every commit.
AWS Fault Injection Service, LitmusChaos, and Gremlin are examples of tools;
use the selected tool's supported experiment configuration. For example,
`AWS FIS stop conditions <https://docs.aws.amazon.com/fis/latest/userguide/stop-conditions.html>`__
use alarms to halt an experiment when defined thresholds are reached.

Verification and Recovery
-------------------------

For each pipeline, verify that a failed check blocks promotion, that artifact
identity is traceable to the source revision, and that logs omit credentials.
Test cancellation, timeout, retry, and concurrent-run behavior. Keep
deployment health checks separate from a successful build result. Document
how to roll back the service or redeploy the last known-good artifact.

Automatic Rollback
~~~~~~~~~~~~~~~~~~

Define a bounded observation window and failure thresholds before promotion.
On a confirmed regression, stop further rollout, preserve evidence, and restore
the known-good artifact or traffic route only if its code and data are still
compatible. Verify recovery and escalate if it fails; avoid endless
rollback/redeploy loops. Loss of monitoring may call for pausing and operator
review instead of blindly reverting.

A Git revert changes repository history through a new commit; it changes a
running service only when the delivery or reconciliation process applies it.
For the Kubernetes command procedure, see :ref:`kubernetes-deployment-recovery`.
Kubernetes can report a stalled Deployment but does not automatically roll it
back; a pipeline or rollout controller must implement that policy. With
:doc:`GitOps <gitops>`, also reconcile the desired-state repository so a live
rollback is not immediately overwritten.

.. _cicd-critical-path-and-flakes:

Diagnosing a slow or flaky pipeline
-----------------------------------

Read the dependency graph and job timings for several runs. The critical
path is the longest chain of dependent work for a run. Shortening a job
outside that chain leaves the current pipeline duration unchanged. Account
for runner queue time and repeated setup when comparing runs.

For example, a build taking four minutes feeds two independent jobs taking
five and eight minutes. A deploy taking two minutes needs both. With no queue
time, the run takes 14 minutes. Saving one minute in the five minute job
leaves the run at 14 minutes. Saving two minutes in the eight minute job
reduces it to 12 minutes. Validate the result from actual run timings before
adding more shards, since runner limits and setup can erase the gain.

Use a cache for reusable downloads and a versioned artifact for the
exact build passed between jobs and environments. A cache miss should
affect speed while preserving correctness. Deploy the artifact whose
digest passed verification.

For intermittent failures, compare runs of the same commit and environment.
Retain the first failing log, test seed, and relevant timing. Look for
shared state, implicit test order, timing assumptions, and external
dependencies. Any temporary retry should report the initial failure so
a green rerun cannot hide the flake rate. Improve the regression signal
before treating retry success as release evidence.

Troubleshooting
~~~~~~~~~~~~~~~

.. list-table:: Diagnose the failed stage
   :header-rows: 1
   :class: wrapped-table
   :widths: 30 70

   * - Symptom
     - Check
   * - No pipeline appears
     - Event/branch rules, webhook delivery, workflow path, schedule, and
       whether an eligible runner is available.
   * - Green job, but no meaningful tests
     - Test discovery, collected test count, report upload, ignored exit
       codes, and the revision actually checked out.
   * - Clean build fails, cached build passes
     - Undeclared dependencies, stale cache contents, lock-file drift, and
       differences between runner images.
   * - Build succeeds, deployment fails
     - Deployment identity, artifact availability, configuration, migrations,
       readiness checks, and target capacity.
   * - Rollback does not restore service
     - Schema/data compatibility, desired-state reconciliation, external
       dependencies, and whether the previous artifact is still available.

Related Topics
--------------

* :doc:`Git <../../git/index>`
* :doc:`GitHub Collaboration <../../git/github>`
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
* `GitLab pipeline rules <https://docs.gitlab.com/ci/jobs/job_rules/>`__
* `GitLab manual jobs and blocking gates <https://docs.gitlab.com/ci/jobs/job_control/>`__
* `Jenkins Pipeline syntax <https://www.jenkins.io/doc/book/pipeline/syntax/>`__
* `GitHub dependency caching <https://docs.github.com/en/actions/concepts/workflows-and-actions/dependency-caching>`__
* `setup-python action and caching inputs <https://github.com/actions/setup-python>`__
* `npm clean installs <https://docs.npmjs.com/cli/v11/commands/npm-ci/>`__
* `CircleCI documentation <https://circleci.com/docs/>`__
* `Travis CI documentation <https://docs.travis-ci.com/>`__
* `Azure Pipelines overview <https://learn.microsoft.com/en-us/azure/devops/pipelines/get-started/what-is-azure-pipelines?view=azure-devops>`__
* `AWS CodePipeline overview <https://docs.aws.amazon.com/codepipeline/latest/userguide/welcome.html>`__
* `Terraform in automation <https://developer.hashicorp.com/terraform/tutorials/automation/automate-terraform>`__
* `Kubernetes Deployments and rollback <https://kubernetes.io/docs/concepts/workloads/controllers/deployment/>`__
* `Django migration behavior and backend limitations <https://docs.djangoproject.com/en/5.2/topics/migrations/>`__
