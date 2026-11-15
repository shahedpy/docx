Deploy Nginx Configuration Safely
==================================

Treat shared Nginx configuration changes as production releases. Keep
service boundaries clear, validate the active configuration, and verify
application behavior after each reload.

Separate shared and per-service configuration
---------------------------------------------

Use per-service server blocks and small, reviewed shared snippets. Confirm
that the main configuration includes each file in the intended context;
distribution packages differ in their include paths.

.. code-block:: text

   /etc/nginx/
   |-- nginx.conf
   |-- conf.d/
   |   |-- api.conf
   |   `-- web.conf
   `-- snippets/
       |-- tls.conf
       `-- security_headers.conf

Shared settings such as upstreams, ``map`` blocks, log formats, TLS policy,
or included headers can affect several virtual hosts. Use a shared file only
when the owners, review process, and blast radius are clear. Keep unrelated
applications independently testable and maintain a known-good rollback
version.

Validate and reload a change safely
-----------------------------------

A syntax check catches parsing and file-reference errors, but it cannot
prove that a new upstream, route, certificate, or access policy behaves
correctly.

.. figure:: assets/nginx-safe-deployment.svg
   :alt: Safe Nginx configuration release sequence: edit and version the file, run nginx -t, reload Nginx, verify endpoints and logs, and restore the known-good config if verification fails.
   :align: center
   :width: 100%
   :class: topic-infographic

   Validate before reloading, then confirm the changed route or service works.

.. code-block:: console

   sudo nginx -t
   sudo nginx -T
   sudo systemctl reload nginx
   sudo systemctl status nginx
   curl -fsS https://app.example.com/health

Review ``nginx -T`` output locally before sharing it because configuration
may expose private paths or credentials. Run the same test command and
configuration path used by the service. Test the change in staging or CI
when available, then verify access logs, error rates, upstream connectivity,
and important application endpoints after reload.

A reload starts workers with the new configuration while old workers finish
existing requests. Long-lived connections can keep old workers alive longer.
If the change fails verification, restore the last known-good configuration,
run ``nginx -t``, reload, and repeat the same health checks.

Related Topics
--------------

- :doc:`Nginx configuration fundamentals <index>`
- :doc:`Configure Nginx Upstreams for Resilience <upstream_resilience>`
- :doc:`Capacity and Observability <capacity_and_observability>`
- :doc:`TLS and Access Control <tls_and_access_control>`
