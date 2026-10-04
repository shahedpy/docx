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

.. _authentication-jwt:

JWT
~~~

JWT stands for JSON Web Token. It is a compact token format used to share
claims between systems, often for stateless authentication.

Signed JWT payloads are readable; signing does not encrypt them. Validate the
signature with an explicit algorithm allowlist and trusted keys, plus issuer,
audience, expiry, and other required claims. Use short lifetimes and plan key
rotation and revocation. Do not put secrets in token claims.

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

Password Authentication
~~~~~~~~~~~~~~~~~~~~~~~

Password authentication verifies a secret known by the user. Store passwords
with a password-hashing algorithm designed for credential storage, enforce
reasonable rate limits, and offer password reset and multi-factor
authentication for sensitive systems.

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

Token-Based Authentication
~~~~~~~~~~~~~~~~~~~~~~~~~~

Token authentication gives the client a token after login. The client includes
that token in later requests, commonly as:

.. code-block:: text

   Authorization: Bearer ACCESS_TOKEN

JWT is a common token format, but every token still needs validation,
expiration handling, revocation strategy, and careful storage.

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

References
----------

- `OWASP Authentication Cheat Sheet
  <https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html>`__
- `OWASP Forgot Password Cheat Sheet
  <https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html>`__
- `OWASP Authorization Cheat Sheet
  <https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html>`__
