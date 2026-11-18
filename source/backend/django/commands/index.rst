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

Run Raw SQL in the Django Shell
-------------------------------

Open the project shell from the directory containing ``manage.py``. Django's
``connection`` object connects to the default database configured by the
project settings:

.. code-block:: bash

   python manage.py shell

Use ``connection.cursor()`` to execute SQL and fetch results. Check the active
database and inspect the target row count before changing data:

.. code-block:: python

   from django.db import connection

   print(f"Database: {connection.settings_dict['NAME']}")

   with connection.cursor() as cursor:
       cursor.execute('SELECT COUNT(*) FROM "distribution_distributionline"')
       print(f"Rows before: {cursor.fetchone()[0]}")

To delete every row from that table, run the following after confirming the
database and target table:

.. warning::

   This permanently deletes all rows from the selected table. It does not use
   Django's ORM deletion collector or send model delete signals. Database
   constraints still apply, so a delete may fail if related rows prevent it.

.. code-block:: python

   with connection.cursor() as cursor:
       cursor.execute('DELETE FROM "distribution_distributionline"')
       print(f"Deleted {cursor.rowcount} distribution line rows")

For queries that use values, pass them separately as parameters. Keep the
``%s`` placeholder unquoted; do not build SQL by interpolating values into the
query string:

.. code-block:: python

   line_id = 123
   with connection.cursor() as cursor:
       cursor.execute(
           'DELETE FROM "distribution_distributionline" WHERE id = %s',
           [line_id],
       )

When a model is available, prefer its ORM for ordinary data changes; ORM
deletion also applies Django's configured related-object behavior and sends
``pre_delete`` and ``post_delete`` signals. The table name and identifier
quoting in these SQL examples depend on the schema and database backend.

See `Performing raw SQL queries in Django
<https://docs.djangoproject.com/en/5.2/topics/db/sql/>`__ for cursor usage,
parameter handling, and other raw query options.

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

For storage backend configuration, hashed assets, and cache-busting with
``ManifestStaticFilesStorage``, see :doc:`../static_and_media_storage`.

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
