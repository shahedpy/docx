DevSecOps and Software Supply Chain Security
============================================

DevSecOps integrates security into software planning, implementation,
delivery, and operation. Developers, operators, and security specialists
share responsibility for reducing risk; automation makes repeatable checks
fast, while people still review findings, make risk decisions, and respond to
incidents. The goal is to find and fix issues while changes are small and to
verify that the software running in production is the software that passed
review.

This approach matters for every application, including a Django service that
uses PostgreSQL, a Docker image deployed to Kubernetes, and the AWS resources
that host it. A security check is useful only when it has an owner, an agreed
response, and a result that can be tied to a source revision or release.

Secure Delivery Workflow
------------------------

Use the security controls that fit the system's data, exposure, and threat
model. Add checks to the existing development and release workflow instead of
creating a separate security process that teams can bypass.

.. list-table:: Security controls across the delivery lifecycle
   :header-rows: 1
   :widths: 18 50 32

   * - Stage
     - Example controls
     - Useful evidence
   * - Plan and design
     - Identify sensitive data, trust boundaries, entry points, abuse cases,
       and operational requirements. Revisit the threat model when those
       boundaries change.
     - Reviewed requirements, data-flow diagrams, and risk decisions.
   * - Code and dependencies
     - Review authentication and authorization, validate untrusted input,
       use safe database APIs, scan source code, audit direct and transitive
       packages, and prevent credentials from entering Git.
     - Review history, tests, scanner results, and a lock file or dependency
       inventory.
   * - Build and test
     - Run unit and integration tests, use fuzzing for parsers or complex
       input boundaries where it adds value, test a running preview with
       DAST, scan infrastructure and container configuration, and produce a
       software bill of materials (SBOM).
     - Reproducible build logs, test results, scan reports, and artifact
       metadata.
   * - Release and deploy
     - Promote the same immutable artifact that passed checks. Verify its
       digest and signature where signing is configured. Require an approved
       identity, scoped permissions, and a tested rollout or rollback path.
     - Source revision, image digest, signature or provenance, approval, and
       deployment health.
   * - Operate and improve
     - Monitor service and host signals, triage new vulnerability reports,
       patch supported systems and dependencies, review access, and rehearse
       incident and recovery procedures.
     - Alerts, patch records, incident timeline, restore evidence, and
       tracked follow-up work.

Threat Modeling and Secure Coding
----------------------------------

Threat modeling is a structured way to ask what can go wrong before or while
designing a system. Start with the assets, trust boundaries, entry points,
data flows, and identities. Consider attacker goals such as reading another
user's data, changing a payment, taking over an account, or reaching an
internal service. Turn important risks into requirements and tests. For a
system-design walkthrough, see :doc:`System Analysis and Design
<../system_analysis_and_design/index>`.

An authorized red-team exercise tests how controls hold up under simulated
attack; blue-team work builds detection, investigation, and response. Scope
both activities to systems the team owns or has explicit permission to test,
then track the findings to a verified fix.

For a Django API, for example, test that a user cannot read another user's
object by changing an ID, that authorization runs on every request, and that
database queries use parameterized ORM operations. Use Django's deploy checks
against the production settings module and audit Python dependencies:

.. code-block:: bash

   python manage.py check --deploy --settings=config.settings.production
   bandit -r myapp/
   pip-audit -r requirements.txt

For PostgreSQL, use a separate runtime role from the schema-migration or
administrative role. Grant it only the database, schema, table, and sequence
privileges the service needs; see :doc:`PostgreSQL role and permission
commands <../postgres/index>`.

Bandit can flag common risky Python patterns. ``pip-audit`` reports known
vulnerabilities in Python dependencies; it does not prove that a package is
safe, detect every malicious package, or analyze application source code.
Review findings, update dependencies through the normal test process, and
retain a documented owner and expiration for accepted exceptions. Django's
deployment checklist and the project's
:doc:`authentication guidance <../authentication/index>` cover related
application controls.

Security Test Types
-------------------

Choose tests by the question they answer:

* **SAST** (static application security testing) analyzes source or compiled
  code without running the application. It can find known risky patterns but
  needs review to distinguish exploitable findings from false positives.
* **SCA** (software composition analysis) inventories dependencies and checks
  them for known vulnerabilities or policy issues. A dependency may still be
  unsafe for reasons a vulnerability database does not report. Review package
  identity, source, and lock-file changes as well as advisory results.
* **DAST** (dynamic application security testing) sends test requests to a
  running application. Run it against an isolated test or preview deployment,
  with test data and explicit authorization.
* **IAST** (interactive application security testing) observes a running
  application while tests exercise it. It depends on compatible runtime
  instrumentation and meaningful test coverage.
* **Fuzzing** supplies unexpected or generated inputs to code such as file
  parsers, protocol handlers, and deserializers. Use a bounded test target and
  preserve inputs that reproduce a failure.

These techniques find different classes of problems. Combine them with code
review, threat modeling, and tests that assert the application's security
rules. For a scoped, manual assessment of a running system and the path from
findings to retesting, see :doc:`Vulnerability Assessment and Penetration
Testing <vapt>`.

For a passive baseline scan of a test deployment with OWASP ZAP, use its
maintained Docker image and target only a host you are authorized to assess:

.. code-block:: bash

   docker run --rm -t ghcr.io/zaproxy/zaproxy:stable \
     zap-baseline.py -t https://staging.example.net

The baseline scan crawls the target and reports passive findings; it is not a
complete active penetration test. For a Python parser or import path, a
coverage-guided fuzzer such as Atheris can exercise byte inputs repeatedly.
Save this as ``fuzz_parser.py`` and adapt the import and expected input error
to the parser under test:

.. code-block:: bash

   python -m pip install atheris

.. code-block:: python

   import sys
   import atheris

   with atheris.instrument_imports():
       from myapp.parser import InvalidPayload, parse_payload

   def test_one_input(data: bytes) -> None:
       try:
           parse_payload(data)
       except InvalidPayload:
           return

   atheris.Setup(sys.argv, test_one_input)
   atheris.Fuzz()

Run it for a bounded number of iterations in an isolated development
environment, for example ``python fuzz_parser.py -atheris_runs=10000``. Add
unexpected crashes to the regression test suite after triage.

Security Checks in GitHub Actions
---------------------------------

Add checks to pull-request and release workflows so a vulnerable change is
visible before promotion. This compact example combines ordinary tests with
Python static and dependency checks. Replace paths and settings with those
used by the project:

.. code-block:: yaml

   name: Python security checks

   on:
     pull_request:

   permissions:
     contents: read

   jobs:
     checks:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v7
         - uses: actions/setup-python@v7
           with:
             python-version: "3.x"
         - name: Install project and security tools
           run: python -m pip install -r requirements-ci.txt
         - name: Run tests
           run: python -m pytest
         - name: Audit Python dependencies
           run: pip-audit -r requirements.txt
         - name: Analyze Python source
           run: bandit -r myapp/
         - name: Check Django production settings
           run: python manage.py check --deploy --settings=config.settings.production

Install scanner versions from a reviewed, pinned development dependency set.
The example assumes ``requirements-ci.txt`` installs the application's test
and scanner dependencies from the project's selected versions.
The deployment check can require environment configuration. Configure a
secret scanner or GitHub secret scanning and push protection where available.
For dependency updates, review the manifest and lock-file changes, not only
the alert count. For source scanning, choose CodeQL or another analyzer that
supports the language and framework.

Give workflow jobs only the permissions they need. Do not expose deployment
credentials to jobs that run untrusted pull-request code. Pin third-party
actions to reviewed full-length commit SHAs in hardened workflows, restrict
deployment environments, and use short-lived credentials where supported.
See :doc:`CI/CD and GitOps <delivery/index>` for the workflow lifecycle and
GitHub Actions basics.

Build, Container, and Infrastructure Integrity
-----------------------------------------------

An image tag can be moved to refer to different bytes. Use an immutable
digest to identify the artifact that passed review, and keep build tools and
development dependencies out of the runtime image when practical. Scan the
image and infrastructure configuration before release. For example, with
Trivy installed from its official distribution:

.. code-block:: bash

   trivy config .
   trivy image --severity HIGH,CRITICAL registry.example.com/team/django@sha256:IMAGE_DIGEST
   trivy image --format cyclonedx --output image-sbom.json \
     registry.example.com/team/django@sha256:IMAGE_DIGEST

These scans can find known vulnerabilities or risky configuration, but they
do not prove an image is safe. Review the finding, severity, exploitability,
runtime exposure, and available patch before deciding whether a release may
proceed. The existing :doc:`Docker guidance <docker>` covers safer image and
runtime defaults; :doc:`Terraform <terraform>` covers plan review and
infrastructure policy checks. Run network vulnerability scans only against
assets that the team owns or is explicitly authorized to assess, with a
written scope and a safe test window for production targets.

For higher-assurance releases, generate an SBOM, record build provenance, and
sign the image digest. Verify the signature and expected signer identity at
deployment or admission time. Signing establishes that an artifact came
through a trusted signing identity; it does not establish that the source is
bug-free. With an image signed by the matching key, verify its signature
before deployment:

.. code-block:: bash

   cosign verify --key cosign.pub registry.example.com/team/django@sha256:IMAGE_DIGEST

Sigstore Cosign can sign and verify container images. Use a controlled
identity or key-management system and protect signing permissions as
production credentials.

Secrets, Identity, and Runtime Defense
--------------------------------------

Never commit a live password, token, private key, or database connection
string. A ``.gitignore`` rule helps prevent new files from being staged, but it
does not remove a secret already committed. Revoke or rotate an exposed
credential first, inspect its use, and then remove the leaked value from
repository history if needed. Do not log credentials or place them in Docker
build arguments, image layers, public build artifacts, or issue reports.

Use a managed secret store such as AWS Secrets Manager or Vault for runtime
credentials, restrict access to the workload that needs each value, and
rotate secrets through the owning system. For GitHub Actions to access AWS,
prefer OpenID Connect federation to a narrowly scoped IAM role over a stored
long-lived access key. Restrict the role's trust policy to the expected
organization, repository, branch, or protected environment. Verify the
assumed identity without printing credentials:

.. code-block:: bash

   aws sts get-caller-identity

For Kubernetes workloads, grant the service account only required API
permissions, use a non-root runtime and read-only filesystem when compatible,
drop unneeded capabilities, and apply network policies supported by the
cluster's network plugin. Use a suitable Pod Security Standard for each
namespace. The existing :doc:`Kubernetes application guide
<kubernetes/applications>` covers workload manifests and secrets, while
:doc:`AWS security and operations <aws/index>` covers IAM, key management,
CloudTrail, and managed secrets. Where you have permission to impersonate a
service account, verify its effective API access and inspect namespace network
policies:

.. code-block:: bash

   kubectl auth can-i get secrets --as=system:serviceaccount:production:web -n production
   kubectl get networkpolicy --namespace production

Operational security includes patch management and runtime monitoring. Track
which service owns each image, operating-system package, and dependency; set a
remediation target based on exposure and severity; and verify that patched
artifacts are rebuilt and redeployed. Investigate unexpected process,
identity, network, and application behavior using the same timestamped logs,
metrics, and traces used for reliability work. During a suspected compromise,
contain affected credentials and workloads, preserve relevant evidence, and
follow the incident process in :doc:`Observability and Operations
<observability>`.

Malware and Endpoint Protection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Malware** is software intended to harm a system, steal information, or gain
unauthorized access. A virus is one kind of malware; the terms are not
interchangeable.

.. list-table:: Malware types and protective controls
   :header-rows: 1
   :widths: 22 78

   * - Term
     - Meaning
   * - Malware
     - The umbrella term for harmful software; it includes viruses, worms,
       Trojan horses, ransomware, and spyware.
   * - Virus
     - Malware that attaches to a program or file and becomes active when
       that host is run.
   * - Worm
     - Malware that can copy itself and spread between systems, often across
       a network, without attaching to a host program in the same way a virus
       does.
   * - Trojan horse
     - Malware presented as useful or legitimate software. The name describes
       how it is delivered or disguised; it does not mean the program
       self-replicates.
   * - Ransomware
     - Malware that can encrypt or otherwise make data unavailable and demand
       payment. Some incidents also involve stealing data before encryption.
   * - Spyware
     - Software that secretly monitors activity or collects information.
   * - Adware
     - Software that displays advertising. Some adware is also malware when
       it behaves deceptively or harms privacy or system security.
   * - Antivirus / endpoint protection
     - Defensive software that checks files and activity for known or
       suspicious threats and may block, quarantine, or remove them. It
       reduces risk but cannot guarantee that a device is safe.
   * - Firewall
     - A control that allows or blocks network connections according to
       rules. It can limit unwanted traffic; it is not a substitute for
       malware protection and does not stop every harmful download or action.

Use several controls together:

* Install operating-system, browser, and application security updates
  promptly; enable automatic updates where they are supported.
* Get software from the vendor's official site or a trusted package store.
  Treat unexpected links and attachments cautiously, and verify surprising
  requests through a separate, known contact method.
* Keep the operating system's supported security protection and firewall
  enabled. Review alerts instead of dismissing them automatically.
* Use a standard, non-administrator account for everyday work. Protect
  accounts with unique passwords and multi-factor authentication where
  available.
* Keep important backups in a separate or offline location and test that you
  can restore them. A backup that is always writable from the affected
  computer may also be damaged by ransomware.

For a suspected infection on a managed device, contact the organization's IT
or security team and follow its incident process. Avoid using the device to
sign in to sensitive accounts until it has been assessed. For server and
network firewall configuration, use the relevant
:doc:`Linux and server administration guidance <linux/index>` and
:doc:`networking fundamentals <../networking/index>` rather than applying
generic rules without checking the host's role and existing policy.

Security Review and Release Decisions
-------------------------------------

Do not treat a scanner's green status as proof of security or a red status as
an automatic reason to ignore it. Define which findings block release, who
can approve an exception, what evidence is required, and when an exception
expires. Prioritize actively exploited issues, reachable vulnerable code,
exposed services, and privileged credentials. Recheck exceptions when the
artifact, deployment boundary, or threat changes.

For a practical Django release, a pull request runs tests and code and
dependency checks; the release job builds one image, scans it, and pushes it
to a restricted registry; a protected deployment job obtains a temporary AWS
role through OIDC and deploys the image by digest; Kubernetes enforces
workload and network policy; and production signals confirm the rollout. A
failed health check stops promotion and triggers the documented rollback or
incident path.

Related Topics
--------------

* :doc:`DevOps Lifecycle <index>`
* :doc:`Vulnerability Assessment and Penetration Testing <vapt>`
* :doc:`CI/CD Fundamentals and Release Engineering <delivery/cicd>`
* :doc:`GitHub Collaboration <../git/github>`
* :doc:`Docker <docker>` and :doc:`Kubernetes <kubernetes/index>`
* :doc:`Cloud and AWS <cloud/index>` and :doc:`AWS Operations <aws/index>`
* :doc:`PostgreSQL Operations <../postgres/index>`
* :doc:`System Analysis and Design <../system_analysis_and_design/index>`
* :doc:`Monitoring, Logging, and Observability <observability>`

References
----------

* `NIST Secure Software Development Framework (SSDF)
  <https://csrc.nist.gov/pubs/sp/800/218/final>`__
* `GitHub Actions secure use reference
  <https://docs.github.com/en/actions/reference/security/secure-use>`__
* `GitHub dependency review
  <https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review>`__
* `GitHub secret scanning and push protection
  <https://docs.github.com/en/code-security/concepts/secret-security>`__
* `Bandit documentation <https://bandit.readthedocs.io/en/latest/>`__
* `pip-audit documentation <https://github.com/pypa/pip-audit>`__
* `OWASP ZAP baseline scan
  <https://www.zaproxy.org/docs/docker/baseline-scan/>`__
* `Google Atheris Python fuzzer <https://github.com/google/atheris>`__
* `Trivy image scanning
  <https://trivy.dev/docs/latest/references/configuration/cli/trivy_image/>`__
* `Sigstore Cosign container signing
  <https://docs.sigstore.dev/cosign/signing/signing_with_containers/>`__
* `AWS IAM OIDC federation
  <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.html>`__
* `Django deployment checklist
  <https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/>`__
* `Kubernetes Pod Security Standards
  <https://kubernetes.io/docs/concepts/security/pod-security-standards/>`__
* `NIST malware glossary <https://csrc.nist.gov/glossary/term/malware>`__ and
  `virus glossary <https://csrc.nist.gov/glossary/term/virus>`__
* `CISA Secure Our World <https://www.cisa.gov/secure-our-world>`__
* `CISA StopRansomware Guide <https://www.cisa.gov/stopransomware/ransomware-guide>`__
* `Microsoft Windows Firewall and network protection
  <https://support.microsoft.com/en-us/windows/security/windows-security/firewall-and-network-protection-in-the-windows-security-app>`__
