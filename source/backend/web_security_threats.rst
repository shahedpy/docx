.. _web-security-threats:

Web Security Threats and Backend Defenses
=========================================

Overview
--------

Every backend API and server-rendered application accepts untrusted input
across HTTP headers, query parameters, cookies, and JSON bodies. Three
high-impact vulnerabilities—**SQL Injection (SQLi)**, **Cross-Site Scripting
(XSS)**, and **Cross-Site Request Forgery (CSRF)**—exploit broken trust
boundaries between data and executable code or ambient browser credentials.
For authentication tokens and authorization patterns such as JWTs, OAuth 2.0,
and Role-Based Access Control, see :doc:`Authentication and Authorization
<../authentication/index>`. For object-level authorization checks against IDOR
(Broken Object Level Authorization), see :doc:`REST API Design Patterns
<rest_api_design_patterns>`.

.. figure:: assets/web-security-threats-sql-xss-csrf.svg
   :alt: Three-row threat and defense diagram contrasting SQL Injection vs parameterized queries, XSS vs context-aware escaping and HttpOnly CSP controls, and CSRF vs SameSite cookies and synchronizer tokens.
   :align: center
   :class: topic-infographic

   Attack vectors and structural backend defenses for SQL Injection, XSS, and CSRF.

SQL Injection (SQLi)
--------------------

**Mechanism:** When server code builds SQL statements using string
concatenation, user-supplied quotes or boolean clauses (for example ``1 OR 1=1``)
alter the SQL parse tree, allowing attackers to bypass filters, exfiltrate
tables, or mutate records.

**Defenses:**

1. **Always use parameterized queries (prepared statements):** Bind input values
   separately from compiled SQL commands using ``PreparedStatement`` in JDBC,
   parameter placeholders in ``psycopg``/``sqlite3``, or parameterized ORM
   criteria in Hibernate/Django/SQLAlchemy.
2. **Enforce least-privilege database roles:** Restrict web application database
   accounts so they cannot run administrative DDL or read unrelated schemas.
3. **Allowlist dynamic identifiers:** Whenever queries must sort or filter by
   client-chosen column names (which SQL parameters cannot bind), map the
   input against a strict server-side allowlist of column names.

.. code-block:: java

   // Vulnerable: untrusted input concatenated into SQL syntax
   String unsafe = "SELECT * FROM users WHERE email = '" + email + "'";

   // Secure: bound parameter treated strictly as literal data
   String safe = "SELECT id, email, role FROM users WHERE email = ?";
   PreparedStatement stmt = connection.prepareStatement(safe);
   stmt.setString(1, email);

Cross-Site Scripting (XSS)
--------------------------

**Mechanism:** An application renders untrusted user input into HTML, DOM sinks
(such as ``innerHTML``), or attribute contexts without proper escaping.
Attacker JavaScript executes inside the victim's browser origin, where it can
read accessible cookies/storage, scrape sensitive DOM views, and issue
authenticated API calls on the user's behalf.

**Defenses:**

1. **Context-aware output encoding:** Escape user strings for the exact output
   context (HTML text nodes, HTML attributes, JSON, URL query components).
   Modern template engines (Thymeleaf, React JSX, Django templates) auto-escape
   HTML text by default; avoid raw/unescaped rendering APIs.
2. **Mark session cookies ``HttpOnly``:** Prevent client-side JavaScript from
   reading authentication cookies via ``document.cookie``.
3. **Enforce Content Security Policy (CSP):** Restrict script execution via
   ``Content-Security-Policy: default-src 'self'; script-src 'self'`` (or
   per-request nonces) to block unauthorized inline scripts.
4. **Sanitize rich HTML uploads:** When users must submit formatted HTML, scrub
   dangerous tags and event handlers (such as ``<script>`` or ``onerror=``) with
   a strict server-side HTML sanitizer allowlist.

Cross-Site Request Forgery (CSRF)
---------------------------------

**Mechanism:** When a user holds an active authentication cookie, browsers
automatically attach that cookie on cross-origin requests triggered by malicious
forms, image tags, or redirects. A forged ``POST`` or state-changing request
from ``evil.example`` can silently execute transfers or password changes unless
the backend verifies request intent.

**Defenses:**

1. **Synchronizer CSRF tokens:** Issue a cryptographic per-session anti-CSRF
   token embedded in forms or custom request headers (``X-CSRF-Token`` /
   ``X-XSRF-TOKEN``) and validate it on every mutating request (``POST``,
   ``PUT``, ``PATCH``, ``DELETE``). Spring Security enables CSRF token checks
   automatically for stateful browser sessions.
2. **``SameSite`` cookie attributes:** Configure session cookies with
   ``SameSite=Lax`` (blocks cross-site ``POST`` cookie attachment while
   preserving normal top-level navigation) or ``SameSite=Strict``.
3. **Prefer non-ambient headers for pure APIs:** REST clients sending tokens
   explicitly via ``Authorization: Bearer <token>`` are not vulnerable to
   ambient browser cookie submission across origins.

Production Hardening Checklist
------------------------------

- Serve all login, session, and API traffic strictly over **HTTPS (TLS 1.2+)**
  with HSTS enabled.
- Enforce **role and permission authorization** on every endpoint (for example,
  ``@PreAuthorize("hasRole('ADMIN')")`` in Spring Security), rather than
  relying on UI visibility alone.
- Validate schemas and bounds strictly at entry points (Bean Validation DTOs
  or Pydantic/DRF serializers) and return generic error messages externally
  instead of stack traces or SQL errors.
- Configure explicit **CORS** origins rather than ``Access-Control-Allow-Origin: *``
  with credentials.
- Enable **rate limiting** and structured security audit logging on login,
  token issuance, and password reset endpoints.

Related Topics
--------------

- :doc:`Authentication and Authorization <../authentication/index>`
- :doc:`REST API Design Patterns <rest_api_design_patterns>`
- :doc:`Building REST APIs with Spring Boot <spring_boot/rest_apis>`
- :doc:`Backend Shipping Checklist <shipping_checklist>`

