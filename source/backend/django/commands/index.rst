Django Management Command Reference
===================================

.. figure:: assets/django-management-command-reference-topic-map.svg
   :alt: A project-aware command dispatcher accepts python manage.py COMMAND and routes to database
         operations, development checks, authentication/data tasks, or static-file and translation
         tasks. Categories are alternatives, not a sequence.
   :align: center
   :width: 100%
   :class: topic-infographic

   manage.py loads the project settings and installed applications.

Overview
--------

Run project-aware commands through ``python manage.py`` from the directory
that contains ``manage.py``.

Use ``python manage.py help`` to list installed commands and
``python manage.py help COMMAND_NAME`` to inspect a command's arguments.

Users and Authentication
------------------------

Create an administrative user or change a user's password:

.. code-block:: bash

   python manage.py createsuperuser
   python manage.py changepassword USERNAME

Project Inspection
------------------

Check the project, compare active settings with Django defaults, or test email
delivery:

.. code-block:: bash

   python manage.py check
   python manage.py diffsettings
   python manage.py sendtestemail RECIPIENT@example.com

Migrations and Database Operations
----------------------------------

Create, apply, inspect, and combine migrations:

.. code-block:: bash

   python manage.py makemigrations
   python manage.py migrate
   python manage.py showmigrations
   python manage.py sqlmigrate APP_LABEL MIGRATION_NAME
   python manage.py squashmigrations APP_LABEL START_MIGRATION END_MIGRATION

Inspect or connect to the configured database:

.. code-block:: bash

   python manage.py inspectdb
   python manage.py dbshell
   python manage.py sqlflush
   python manage.py sqlsequencereset APP_LABEL

.. warning::

   ``flush`` removes all data from the configured database while preserving
   the schema and migration history. Verify the active settings and database
   before running it.

.. code-block:: bash

   python manage.py flush

Data Import and Export
----------------------

Export and restore fixture data:

.. code-block:: bash

   python manage.py dumpdata APP_LABEL.ModelName --output OUTPUT_FILE.json
   python manage.py loaddata OUTPUT_FILE.json

Development and Testing
-----------------------

Create projects or applications, open a shell, run the development server, and
execute tests:

.. code-block:: bash

   django-admin startproject PROJECT_NAME
   python manage.py startapp APP_NAME
   python manage.py shell
   python manage.py runserver
   python manage.py test
   python manage.py testserver FIXTURE_NAME

Static Files, Sessions, and Caches
----------------------------------

.. code-block:: bash

   python manage.py collectstatic
   python manage.py findstatic STATIC_FILE
   python manage.py clearsessions
   python manage.py createcachetable

Content Types and Translations
------------------------------

Remove stale content types and manage translation message files:

.. code-block:: bash

   python manage.py remove_stale_contenttypes
   python manage.py makemessages --locale LOCALE_CODE
   python manage.py compilemessages

Related Topics
--------------

- :doc:`Create a Custom Django Management Command <../custom_management_command>`
- `Official django-admin command reference
  <https://docs.djangoproject.com/en/stable/ref/django-admin/>`__
