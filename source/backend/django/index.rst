Django
======

.. figure:: assets/django-topic-map.svg
   :alt: A browser request crosses middleware and URL routing to reach a view. The view can use the
         ORM or render a template with context, then creates an HTML, JSON, redirect, or error
         response that returns through middleware. Data and templates are dependencies rather than a
         mandatory combined step.
   :align: center
   :width: 100%
   :class: topic-infographic

   Routing selects a view; the view chooses data access and output.

Django is a Python web framework with URL routing, views, templates, forms,
an ORM, migrations, authentication, and an administration site. Its built-in
security protections depend on correct configuration and safe application
code. For a practical assessment of authorization, workflows, production
settings, and infrastructure, see :ref:`VAPT for Django applications
<django-vapt-checklist>`.

.. toctree::
   :maxdepth: 1
   :caption: Getting Started

   roadmap/index
   quick_start

.. toctree::
   :maxdepth: 1
   :caption: Project Structure and Best Practices

   application_directory
   environment_variables
   static_and_media_storage

.. toctree::
   :maxdepth: 1
   :caption: Model Design

   model_base
   event_model
   survey_model

.. toctree::
   :maxdepth: 1
   :caption: Queries

   query_filters

.. toctree::
   :maxdepth: 1
   :caption: Admin, Templates, and Output

   admin
   inline_editing
   grouper
   pagination
   multi_language/index
   pdf

.. toctree::
   :maxdepth: 1
   :caption: APIs and Integrations

   rest_framework/index
   sso/index

.. toctree::
   :maxdepth: 1
   :caption: Specialized Topics and Reference

   gis/index
   pwa
   commands/index
   custom_management_command
   modules

Framework Features
------------------

- **Templates:** use built-in tags such as ``url``, ``if``, ``block``, and
  ``for``, and filters such as ``date``, ``default``, and ``length``. Put
  reusable presentation logic in custom template tags or filters and load
  them with ``{% load custom_tags %}``.
- **Context processors:** supply shared values to templates rendered with a
  request context.
- **Forms:** validate input through forms and model forms before persistence.
- **Authentication:** use Django's session, password reset, Group, and
  Permission facilities. OTP recovery and federated login need additional
  integration and account-recovery controls.
- **Data access:** use ORM queries, migrations, and ``select_related()`` or
  ``prefetch_related()`` to control query count.
- **Internationalization:** mark translatable text and maintain gettext
  catalogs; see :doc:`multi_language/index`.
- **Testing:** use Django's test runner and ``TestCase`` for application and
  database behavior.

Optional Integrations
---------------------

Choose integrations for a concrete requirement and verify version support:

- APIs: Django REST framework for serializers, permissions, and viewsets.
- Background work: Celery and a broker such as Redis for slow or scheduled jobs.
- Caching: Redis or Memcached; see :doc:`../../system_analysis_and_design/caching`.
- Files: object storage such as S3 or Google Cloud Storage for shared media;
  see :doc:`static_and_media_storage`.
- Search: Elasticsearch or Django Haystack when database queries are insufficient.
- Observability: Sentry for errors and Prometheus/Grafana for metrics.
- Spreadsheets: openpyxl for Excel import and export.
- Delivery: uWSGI/Nginx, Docker/Compose, or a managed platform such as Heroku,
  Railway, or DigitalOcean App Platform. See :doc:`../../devops/centos` for the
  environment-specific deployment reference.
- CI: run tests and validation in GitHub Actions, CircleCI, or your chosen CI
  service.

Inspect Migrations and Test Coverage
------------------------------------

Preview migration generation for an installed application:

.. code-block:: bash

   python manage.py makemigrations APP_LABEL --dry-run

With ``coverage`` installed in the project's development environment:

.. code-block:: bash

   coverage run manage.py test
   coverage xml -o coverage.xml
   coverage report

For other project commands, see :doc:`commands/index`.
