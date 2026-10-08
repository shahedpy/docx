Deploy a Kubernetes Cluster and Use Rancher
===========================================

Deploying a cluster means installing or obtaining its control plane, joining
nodes, configuring networking, and verifying the platform before workloads
depend on it. The exact installation steps are specific to the distribution
and release. Use the selected platform's current compatibility and upgrade
documentation for executable installation commands.

Create a Local Learning Cluster
-------------------------------

``kind`` runs Kubernetes nodes in containers and is useful for disposable
local learning and CI checks. Install it from the
`official kind guide <https://kind.sigs.k8s.io/docs/user/quick-start/>`__
with a compatible container runtime, then create and verify a cluster:

.. code-block:: bash

   kind create cluster --name devops-lab
   kubectl config current-context
   kubectl get nodes
   kubectl get pods --all-namespaces

Delete the disposable cluster after saving any manifests or data that must
remain:

.. code-block:: bash

   kind delete cluster --name devops-lab

This local environment does not demonstrate production capacity, external
load balancing, cloud storage, or multi-zone availability.

Deploy a Multi-node Self-managed Cluster
----------------------------------------

For a production self-managed environment, first compare the labor and
recovery requirements with a managed service. A ``kubeadm`` cluster needs a
supported Linux release, a compatible container runtime, unique host
identities, routable node addresses, firewall rules for the chosen design,
and an agreed Pod and Service address plan. The selected CNI network add-on
may require specific arguments, and its Pod CIDR must not overlap with host
or service networks.

The high-level kubeadm sequence is:

1. Prepare the control-plane and worker nodes using the current Kubernetes
   installation instructions. Keep ``kubeadm``, the control-plane
   components, and kubelet within the supported version-skew policy.
2. For a cluster that may later become highly available, choose the shared
   control-plane endpoint and load-balancer design before initialization.
3. Initialize the first control-plane node using the configuration for the
   selected network add-on. Install exactly one CNI-based Pod network.
4. Verify that the control-plane components and CoreDNS become healthy.
   Retain the generated join command as a secret; it authorizes nodes to join.
5. Join worker nodes with the generated command. Check ``kubectl get nodes``
   and verify that each node reaches ``Ready``.
6. Configure separate least-privilege kubeconfigs, back up etcd, monitor
   control-plane and node health, and rehearse upgrades and node replacement.

The generated ``admin.conf`` grants cluster-admin access. Do not distribute it
to application teams. For high availability, use multiple control-plane
instances behind the chosen endpoint and plan etcd quorum and backups; a
single-control-plane learning cluster is a failure domain.

For the exact command sequence, host prerequisites, CNI installation, and
joining nodes, follow the
`Kubernetes kubeadm cluster guide <https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/>`__.

Rancher Overview and Practical Use
----------------------------------

Rancher Manager provides a central interface for managing Kubernetes
clusters, access, projects, and workloads. Depending on the provider and
cluster type, it can provision a cluster or register an existing one; the
available lifecycle operations are not identical for every cluster.

A safe evaluation workflow is:

1. Choose a supported Rancher release and verify its Kubernetes compatibility
   matrix. Review the documented installation architecture and backups.
2. Install Rancher using its current official procedure on an isolated,
   secured management environment with TLS and a protected administrator
   account.
3. Register a disposable cluster first. Cluster registration requires
   powerful permissions on that cluster; review the generated manifest and
   requested access before applying it.
4. Create explicit user or group roles and namespace boundaries. Verify
   which users can view, deploy, and administer workloads.
5. Test cluster health, access logging, monitoring, upgrades, and removal in
   the environment's supported workflow before managing production clusters.

Rancher is a management layer, not a replacement for Kubernetes knowledge.
Continue to verify cluster networking, workload state, and storage through
the Kubernetes API and the underlying provider. Avoid assuming that every
cluster can be upgraded or deleted from the Rancher interface.

Verification and Troubleshooting
---------------------------------

.. code-block:: bash

   kubectl config get-contexts
   kubectl get nodes -o wide
   kubectl get pods -A
   kubectl describe node NODE_NAME
   kubectl get events -A --sort-by=.metadata.creationTimestamp

If a node is not ready, check the container runtime, kubelet service, node
conditions, CNI pods, routes, and firewall before changing cluster objects.
For an unavailable workload, inspect its events, logs, image pull status,
resource requests, probes, and storage claims.

Related Topics
--------------

* :doc:`Kubernetes Fundamentals <index>`
* :doc:`Deploying Applications <applications>`
* :doc:`Networking and Persistent Storage <networking_storage>`
* :doc:`Infrastructure as Code with Terraform <../terraform>`

References
----------

* `Kubeadm production cluster guide <https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/>`__
* `Rancher cluster registration guide <https://ranchermanager.docs.rancher.com/how-to-guides/new-user-guides/kubernetes-clusters-in-rancher-setup/register-existing-clusters>`__
* `Rancher documentation <https://ranchermanager.docs.rancher.com/>`__
