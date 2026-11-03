Production Launch Checklist
===========================

.. figure:: assets/production-launch-verification-gates.svg
   :alt: A ten-point pre-launch verification lifecycle that organizes critical readiness gates across four operational domains: data and access security, cost and quotas, external integrations, and client experience and resilience before promoting services to live traffic.
   :align: center
   :width: 100%
   :class: topic-infographic

   Verify critical failure vectors across data, credentials, integrations, and recovery before routing live traffic.

Deploying a web application or public website to production requires moving
beyond basic functional testing. While an architectural checklist guides the
initial selection of frameworks, databases, and background workers, a
**pre-launch verification checklist** serves as an operational and adversarial gate.

Before opening a service to real users, verify these ten non-negotiable failure
vectors to prevent data leakage, financial runaway, broken payment fulfillment,
deliverability failures, and catastrophic data loss.

Pre-Launch Verification Gates
-----------------------------

.. list-table::
   :widths: 5 25 35 35
   :header-rows: 1

   * - #
     - Verification Gate
     - Primary Failure Risk
     - Verification Method
   * - 1
     - Database Rules & RLS
     - Cross-tenant data leakage; unauthorized record queries
     - Multi-user adversarial query integration test
   * - 2
     - Secret Key Exposure
     - Private API keys bundled into client-side JavaScript
     - Source bundle grep and automated secret scanning
   * - 3
     - Public File Shield
     - Web server serves ``.env``, ``.git``, or config dumps
     - Direct HTTP ``GET`` probe asserting ``404 Not Found``
   * - 4
     - Spend Limits & Quotas
     - Financial Denial of Wallet (FDoW) from runaway loops
     - Provider billing hard caps and Redis rate limiters
   * - 5
     - Server Authorization
     - IDOR / BOLA vulnerabilities via direct API endpoints
     - Backend role and tenant checks independent of UI state
   * - 6
     - Live Payment & Webhooks
     - Test mode keys in prod; unhandled webhook signature
     - Real \$1 charge with live card, webhook grant, and refund
   * - 7
     - Transactional Email DNS
     - Password resets and receipts routed to Spam
     - SPF, DKIM, and DMARC verification with fresh Gmail inbox
   * - 8
     - Physical Mobile UX
     - Broken layout, hidden keyboard inputs, failed checkout
     - End-to-end signup and payment on physical iOS and Android
   * - 9
     - Core Web Vitals (CWV)
     - Slow LCP, layout shift, poor search ranking, bounce
     - PageSpeed Insights: LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1
   * - 10
     - Backup Restore Drill
     - "Schrödinger's Backup": corrupt or unrestorable snapshots
     - Automated point-in-time recovery test to scratch database

1. Database Rules and Tenant Isolation
--------------------------------------

In multi-tenant architectures, applications frequently query shared database
tables. Relying exclusively on application-level filtering (such as an ORM
``WHERE user_id = current_user`` clause) introduces catastrophic risk: a single
omitted clause in a new endpoint exposes all tenant records to any authenticated
user.

Public incidents (such as exposed user records and API keys in early AI platform
releases) demonstrate that defense-in-depth must be enforced at the storage layer.

.. figure:: assets/database-row-level-security-isolation.svg
   :alt: Comparison of multi-tenant query execution with Row-Level Security disabled versus enabled. When disabled, an authenticated User 2 receives records owned by User 1, causing a data breach. When enabled, the database engine filters rows using security policies at the storage layer, ensuring User 2 receives only their authorized data.
   :align: center
   :width: 100%
   :class: topic-infographic

   Row-Level Security enforces tenant boundary rules in the storage engine regardless of application-level queries.

Enforcing Row-Level Security in PostgreSQL
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Enable Row-Level Security (RLS) on all multi-tenant tables in PostgreSQL or
hosted platforms such as Supabase:

.. code-block:: sql

   -- Enable row level security on the target table
   ALTER TABLE orders ENABLE ROW LEVEL SECURITY;

   -- Force row security even for table owners (recommended for app roles)
   ALTER TABLE orders FORCE ROW LEVEL SECURITY;

   -- Create policy restricting SELECT to rows matching the authenticated tenant
   CREATE POLICY orders_tenant_isolation_policy ON orders
       FOR ALL
       USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), '')::uuid);

Verification Procedure
~~~~~~~~~~~~~~~~~~~~~~

1. Create two test accounts: ``User A`` (Tenant A) and ``User B`` (Tenant B).
2. Populate Tenant A with proprietary test records.
3. Authenticate as ``User B`` and issue direct queries and API requests targeting
   Tenant A record IDs and broad collection endpoints (``SELECT * FROM orders``).
4. Assert that the query returns strictly Tenant B records or HTTP ``404 Not Found``
   / ``403 Forbidden``.

2. Client-Side Secret Key Leakage Audit
---------------------------------------

Modern frontend frameworks (Next.js, Nuxt, Vite, Remix) bundle environment
variables at build time. Prefixing a secret key with a public identifier or
importing a server configuration module into a client component embeds private
credentials directly into downloadable JavaScript chunks.

Common Leakage Vectors
~~~~~~~~~~~~~~~~~~~~~~

- Accidental usage of ``NEXT_PUBLIC_`` or ``VITE_`` prefixes on server secrets
  (e.g., ``NEXT_PUBLIC_STRIPE_SECRET_KEY`` or ``NEXT_PUBLIC_OPENAI_API_KEY``).
- Importing server helper files containing API keys into client-rendered
  React/Vue components.
- Committing source maps (``.map`` files) to public production web roots.

Verification Procedure
~~~~~~~~~~~~~~~~~~~~~~

Inspect the compiled client assets before releasing to production:

.. code-block:: bash

   # 1. Fetch live production homepage HTML and inspect inline scripts
   curl -s https://example.com | grep -iE "(sk_live|sk_proj|whsec_|bearer|AIza)"

   # 2. Search compiled client bundle chunks for private API key signatures
   grep -roE "(sk_live_[0-9a-zA-Z]{24,}|sk-proj-[0-9a-zA-Z]{20,}|whsec_[0-9a-zA-Z]{20,})" .next/static/ dist/

   # 3. Verify automated scanner catches zero uncommitted or committed secrets
   gitleaks detect --source . --verbose

3. Public Web Server File Exposure
----------------------------------

Web servers and reverse proxies (Nginx, Caddy, Apache, or cloud storage buckets)
must explicitly reject requests for hidden files, version control metadata, and
configuration files. If misconfigured, requesting ``https://example.com/.env`` or
``https://example.com/.git/config`` serves the raw configuration file to the
browser.

Nginx Hardening Configuration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In your Nginx server block, deny access to all hidden dotfiles (except ACME
challenge directories required for Let's Encrypt SSL renewal):

.. code-block:: nginx

   # Deny access to hidden files and return 404 to avoid disclosing existence
   location ~ /\.(?!well-known) {
       deny all;
       return 404;
       access_log off;
       log_not_found off;
   }

   # Explicitly block sensitive application files and database backups
   location ~* \.(env|git|bak|sql|tar|gz|yml|yaml|dockerignore|dockerfile)$ {
       deny all;
       return 404;
       access_log off;
       log_not_found off;
   }

Verification Procedure
~~~~~~~~~~~~~~~~~~~~~~

Run an automated HTTP curl probe against your staging and live domains:

.. code-block:: bash

   # Assert that all probes return 404 Not Found or 403 Forbidden
   for path in "/.env" "/.env.local" "/.git/config" "/docker-compose.yml" "/backup.sql"; do
       code=$(curl -s -o /dev/null -w "%{http_code}" "https://example.com${path}")
       echo "Path: ${path} -> HTTP ${code}"
       if [[ "$code" == "200" ]]; then
           echo "CRITICAL SECURITY LEAK: ${path} returned 200 OK!"
           exit 1
       fi
   done

4. API Spend Limits and Quota Management
----------------------------------------

Third-party AI APIs (OpenAI, Anthropic, Gemini) and metered cloud services
(resend, Twilio, AWS Lambda) can incur thousands of dollars in debt within hours
if caught in an uncontrolled recursive loop or targeted by automated scrapers.
This failure is known as **Financial Denial of Wallet (FDoW)**.

Mitigation Controls
~~~~~~~~~~~~~~~~~~~

Provider-Level Hard Spending Caps
   - Access billing dashboards for OpenAI, Anthropic, and cloud providers.
   - Set monthly hard limits (e.g., \$50-\$200 for a new project) that
     immediately disable API key access if breached.
   - Configure email and webhook alerts at 50% and 80% consumption thresholds.

Application-Level Per-User Rate Limiting
   - Never allow anonymous or authenticated callers to invoke generative AI or
     expensive endpoints without quota enforcement.
   - Implement token-bucket or sliding-window rate limiting backed by Redis or
     Upstash:

.. code-block:: typescript

   import { Ratelimit } from "@upstash/ratelimit";
   import { Redis } from "@upstash/redis";

   const ratelimit = new Ratelimit({
     redis: Redis.fromEnv(),
     limiter: Ratelimit.slidingWindow(20, "1 m"), // 20 requests per minute
     analytics: true,
   });

   export async function enforceUserQuota(userId: string) {
     const { success, limit, remaining, reset } = await ratelimit.limit(userId);
     if (!success) {
       throw new Response("Monthly or minute quota exceeded", { status: 429 });
     }
   }

5. Server-Side Authorization Enforcement
----------------------------------------

A common frontend vulnerability is relying on client-side conditional rendering
for access control (for example, hiding an ``<AdminPanel />`` component or
disabling a ``<button>Delete User</button>`` for non-admin accounts).

Attackers bypass client-side UI restrictions by inspecting JavaScript bundles,
extracting endpoint paths, and issuing raw HTTP requests directly via ``curl``
or Postman.

.. _idor-prevention:

Insecure Direct Object References (IDOR)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An Insecure Direct Object Reference (IDOR) — also classified as Broken Object
Level Authorization (BOLA, OWASP API #1) — occurs when an endpoint accepts a
database identifier or resource key (such as ``/api/invoices/105``) from client
input without verifying that the authenticated caller has permission to access
that specific record.

.. figure:: assets/idor-vulnerability-authorization-bypass.svg
   :alt: Insecure Direct Object Reference (IDOR) exploit lifecycle and authorization guard. An authenticated client tampers with the object identifier in an HTTP request. In the vulnerable handler, direct database lookup exfiltrates another user's private invoice. In the secure handler, server-side object ownership and tenant scope verification blocks unauthorized access and returns HTTP 404 to prevent resource enumeration.
   :align: center
   :width: 100%
   :class: topic-infographic

   Insecure Direct Object Reference (IDOR) attack lifecycle and server-side object-level access control defense.

Because the attacker is legally authenticated, boundary firewalls, API gateways,
and rate limiters allow the traffic. If the application server fails to bind the
caller's session identity to the target object, the database returns private
records belonging to other users or tenants, enabling horizontal privilege
escalation.

Defensive Implementation
^^^^^^^^^^^^^^^^^^^^^^^^

Never perform blind database queries using untrusted client-supplied keys.
Always scope database lookups to the authenticated user's organization,
tenant, and identity:

.. code-block:: typescript

   // INSECURE: Relies only on client hiding the link
   app.get("/api/invoices/:id", async (req, res) => {
     const invoice = await db.invoices.findById(req.params.id);
     return res.json(invoice); // LEAK: Any user can fetch any invoice by changing the ID!
   });

   // SECURE: Enforces tenant and identity ownership on the server
   app.get("/api/invoices/:id", async (req, res) => {
     const session = await getAuthenticatedSession(req);
     if (!session) {
       return res.status(401).json({ error: "Authentication required" });
     }

     const invoice = await db.invoices.findOne({
       where: {
         id: req.params.id,
         tenantId: session.tenantId, // Must match tenant
         userId: session.userId,     // Or match owner/admin role
       },
     });

     if (!invoice) {
       // Return 404 rather than 403 to prevent record enumeration
       return res.status(404).json({ error: "Invoice not found" });
     }

     return res.json(invoice);
   });

In Python and Django applications, use scoped querysets rather than querying the
model class directly:

.. code-block:: python

   # INSECURE: Blind lookup by primary key
   def invoice_detail(request, pk):
       invoice = get_object_or_404(Invoice, pk=pk)  # LEAK: Cross-tenant access
       return JsonResponse(invoice.serialize())

   # SECURE: Queryset scoped to authenticated user and tenant
   def invoice_detail(request, pk):
       if not request.user.is_authenticated:
           return HttpResponse(status=401)

       invoice = get_object_or_404(
           Invoice.objects.filter(
               tenant=request.user.tenant,
               user=request.user,
           ),
           pk=pk,
       )
       return JsonResponse(invoice.serialize())

6. Live Payment and Webhook Verification
----------------------------------------

Testing payments in Stripe, Paddle, or Lemon Squeezy using test credentials
(``pk_test_...`` / ``sk_test_...``) does not prove that live customer transactions
will succeed. Production environments require distinct publishable keys, secret
keys, and webhook signing secrets.

.. figure:: assets/payment-webhook-fulfillment-lifecycle.svg
   :alt: End-to-end verification of payment processing and asynchronous webhook fulfillment in live mode. A real test purchase initiates a payment event in Stripe Live, which dispatches a cryptographically signed webhook to the application server. The server verifies the signature, fulfills user access in the database, and processes an immediate refund.
   :align: center
   :width: 100%
   :class: topic-infographic

   Verify the complete payment lifecycle in live mode including webhook verification and refund handling.

Live Payment Verification Protocol
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Verify Environment Variables**:
   Confirm production environment variables contain live keys (``pk_live_...``,
   ``sk_live_...``, and ``whsec_...``).
2. **Execute Live Card Purchase**:
   Perform a real transaction (\$1 to \$20) using a personal credit card on the
   public production site.
3. **Verify Webhook Delivery and Cryptographic Signature**:
   Inspect backend server logs and the payment gateway dashboard to confirm:
   - Webhook endpoint received HTTP ``200 OK``.
   - Signature verification passed using the live webhook signing secret.
   - Idempotency handling prevented duplicate account credits.
4. **Confirm Database Provisioning**:
   Log in to the purchaser account and confirm that paid entitlements (pro plan,
   credits, or license keys) unlocked immediately.
5. **Issue Immediate Refund**:
   Refund the transaction from the gateway dashboard or via API. Confirm the
   application cleanly handles the ``charge.refunded`` or subscription cancellation
   event.

7. Transactional Email Deliverability
-------------------------------------

When a user registers or requests a password reset, transactional emails must
arrive in their Primary Inbox within seconds. If DNS authentication records
are missing or invalid, mail providers (Google, Microsoft, Yahoo) flag the
domain as untrusted and route messages directly to the Spam folder or silently
drop them.

Required DNS Authentication Records
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **SPF (Sender Policy Framework)**:
   Authorizes the mail server or sending service (Resend, SendGrid, Postmark) to
   send messages on behalf of your domain:

   .. code-block:: text

      Type: TXT
      Host: @
      Value: v=spf1 include:sendgrid.net include:resend.com ~all

2. **DKIM (DomainKeys Identified Mail)**:
   Attaches a cryptographic signature verified against public keys published in
   your domain's DNS:

   .. code-block:: text

      Type: CNAME
      Host: resend._domainkey.example.com
      Value: dkim.resend.com

3. **DMARC (Domain-based Message Authentication, Reporting, and Conformance)**:
   Specifies how receiving servers handle messages that fail SPF or DKIM:

   .. code-block:: text

      Type: TXT
      Host: _dmarc.example.com
      Value: v=DMARC1; p=quarantine; rua=mailto:dmarc-reports@example.com; pct=100

Verification Procedure
~~~~~~~~~~~~~~~~~~~~~~

- Send test password reset and invitation emails to freshly created free accounts
  on both Gmail and Outlook.
- Open the message headers in Gmail (select **Show original**) and confirm:
  - ``SPF: PASS``
  - ``DKIM: PASS``
  - ``DMARC: PASS``
- Confirm the message appeared directly in the **Primary Inbox** rather than Spam.

8. Physical Mobile Device and Checkout Usability
------------------------------------------------

Desktop browser emulation (such as Chrome DevTools mobile view) simulates
viewport dimensions, but fails to replicate physical mobile constraints:
dynamic touch targets, virtual keyboards, address bar height fluctuations,
haptic inputs, and mobile payment wallet sheets (Apple Pay / Google Pay).

Physical Testing Gates
~~~~~~~~~~~~~~~~~~~~~~

- **Virtual Keyboard Resizing**:
  Test text entry on physical iOS Safari and Android Chrome. Ensure the virtual
  keyboard does not obscure submit buttons or cause horizontal viewport scrolling.
- **Touch Target Sizing**:
  Verify that all interactive elements, links, and buttons maintain minimum
  dimensions of 44×44 CSS pixels with adequate spacing to prevent misclicks.
- **Viewport Meta Tag**:
  Ensure the HTML template contains standard responsive viewport configuration:

  .. code-block:: html

     <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">

- **Native Mobile Checkout**:
  Test the complete registration and payment flow on a physical mobile device,
  confirming Apple Pay or Google Pay sheet initialization.

9. Core Web Vitals and Performance Budgets
------------------------------------------

Site speed directly dictates conversion rates, search indexing, and bounce
metrics. Google's Core Web Vitals (CWV) define concrete thresholds that modern
web applications must satisfy on mobile hardware under simulated 4G connections.

Core Web Vitals Thresholds
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :widths: 20 20 60
   :header-rows: 1

   * - Metric
     - Target (Good)
     - Optimization Strategy
   * - **Largest Contentful Paint (LCP)**
     - **≤ 2.5 seconds**
     - Optimize hero images (AVIF/WebP), compress under 200 KB, enable HTTP/3 and edge CDN caching.
   * - **Interaction to Next Paint (INP)**
     - **≤ 200 milliseconds**
     - Eliminate long JavaScript tasks, break client hydration, defer analytics scripts.
   * - **Cumulative Layout Shift (CLS)**
     - **≤ 0.1**
     - Set explicit ``width`` and ``height`` attributes on images and reserve ad banner container heights.

Verification Procedure
~~~~~~~~~~~~~~~~~~~~~~

1. Run Google PageSpeed Insights on production URLs:
   ``https://pagespeed.web.dev/``
2. Verify that both Mobile and Desktop scores achieve the "Good" green threshold
   for LCP, INP, and CLS.
3. Check the network waterfall in browser developer tools: ensure hero images are
   compressed below 200 KB and total initial JavaScript payload is under 300 KB gzipped.

10. Disaster Recovery and Restore Drills
----------------------------------------

A backup is merely an unverified assumption until you have restored it.
In production operations, teams often discover that their database dump was
corrupted, missing foreign keys, lacking table definitions, or unrecoverable due
to missing environment secrets only *after* a catastrophic incident occurs.

.. figure:: assets/database-backup-restore-verification.svg
   :alt: Overcoming Schrödinger's Backup through automated restore drills. Backups are generated from production, transferred to isolated staging storage, restored into an ephemeral database instance, and validated for schema and row count integrity before confirming recovery readiness.
   :align: center
   :width: 100%
   :class: topic-infographic

   Automated restore drills validate data integrity, recovery point objectives, and recovery time before disasters strike.

The Restore Drill Procedure
~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Trigger Automated Production Snapshot**:
   Create a point-in-time recovery (PITR) snapshot or generate a logical dump:

   .. code-block:: bash

      pg_dump -Fc -h "$DB_HOST" -U "$DB_USER" -d "$DB_NAME" -f /backups/prod-test.dump

2. **Restore into an Ephemeral Staging Instance**:
   Spin up an isolated container or scratch database (never restore into production):

   .. code-block:: bash

      pg_restore -h "$STAGING_HOST" -U "$STAGING_USER" -d "$STAGING_DB" --clean --no-owner /backups/prod-test.dump

3. **Execute Data Integrity Assertions**:
   Run automated queries asserting table row counts, foreign key constraints, and
   data consistency:

   .. code-block:: sql

      -- Verify user and order counts match production baseline
      SELECT 'users' AS tbl, count(*) FROM users
      UNION ALL
      SELECT 'orders' AS tbl, count(*) FROM orders;

4. **Record Recovery Metrics**:

   - **Recovery Point Objective (RPO)**: Confirm how much data would be lost
     between snapshots (target: < 5 minutes with WAL archiving).
   - **Recovery Time Objective (RTO)**: Measure the total wall-clock duration
     required to restore full service (target: < 15 minutes).

Pre-Launch Sign-off Matrix
--------------------------

Before updating DNS records or announcing public launch, complete this checklist:

.. list-table::
   :widths: 50 25 25
   :header-rows: 1

   * - Verification Check
     - Responsible Role
     - Status
   * - 1. Database RLS policies active and multi-tenant queries verified
     - Backend Lead
     - ☐ Verified
   * - 2. Client bundles scanned for API keys (0 matches for ``sk-``)
     - Security / Frontend
     - ☐ Verified
   * - 3. HTTP ``GET`` probe on ``/.env`` and ``/.git`` returns ``404 Not Found``
     - DevOps / SRE
     - ☐ Verified
   * - 4. Third-party API spend caps and per-user rate limiters enabled
     - Product / Tech Lead
     - ☐ Verified
   * - 5. Server-side authorization and IDOR protections enforced on all routes
     - Backend / QA
     - ☐ Verified
   * - 6. Real payment processed in live mode, webhook verified, and refunded
     - Full-Stack Lead
     - ☐ Verified
   * - 7. SPF, DKIM, and DMARC active; password reset lands in Gmail Inbox
     - DevOps / Infra
     - ☐ Verified
   * - 8. Signup and payment completed on physical iOS and Android devices
     - QA / Mobile Lead
     - ☐ Verified
   * - 9. Core Web Vitals mobile benchmark cleared (LCP ≤ 2.5s, CLS ≤ 0.1)
     - Frontend Lead
     - ☐ Verified
   * - 10. Point-in-time backup successfully restored to scratch database
     - Database Admin / SRE
     - ☐ Verified

Related Guides
--------------

- :doc:`Backend Shipping Checklist <shipping_checklist>`
- :doc:`REST API Design Patterns <rest_api_design_patterns>`
- :doc:`Server Health Checks <../devops/server_health_checks>`
- :doc:`Backup and Recovery Strategies <../devops/backup_recovery>`
- :doc:`Vulnerability Assessment and Penetration Testing (VAPT) <../devops/vapt>`
- :doc:`Authentication <../authentication/index>`
- :doc:`PostgreSQL Administration <../postgres/index>`
