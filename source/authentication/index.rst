Authentication
==============

Visual Summary
--------------

.. figure:: assets/authentication-topic-map.svg
   :alt: Authentication and Authorization showing Login request, Identity check, Session or JWT, OAuth flow, Protected resource
   :align: center
   :width: 100%
   :class: topic-infographic

   Authentication establishes identity; authorization evaluates permissions for each resource.

Authentication verifies who a user is. Authorization determines what that user
is allowed to access after identity is known.

Core Concepts
-------------

Authentication
~~~~~~~~~~~~~~

Authentication confirms identity, usually through a password, token, passkey,
single sign-on provider, or another credential.

Authorization
~~~~~~~~~~~~~

Authorization decides what an authenticated user can do. It is commonly based
on roles, permissions, ownership, organization membership, or policy rules.

JWT
~~~

JWT stands for JSON Web Token. It is a compact token format used to share
claims between systems, often for stateless authentication.

JWTs should be signed, validated on every request, and kept short-lived when
used for sensitive access.

OAuth
~~~~~

OAuth lets users grant an application limited access through an existing
account or identity provider.

OAuth is commonly used for "sign in with" flows and third-party integrations,
but the application still needs to verify scopes and permissions.

Session
~~~~~~~

A session stores user state between requests. Session data may live in a
server-side store, a database, Redis, or a signed cookie depending on the
application design.

Common Authentication Methods
-----------------------------

- Password-based authentication
- HTTP Basic Access Authentication
- Session-cookie authentication
- Token-based authentication
- API Keys: A Simple Token Approach
- One-Time Passwords (OTP)
- Time-Based One-Time Password (TOTP)
- Federated identity and Single Sign-On (SSO)
