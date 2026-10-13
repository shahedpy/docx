Development Workflow Concepts
=============================

.. figure:: assets/development-workflow-concepts-topic-map.svg
   :alt: Git records a reviewed change and CI builds and tests it. A container image is a versioned
         artifact. Kubernetes schedules running containers and monitors deployment health. Test
         failures and production signals inform the next source change; containerization and
         orchestration are workflow choices, not universal requirements.
   :align: center
   :width: 100%
   :class: topic-infographic

   A source change becomes a tested artifact, then a managed deployment.

Modern development workflows combine automation, packaging, deployment, and
release discipline.

.. _development-workflow-ci-cd:

CI/CD
-----

CI/CD automates testing and deployment.

Continuous integration runs checks when code changes so problems are caught
early. Continuous delivery or deployment prepares releases so code can move to
production reliably and repeatedly.

Common pipeline steps:

- Install dependencies.
- Run formatters, linters, and tests.
- Build application artifacts.
- Scan for security issues.
- Deploy to staging or production.

Docker
------

Docker packages applications and dependencies into portable containers.

Containers make local development, CI, staging, and production more consistent.
See :doc:`docker` for the dedicated Docker guide.

.. _development-workflow-kubernetes:

Kubernetes
----------

Kubernetes manages containerized applications at scale.

It schedules containers, restarts failed workloads, exposes services, manages
configuration, and supports rolling deployments.

Core objects:

- **Pod** - The smallest deployable unit.
- **Deployment** - Manages replicated pods and rollouts.
- **Service** - Provides stable networking for pods.
- **ConfigMap and Secret** - Provide configuration and sensitive values.
- **Ingress** - Routes external HTTP traffic into the cluster.

.. _development-workflow-git-rebase:

Git Rebase
----------

Git rebase moves or combines commits to create a cleaner project history.

It is useful for updating a feature branch on top of the latest main branch or
cleaning local commits before review. Avoid rebasing shared branches unless the
team expects it. For rebase workflows, conflict resolution, and recovery, see
:doc:`Git <../git/index>`.

.. _development-workflow-semantic-versioning:

Semantic Versioning
-------------------

Semantic versioning uses ``MAJOR.MINOR.PATCH`` to communicate changes.

- Increase ``MAJOR`` for breaking changes.
- Increase ``MINOR`` for backward-compatible features.
- Increase ``PATCH`` for backward-compatible bug fixes.

For example, ``2.4.1`` means major version 2, minor version 4, patch version 1.
