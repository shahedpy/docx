.. _vapt:

Vulnerability Assessment and Penetration Testing (VAPT)
=======================================================

VAPT combines **vulnerability assessment**, which identifies and triages
potential weaknesses, with **penetration testing**, which safely validates
whether an authorized tester can use a weakness to affect a real system.
Together they provide evidence for fixing exploitable problems before they
harm users or data. The work must have written authorization, a defined scope,
test accounts, a contact for incidents, and agreed limits on disruptive tests.

Start with :doc:`authentication and authorization <../authentication/index>`
and :doc:`DevSecOps controls <security>` if those concepts are unfamiliar.
VAPT is a focused assessment of a particular system and point in time; secure
design, code review, automated checks, monitoring, and patching continue
between assessments.

.. figure:: assets/vapt-authorized-assessment-lifecycle.svg
   :alt: Five stages show an authorized security assessment moving from scope and asset mapping through validation, risk prioritization, and retesting.
   :align: center
   :width: 100%
   :class: topic-infographic

   Scope, evidence, remediation, and retesting form one traceable workflow.

Assessment and Testing
----------------------

.. list-table:: Vulnerability assessment compared with penetration testing
   :header-rows: 1
   :widths: 24 38 38

   * - Question
     - Vulnerability assessment
     - Penetration testing
   * - Primary aim
     - Find and classify possible weaknesses across the agreed assets.
     - Demonstrate, within agreed limits, whether a weakness is exploitable
       and what it permits.
   * - Typical evidence
     - Inventory, configuration review, scanner results, and suspected
       findings awaiting validation.
     - Reproducible behavior, affected privileges or data, and a bounded
       proof of impact.
   * - Limit
     - A reported finding may be a false positive or may not be reachable.
     - The test samples paths and conditions; it cannot prove the absence of
       other vulnerabilities.

Both approaches matter. A broad assessment helps find exposed services,
outdated packages, and configuration mistakes. A controlled penetration test
checks whether important findings actually cross a security boundary. This
supports risk decisions, release readiness, and remediation planning.

Scope and Knowledge Levels
--------------------------

Choose an approach based on the information given to the tester, not on how
aggressive the test will be:

* **Black-box:** little or no internal design information; useful for the
  externally visible attack surface, though coverage may be limited.
* **White-box:** source code, architecture, configuration, and suitable test
  access are available; useful for tracing hidden paths and controls.
* **Gray-box:** selected design information and accounts are available; useful
  for testing role changes, authenticated APIs, and tenant boundaries.

Record included domains, APIs, IP ranges, environments, third-party systems,
accounts and roles, test windows, data handling, prohibited techniques,
rate limits, and escalation contacts. Keep production testing bounded; use
staging and synthetic data for destructive or high-volume scenarios.

VAPT Lifecycle
--------------

1. **Define scope:** agree on assets, objectives, permissions, test limits,
   and success criteria.
2. **Gather information:** map reachable hosts, routes, roles, data flows,
   technologies, and trust boundaries.
3. **Discover vulnerabilities:** review behavior, code and configuration where
   available, dependencies, exposed services, and scanner leads.
4. **Validate:** reproduce suspected issues and discard false positives;
   record the exact affected version, role, request, and conditions.
5. **Exploit safely:** demonstrate only the minimum impact needed to establish
   risk. Stop at the agreed boundary and protect test evidence.
6. **Assess risk:** combine impact, likelihood, exposure, required privileges,
   affected data, and existing controls.
7. **Report:** provide evidence, impact, affected assets, owner, priority, and
   actionable remediation for each confirmed finding.
8. **Remediate:** fix the underlying control, update tests and configuration,
   and deploy through the normal review process.
9. **Retest:** repeat the original reproduction and nearby abuse cases against
   the deployed fix; record whether the issue is resolved, partially fixed,
   or still present.

.. figure:: assets/vapt-finding-to-retest.svg
   :alt: A confirmed finding becomes a prioritized risk and an assigned fix. A
         retest verifies the fix; a failed retest returns to remediation.
   :align: center
   :width: 100%
   :class: topic-infographic

   Keep the evidence and finding ID through remediation and retesting so the
   outcome remains traceable.

Reconnaissance, Discovery, and Threat Families
-----------------------------------------------

The early assessment steps explain how the later findings were reached. Keep
them separate from exploitation and keep every action inside the approved
scope:

* **Passive reconnaissance** uses information that is already public or
  provided by the owner, such as registered domains, published endpoints,
  documentation, metadata, and approved architecture records. It should not
  contact a target simply to confirm a guess.
* **Active discovery** sends bounded requests to approved hosts to inventory
  reachable services, routes, and versions. Rate-limit the work, identify the
  test source, and stop when the scope or traffic budget is exhausted.
* **Enumeration** adds meaning to a discovered service: its identity, access
  boundary, supported operations, and safe test accounts. A list of open ports
  is an inventory lead, not proof of a vulnerability.
* **Vulnerability analysis** connects a suspected weakness to an affected
  version, reachable path, required privilege, and realistic impact. Use CVE
  for a public issue identifier, CWE for a weakness family, and CVSS as one
  severity input rather than an automatic priority.
* **Human and endpoint threats** include phishing, pretexting, credential
  reuse, unsafe removable media, and malware. Test awareness and controls only
  with explicit approval; prefer simulations, synthetic data, and a clear stop
  condition.

.. figure:: assets/vapt-coverage-and-controls.svg
   :alt: Three columns compare web and API, network and service, and human and endpoint assessment areas with representative risks and defensive checks.
   :align: center
   :width: 100%
   :class: topic-infographic

   A scanner creates leads; the assessment connects each lead to a boundary,
   control, owner, and retest.

.. legacy-anchor:: what-to-test

Assessment Scope
----------------

Use the system's threat model and data flows to choose cases. The layers
below overlap: a web page may call an API, which depends on a reverse proxy,
server, and network controls.

.. list-table:: Coverage across application and infrastructure boundaries
   :header-rows: 1
   :widths: 23 77

   * - Area
     - Representative questions
   * - Web application
     - Can untrusted input reach an unsafe output or query? Are session,
       CSRF, upload, and error-handling controls effective?
   * - API
     - Does every method and object enforce the caller's permission? Can a
       user change an ID, tenant, field, or workflow state to cross a boundary?
       Are tokens, rate limits, and error responses handled safely?
   * - Authentication and authorization
     - Do login, logout, recovery, MFA, and session expiry behave as intended?
       Are role and object-level checks made on the server for every request?
   * - Business logic
     - Can a user skip approval, repeat a discount, change a payment amount,
       or use steps out of order even when every individual request is valid?
   * - Server and network
     - Are only intended ports and admin interfaces exposed? Are TLS,
       reverse-proxy forwarding, service permissions, patch levels, and
       segmentation configured as intended?

The `OWASP Top 10 <https://owasp.org/projects/top-ten/>`__ is a useful web
application risk awareness map, not a complete test plan. Use the
`OWASP Web Security Testing Guide
<https://owasp.org/projects/web-security-testing-guide/>`__ for test ideas and
the `OWASP API Security Top 10
<https://owasp.org/www-project-api-security/>`__ for API-specific risks. Add
system-specific authorization and business-rule cases even when they do not
fit neatly into a list.

Manual Testing and Tools
------------------------

Automated scanning efficiently finds known signatures, missing headers,
outdated dependencies, and exposed services. Manual testing is needed to
understand roles, workflows, business intent, and the real impact of a
finding. Neither substitutes for the other. A scanner alert is a lead:
reproduce it, inspect the conditions and affected asset, and document why it
is confirmed or a false positive. Avoid declaring a vulnerability solely
from a version string when the vulnerable path is unreachable or patched.

.. list-table:: Common tools and their appropriate role
   :header-rows: 1
   :widths: 28 72

   * - Tool
     - Typical use
   * - Burp Suite
     - Inspect and replay web or API requests during authorized manual tests;
       compare behavior across roles and objects.
   * - OWASP ZAP
     - Proxy requests and run passive or carefully scoped active web scans.
       See the :doc:`DevSecOps baseline example <security>`.
   * - Nmap
     - Inventory reachable hosts, ports, and services within an approved
       network scope. See :doc:`Nmap Host and Service Discovery
       <../networking/nmap>` for the command workflow and scan-state limits.
   * - Nikto
     - Check an authorized web server for known misconfiguration and
       potentially risky files; verify results manually.
   * - Dependency and security scanners
     - Check packages, source patterns, images, and configuration for known
       issues. See :doc:`Security Test Types <security>` for SAST, SCA,
       DAST, IAST, and fuzzing.

Severity, Reporting, and Retesting
----------------------------------

Severity describes technical impact and exploitability; priority also
reflects business context. A reachable issue affecting sensitive data or a
privileged public service may need faster action than a high scanner score on
an isolated, unused component. Record the scoring method (for example,
`CVSS <https://www.first.org/cvss/>`__) and then document exposure,
preconditions, affected users, compensating controls, and the reason for any
priority change. Agree on owners and deadlines; track accepted risk with an
expiry and review date.

A useful VAPT report contains:

* Executive summary, scope, dates, authorization, and limitations.
* Method, accounts or roles tested, and a coverage summary.
* A finding ID for each confirmed issue, affected asset and version,
  severity, business impact, safe reproduction steps, and redacted evidence.
* Root cause, recommended fix, owner, target date, and any temporary control.
* Retest status with date, environment, build or release, and evidence that the
  original path and related paths were checked.

Restrict report access and remove secrets, tokens, and personal data from
evidence. After a fix, test the original issue with the same role and
conditions, then a nearby regression case. Re-running a scanner alone is not
enough for authorization or business-logic findings.

.. _django-vapt-checklist:

VAPT for Django Applications
----------------------------

Django offers built-in protections for several common risks: CSRF middleware,
parameterized ORM queries that help prevent SQL injection when used correctly,
template autoescaping that reduces XSS risk, clickjacking middleware,
configurable password hashing, session handling, and host validation through
``ALLOWED_HOSTS``. These protections depend on correct use and deployment.
Raw HTML, unsafe SQL, missing middleware, permissive settings, and application
logic can bypass or weaken them. **Django does not replace VAPT.** See
`Security in Django <https://docs.djangoproject.com/en/stable/topics/security/>`__
and the `Django deployment checklist
<https://docs.djangoproject.com/en/stable/howto/deployment/checklist/>`__.

Test Django applications across these boundaries:

* **Identity and access:** test login, logout, password reset, account
  recovery, session expiry, brute-force and rate-limit behavior. Compare
  anonymous, ordinary, staff, and cross-tenant accounts. Verify permissions
  on each view and API action, especially object-level authorization/IDOR
  (see :ref:`idor-prevention`), exports, admin functions, and writable serializer
  fields. Hiding a button in a template does not enforce permission.
* **Business rules and data:** try unauthorized state transitions and repeated
  actions. Inspect raw SQL, ``extra()``, and custom query construction for
  untrusted input. Check responses, logs, backups, and errors for sensitive
  data exposure.
* **Files and secrets:** validate upload type, size, storage location,
  download permission, and processing behavior. Look for hardcoded secrets in
  source, settings, images, and build artifacts; rotate any exposed credential.
* **Production settings and browser controls:** run
  ``python manage.py check --deploy`` with the production settings module.
  Verify ``DEBUG`` is off; ``ALLOWED_HOSTS``, CSRF, security and clickjacking
  middleware are correct; cookies use appropriate ``Secure``, ``HttpOnly``,
  and ``SameSite`` settings; and HTTPS redirects, HSTS, and security headers
  match the deployment. Review trusted proxy headers carefully so requests
  cannot spoof their original scheme or host.
* **Dependencies and infrastructure:** review third-party Django and Python
  packages for known vulnerabilities. Check Nginx or another reverse proxy,
  static and media handling, exposed ports, administrative access, and server
  or network boundaries. See :doc:`Nginx <nginx/index>` and
  :doc:`DevSecOps supply-chain checks <security>`.

Turn confirmed authorization and workflow defects into regression tests with
multiple users and roles. Retest the deployed configuration as well as the
application code; a secure view behind a misconfigured proxy is still an
exposed system.

Related Topics
--------------

* :doc:`DevSecOps and Software Supply Chain Security <security>`
* :doc:`Authentication and Authorization <../authentication/index>`
* :doc:`Django <../backend/django/index>` and
  :doc:`Backend Shipping Checklist <../backend/shipping_checklist>`
* :doc:`Software Testing and Quality Assurance <../software_testing/index>`
