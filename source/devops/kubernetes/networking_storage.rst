Kubernetes Networking and Persistent Storage
============================================

Kubernetes networking gives Pods, Services, and external clients distinct
communication paths. Storage resources separate an application's request for
data from the platform-specific volume that satisfies it.

Services, Ingress, and Gateway API
----------------------------------

Pods can be replaced and receive different IP addresses. A Service selects
Pods by labels and offers a stable virtual address. ``ClusterIP`` is for
in-cluster access; ``NodePort`` exposes a port on each node; ``LoadBalancer``
requests an external load balancer when the cluster platform provides one.

An Ingress resource describes HTTP or HTTPS routing, but requires an Ingress
controller to implement it. The Kubernetes Ingress API remains supported but
is frozen; the Kubernetes project recommends the Gateway API for new routing
capabilities. Gateway API also requires a compatible implementation. Verify
the controller, load balancer, TLS handling, health checks, and network policy
for the chosen platform rather than assuming that creating an API object
installs its implementation.

NetworkPolicy objects can restrict Pod traffic only when the installed
network plugin implements them. Start from the plugin's policy model, define
required ingress and egress, and test DNS, service-to-service, and external
traffic after applying a policy.

Persistent Volumes and Claims
-----------------------------

* A **PersistentVolume (PV)** represents storage provisioned for the cluster.
* A **PersistentVolumeClaim (PVC)** requests storage capacity and access
  behavior for a namespaced workload.
* A **StorageClass** describes a provisioner and policy for dynamic volume
  creation, such as disk type and reclaim behavior.
* A **volume mount** makes a claim available at a path inside a Pod.

Before requesting storage, list the cluster's storage classes and inspect the
reclaim policy with the cluster administrator. A default class may not exist,
and deleting a claim may lead to storage deletion depending on the provisioner
and reclaim policy.

.. code-block:: bash

   kubectl get storageclass
   kubectl get persistentvolume
   kubectl get persistentvolumeclaim --all-namespaces

Stateful Workloads
------------------

A StatefulSet is useful when replicas need stable network identities or
separate persistent claims. It does not make the application itself
replication-safe. Databases still need a supported cluster topology, backups,
restore tests, failover handling, and ordered upgrades.

Do not use ``hostPath`` for production state merely because it is easy to
configure: it ties the data to a particular node and has security and
availability implications. Prefer the cluster's documented CSI-backed
storage class or an external managed data service. Test how snapshots,
resizing, node loss, and claim deletion behave with that specific provider.

Troubleshoot Connectivity and Claims
------------------------------------

.. code-block:: bash

   kubectl get service,endpointslice -n NAMESPACE
   kubectl get pods -n NAMESPACE -o wide
   kubectl describe service SERVICE_NAME -n NAMESPACE
   kubectl describe persistentvolumeclaim CLAIM_NAME -n NAMESPACE
   kubectl get events -n NAMESPACE --sort-by=.metadata.creationTimestamp

Check label selectors, endpoint readiness, DNS, network policy, external
load-balancer status, the storage class, capacity, and volume attachment
events. A ``Pending`` claim often points to a missing storage class, an
unsatisfied access mode, a quota, or an unavailable provisioner.

Related Topics
--------------

* :doc:`Kubernetes Fundamentals <index>`
* :doc:`Deploying Applications <applications>`
* :doc:`Linux System Administration <../linux/system_administration>`
* :doc:`Backup and Disaster Recovery <../backup_recovery>`

References
----------

* `Kubernetes Services and networking <https://kubernetes.io/docs/concepts/services-networking/>`__
* `Kubernetes Ingress <https://kubernetes.io/docs/concepts/services-networking/ingress/>`__
* `Kubernetes Gateway API <https://gateway-api.sigs.k8s.io/>`__
* `Kubernetes persistent volumes <https://kubernetes.io/docs/concepts/storage/persistent-volumes/>`__
* `Kubernetes StatefulSets <https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/>`__
