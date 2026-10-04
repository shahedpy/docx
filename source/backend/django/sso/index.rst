.. _sso:

Django Single Sign-On
=====================

.. figure:: assets/sso-topic-map.svg
   :alt: A browser without a local app session is redirected to an identity provider. The provider
         authenticates the user once and returns an identity response for validation. Each Django
         application creates its own session; another app can reuse the provider login without
         sharing the first app session cookie.
   :align: center
   :width: 100%
   :class: topic-infographic

   One identity provider can establish separate local sessions in each app.

.. _what-is-django:

SSO lets multiple applications reuse an identity-provider login. Each Django
application validates the identity response and establishes its own local
session. Authorization remains the application's responsibility; see
:doc:`../../../authentication/index`.

.. _importance-of-sso-in-django-applications:

Integration Checklist
---------------------

1. Choose a maintained integration compatible with the deployed Django version.
2. Register the application's exact HTTPS callback URLs with the provider.
3. Keep client secrets in protected server configuration.
4. For OpenID Connect, use authorization code flow with PKCE where supported;
   validate state, nonce, signature, issuer, audience, and expiry through the
   integration library.
5. Map the provider's stable subject identifier to a local account. Define
   account-linking and provisioning rules explicitly.
6. Enforce local permissions and test expired responses, replay attempts,
   invalid callbacks, denied access, and logout behavior.

SSO reduces duplicated password handling but centralizes risk. Provider failure
can block new logins. A compromised application can expose local sessions,
tokens, and application data even when it never receives the user's password.
Local logout and provider logout are separate actions.

.. _tutorial-implementing-sso-in-django-applications-with-django-simple-sso:
.. _what-is-django-simple-sso:

django-simple-sso
-----------------

The existing ``django-simple-sso`` example uses a Django provider and clients
identified by a key and shared secret. HMAC signing provides integrity and
request authentication, not encryption; use HTTPS. This protocol is distinct
from OpenID Connect. Review its supported Django versions, maintenance, and
threat model before adapting an older tutorial to a new deployment.

References
----------

- `django-simple-sso source <https://github.com/divio/django-simple-sso>`__
- `OpenID Connect Core <https://openid.net/specs/openid-connect-core-1_0.html>`__
- `Original django-simple-sso tutorial <https://frontegg.com/guides/django-sso>`__
