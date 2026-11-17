.. _django-apps-directory:

Organizing Django Applications Using an apps/ Directory
=======================================================

Keep business-domain applications under an ``apps/`` package when a growing
project needs a clearer root directory. This is an optional organization
convention: Django does not require a directory named ``apps``, and a flat
layout remains a good choice for smaller projects. Moving files does not
automatically improve application boundaries or runtime performance.

Prerequisites: complete :doc:`quick_start` and understand the difference
between a project and an application. Examples use **Django 5.2**, matching
the quick start, with an activated virtual environment. Run Bash commands
from the directory containing ``manage.py`` unless instructed otherwise.

Flat and Grouped Layouts
------------------------

``startproject`` creates project configuration and ``manage.py``;
``startapp`` creates the skeleton of a feature package. A typical flat layout
keeps application packages beside the configuration package:

.. code-block:: text

   myproject/
   ├── blog/
   │   ├── __init__.py
   │   ├── apps.py
   │   ├── migrations/
   │   ├── models.py
   │   ├── tests.py
   │   └── views.py
   ├── accounts/
   ├── config/
   │   ├── __init__.py
   │   ├── settings.py
   │   ├── urls.py
   │   ├── asgi.py
   │   └── wsgi.py
   └── manage.py

Here, ``config/`` holds site configuration, while ``blog/`` and
``accounts/`` own business features. Generated applications also contain
``admin.py``; the trees omit some files for readability. An application can
later own its own URL routes, templates, static files, and management commands.

A grouped layout moves the business packages into one importable parent:

.. code-block:: text

   myproject/
   ├── apps/
   │   ├── __init__.py
   │   ├── blog/
   │   └── accounts/
   ├── config/
   ├── core/
   ├── examples/
   ├── .env
   ├── .gitignore
   ├── manage.py
   ├── README.md
   └── requirements.txt

The contents of each application stay together, including its migrations.
The parent ``apps/`` is a Python package, not an application to register in
``INSTALLED_APPS``. Its name is unrelated to Django's ``django.apps`` registry
and the generated ``apps.py`` configuration modules.

Trade-offs and Project Size
---------------------------

On narrow screens, scroll the comparison table horizontally.

.. list-table:: Choosing an application layout
   :header-rows: 1
   :widths: 24 38 38
   :class: wrapped-table app-layout-comparison

   * - Concern
     - Flat layout
     - ``apps/`` layout
   * - Organization
     - Direct access with little nesting; the root can become busy.
     - Groups domain code and separates it from configuration and tooling.
   * - Maintainability and growth
     - Simple for a few cohesive apps.
     - Easier to scan as apps grow; adds a directory level to every path.
   * - Separation of concerns
     - Clear boundaries are possible with domain-focused packages.
     - Makes the domain grouping visible; does not enforce dependency rules.
   * - Team collaboration
     - Fewer path conventions to learn.
     - A shared location helps ownership and onboarding; consistency still matters.
   * - Python imports
     - Short paths such as ``blog.models``.
     - Explicit paths such as ``apps.blog.models``; tools must use them too.
   * - Moving existing code
     - No relocation cost for an established flat project.
     - Requires an import and migration-history audit before deployment.

For a **small project**, prefer flat packages if they remain easy to find.
For a **medium project** with several business domains, ``apps/`` can reduce
root-directory clutter. For a **large project**, it provides a predictable
location for domain code, but dependency design, tests, and team ownership
matter more than directory count. Neither layout changes database capacity
or request throughput. Avoid a disruptive move solely to match a template.

Create an Application Under apps/
---------------------------------

Choose one of the following methods for a new ``blog`` application.
Do not run both against the same destination.

Explicit destination
~~~~~~~~~~~~~~~~~~~~

Create the parent package and the destination before running ``startapp``:

.. code-block:: bash

   mkdir -p apps
   touch apps/__init__.py

   mkdir -p apps/blog
   python manage.py startapp blog apps/blog

In Django 5.2, an explicit destination must already exist. The first argument
is the application name, ``blog``, not the dotted path ``apps.blog``.
Use an empty destination for a new app; ``startapp`` does not overwrite
conflicting files.

Create from inside the parent package
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Alternatively, let ``startapp`` create the ``blog/`` directory itself:

.. code-block:: bash

   mkdir -p apps
   touch apps/__init__.py
   cd apps
   django-admin startapp blog
   cd ..

``django-admin`` must come from the activated environment. This method creates
the same skeleton and needs the same configuration changes below. Neither
method automatically adds the parent package to the generated
``AppConfig.name``.

Configure and Register the Application
--------------------------------------

In ``apps/blog/apps.py``, set the full import path to the application:

.. code-block:: python

   from django.apps import AppConfig


   class BlogConfig(AppConfig):
       default_auto_field = "django.db.models.BigAutoField"
       name = "apps.blog"

In ``config/settings.py``, append the configuration class to the existing list:

.. code-block:: python

   INSTALLED_APPS = [
       # Keep the existing Django and third-party applications here.
       "django.contrib.admin",
       "django.contrib.auth",
       "django.contrib.contenttypes",
       "django.contrib.sessions",
       "django.contrib.messages",
       "django.contrib.staticfiles",
       # Local business applications
       "apps.blog.apps.BlogConfig",
   ]

``AppConfig.name`` identifies the application's Python package;
the ``INSTALLED_APPS`` entry above identifies its configuration class.
``"blog"`` no longer resolves as a root-level package in this layout.
Django 5.2 can also discover a single eligible configuration from
``"apps.blog"``, but the class path makes the selected configuration
explicit. Register only one entry for the app.

Keep the project root importable in the development, test, worker, and
deployment environments. Normal ``manage.py`` execution makes this possible.
Do not add ``apps/`` itself to ``sys.path`` to preserve old short imports:
that can load the same code under two module names.

Imports and Application Identity
--------------------------------

After defining a ``Post`` model in ``apps/blog/models.py``, import it
from another application using its Python package path:

.. code-block:: python

   from apps.blog.models import Post

Inside ``blog``, a relative import is also appropriate:

.. code-block:: python

   from .models import Post

Use absolute imports consistently between applications, and choose a
consistent policy for imports inside each app. Import models only after
Django setup, for example in views or services; avoid eager model imports in
``apps/__init__.py`` or at module scope in the configuration module.

The Python package path and Django's **application label** serve different
purposes. With ``name = "apps.blog"``, the default label remains
``blog``. Model-reference strings use that label, not the package path:

.. code-block:: python

   # In another application's model definition:
   post = models.ForeignKey("blog.Post", on_delete=models.PROTECT)

This field example assumes ``from django.db import models``. Likewise,
``AUTH_USER_MODEL`` uses a value such as ``"accounts.User"`` only when that
custom user model actually exists; URL includes use Python paths such as
``include("apps.blog.urls")`` when the app defines ``urls.py``.

.. legacy-anchor:: what-belongs-inside-and-outside-apps

Application and Project File Placement
--------------------------------------

- **apps/**: business-domain Django apps such as ``blog`` and ``accounts``.
  Keep each app's models, migrations, views, admin registration, tests,
  templates, and static assets with that app. Namespace templates and static
  files, for example ``templates/blog/`` and ``static/blog/``.
- **config/**: settings, root URL routing, and ASGI/WSGI entry points.
- **core/**: small, cohesive shared utilities or base classes. Avoid turning
  it into a catch-all for unrelated business logic. For abstract models,
  see :doc:`model_base` instead of duplicating their implementation.
- **tests/**: optional centralized integration or end-to-end tests, beside
  ``manage.py``. App-specific tests can stay inside each app; configure the
  chosen runner to discover centralized tests and make them importable.
- **scripts/**: maintenance and automation scripts. Use a Django management
  command when a task needs the configured app registry or ORM; see
  :doc:`custom_management_command`.
- **examples/**: optional sample inputs and usage examples, without secrets
  or production data.

Make ``core/`` an importable package with ``__init__.py`` if Python code uses
it. It does not need to be installed as a Django application solely because
it contains utilities or abstract base models. Register it with an
``AppConfig`` if it owns concrete models, migrations, management commands,
or other features that rely on installed-app discovery. A shared registered
app may live at ``core/`` or ``apps/core/``; choose one location and keep its
imports consistent.

Keep the virtual environment (for example ``.venv/``) out of Git. The sample
``.env`` is a local configuration file, not a place to commit credentials;
ignore it too and provide a sanitized ``.env.example`` when useful.
This directory layout does not load environment variables automatically; see
:doc:`environment_variables` to load them using ``python-decouple``.

Move an Existing Application Safely
-----------------------------------

A package move from ``blog`` to ``apps.blog`` is not necessarily an
application rename. Preserve its label and model identity so that the
database continues to represent the same application.

1. **Record the baseline.** Work on a branch, run the verification commands
   below and the existing tests, and record the applied migrations and table
   names. Resolve pre-existing model drift separately from the move. Use a
   disposable database copy for rehearsal before deployment.
2. **Move the complete package.** Create ``apps/__init__.py`` and move
   ``blog/`` to ``apps/blog/``, including ``migrations/`` and all local
   resources. Do not create a fresh app over the existing package.
3. **Update configuration while preserving identity.** Change
   ``AppConfig.name`` and the ``INSTALLED_APPS`` entry. Keep the original
   ``default_auto_field`` value; the new-app example's ``BigAutoField`` is
   not an instruction to change existing primary keys.
4. **Audit paths and references.** Update imports, URL includes,
   ``AppConfig.ready()`` signal imports, test targets, task modules, dotted
   settings, fixtures with import paths, and packaging or deployment rules.
   Review any explicit ``Meta.app_label`` and ``Meta.db_table`` values
   without changing their existing identities.
5. **Review migration history.** Keep existing migration files, names, and
   label-based dependencies. Inspect historical Python imports as described
   below; update ``MIGRATION_MODULES`` package paths if configured.
6. **Verify both database histories.** Run checks and tests on the rehearsed
   existing database, then replay all migrations on a separate empty test
   database. Check that existing rows, table names, content types, and
   permissions remain associated with the same models. Repeat in staging
   before deploying the package move and restarting affected processes.

Preserve the label
~~~~~~~~~~~~~~~~~~

For an app whose existing label is ``blog``, the moved configuration can
make that identity explicit:

.. code-block:: python

   class BlogConfig(AppConfig):
       # Retain all other existing configuration attributes.
       name = "apps.blog"
       label = "blog"

The import of ``AppConfig`` remains as shown earlier. If the original app
used a custom label, retain that exact value instead. Explicit ``label`` is
optional when the last component of ``name`` and the old label are both
``blog``. Labels must remain unique even when apps have different parent
packages. Changing an established label affects migration references and
default table names; treat it as a separate migration project.

Review historical references
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A dependency such as ``("blog", "0001_initial")`` and a relationship
such as ``"blog.Post"`` retain the label. Do not mechanically replace
them with ``apps.blog``.

Historical migrations may import custom fields, managers, base classes,
validators, ``upload_to`` callables, or data-migration helpers through the
old package path. Search migration files across the entire project. Preserve
required paths with a narrow compatibility module, or carefully update the
references and verify full replay. A compatibility module must not register
a second copy of the application or redeclare its concrete models.
Data migrations should use the historical registry, for example
``apps.get_model("blog", "Post")`` inside a ``RunPython`` callable,
where ``apps`` is the callable's registry argument.

.. warning::

   A directory move alone should not require dropping tables, deleting
   migrations, resetting migration records, or using ``migrate --fake``.
   Unexpected create/delete operations indicate an identity or model-state
   change that needs investigation before deployment.

Verification
------------

Run these commands after configuration and again after moving existing code:

.. code-block:: bash

   python manage.py check
   python manage.py makemigrations --check --dry-run
   python manage.py migrate --plan

- ``check`` inspects the configured project for common errors and exposes
  application-loading failures. It does not exercise every import or route.
- ``makemigrations --check --dry-run`` fails if model changes lack migrations
  and writes no migration files. For a pure package move, expect no changes.
  It compares models with migration state, not with the live database schema.
- ``migrate --plan`` lists pending migration operations against the selected
  database without applying them. Existing pending migrations may appear;
  compare the plan with the baseline and investigate unexpected differences.

Also run the project's tests, check representative routes and admin pages,
and exercise workers or scripts that import the moved app. For the example's
app-local tests:

.. code-block:: bash

   python manage.py test apps.blog

For a **new model**, create and review its migration in development with
``python manage.py makemigrations blog`` and commit it. Run
``python manage.py migrate`` only when the reviewed plan contains intended
pending migrations, such as initial project setup or an approved model
change. An existing database with no pending migrations needs no migration
solely because the package moved. For projects with multiple databases,
repeat the relevant checks and plans using their configured aliases and
router policies.

Troubleshooting
---------------

- **Destination does not exist:** create ``apps/blog/`` before using the
  explicit-destination command. With no destination, ``startapp`` creates
  the app directory itself.
- **Cannot import blog:** check ``AppConfig.name``, ``INSTALLED_APPS``,
  remaining short imports, the active environment, and project-root
  importability. Confirm both package ``__init__.py`` files are present.
- **Duplicate application labels:** remove duplicate registrations or resolve
  genuinely conflicting app identities deliberately. A parent package does
  not make an existing short label unique.
- **New tables or model deletions appear:** stop and compare the app label,
  model names, primary-key configuration, migration files, and explicit
  table settings with the baseline.
- **Fresh installs fail but the existing database works:** inspect historical
  migration imports; already-applied migrations can conceal broken paths.

Best Practices
--------------

- Use lowercase Python identifiers, with underscores for multiword package
  names. Pick clear domain names; singular versus plural is a team convention.
  Avoid names that shadow Django, the standard library, or installed packages.
- Group related business behavior in cohesive apps. Do not create an app for
  every model, and avoid circular dependencies between domains.
- Keep ``apps/__init__.py`` minimal. Do not turn it into an eager importer
  for all models, signals, or services.
- Add service modules, subpackages, or shared abstractions only when existing
  code needs them. Keep domain-specific rules in the owning domain app.
- Record the layout and import policy in the project README. When the project
  grows, review dependency direction and ownership before adding more layers.

Related Topics and Sources
--------------------------

- :doc:`quick_start`: environment and project setup.
- :doc:`model_base`: shared abstract models and field design.
- :doc:`custom_management_command`: scripts that need Django's runtime.
- `Django 5.2 application configuration
  <https://docs.djangoproject.com/en/5.2/ref/applications/>`__:
  package names, labels, and configuration discovery.
- `Django 5.2 startapp
  <https://docs.djangoproject.com/en/5.2/ref/django-admin/#startapp>`__ and
  `migration commands
  <https://docs.djangoproject.com/en/5.2/ref/django-admin/#makemigrations>`__.
- `Django 5.2 historical models
  <https://docs.djangoproject.com/en/5.2/topics/migrations/#historical-models>`__:
  migration replay and long-lived import references.
