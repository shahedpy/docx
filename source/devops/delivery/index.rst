CI/CD and GitOps
================

Continuous integration and delivery automate checks and release preparation.
Continuous deployment goes further by releasing every eligible change to a
target environment without a separate human release decision. GitOps applies
the same reviewable change model to infrastructure or application state that
a controller reconciles from Git.

Use :doc:`CI/CD Fundamentals, Jenkins, and GitHub Actions <cicd>` to build and
verify an application. Use :doc:`Argo CD and GitOps <gitops>` when a cluster
should continuously reconcile its declared configuration from a repository.
These systems can work together: CI builds and publishes an immutable image,
then a reviewed repository change updates the environment's desired image.

Related Topics
--------------

* :doc:`Git <../../git/index>`
* :doc:`Docker <../docker>`
* :doc:`Kubernetes <../kubernetes/index>`
* :doc:`Terraform <../terraform>`
* :doc:`Observability <../observability>`

.. toctree::
   :maxdepth: 1
   :caption: Delivery Topics

   cicd
   gitops
