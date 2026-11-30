Monitoring, Logging, and Observability
======================================

Monitoring records known signals and alerts on conditions that require
attention. Observability uses a system's outputs to investigate behavior that
was not fully anticipated. Both help teams answer whether a service is
available, why it is failing, and what changed.

.. figure:: assets/observability-telemetry-pipeline.svg
   :alt: Observability and telemetry pipeline where microservices emit metrics to Prometheus, structured logs to ELK Stack or Loki, and distributed traces to OpenTelemetry and Jaeger, all correlated in Grafana for Slack, Email, and PagerDuty alerting.
   :width: 100%
   :align: center
   :class: topic-infographic

   Microservices emit metrics, logs, and traces along separate collection pipelines that converge in Grafana for correlation and alerting.

Choose Signals for Questions
----------------------------

.. list-table:: Common telemetry signals
   :header-rows: 1
   :widths: 20 38 42

   * - Signal
     - What it records
     - Useful questions
   * - Metrics
     - Numeric measurements over time, usually aggregated.
     - Is latency rising? Are requests failing? Is CPU or queue depth near a limit?
   * - Logs
     - Individual timestamped events, ideally structured.
     - What did this process report for a particular request or failure?
   * - Traces
     - A request's path and timing across services.
     - Which dependency or operation added latency or failed?
   * - Events and profiles
     - State changes or sampled resource use at finer code boundaries.
     - What changed in the platform? Which code path consumes resources?

Give related telemetry a request, trace, deployment, or service identifier so
an operator can move between signals. Add instrumentation that answers user
and operational questions rather than collecting every possible field.

Monitoring and Alerting Fundamentals
------------------------------------

Choose a small set of service indicators such as request success, latency,
throughput, and saturation. Define service-level objectives for the behavior
users need, with a time window and an owner. Alert when a user-facing symptom
or a fast-moving risk needs action; use dashboards and lower-priority
notifications for context.

An actionable alert names the affected service, the observed condition, its
impact, a runbook, and the expected responder. Test the alert route and
escalation path. Tune alerts that page without action, and retain the
underlying signal so an operator can verify that recovery succeeded.

Prometheus and Grafana
----------------------

Prometheus collects numeric time-series metrics, commonly by scraping HTTP
endpoints. It stores metric samples with timestamps and labels, provides
PromQL for queries, and can evaluate recording and alerting rules. Exporters
make metrics available for systems that do not expose a Prometheus endpoint.
Prometheus is designed for operational monitoring; it is not a complete
event ledger or an exact billing system.

A small scrape configuration might look like this:

.. code-block:: yaml

   global:
     scrape_interval: 30s

   scrape_configs:
     - job_name: node
       static_configs:
         - targets: ["node-exporter:9100"]

Replace the target with an endpoint reachable from Prometheus. Restrict access
to metrics endpoints and avoid high-cardinality labels such as raw user IDs,
full URLs, or unbounded error text; they can increase storage cost and degrade
queries.

Grafana connects to data sources such as Prometheus, Elasticsearch, and
managed monitoring backends. A dashboard combines queries and panels to show
the state of a service. Keep dashboards focused on a question, label units,
show an appropriate time range, and link alerts to the relevant dashboard and
runbook. Grafana visualizes data; it does not replace the storage and query
system behind each data source.

Log Management: ELK and EFK
---------------------------

Centralized logging collects application and system events from multiple
hosts, adds useful context, and makes them searchable with access controls and
retention rules.

The **Elastic Stack**, commonly called ELK, includes Elasticsearch for
indexing and searching, Kibana for exploration and dashboards, and optional
ingestion components. Logstash can parse and transform event pipelines.
Elastic Agent now replaces Beats for many new collection workflows; check
the chosen Elastic deployment's current support and version requirements.

The **EFK** name usually describes Elasticsearch, Fluentd, and Kibana.
Fluentd collects and routes events using plugins before they reach a store.
Fluent Bit is a smaller telemetry agent commonly used as a node-level
collector; it can parse, buffer, and forward telemetry. Some teams use
Fluent Bit in an EFK-style pipeline. These names describe common combinations,
not one required architecture.

Choose parsers, index or data-stream naming, retention, access controls,
encryption, and deletion behavior before production use. Do not place
passwords, authorization headers, session tokens, personal data, or large
request bodies in logs without a documented need and access policy.

Grafana Loki, Alloy, and Grafana
--------------------------------

**Grafana Loki** stores and queries log streams. **Grafana Alloy** runs near
the workloads, reads selected systemd journal entries or log files, and sends
them to Loki. **Grafana** queries Loki with LogQL and presents the results in
Explore, dashboards, and alerts. This separates collection, storage, and
visualization while allowing logs to be correlated with metrics and traces.

A small Alloy example that collects one application's text logs is:

.. code-block:: hcl

   loki.source.file "myapp_backup" {
     targets = [{
       "__path__" = "/var/log/myapp/backup/*.log",
       "job"      = "myapp-backup",
     }]
     forward_to = [loki.write.central.receiver]
     file_match {
       enabled = true
     }
   }

   loki.write "central" {
     endpoint {
       url = "https://loki.example.invalid/loki/api/v1/push"
     }
   }

Replace the example endpoint and configure its authentication and TLS trust
using the collector's supported secret mechanism. Limit file access to the
Alloy service account. To collect systemd logs, use Alloy's journal source
instead of scraping the same events from both the journal and text files.
Use stable, low-cardinality labels such as service, environment, and host;
keep request IDs, user IDs, and other per-event values in the log body rather
than labels. Set Loki retention and storage limits deliberately, and monitor
the collector's delivery errors and local buffering so a backend outage is
visible.

OpenTelemetry for Traces, Metrics, and Logs
-------------------------------------------

OpenTelemetry is a vendor-neutral set of APIs, SDKs, and collection tools to
generate, process, and export telemetry. It is not itself a storage or
visualization backend. Applications can use language SDKs to instrument
requests, create spans, record metrics, and attach trace context. The
OpenTelemetry Collector can receive, process, and export telemetry to one or
more compatible backends.

Start with the paths that cross a service boundary. Propagate trace context
through supported HTTP or messaging protocols, export only useful attributes,
and sample traces in a way that preserves incident evidence. Verify that
collector queues, exporters, and backend retention can handle outages and
traffic peaks.

Practical Monitoring Workflow
-----------------------------

For one web application, begin with the user-visible request path:

1. Measure request count, error rate, and latency at the application boundary.
2. Export host or container CPU, memory, disk, restart, and queue metrics.
3. Emit structured logs with timestamp, severity, service name, and a
   request or trace identifier.
4. Instrument key cross-service operations with OpenTelemetry spans.
5. Create a dashboard that links request behavior to dependency and capacity
   signals.
6. Alert on a sustained rise in user-visible errors or latency, and add a
   runbook that explains first checks and escalation.
7. Test the telemetry and alert path by generating a controlled failure in a
   non-production environment.

During an incident, state the symptom and time range first, compare it with
the last deployment or infrastructure change, then use a request identifier
to correlate logs and traces. Confirm recovery from both the telemetry and
the user-facing health check. See :doc:`Server Health Check Operations
<server_health_checks>` for Linux host commands.

On-Call, Incidents, and Post-Incident Review
--------------------------------------------

An alert starts an investigation; it does not by itself explain user impact
or identify a root cause. For a significant incident, assign an incident lead,
state the affected service and current impact, and keep a timestamped record
of decisions and evidence.

1. **Detect and scope:** confirm the symptom with service signals and identify
   affected users, dependencies, and regions.
2. **Stabilize:** stop a harmful rollout, shed load, fail over, or roll back
   using the service's tested recovery procedure.
3. **Communicate:** share concise status updates with the people who need to
   coordinate or make decisions.
4. **Restore and verify:** check the user-facing path and the service's
   recovery objectives, not only that a process is running.
5. **Review and improve:** write a blameless timeline, identify contributing
   conditions, assign owners and dates to follow-up work, and track those
   actions to completion.

Use the incident record to improve tests, alerts, deployment safety, and
runbooks. Preserve evidence and follow the security-response process when the
incident may involve unauthorized access or data exposure; see
:doc:`DevSecOps and Software Supply Chain Security <security>`.

Related Topics
--------------

* :doc:`DevOps Lifecycle <index>`
* :doc:`CI/CD and GitOps <delivery/index>`
* :doc:`Kubernetes <kubernetes/index>`
* :doc:`AWS operations <aws/index>`
* :doc:`Backup and Disaster Recovery <backup_recovery>`
* :doc:`DevSecOps and Software Supply Chain Security <security>`

References
----------

* `Prometheus overview <https://prometheus.io/docs/introduction/overview/>`__
* `Grafana dashboards <https://grafana.com/docs/grafana/latest/fundamentals/dashboards-overview/>`__
* `OpenTelemetry overview <https://opentelemetry.io/docs/what-is-opentelemetry/>`__
* `OpenTelemetry signals <https://opentelemetry.io/docs/concepts/signals/>`__
* `Elastic Stack overview <https://www.elastic.co/guide/en/elastic-stack/current/overview.html>`__
* `Fluent Bit documentation <https://docs.fluentbit.io/manual/>`__
* `Grafana Loki documentation <https://grafana.com/docs/loki/latest/>`__
* `Grafana Alloy file log source <https://grafana.com/docs/alloy/latest/reference/components/loki/loki.source.file/>`__
* `Grafana Alloy Linux log collection <https://grafana.com/docs/alloy/latest/monitor/monitor-linux/>`__
