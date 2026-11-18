Django Learning Roadmap
=======================

.. figure:: assets/django-roadmap-a-comprehensive-guide-topic-map.svg
   :alt: A Django learning route starts with Python, HTTP, HTML, and SQL. Environment and MTV basics
         support data models and migrations, then URLs, views, templates, forms, authentication, and
         APIs. Production skills add testing, security, deployment, caching, and background jobs.
   :align: center
   :width: 100%
   :class: topic-infographic

   Build a working slice at each stage, then verify it from a clean setup.

Prerequisites
-------------

- :doc:`Python <../../../programming/python>`: variables, loops, functions,
  classes, modules, and standard-library tools such as ``os``, ``datetime``,
  and ``json``.
- :doc:`HTML <../../../frontend/html>` and :doc:`CSS <../../../frontend/css>`
  for page structure and presentation, plus :doc:`JavaScript and DOM basics
  <../../../frontend/javascript>`.
- :doc:`HTTP <../../../networking/http>` requests, responses, status codes,
  and :doc:`API concepts <../../api>`.
- :doc:`SQL <../../../sql/index>` tables, queries, joins, and relationships;
  familiarity with SQLite, PostgreSQL, or MySQL.

Learning Sequence
-----------------

1. Understand Django's model-template-view structure and reusable apps.
2. Follow :doc:`../quick_start` to create an environment, project, and app.
3. Define models, inspect migrations, and practice ORM queries.
4. Connect URLs to function-based and class-based views.
5. Render templates, validate forms, and configure the admin.
6. Add authentication and permissions, then test access boundaries.
7. Build an API with :doc:`../rest_framework/index` when a separate client
   needs one.
8. Configure :doc:`static and media storage <../static_and_media_storage>`,
   settings, logging, and production deployment.

Build a small application through each stage, then verify it from a clean
setup. Use :doc:`../commands/index` as the command reference.
