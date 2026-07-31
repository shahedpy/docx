Django
======

Visual Summary
--------------

.. figure:: assets/django-topic-map.svg
   :alt: Django Request Lifecycle showing Browser request, URL dispatcher, View, Model or template, Response
   :align: center
   :width: 100%
   :class: topic-infographic

   Middleware can inspect or modify the request and response around the view.

What is Django?
---------------

| Django is a high-level Python web framework that promotes swift
  development and clean, pragmatic design. Its goal is to provide the
  infrastructure required for web development, allowing you to focus on
  writing your app. It’s free and open source, supported by a large
  community of developers.
| Django follows a “batteries included” philosophy. It provides many
  features, like authentication and messaging, out of the box, without
  requiring you to install separate libraries. Django also provides
  scalability, allowing developers to build high-performing, elegant web
  applications that can scale to handle large amounts of traffic. When
  it comes to security, Django helps developers avoid common security
  weaknesses, such as cross-site scripting, SQL injection, and
  clickjacking.

Topics
------

- **Template Tags**

  - Built-in template tags: ``{% url %}``, ``{% if %}``,
    ``{% block %}``, ``{% for %}``, etc.
  - Using filters like ``|date``, ``|default``, ``|length``.

- **Custom Template Tags**

  - Creating reusable template logic with {% custom_tag %}.
  - Using template filters (e.g., unit_converter.py as in your case).
  - Loading custom template tags using {% load custom_tags %}.

- **Scripting**

  - Management Script

- **Context Processor**
- **Password Reset**

Tools
-----

- **Deployment**

  - **Heroku** (PaaS for Django projects)
  - **Railway** (Modern deployment platform)
  - **DigitalOcean App Platform**
  - **uWSGI** + **Nginx**
  - **Docker** + **Docker Compose** ## Features

- **Password Reset (Email)**

  - Send reset links via email.
  - Use Django’s built-in PasswordResetView.

- **Password Reset (OTP)**

  - Implement OTP-based reset via SMS/Email.
  - Use Django OTP libraries like django-otp.

- **Progressive Web App (PWA)**

  - Add service workers for offline functionality.
  - Use django-pwa or build custom implementations.

- **Multi-Language**

  - Use Django’s built-in internationalization (I18N) system.
  - Add gettext translations and LOCALE_PATHS. ## Additional Features

- **API Development**

  - Use Django REST Framework (DRF) to create RESTful APIs.
  - Implement authentication (JWT, OAuth2).

- **Role-based Permissions**

  - Leverage Django’s Group and Permission models for fine-grained
    access control.

- **Caching and Optimization**

  - Implement Redis or Memcached caching strategies.
  - Optimize queries with Django’s ORM (e.g., .select_related()).

- **Asynchronous Tasks**

  - Use Celery with Redis to handle background tasks (e.g., email
    notifications).

- **File Storage**

  - Integrate AWS S3 or Google Cloud Storage for media/static files.

- **Search Functionality**

  - Use Elasticsearch or Django-Haystack for advanced search.

- **Monitoring and Error Tracking**

  - Implement Sentry for real-time error tracking.
  - Use Prometheus + Grafana for performance monitoring.

- **Testing and CI/CD**

  - Write unit tests using Django’s TestCase.
  - Use tools like GitHub Actions or CircleCI for automated CI/CD. ##
    Packages

- openpyxl
- django-rest-framework

::

   python manage.py makemigrations contract_management --dry-run 

::

   python manage.py check

::

   # coverage reports
       coverage run manage.py test
       coverage xml -o coverage.xml
       coverage report

.. toctree::
   :maxdepth: 2
   :caption: Django Topics

   quick_start
   admin
   admin_form
   clear_logs
   commands/index
   db_model_functions
   custom_management_command
   event_model
   gis/index
   grouper
   learning/index
   model_base
   modules
   multi_language/index
   pagination
   pdf
   pwa
   roadmap/index
   rest_framework/index
   sso/index
   standard/index
   survey_model
