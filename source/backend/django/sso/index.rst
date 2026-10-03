SSO
===

.. figure:: assets/sso-topic-map.svg
   :alt: A browser without a local app session is redirected to an identity provider. The provider
         authenticates the user once and returns an identity response for validation. Each Django
         application creates its own session; another app can reuse the provider login without
         sharing the first app session cookie.
   :align: center
   :width: 100%
   :class: topic-infographic

   One identity provider can establish separate local sessions in each app.

What Is Django?
---------------

Django is a high-level Python web framework that promotes swift
development and clean, pragmatic design. Its goal is to provide the
infrastructure required for web development, allowing you to focus on
writing your app. It’s free and open source, supported by a large
community of developers.

Django follows a “batteries included” philosophy. It provides many
features, like authentication and messaging, out of the box, without
requiring you to install separate libraries. Django also provides
scalability, allowing developers to build high-performing, elegant web
applications that can scale to handle large amounts of traffic. When it
comes to security, Django helps developers avoid common security
weaknesses, such as cross-site scripting, SQL injection, and
clickjacking.

Importance of SSO in Django Applications
----------------------------------------

Here are a few reasons you should consider implementing SSO in your
Django application: - **Improve security:** SSO allows users to access
multiple applications with one set of login credentials. SSO can be a
game-changer in terms of security, eliminating the need for multiple
usernames and passwords, and reducing the risk of password-related
breaches. - **Separating authentication from your app:** SSO
implementation ensures that authentication is handled by a dedicated
system, separate from the application. This segregation means that even
if your application is compromised, the attacker will not gain access to
your users’ login credentials. - **Enhanced user experience:** With SSO,
users need to remember just one set of credentials, no matter how many
applications they are using. This makes their experience smoother and
more enjoyable. This is especially beneficial in enterprise settings,
where users typically interact with multiple applications run by the
same organization. - **Streamlining authentication processes:** With
traditional authentication systems, developers need to create separate
login systems for each application. However, with SSO, you only need to
have one authentication system that can be reused across multiple
applications. - **Reduced administrative overhead:** With SSO,
administrators only need to manage a single set of credentials for each
user, irrespective of the number of applications they have access to.
Administrators can centrally manage access levels for users, and it
becomes much easier to manage password resets and troubleshoot
authentication issues.

What Is django-simple-sso?
--------------------------

django-simple-sso is an open-source library designed to integrate Single
Sign-On (SSO) functionality into Django applications. It serves as a
bridge between a Django server, which acts as the SSO provider, and one
or more Django clients, which utilize the SSO service for
authentication. The primary components of django-simple-sso are the
Server, which holds user information and handles authentication, and the
Client, a Django website that facilitates login via SSO using the
Server.

django-simple-sso manages user authentication centrally at the Server
level, thereby simplifying the login process across multiple Client
applications. The library uses a combination of a public ‘Key’ for
identifying a Client and a private ‘Secret’ for secure communication
between the Server and each Client. These mechanisms ensure that user
credentials and authentication processes are handled securely and
efficiently.

Django-simple-sso ensures secure communication by using HMAC-SHA256 for
signing all requests, ensuring the integrity and authenticity of the
data exchanged between the Server and Clients. Each request is
accompanied by a signature, created using the Secret key, which the
Server verifies to authenticate the request.

**Here is how django-simple-sso’s authentication workflow works:** 1.
When a user wishes to log into a Client application, they are redirected
to the Server for authentication. 2. The Server then generates a Request
Token and an Auth Token, which are used to validate the user’s identity
and session. 3. After successful authentication, the Server returns a
serialized Django User object to the Client, enabling the Client to log
the user in.

This process ensures that the user’s login credentials remain secure and
are not directly handled by the Client applications.

Tutorial: Implementing SSO in Django Applications With django-simple-sso
------------------------------------------------------------------------

- `Django SSO: Setting Up an SSO Server with
  django-simple-sso <https://frontegg.com/guides/django-sso>`__
