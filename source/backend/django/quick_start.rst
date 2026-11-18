.. _django-quick-start:

Django Quick Start
==================

.. figure:: assets/django-quick-start-topic-map.svg
   :alt: Inside a virtual environment, install Django and create project configuration. Create and
         register the feature app, apply migrations, then run a development server and verify it in
         a browser. The directory illustration separates project settings from application code.
   :align: center
   :width: 100%
   :class: topic-infographic

   Create a project, register an app, migrate, and verify a development server.

Create a local Django project, register an application, initialize its
database, and verify the development server. These examples use Django 5.2
and Python 3.10 or newer; use a supported Python release compatible with your
project's pinned Django version.

Create the Environment
----------------------

On macOS or Linux:

.. code-block:: bash

   mkdir myproject
   cd myproject
   python3 -m venv .venv
   source .venv/bin/activate

On Windows Command Prompt, activate the environment with:

.. code-block:: bat

   .venv\Scripts\activate.bat

Install Django and create the project and application:

.. code-block:: bash

   python -m pip install --upgrade pip
   python -m pip install "Django>=5.2,<5.3"
   django-admin startproject config .
   python manage.py startapp core

Add ``"core.apps.CoreConfig"`` to ``INSTALLED_APPS`` in ``config/settings.py``.
A project holds site configuration; an app groups a reusable feature.

Configure Environment Variables
-------------------------------

Decouple configuration parameters and secrets from source code rather than
hardcoding values in ``config/settings.py``. Install ``python-decouple``:

.. code-block:: bash

   python -m pip install python-decouple

Create a ``.env`` file in the project root:

.. code-block:: ini

   SECRET_KEY='YOUR_SECRET_KEY'
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1,10.0.2.2

.. note::

   Wrap the ``SECRET_KEY`` in quotes when it contains special characters such as
   ``#`` to avoid comment truncation. The IP address ``10.0.2.2`` routes to your
   host computer's ``127.0.0.1`` inside the standard Android emulator, allowing
   mobile clients to reach the local Django development server.

Load these parameters in ``config/settings.py``:

.. code-block:: python

   from decouple import Csv, config

   SECRET_KEY = config("SECRET_KEY")
   DEBUG = config("DEBUG", default=False, cast=bool)
   ALLOWED_HOSTS = config(
       "ALLOWED_HOSTS",
       default="127.0.0.1,localhost",
       cast=Csv(),
   )

For complete secret management, casting options, and ``.gitignore`` rules, see
:doc:`environment_variables`.

Initialize the Database
------------------------

The generated settings use SQLite for local development. Apply the built-in
migrations and create an admin account before starting the server:

.. code-block:: bash

   python manage.py migrate
   python manage.py createsuperuser
   python manage.py check
   python manage.py runserver

Visit ``http://127.0.0.1:8000/`` and ``http://127.0.0.1:8000/admin/``. The
built-in server is for development. Stop it with ``Ctrl+C``.

After adding or changing an installed app's models, run
``python manage.py makemigrations`` and ``python manage.py migrate``. For
reusable timestamp fields, see :doc:`model_base`.

Route URLs to Views
-------------------

In ``core/views.py``:

.. code-block:: python

   from django.http import HttpResponse
   from django.views import View


   def home(request):
       return HttpResponse("Hello from Django")


   class HomeView(View):
       def get(self, request):
           return HttpResponse("Hello from a class-based view")

In ``core/urls.py``, connect both view styles:

.. code-block:: python

   from django.urls import path

   from . import views

   urlpatterns = [
       path("", views.home, name="home"),
       path("class-view/", views.HomeView.as_view(), name="class-home"),
   ]

Include the app routes from ``config/urls.py`` while retaining admin routes:

.. code-block:: python

   from django.contrib import admin
   from django.urls import include, path

   urlpatterns = [
       path("admin/", admin.site.urls),
       path("", include("core.urls")),
   ]

The same ``include()`` pattern can mount another app under a prefix, such as
``path("blog/", include("blog.urls"))`` when that app exists.

Template Filters
----------------

Use ``default_if_none`` for a fallback only when a value is ``None`` and
``truncatechars`` to limit displayed text:

.. code-block:: django

   {{ profile.bio|default_if_none:"No biography"|truncatechars:80 }}

Verification and Next Steps
---------------------------

- Check that both example routes return the expected text.
- Configure environment variables and secrets with :doc:`environment_variables`.
- For growing projects, compare layouts and configure grouped apps in
  :doc:`application_directory`.
- Configure static asset hashing and media uploads with
  :doc:`static_and_media_storage`.
- Run :doc:`commands/index` for migrations, tests, and other project tasks.
- Use :doc:`admin` for model registration and admin customization.
- See :doc:`roadmap/index` for the learning sequence and :doc:`index` for
  Django features and related guides.
- `Django tutorial <https://docs.djangoproject.com/en/5.2/intro/tutorial01/>`__
