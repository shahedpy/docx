Deploy Applications to Kubernetes
=================================

Use a Deployment for a stateless application that should have one or more
replaceable Pod replicas. A Service gives those Pods a stable in-cluster
address. Kubernetes controllers act on the declared configuration; they do
not verify that the application meets its user-facing service objective.

Create a Deployment and Service
-------------------------------

Save the following manifest as ``web.yaml``. Replace the image with an
application image you own and update the health-check path to one that the
application serves:

.. code-block:: yaml

   apiVersion: apps/v1
   kind: Deployment
   metadata:
     name: web
   spec:
     replicas: 2
     selector:
       matchLabels:
         app: web
     template:
       metadata:
         labels:
           app: web
       spec:
         containers:
           - name: web
             image: registry.example.com/team/web:RELEASE_TAG
             ports:
               - name: http
                 containerPort: 8080
             resources:
               requests:
                 cpu: 100m
                 memory: 128Mi
               limits:
                 memory: 256Mi
             readinessProbe:
               httpGet:
                 path: /healthz
                 port: http
               periodSeconds: 10
   ---
   apiVersion: v1
   kind: Service
   metadata:
     name: web
   spec:
     selector:
       app: web
     ports:
       - name: http
         port: 80
         targetPort: http

The readiness endpoint and named container port must exist in the application.
The resource request helps the scheduler place the Pod; a memory limit can
cause the container to be terminated if it exceeds that limit. CPU throttling
and memory behavior should be reviewed against the application's load tests.

Apply and inspect the rollout:

.. code-block:: bash

   kubectl apply --filename web.yaml
   kubectl rollout status deployment/web
   kubectl get deployment,replicaset,pod,service -l app=web
   kubectl describe deployment web
   kubectl logs deployment/web

The ClusterIP Service is reachable from other workloads in the cluster. Use
an ingress or Gateway API implementation, or a provider-supported load
balancer, to expose a service outside the cluster.

.. _kubernetes-deployment-recovery:

Update and Recover a Deployment
-------------------------------

Change the image to a tested release tag or immutable digest, then apply the
updated manifest. Check the status before and after rollout:

.. code-block:: bash

   kubectl apply --filename web.yaml
   kubectl rollout status deployment/web
   kubectl rollout history deployment/web

If the new ReplicaSet fails health checks, inspect its events and logs. A
rollback restores a previous Deployment revision when that revision remains
available:

.. warning::

   Undo changes the running Deployment's Pod template and may interrupt
   service. Verify the cluster context, namespace, and desired revision in
   the rollout history first. It does not restore database contents or
   reverse external configuration changes.

.. code-block:: bash

   kubectl rollout undo deployment/web
   kubectl rollout status deployment/web

Check application health and key user journeys after the rollout completes.
Kubernetes reports stalled rollouts but does not automatically roll back a
Deployment; automation must explicitly implement that policy.

Keep the source manifest or Helm/Kustomize configuration as the main record
of desired state. A command-line change made only to a live object may be
overwritten by a later reconciliation or redeployment.

Configuration, Secrets, and Security
------------------------------------

Use ConfigMaps for non-secret configuration and a supported secret manager
for credentials. Kubernetes Secret objects are not automatically encrypted
in etcd in every cluster configuration. Restrict read permissions, enable
encryption at rest where supported, avoid writing secret values to logs, and
prefer workload identity when a platform supports it.

Run the container as a non-root user where the image allows it, drop
unneeded capabilities, use a read-only root filesystem when compatible, set
resource requests, and apply namespace quotas or policies where appropriate.
Store images in a controlled registry and restrict who can change deployment
configuration.

Related Topics
--------------

* :doc:`Kubernetes Fundamentals <index>`
* :doc:`Networking and Persistent Storage <networking_storage>`
* :doc:`Docker <../docker>`
* :doc:`CI/CD <../delivery/cicd>`
* :doc:`GitOps <../delivery/gitops>`
* :doc:`DevSecOps and Software Supply Chain Security <../security>`
