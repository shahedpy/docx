Argo CD and GitOps Fundamentals
===============================

GitOps stores the intended configuration of an environment in version
control and uses a controller to reconcile live systems with that desired
state. Git pull requests provide review history; a controller observes the
repository and applies approved changes to a cluster. The live cluster is
observed state, not the long-term source of truth.

Argo CD is a declarative continuous delivery tool for Kubernetes. An Argo CD
Application connects a repository path and revision to a destination cluster
and namespace. Argo CD compares the rendered desired objects with live
objects and reports synchronization and health status.

Separate Build from Reconciliation
----------------------------------

A common delivery flow is:

1. CI tests source and builds a versioned container image.
2. CI scans and publishes the immutable image to a registry.
3. A deployment repository changes the image reference or chart values.
4. A reviewer approves the environment change.
5. Argo CD detects the repository revision and synchronizes the cluster.
6. Operators inspect application health and production signals.

The CI system should not need cluster-admin credentials merely to deploy a
change if Argo CD is responsible for reconciliation. Keep source, build, and
environment manifests in the same repository only when their owners and
promotion requirements align.

Define an Argo CD Application
-----------------------------

This example watches a placeholder repository and path. Replace the repository
URL, revision, path, project, and namespace with values that exist in the
Argo CD environment:

.. code-block:: yaml

   apiVersion: argoproj.io/v1alpha1
   kind: Application
   metadata:
     name: web-staging
     namespace: argocd
   spec:
     project: default
     source:
       repoURL: https://github.com/ORG/ENVIRONMENT-REPOSITORY.git
       targetRevision: main
       path: environments/staging/web
     destination:
       server: https://kubernetes.default.svc
       namespace: web-staging
     syncPolicy:
       automated: {}

Start with manual synchronization in a learning environment if operators
need to inspect the diff before every apply. Automated sync removes that
manual deployment step, but it does not mean that deleting resources is
automatically safe. Pruning and self-healing are separate policy choices;
enable them only after reviewing deletion, drift, and recovery behavior.

Promote Changes Safely
----------------------

Use separate directory paths, branches, or repositories for environments
when they need different review and access boundaries. Promote a tested image
by changing its digest or release tag through a reviewed commit; do not build
a different image in the deployment controller. Protect the target branch,
validate manifests in CI, restrict Argo CD repository credentials, and keep
secret values encrypted or external to the repository.

Use ``argocd app get`` or the Argo CD interface to inspect sync and health
state. Compare a failed sync with its rendered manifests and Kubernetes
events. Revert the desired-state commit to restore a prior manifest; confirm
that the application and data can safely return to that revision.

.. code-block:: bash

   argocd app get web-staging
   argocd app diff web-staging
   argocd app history web-staging

Commands require the Argo CD CLI to be installed and authenticated to the
intended server. Never place an admin token in a script or commit it to Git.

Related Topics
--------------

* :doc:`CI/CD Fundamentals, Jenkins, and GitHub Actions <cicd>`
* :doc:`Git <../../git/index>`
* :doc:`Deploying Applications to Kubernetes <../kubernetes/applications>`
* :doc:`Observability <../observability>`

References
----------

* `Argo CD documentation <https://argo-cd.readthedocs.io/en/stable/>`__
* `Argo CD automated sync policy <https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/>`__
* `Kubernetes declarative object management <https://kubernetes.io/docs/tasks/manage-kubernetes-objects/declarative-config/>`__
