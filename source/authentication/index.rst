.. _authentication:

Authentication
==============

.. figure:: assets/authentication-topic-map.svg
   :alt: A client presents a credential. The application verifies identity locally or with an
         identity provider, then evaluates a resource policy. An allowed request reaches the
         resource; denied requests return an authentication or authorization error.
   :align: center
   :width: 100%
   :class: topic-infographic

   Identity verification and permission checks are separate decisions.

Authentication verifies who a user is. Authorization determines what that user
is allowed to access after identity is known.

Core Concepts
-------------

.. _authentication-authentication:

Authentication
~~~~~~~~~~~~~~

Authentication confirms identity, usually through a password, token, passkey,
single sign-on provider, or another credential.

.. _authentication-authorization:

Authorization
~~~~~~~~~~~~~

Authorization decides what an authenticated user can do. It is commonly based
on roles, permissions, ownership, organization membership, or policy rules.
For server-side object-level access control and IDOR vulnerability prevention,
see :ref:`idor-prevention`.

.. _authentication-jwt:

JWT
~~~

JWT stands for JSON Web Token (RFC 7519). It is a compact, URL-safe token format
used to share verifiable claims between systems, commonly employed for stateless
API authentication.

Signed JWT payloads are Base64URL-encoded and publicly readable; signing guarantees
data integrity and authenticity, but does **not** encrypt the content. Validate
signatures against an explicit algorithm allowlist and trusted keys, verify standard
claims (such as ``exp``, ``iss``, and ``aud``), enforce short lifetimes, and never
store confidential secrets in token claims. For the complete token structure,
cryptographic signing formulas, and stateless request lifecycle, see
:ref:`authentication-jwt-architecture`. For the dual-token model pairing short-lived
access tokens with long-lived refresh tokens, see
:ref:`authentication-access-token-vs-refresh-token`.

.. _authentication-oauth:

OAuth
~~~~~

OAuth lets users grant an application limited access through an existing
account or identity provider.

OAuth delegates authorization. For login, use an identity protocol such as
OpenID Connect, which adds identity validation to OAuth. Scopes limit delegated
access; the application still enforces its resource permissions.

.. _authentication-session:

Session
~~~~~~~

A session stores user state between requests. Session data may live in a
server-side store, a database, Redis, or a signed cookie depending on the
application design.

Common Authentication Methods
-----------------------------

.. _authentication-password:

Password Authentication
~~~~~~~~~~~~~~~~~~~~~~~

Password authentication verifies a secret known by the user. Never store
passwords in plaintext or with fast general-purpose hashes such as SHA-256. Use
a slow, memory-hard key derivation function with a unique cryptographic random
salt per user (``Argon2id`` recommended by OWASP, or ``bcrypt`` with an explicit
work factor), enforce reasonable rate limits, and offer password reset and
multi-factor authentication for sensitive systems.

.. figure:: assets/password-hashing-and-salting-flow.svg
   :alt: Credential storage flow combining password and unique CSPRNG salt into Argon2id or bcrypt, paired with login re-hashing and constant-time digest comparison.
   :align: center
   :class: topic-infographic

   Per-user salting, adaptive password hashing, and constant-time login verification.

In Spring Security, declare a ``PasswordEncoder`` bean so registration hashes
passwords automatically and ``matches(...)`` verifies logins in constant time:

.. code-block:: java

   @Bean
   public PasswordEncoder passwordEncoder() {
       return new BCryptPasswordEncoder(12);
   }

For credential transport hardening, CSRF protection, and SQL injection
defenses across login forms and APIs, see
:doc:`Web Security Threats <../backend/web_security_threats>`.

HTTP Basic Authentication
~~~~~~~~~~~~~~~~~~~~~~~~~

Basic authentication sends a username and password in the ``Authorization``
header using Base64 encoding. It must only be used over HTTPS. It is simple,
but it is usually a poor fit for browser applications because credentials are
sent with every request.

Session-Cookie Authentication
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Session authentication stores a session identifier in a cookie and keeps the
session state on the server or in a signed cookie. It works well for browser
applications when paired with secure cookie flags and CSRF protection for
state-changing requests.

Work through :ref:`php-signup-login` for a PHP and MySQL implementation of
signup, password verification, and session-backed profiles.

Token-Based Authentication
~~~~~~~~~~~~~~~~~~~~~~~~~~

Token authentication gives the client a token after login. The client includes
that token in later requests, commonly as:

.. code-block:: text

   Authorization: Bearer ACCESS_TOKEN

JWT is a common token format, but every token still needs validation,
expiration handling, revocation strategy, and careful storage. See
:ref:`authentication-access-token-vs-refresh-token` for separating short-lived API
authorization from secure token renewal.

.. figure:: assets/session-and-bearer-token-state.svg
   :alt: A server-backed session sends a cookie identifier that the application resolves in a
         session store. A JWT bearer example sends a signed token in an Authorization header and
         validates signature and claims. Sessions can instead use signed cookies, and bearer tokens
         can be opaque; every design needs secure storage, expiry, and revocation strategy.
   :align: center
   :width: 100%
   :class: topic-infographic

   Credential format and storage location are separate design choices.

API Key Authentication
~~~~~~~~~~~~~~~~~~~~~~

API keys identify an application, script, or integration. They are useful for
server-to-server access and simple developer APIs, but they usually do not
represent an end user by themselves. Store API keys as secrets and rotate them
when exposure is suspected.

OAuth 2.0
~~~~~~~~~

OAuth 2.0 lets a user or system grant limited access without sharing the
user's password with the client application. It is commonly used for "sign in
with" flows, third-party integrations, and scoped API access.

OAuth 2.0 defines four distinct actors:

.. list-table:: OAuth 2.0 Architectural Roles
   :header-rows: 1
   :widths: 26 74

   * - Role
     - Responsibility
   * - **Resource Owner**
     - End user or account holder who owns protected resources and grants scoped consent.
   * - **Client Application**
     - Application requesting delegated access on behalf of the resource owner.
   * - **Authorization Server**
     - Verifies the user's identity, displays consent scopes, and mints access and refresh tokens.
   * - **Resource Server**
     - Backend API hosting protected data that validates Bearer access tokens and enforces scopes.

.. figure:: assets/oauth2-roles-and-authorization-flow.svg
   :alt: Sequence diagram of OAuth 2.0 Authorization Code with PKCE flow across Resource Owner, Client Application, Authorization Server, and Resource Server.
   :align: center
   :class: topic-infographic

   OAuth 2.0 roles and the Authorization Code with PKCE delegation exchange.

OpenID Connect
~~~~~~~~~~~~~~

OpenID Connect adds an identity layer on top of OAuth 2.0. Use it when the
client needs to verify the user's identity, not only receive delegated access
to an API.

One-Time Passwords and TOTP
~~~~~~~~~~~~~~~~~~~~~~~~~~~

One-time passwords add a second proof during login. TOTP generates short-lived
codes from a shared secret and current time. OTP and TOTP are usually used as
multi-factor authentication, not as the only authentication mechanism.

Federated Identity and SSO
~~~~~~~~~~~~~~~~~~~~~~~~~~

Federated identity lets users authenticate through an external identity
provider. Single Sign-On centralizes login across multiple applications and
reduces repeated password prompts, but each application still needs its own
authorization rules.

.. _authentication-api-keys-vs-oauth-vs-jwt:

Comparing API Keys, OAuth 2.0, and JWT
--------------------------------------

Engineers frequently compare API keys, OAuth 2.0, and JWT as alternatives, even
though they operate at different layers: **API keys** are credentials identifying
a project or application, **OAuth 2.0** is a delegated authorization protocol,
and **JWT** is a signed token format often issued *by* an OAuth 2.0 server.

.. list-table:: API Keys vs. OAuth 2.0 vs. JWT
   :header-rows: 1
   :widths: 18 27 27 28

   * - Dimension
     - API Key
     - OAuth 2.0
     - JWT (RFC 7519)
   * - **What It Is**
     - Opaque secret string identifying a calling application or developer account.
     - Authorization framework for issuing scoped, time-bound access tokens.
     - Self-contained, signed JSON token format (``Header.Payload.Signature``).
   * - **Primary Identity**
     - Application, project, or billing tenant (not typically an individual end user).
     - End user + client application (or service-to-service client).
     - Any principal and claims encoded by the issuer.
   * - **Delegated Consent & Scopes**
     - Coarse project-level permissions; no per-user consent screen.
     - Native user consent and fine-grained scopes (e.g., ``read:orders``).
     - Encodes scopes/roles as claims inside the payload.
   * - **Revocation & Rotation**
     - Revoked immediately in key store; manual rotation unless automated.
     - Short-lived access tokens + revocable refresh tokens (RTR).
     - Valid until ``exp`` unless backed by short TTLs, denylists, or token versions.
   * - **Best Fit**
     - Public developer metering, server-to-server SaaS webhooks/SDKs, quota billing.
     - Third-party integrations, user-delegated APIs, SPAs, and mobile apps.
     - Stateless verification of short-lived claims across distributed microservices.

.. _authentication-oauth2-grant-selection:

Selecting an OAuth 2.0 / OAuth 2.1 Grant Flow
---------------------------------------------

Choosing the right OAuth grant depends on whether a human user is present and
whether the client can keep a client secret confidential:

.. list-table:: OAuth 2.0 / 2.1 grant selection guide
   :header-rows: 1
   :widths: 26 28 46

   * - Grant Flow
     - Client Type
     - When to Use
   * - **Authorization Code + PKCE**
     - SPAs, native mobile apps, and confidential server-side web apps
     - Default flow for all user-facing logins and delegated API access. PKCE
       (Proof Key for Code Exchange) prevents authorization code interception
       even on public clients without a client secret.
   * - **Client Credentials**
     - Confidential backend services, daemons, CLI automation
     - Machine-to-machine (M2M) communication where no end user is involved and
       the client authenticates directly with its own credentials or assertion.
   * - **Device Authorization**
     - Smart TVs, IoT devices, headless CLIs
     - Input-constrained devices lacking a full browser; displays a short URL and
       user code to complete login on a secondary device.
   * - **Refresh Token Grant**
     - Confidential clients and SPAs/mobile (with rotation)
     - Renews short-lived access tokens silently without re-prompting the user.

.. warning::

   **Deprecated Legacy Grants:** Under **OAuth 2.1**, both the **Implicit Grant**
   (which exposes access tokens directly in browser URL fragments) and the
   **Resource Owner Password Credentials (ROPC)** grant (which collects raw user
   passwords directly in third-party apps) are removed. Always use **Authorization
   Code with PKCE** instead.

.. _authentication-jwt-architecture:

JSON Web Tokens (JWT) Architecture
----------------------------------

.. figure:: assets/jwt-token-structure-and-flow.svg
   :alt: JSON Web Token (JWT) architecture showing the three Base64URL-encoded segments (Header, Payload, and Signature) alongside the complete authentication and stateless authorization lifecycle flow between User, Browser, and Backend API Server.
   :align: center
   :width: 100%
   :class: topic-infographic

   JSON Web Tokens combine a metadata header, claims payload, and cryptographic signature to authenticate requests without centralized session storage.

A **JSON Web Token (JWT)**, standardized in `RFC 7519 <https://datatracker.ietf.org/doc/html/rfc7519>`__,
is a compact, URL-safe format used to transmit cryptographically verifiable claims
between two parties. JWTs are widely adopted in modern web applications, single-page
applications (SPAs), microservices, and mobile apps. They can support designs
where services verify access tokens locally, but JWT itself does not define an
application's authentication flow or authorization policy.

Anatomy of a JWT: The Three Segments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A serialized JWT consists of three separate components concatenated by periods (``.``):

.. code-block:: text

   <Header> . <Payload> . <Signature>
   eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjMiLCJuYW1lIjoiU2hpdmFtIiwicm9sZSI6IkFETUlOIiwiZXhwIjoxNzY2MTc0MDAwfQ.dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk

Each segment serves a specific structural and security role:

1. Header (Metadata and Algorithm)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The **Header** typically consists of two properties identifying how the token was
constructed:

* ``alg``: The cryptographic hashing or signing algorithm used (e.g., ``HS256``,
  ``RS256``, or ``ES256``).
* ``typ``: The token type, conventionally ``JWT``.

.. code-block:: json

   {
     "alg": "HS256",
     "typ": "JWT"
   }

The header JSON object is encoded into a URL-safe string using Base64URL:

.. code-block:: text

   base64UrlEncode(JSON.stringify(header))
   => "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"

2. Payload (Claims and Identity)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The **Payload** contains the **claims**—statements about an entity (usually the
authenticated user) and operational metadata. Claims fall into three categories:

* **Registered Claims**: Standardized, predefined claims defined by RFC 7519:

  * ``sub`` (*Subject*): Unique identifier of the principal (e.g., user ID ``"123"``).
  * ``exp`` (*Expiration Time*): Unix timestamp after which the token must be rejected.
  * ``iat`` (*Issued At*): Unix timestamp indicating when the token was created.
  * ``iss`` (*Issuer*): String identifying the authorization server that issued the token.
  * ``aud`` (*Audience*): Intended recipient or API audience for which the token is valid.
  * ``nbf`` (*Not Before*): Unix timestamp before which the token must not be accepted.
  * ``jti`` (*JWT ID*): Unique identifier used for one-time verification and token revocation.

* **Public Claims**: Claims defined in public registries or URI namespaces to avoid
  naming collisions.
* **Private Claims**: Custom claims agreed upon by the producing and consuming systems
  (e.g., ``"name": "Shivam"``, ``"role": "ADMIN"``, or tenant identifiers).

.. code-block:: json

   {
     "sub": "123",
     "name": "Shivam",
     "role": "ADMIN",
     "exp": 1766174000
   }

The payload JSON object is similarly encoded using Base64URL:

.. code-block:: text

   base64UrlEncode(JSON.stringify(payload))
   => "eyJzdWIiOiIxMjMiLCJuYW1lIjoiU2hpdmFtIiwicm9sZSI6IkFETUlOIiwiZXhwIjoxNzY2MTc0MDAwfQ"

.. important::

   **Base64URL encoding is NOT encryption.** The payload is completely visible
   to anyone possessing the token. Never store sensitive credentials, database
   passwords, credit card numbers, or confidential personally identifiable
   information (PII) inside a JWT payload.

3. Signature (Cryptographic Integrity)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The **Signature** prevents tampering, forgery, and elevation of privilege. It is
generated by taking the Base64URL-encoded header, concatenating a dot, the
Base64URL-encoded payload, and signing the string with a cryptographic secret key:

.. code-block:: text

   HMACSHA256(
     base64UrlEncode(header) + "." +
     base64UrlEncode(payload),
     secretKey
   )

If an attacker modifies even a single character in the header (such as altering the
algorithm) or the payload (such as escalating ``"role": "USER"`` to ``"ADMIN"``),
the recalculated signature will not match, and the receiving server immediately
rejects the request with an HTTP 401 Unauthorized status.

Signing Algorithms: Symmetric vs. Asymmetric
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

JWTs support two primary classes of digital signing:

* **Symmetric Signing (HMAC, e.g., HS256, HS384, HS512)**:
  Uses a single shared secret key for both signing and verifying the token.
  Both the authorization server (issuer) and the resource server (consumer) must
  share the exact same secret. Symmetric keys are suitable for monolithic
  applications or closely managed private backend networks.
* **Asymmetric Signing (RSA/ECDSA/EdDSA, e.g., RS256, ES256, Ed25519)**:
  Uses a public/private key pair. The identity provider signs tokens using its
  private key, while all downstream microservices and third-party APIs verify
  signatures using the corresponding public key (often published via a JSON Web Key
  Set / JWKS endpoint). Asymmetric signing is ideal for distributed architectures
  because resource servers never hold the private signing key.

The End-to-End JWT Authentication Lifecycle
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A typical JWT authentication and authorization workflow follows a 4-stage lifecycle:

1. **User Login**: The user provides credentials (username and password) via the
   frontend web browser or mobile client.

2. **Credential Verification and Token Issuance**:

   * The client transmits a ``POST /api/login`` request over encrypted HTTPS.
   * The backend server queries the database once to locate the user and verify
     the password hash (using Argon2id or bcrypt).
   * Upon successful verification, the backend constructs the JWT header, injects
     claims (``sub``, ``role``, ``exp``), computes the cryptographic signature,
     and returns the signed token in the response payload or a secure cookie.

3. **Subsequent API Requests**: The client stores the token and includes it in
   the HTTP ``Authorization`` header for subsequent requests:

   .. code-block:: text

      Authorization: Bearer <jwt_token>

4. **Stateless Verification and Resource Delivery**:

   * The receiving API server extracts the token and validates the signature using
     its secret or public key.
   * If valid, the server confirms that ``exp > currentTime`` and checks that the
     caller possesses required permissions (e.g., verifying ``role == "ADMIN"``).
   * When no revocation, session, or permission lookup is required, the service
     can validate the token locally without consulting a centralized session
     store. Applications may still use shared state for those checks.

.. _authentication-session-vs-jwt:
.. _stateless-tokens-vs-stateful-sessions:

Session-Cookie vs. JWT Bearer Authentication
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/session-vs-jwt-lifecycle-flow.svg
   :alt: Side-by-side comparison of session-based and JWT-based authentication lifecycles: login, token generation, storage partitioning between frontend and backend, and request verification.
   :align: center
   :width: 100%
   :class: topic-infographic

   Stateful session management stores state across client cookies and server databases, whereas stateless JWT authentication packages claims into self-contained signed tokens.

This compares two primary architectural patterns for managing user authentication
across web applications and distributed systems: **stateful server-managed
sessions** and **stateless JSON Web Tokens (JWTs)**.

Authentication Lifecycle Step-by-Step
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Both mechanisms authenticate users upon initial login, but diverge radically in
how credentials are generated, stored, and validated on subsequent requests:

**Step 1: User Login & Submission**
  The client submits user credentials (such as username and password) to the
  backend over an encrypted HTTPS connection.

**Step 2: Credential Generation**
  - **Session-Based**: The server verifies credentials and generates an **opaque
    Session ID** (e.g., a random 32-character string). This identifier contains
    no embedded user data or claims; it serves strictly as a pointer.
  - **JWT-Based**: The server verifies credentials, constructs a JSON claims set
    (e.g., ``sub``, ``role``, ``exp``), and signs the payload using a
    cryptographic secret or private key, producing an encoded
    ``header.payload.signature`` string.

**Step 3: Storage Partitioning**
  - **Session-Based (Dual Storage)**: The browser stores the opaque ID in a cookie
    (``Set-Cookie: session_id=...; HttpOnly; Secure; SameSite=Lax``). Meanwhile,
    the server persists the session record in a state store (such as Redis or a
    relational database), mapping the ID to user identity, permissions, and
    expiration timestamps.
  - **JWT-Based (Client-Only Storage)**: The client stores the signed JWT in
    memory, an ``HttpOnly`` cookie, or secure mobile storage. The server stores
    **zero** per-user session records, retaining only the verification secret
    (HMAC) or public key (RSA/ECDSA) needed to validate signatures.

**Step 4: Subsequent Request Verification**
  - **Session-Based**: The browser transmits the session cookie. The backend
    queries the session store (``SELECT * FROM sessions WHERE id = ...``) on
    every incoming request to confirm the session remains active.
  - **JWT-Based**: The client sends the token in the ``Authorization: Bearer <token>``
    header. The server parses the token, checks ``exp > now()``, and recomputes
    the cryptographic signature locally without querying a database.

Architectural Trade-offs: Stateful vs. Stateless
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table:: Common implementation trade-offs
   :widths: 22 39 39
   :header-rows: 1

   * - Criterion
     - Server-managed session cookie
     - JWT bearer token
   * - **State Location**
     - The server keeps a session record; the cookie usually carries an opaque
       session ID. Some systems store signed session data in the cookie.
     - Claims travel in the token. An application may still keep revocation
       records or look up current permissions.
   * - **Request Contents**
     - Usually a session ID cookie, which the browser sends automatically when
       its cookie rules match.
     - Commonly an ``Authorization: Bearer`` header. A JWT can also be placed
       in a cookie.
   * - **Validation and scaling**
     - The application resolves the ID through a session store. Multiple
       instances can share or replicate that store; sticky routing is another
       option with trade-offs.
     - A service can verify the signature and claims locally, avoiding a
       session-store lookup when no online checks are needed. Key management,
       revocation, and current authorization still need a design.
   * - **Logout and revocation**
     - A server-managed session can be invalidated centrally, for example by
       deleting its record.
     - A signed JWT usually remains usable until expiry unless the system checks
       a denylist, token version, or other revocation state.
   * - **Browser security**
     - Set ``HttpOnly``, ``Secure``, and appropriate ``SameSite`` cookie
       attributes. Protect state-changing requests against CSRF.
     - If carried in a cookie, CSRF protections still matter. If exposed to
       JavaScript, an XSS flaw can steal it; choose storage and lifetimes
       carefully.
   * - **Credential size**
     - The cookie commonly carries only an opaque session identifier.
     - A JWT is usually larger because it carries claims; size depends on the
       claims and encoding.
   * - **Typical fit**
     - First-party browser applications that benefit from centralized session
       control and straightforward logout.
     - APIs or non-browser clients where independent verification of short-lived
       claims is useful. It does not make scaling or cross-domain access
       automatic.

Choose based on the application's clients, deployment, revocation needs, and
operational costs. A shared session store can scale across application
instances, while JWT verification can avoid a per-request session lookup; neither
approach is inherently more secure. Both need HTTPS, safe credential storage,
expiration, and authorization checks. For browser cookies, account for CSRF;
for bearer tokens, reduce exposure to token theft and limit token lifetime.

JWT Security Best Practices
~~~~~~~~~~~~~~~~~~~~~~~~~~~

To prevent known security vulnerabilities in JWT implementations, adhere to the
following defensive engineering practices:

* **Enforce an Explicit Algorithm Allowlist**: Never rely on the algorithm declared
  in the incoming token's header. An attacker can set ``"alg": "none"`` or conduct
  an algorithm confusion attack (switching an asymmetric ``RS256`` public key into
  an HMAC ``HS256`` secret). Explicitly whitelist allowed algorithms in your
  verification library (e.g., ``algorithms=["HS256"]``).

* **Enforce Strong Secret Key Entropy**: Symmetric HMAC secrets must contain at least
  256 bits of cryptographically generated entropy. Weak or predictable secrets can
  be cracked offline at billions of guesses per second using tools like hashcat.

* **Store Tokens Defensively in Browsers**:

  * Avoid storing sensitive access tokens in ``localStorage``, which is vulnerable
    to script injection via Cross-Site Scripting (XSS).
  * Prefer storing tokens in **HttpOnly, Secure, SameSite** cookies to protect
    against XSS exfiltration. For state-changing operations, combine with CSRF
    protection headers (e.g., ``X-Requested-With`` or anti-forgery tokens).

* **Use Short Expiration Lifetimes with Refresh Tokens**:

  * Set access token validity to short durations (e.g., 5 to 15 minutes).
  * Issue a separate, long-lived **Refresh Token** stored securely in an HttpOnly
    cookie. When the access token expires, the client silently requests a new
    access token from a dedicated ``/refresh`` endpoint.
  * Implement **Refresh Token Rotation**: Each time a refresh token is used, invalidate
    it and issue a replacement. If a previously consumed refresh token is presented,
    invalidate the entire refresh token family to mitigate token theft.
  * For the complete comparative architecture, 3-party token exchange flow, and
    Axios/FastAPI code implementations, see :ref:`authentication-access-token-vs-refresh-token`.

* **Implement Revocation Strategies for Compromised Tokens**:

  * *Denylist / Blocklist*: Maintain a fast in-memory cache (such as Redis) of
    revoked token identifiers (``jti``). Keys expire automatically when the token's
    original ``exp`` timestamp elapses.
  * *User Token Version (Epoch)*: Store an integer ``auth_version`` or
    ``password_last_changed`` timestamp in the user's database record and inside the
    JWT payload. When a user changes their password or logs out of all devices,
    increment the database counter; incoming tokens with an older version are
    rejected immediately.

.. _authentication-access-token-vs-refresh-token:

Access Token vs. Refresh Token
------------------------------

In modern distributed systems, single-token architectures create an inherent
security dilemma:

* If a token has a **long lifetime** (e.g. 30 days), users enjoy a seamless
  experience without repetitive logins, but if the token is stolen (via XSS,
  network interception, or log leaks), the attacker maintains prolonged
  unauthorized access that is difficult to revoke statelessly.
* If a token has a **short lifetime** (e.g. 10 minutes), the damage window of a
  stolen token is minimal, but users are repeatedly interrupted by login prompts.

The **Dual-Token Architecture** (standardized in `OAuth 2.0 / RFC 6749
<https://datatracker.ietf.org/doc/html/rfc6749>`__) resolves this dilemma by
separating concerns into two distinct token types with complementary lifetimes,
audiences, and storage locations:

1. **Access Token**: A short-lived, stateless credential used by the client to
   authorize requests against protected API resources.
2. **Refresh Token**: A long-lived, stateful credential used solely to request
   fresh access tokens from the central authorization server without prompting
   the user for their original password or multi-factor credentials.

Core Architectural Differences
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 40 40

   * - Characteristic
     - Access Token
     - Refresh Token
   * - **Primary Purpose**
     - Authorizes immediate requests to protected API endpoints.
     - Obtains a replacement access token when the current one expires.
   * - **Lifespan**
     - **Short-lived**: Typically **5 to 15 minutes** (rarely exceeding 1 hour).
     - **Long-lived**: Typically **7 to 30 days** (or rolling inactivity window).
   * - **Target Audience**
     - **Resource Server** (APIs, microservices, backend data services).
     - **Authorization Server ONLY** (Identity provider / auth microservice).
   * - **Data Format**
     - Commonly a stateless signed **JWT** containing user ID, roles, and scopes.
     - Cryptographically secure, high-entropy **opaque string** (e.g. 256-bit UUID/hex) or tracked JWT.
   * - **Transmission**
     - Included in every API request via the HTTP header:
       ``Authorization: Bearer <token>``.
     - Transmitted only during initial login and silent renewal calls (``POST /auth/refresh``).
   * - **Storage Location**
     - **In-memory only**: JavaScript closure variables, React/Vue state, or mobile process memory.
     - **HttpOnly, Secure, SameSite Cookie** (browsers) or OS Keychain / Keystore (mobile).
   * - **Verification**
     - **Decentralized / Offline**: Resource servers verify the cryptographic signature locally.
     - **Centralized / Stateful**: Authorization server verifies token presence and status in DB/Redis.
   * - **Revocation**
     - Invalidation occurs automatically on TTL expiration (or via Redis denylist).
     - Can be instantly revoked by deleting or blacklisting the database record.
   * - **Compromise Risk**
     - Minimal exposure: Attacker window closes automatically within minutes.
     - Severe exposure: Attacker can generate access tokens indefinitely unless rotated/revoked.
   * - **Enforcement Rule**
     - **Never persist to storage**: Keep strictly in active client memory (closures/state); never store in ``localStorage``.
     - **Enforce Token Rotation (RTR)**: Revoke the entire token family immediately upon detecting any token reuse attempt.

3-Party Token Lifecycle & Exchange Flow
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/access-token-vs-refresh-token.svg
   :alt: 3-party token lifecycle flow showing Client, Authorization Server, and Resource Server interactions for short-lived access tokens and long-lived refresh tokens with rotation.
   :align: center
   :width: 100%
   :class: topic-infographic

   3-party token lifecycle exchange: access tokens authorize immediate API requests statelessly, while refresh tokens securely obtain new access tokens from the authorization server using Refresh Token Rotation (RTR).

The dual-token interaction spans three distinct architectural entities:

1. **Client**: The browser single-page application (SPA), mobile application, or
   desktop client.
2. **Authorization Server**: The central identity provider that authenticates
   user credentials, issues token pairs, and maintains refresh token records.
3. **Resource Server**: The distributed API services that host data and business
   logic, validating access tokens statelessly without querying the auth database.

Request Sequence
^^^^^^^^^^^^^^^^

1. **Initial Login**: The client submits user credentials (such as username,
   password, and MFA code) to the Authorization Server:

   .. code-block:: http

      POST /auth/login HTTP/1.1
      Host: auth.example.com
      Content-Type: application/json

      {"username": "shivam", "password": "super-secure-password"}

2. **Dual-Token Issuance**: The Authorization Server authenticates the
   credentials and returns:

   * The **Access Token** in the JSON response body for immediate in-memory storage.
   * The **Refresh Token** encapsulated in a secure, ``HttpOnly``, ``SameSite=Lax``
     cookie restricted to the ``/auth/refresh`` endpoint:

   .. code-block:: http

      HTTP/1.1 200 OK
      Content-Type: application/json
      Set-Cookie: refresh_token=d9f482a...; HttpOnly; Secure; SameSite=Lax; Path=/auth/refresh; Max-Age=2592000

      {
        "access_token": "eyJhbGciOiJIUzI1NiIs...",
        "token_type": "Bearer",
        "expires_in": 900
      }

3. **Authorized Resource Requests**: The client attaches the access token to
   subsequent API requests sent to the Resource Server:

   .. code-block:: http

      GET /api/v1/orders HTTP/1.1
      Host: api.example.com
      Authorization: Bearer eyJhbGciOiJIUzI1NiIs...

   The Resource Server validates the JWT signature and claims locally using its
   shared secret or public key (RS256/ES256) and returns the requested payload
   (HTTP 200 OK).

4. **Token Expiration (401 Unauthorized)**: When the 15-minute access token
   elapses, the Resource Server rejects subsequent requests:

   .. code-block:: http

      HTTP/1.1 401 Unauthorized
      WWW-Authenticate: Bearer error="invalid_token", error_description="The access token expired"

5. **Silent Token Renewal**: The client intercepts the 401 response and calls the
   Authorization Server's refresh endpoint without interrupting the user. The browser
   automatically attaches the secure ``refresh_token`` cookie:

   .. code-block:: http

      POST /auth/refresh HTTP/1.1
      Host: auth.example.com
      Cookie: refresh_token=d9f482a...

6. **Validation & Rotation**: The Authorization Server validates the refresh token
   against its session database, marks the old refresh token as consumed, and
   returns a **new access token** along with a **newly rotated refresh token**.

7. **Request Replay**: The client updates its in-memory access token and replays the
   original failed API request seamlessly.

Refresh Token Rotation (RTR) & Theft Detection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The greatest security vulnerability with refresh tokens is **token exfiltration**:
if a malicious actor steals a long-lived refresh token, they could generate new
access tokens indefinitely.

**Refresh Token Rotation (RTR)** mitigates this risk by enforcing that **every
refresh token can be used exactly once**.

Token Family Architecture
^^^^^^^^^^^^^^^^^^^^^^^^^

When a user logs in, the Authorization Server generates a unique **Token Family
ID** (UUID) and issues the first refresh token (Generation 1):

.. code-block:: text

   Login -> Family [F-101] -> Token [T-1] (valid)
   Use T-1 -> Invalidate T-1 -> Issue Token [T-2] (valid)
   Use T-2 -> Invalidate T-2 -> Issue Token [T-3] (valid)

Automatic Breach Detection on Replay
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If an attacker intercepts Token ``T-2`` and attempts to use it after the
legitimate client has already exchanged ``T-2`` for ``T-3``, the Authorization
Server detects that an **already-invalidated token** was submitted:

1. The Authorization Server immediately flags a **token reuse breach**.
2. Rather than merely rejecting the request, the server **invalidates the entire
   token family** (``F-101``) in the database.
3. Both the legitimate user and the attacker are immediately logged out,
   neutralizing the attacker's access and protecting the account.

Defensive Storage Patterns
~~~~~~~~~~~~~~~~~~~~~~~~~~

Choosing where to store tokens on the client determines susceptibility to Cross-Site
Scripting (XSS) and Cross-Site Request Forgery (CSRF):

Browser Applications (SPA / Web)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Never Store Refresh Tokens in ``localStorage`` or ``sessionStorage``**: Any
  third-party JavaScript script, compromised CDN dependency, or XSS flaw can
  read ``window.localStorage`` directly and exfiltrate long-lived refresh tokens.
* **Store Access Tokens in Memory**: Keep access tokens in active JavaScript memory
  (e.g., inside an API client closure variable or application state management).
  Tokens in memory cannot be accessed via simple ``localStorage`` scraping.
* **Store Refresh Tokens in Secure HttpOnly Cookies**: Configure the cookie with:
  
  * ``HttpOnly``: Prevents client-side JavaScript from reading the cookie value.
  * ``Secure``: Ensures transmission occurs strictly over encrypted HTTPS channels.
  * ``SameSite=Strict`` or ``SameSite=Lax``: Prevents the browser from sending
    the cookie during cross-origin requests, blocking CSRF attacks.
  * ``Path=/auth/refresh``: Restricts cookie transmission exclusively to the
    token refresh endpoint, keeping it off general API request headers.

Native Mobile Applications (iOS / Android)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* On iOS, store refresh tokens in **Keychain Services**, protected by hardware-backed
  Secure Enclave encryption.
* On Android, store refresh tokens using the **Android Keystore** and
  ``EncryptedSharedPreferences``.

Implementation: Silent Token Refresh Interceptor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The following frontend JavaScript snippet uses Axios response interceptors to
automatically catch ``401 Unauthorized`` responses, request a fresh access token,
and retry the failed request transparently:

.. code-block:: javascript

   import axios from 'axios';

   let inMemoryAccessToken = null;

   export const setAccessToken = (token) => {
     inMemoryAccessToken = token;
   };

   export const apiClient = axios.create({
     baseURL: 'https://api.example.com',
     withCredentials: true, // Automatically sends HttpOnly refresh cookie to auth endpoints
   });

   // Request interceptor: Attach in-memory access token
   apiClient.interceptors.request.use((config) => {
     if (inMemoryAccessToken) {
       config.headers.Authorization = `Bearer ${inMemoryAccessToken}`;
     }
     return config;
   });

   let isRefreshing = false;
   let failedQueue = [];

   const processQueue = (error, token = null) => {
     failedQueue.forEach((prom) => {
       if (error) {
         prom.reject(error);
       } else {
         prom.resolve(token);
       }
     });
     failedQueue = [];
   };

   // Response interceptor: Handle 401s via silent token refresh
   apiClient.interceptors.response.use(
     (response) => response,
     async (error) => {
       const originalRequest = error.config;

       if (error.response?.status === 401 && !originalRequest._retry) {
         if (isRefreshing) {
           return new Promise((resolve, reject) => {
             failedQueue.push({ resolve, reject });
           })
             .then((token) => {
               originalRequest.headers.Authorization = `Bearer ${token}`;
               return apiClient(originalRequest);
             })
             .catch((err) => Promise.reject(err));
         }

         originalRequest._retry = true;
         isRefreshing = true;

         try {
           // Call Auth Server refresh endpoint; browser sends HttpOnly refresh_token cookie
           const { data } = await axios.post(
             'https://auth.example.com/auth/refresh',
             {},
             { withCredentials: true }
           );

           setAccessToken(data.access_token);
           processQueue(null, data.access_token);

           originalRequest.headers.Authorization = `Bearer ${data.access_token}`;
           return apiClient(originalRequest);
         } catch (refreshError) {
           processQueue(refreshError, null);
           setAccessToken(null);
           window.location.href = '/login'; // Force re-authentication
           return Promise.reject(refreshError);
         } finally {
           isRefreshing = false;
         }
       }

       return Promise.reject(error);
     }
   );

Backend Token Refresh Endpoint with Rotation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The following Python / FastAPI implementation verifies incoming refresh tokens,
detects token reuse breaches, invalidates compromised families, and issues rotated
token pairs:

.. code-block:: python

   import secrets
   from datetime import datetime, timedelta, timezone
   from fastapi import FastAPI, Depends, HTTPException, Response, Cookie, status
   import jwt

   app = FastAPI()

   JWT_SECRET = "super-secure-symmetric-hmac-key-with-256-bits-entropy"
   ALGORITHM = "HS256"

   # In-memory mock database for refresh token tracking
   # Schema: token_string -> {"user_id": str, "family_id": str, "is_consumed": bool, "expires_at": datetime}
   refresh_token_store = {}

   def create_access_token(user_id: str, roles: list[str]) -> str:
       payload = {
           "sub": user_id,
           "roles": roles,
           "iat": datetime.now(timezone.utc),
           "exp": datetime.now(timezone.utc) + timedelta(minutes=15),
       }
       return jwt.encode(payload, JWT_SECRET, algorithm=ALGORITHM)

   @app.post("/auth/refresh")
   def refresh_tokens(response: Response, refresh_token: str | None = Cookie(default=None)):
       if not refresh_token or refresh_token not in refresh_token_store:
           raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

       record = refresh_token_store[refresh_token]

       # Check expiration
       if datetime.now(timezone.utc) > record["expires_at"]:
           del refresh_token_store[refresh_token]
           raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token expired")

       # REUSE DETECTION: If an already consumed token is submitted, breach detected!
       if record["is_consumed"]:
           family_id = record["family_id"]
           # Invalidate all tokens belonging to this family
           for token_key, data in list(refresh_token_store.items()):
               if data["family_id"] == family_id:
                   del refresh_token_store[token_key]

           response.delete_cookie(key="refresh_token", path="/auth/refresh")
           raise HTTPException(
               status_code=status.HTTP_401_UNAUTHORIZED,
               detail="Token reuse detected. All sessions in this family invalidated."
           )

       # Mark current token as consumed
       record["is_consumed"] = True

       # Issue newly rotated refresh token in the same family
       new_refresh_token = secrets.token_urlsafe(64)
       refresh_token_store[new_refresh_token] = {
           "user_id": record["user_id"],
           "family_id": record["family_id"],
           "is_consumed": False,
           "expires_at": datetime.now(timezone.utc) + timedelta(days=14),
       }

       # Issue fresh 15-minute access token
       new_access_token = create_access_token(record["user_id"], roles=["user"])

       # Set rotated refresh token in secure HttpOnly cookie
       response.set_cookie(
           key="refresh_token",
           value=new_refresh_token,
           httponly=True,
           secure=True,
           samesite="lax",
           path="/auth/refresh",
           max_age=14 * 24 * 3600,
       )

       return {
           "access_token": new_access_token,
           "token_type": "Bearer",
           "expires_in": 900
       }

.. _authentication-account-verification:

Account Verification and Recovery
---------------------------------

Email verification proves that the user can receive messages at an address;
it does not prove a real-world identity. Require it only when that property is
important to the product, such as notifications, recovery, or abuse controls.

Use the same defensive design for email-verification and password-reset links:

- Generate a random, high-entropy token with a cryptographically secure random
  number generator.
- Bind the token to one user and one purpose.
- Store a hash of the token rather than the usable token when practical.
- Give the token a short expiration and accept it only once.
- Invalidate older tokens after successful use or a newer request.
- Rate-limit requests and avoid responses that reveal whether an account
  exists.
- Send links only over HTTPS and avoid placing secrets in analytics or logs.
- Re-authenticate or rotate sessions after sensitive recovery operations.

Changing an account's email address is a sensitive action. Confirm the current
credential or another strong factor, notify the old address, and verify the new
address before treating it as trusted.

Role and Permission Authorization
---------------------------------

Role-based access control maps roles such as ``viewer``, ``editor``, and
``administrator`` to permissions. It is a useful starting point, but ownership,
organization membership, resource state, or other attributes may also be
required for a decision.

Apply these rules at the server boundary:

- Deny access by default and grant only the minimum required permission.
- Check authorization on every request, even when the user interface hides the
  action.
- Check access to the specific object, not only the route or broad role.
- Keep policy decisions in a shared authorization layer instead of scattering
  role-name checks throughout handlers.
- Test each role against allowed and forbidden actions, including access to
  another user's object.
- Log policy failures with enough context to investigate them, without logging
  credentials or sensitive object content.

.. _enterprise-tenant-authorization:

Enterprise identity and tenant authorization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use the customer's identity provider for human sign-in, for example with
OpenID Connect (OIDC), and give background integrations separate workload
identities. An OIDC ID token describes the sign-in to its client. The API
validates the access token intended for it. For JWT access tokens, check the
signature, issuer, audience, and expiry according to the issuer's token profile.
See `RFC 9068 <https://www.rfc-editor.org/rfc/rfc9068.html#section-4>`__ for the
standard JWT access token profile.

.. figure:: assets/enterprise-tenant-authorization.svg
   :alt: A valid principal and an allowed action pass identity and role checks.
         The caller can read a resource in their own tenant. The same role is
         denied access to a resource in a different tenant.
   :align: center
   :width: 100%
   :class: topic-infographic

   A support role grants an action within the caller's verified tenant scope.

Map trusted identity to tenant membership on the server, then verify the
action and the specific resource. A gateway can handle shared checks such as
token validation and TLS termination. Enforce tenant and object permissions
where the application can identify the resource, including queries, exports,
background jobs, and retrieval for AI features. Give connectors least-privilege
scopes, store credentials in a secret manager, and use TLS on network paths
that carry tokens or customer data. See `AWS guidance on tenant isolation
<https://docs.aws.amazon.com/whitepapers/latest/saas-architecture-fundamentals/tenant-isolation.html>`__.

Verify the same action against an object in the caller's tenant and in a
different tenant. Exercise expired credentials and missing permissions.
Audit sensitive actions and access denials with principal, tenant, action,
resource ID, and outcome. Keep tokens and customer payloads out of audit logs.

.. _authentication-service-to-service:

Service-to-Service (Machine-to-Machine) Authentication
------------------------------------------------------

Internal microservices, background workers, and automated integrations need to
verify caller identity without human login prompts or static long-lived secrets:

.. list-table:: Service-to-service authentication patterns
   :header-rows: 1
   :widths: 24 38 38

   * - Pattern
     - Mechanism
     - Trade-offs and Best Fit
   * - **Mutual TLS (mTLS)**
     - Both client and server present X.509 certificates during the TLS handshake,
       often automated with short-lived SPIFFE/SPIRE identities in a service mesh
       (Istio, Linkerd).
     - Strong cryptographic workload identity and encrypted transport; adds
       PKI/certificate rotation or mesh operational overhead.
   * - **OAuth 2.0 Client Credentials + JWT**
     - Calling service authenticates to an Identity Provider (using client secret
       or ``private_key_jwt``) and receives a short-lived scoped JWT verified via
       JWKS at receiving APIs.
     - Separates service identity from fine-grained scopes and avoids distributing
       shared secrets across every target service.
   * - **HMAC Request Signing**
     - Caller hashes the HTTP method, path, timestamp, and body with a shared
       secret (used by AWS SigV4 and webhook signatures) to prevent tampering and
       replay.
     - Works over plain HTTP calls without an IdP round trip; requires secure
       per-client secret distribution and clock-skew tolerance.
   * - **Cloud Workload Identity (OIDC Federation)**
     - Platform runtime (Kubernetes ServiceAccount, AWS IAM Role, GitHub Actions)
       exchanges a signed platform JWT for short-lived cloud or API tokens.
     - Eliminates static secrets in environment variables and repositories.

Combine **transport identity** (mTLS or private VPC boundaries) with
**application-level authorization** (OAuth scopes or service allowlists) so a
compromised low-privilege service cannot call sensitive administrative endpoints
on another internal service.

References
----------

- `OWASP Authentication Cheat Sheet
  <https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html>`__
- `OWASP Forgot Password Cheat Sheet
  <https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html>`__
- `OWASP Authorization Cheat Sheet
  <https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html>`__
