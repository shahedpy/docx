Kubernetes Fundamentals and Architecture
========================================

Kubernetes orchestrates containerized applications across a cluster. It
accepts declarative API objects and runs controllers that compare the actual
cluster with the requested state. This can replace repetitive scheduling and
rollout work, but it adds a control plane, network and storage integrations,
access policy, upgrades, and on-call responsibilities.

Cluster Architecture
--------------------

A cluster has a control plane and worker nodes. Managed Kubernetes services
operate much of the control plane; self-managed installations require the
operator to run and protect those components.

.. figure:: assets/kubernetes-cluster-architecture.svg
   :alt: Kubernetes cluster architecture showing kubectl communicating over HTTPS with the control plane kube-apiserver, etcd, scheduler, and controller manager, plus worker nodes running kubelet, kube-proxy, and microservice pods.
   :width: 100%
   :align: center
   :class: topic-infographic

   Kubernetes control plane components coordinate desired cluster state via the API server and etcd while worker node agents run microservice pods.

.. list-table:: Core Kubernetes components
   :header-rows: 1
   :widths: 28 72

   * - Component
     - Responsibility
   * - API server
     - Exposes the Kubernetes API and validates or serves cluster objects.
   * - etcd
     - Stores cluster state. Back it up using the supported procedure for the cluster distribution.
   * - Scheduler
     - Assigns unscheduled Pods to nodes that meet their resource and placement requirements.
   * - Controller manager
     - Runs control loops that create or update objects to approach the requested state.
   * - Kubelet
     - Runs on each node and ensures that its assigned Pods and containers are running.
   * - Container runtime
     - Pulls images and runs containers through the Container Runtime Interface (CRI).
   * - Cluster networking
     - Connects Pods and implements service or network policy behavior through installed components.
   * - Cluster storage
     - Connects persistent volume claims to storage through a storage class and driver.

Pods are the smallest deployable units and may contain one or more closely
related containers. Deployments manage stateless replicas and rollout state;
Services provide stable access to matching Pods. StatefulSets pair stable
identities with persistent claims when an application requires them.
**Namespaces** isolate resources, names, resource quotas, and RBAC policies
across teams or environments (such as ``dev`` and ``prod``) inside a single
cluster. **Helm** acts as the Kubernetes package manager, packaging versioned
manifests into repeatable Charts for consistent multi-environment installs and
rollbacks.

Choose a Kubernetes Platform
----------------------------

.. list-table:: Compare common Kubernetes platform types
   :header-rows: 1
   :widths: 28 36 36

   * - Platform type
     - Useful for
     - Work the team still owns
   * - Local cluster such as kind or minikube
     - Learning manifests and testing application behavior on one workstation.
     - Local resource limits and differences from production.
   * - Managed cloud cluster
     - Production workloads where the team needs Kubernetes but prefers a provider-managed control plane.
     - Workload security, cluster configuration, worker pools or capacity, upgrades within the service model, data, and reliability.
   * - Self-managed cluster with kubeadm or a distribution
     - Environments requiring direct control or on-premises operation.
     - Control plane availability, etcd, node lifecycle, network and storage integration, upgrades, and incidents.
   * - Rancher-managed environment
     - Teams managing multiple Kubernetes clusters through a central interface.
     - Rancher management components, access boundaries, compatibility, and the supported lifecycle of each registered or provisioned cluster.

Do not choose Kubernetes only because an application uses containers. A
single VM, application platform, or managed container service may meet the
requirement with less operational work. Continue to
:doc:`Cluster Deployment and Rancher <clusters>` after choosing the platform.

Operate the Cluster
-------------------

Use a least-privilege ``kubeconfig`` and confirm the current context before
applying changes. A kubeconfig can carry powerful credentials; protect it as
you would an administrative key.

.. code-block:: bash

   kubectl config current-context
   kubectl get nodes
   kubectl get pods --all-namespaces
   kubectl get events --sort-by=.metadata.creationTimestamp

Use :doc:`Deploying Applications <applications>` for a Deployment and
Service example. Learn how :doc:`Networking and Persistent Storage
<networking_storage>` connect workloads to clients and durable data.

Related Topics
--------------

* :doc:`Cluster Deployment and Rancher <clusters>`
* :doc:`Terraform <../terraform>`
* :doc:`Docker <../docker>`
* :doc:`Observability <../observability>`

References
----------

* `Kubernetes cluster architecture <https://kubernetes.io/docs/concepts/architecture/>`__
* `Kubernetes production environment options <https://kubernetes.io/docs/setup/production-environment/>`__

.. toctree::
   :maxdepth: 1
   :caption: Kubernetes Topics

   clusters
   applications
   networking_storage
