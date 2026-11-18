.. _django-static-and-media-storage:
.. _django-storages:

Configure Static and Media Storage with STORAGES in Django
==========================================================

.. figure:: assets/django-static-and-media-storage-topic-map.svg
   :alt: The STORAGES setting routes file operations into two paths: default storage handles user uploads via FileSystemStorage under MEDIA_ROOT, while staticfiles storage compiles project static assets using ManifestStaticFilesStorage with MD5 content hashes and staticfiles.json for immutable HTTP caching.
   :align: center
   :width: 100%
   :class: topic-infographic

   Route user media uploads and static asset compilation through Django's STORAGES setting.

Overview
--------

Django projects handle two distinct categories of files:

- **Static files:** developer-maintained assets (CSS stylesheets, JavaScript scripts,
  fonts, SVG icons, and branding images) deployed alongside application code.
- **Media files:** user-uploaded content (profile avatars, PDF documents, receipts,
  and attachments) generated dynamically while the application runs.

Starting in **Django 4.2**, Django consolidated all storage backends into a single
``STORAGES`` dictionary setting in ``settings.py``. In **Django 5.1**, the legacy
settings ``DEFAULT_FILE_STORAGE`` and ``STATICFILES_STORAGE`` were permanently removed.

This guide demonstrates how to configure ``STORAGES`` for local development and
production, leverage ``ManifestStaticFilesStorage`` for cache-busting static file
delivery, serve user uploads safely, and connect cloud object storage such as AWS S3.

Prerequisites
-------------

- A working Django project running Django 4.2, 5.0, 5.1, 5.2, or newer (see :doc:`quick_start`).
- An activated Python virtual environment.
- Access to the command line and ``manage.py`` in your project root.
- Environment variables configured with ``python-decouple`` (see :doc:`environment_variables`).

Core Configuration with STORAGES
--------------------------------

In ``config/settings.py``, define the ``STORAGES`` dictionary with aliases for
``"default"`` (user media) and ``"staticfiles"`` (application static assets):

.. code-block:: python

   STORAGES = {
       "default": {
           "BACKEND": "django.core.files.storage.FileSystemStorage",
       },
       "staticfiles": {
           "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
       },
   }

Setting Roles and Legacy Migration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Each key in ``STORAGES`` defines an independent storage engine:

.. list-table:: Django STORAGES mapping and migration
   :header-rows: 1
   :widths: 20 30 50

   * - STORAGES Key
     - Replaces Legacy Setting
     - Primary Purpose
   * - ``default``
     - ``DEFAULT_FILE_STORAGE``
     - Handles files uploaded through ``models.FileField`` and ``models.ImageField``.
   * - ``staticfiles``
     - ``STATICFILES_STORAGE``
     - Handles assets collected by ``python manage.py collectstatic`` and referenced by ``{% static %}``.

.. note::

   In Django 5.1 and newer, running ``manage.py check`` or ``runserver`` with
   ``DEFAULT_FILE_STORAGE`` or ``STATICFILES_STORAGE`` raises an error or warning
   because both settings have been removed from the framework. Use ``STORAGES``
   exclusively.

Configuring Static Files for Production Cache-Busting
-----------------------------------------------------

Static files require three path and URL settings in ``config/settings.py``:

.. code-block:: python

   from pathlib import Path

   BASE_DIR = Path(__file__).resolve().parent.parent

   # URL prefix used in HTML templates (e.g. /static/css/style.css)
   STATIC_URL = "static/"

   # Directory where collectstatic collects static files for production deployment
   STATIC_ROOT = BASE_DIR / "staticfiles"

   # Additional local directories containing shared project assets
   STATICFILES_DIRS = [
       BASE_DIR / "static",
   ]

How ManifestStaticFilesStorage Works
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When you configure ``django.contrib.staticfiles.storage.ManifestStaticFilesStorage``
under ``STORAGES["staticfiles"]``, Django activates cache-busting:

1. **Content Hashing:** Running ``python manage.py collectstatic`` computes an MD5
   checksum of each file's contents and appends a 12-character hex string before
   the extension (for example, ``css/style.css`` becomes ``css/style.1a2b3c4d5e6f.css``).
2. **Internal CSS Rewriting:** Any references inside CSS files (such as
   ``url('../fonts/inter.woff2')`` or background images) are automatically updated
   to point to their respective hashed filenames.
3. **Manifest Creation:** A lookup JSON file named ``staticfiles.json`` is written
   into ``STATIC_ROOT``. It maps original asset paths to their hashed targets.
4. **Template Resolution:** When templates load and call the ``{% static %}`` tag:

   .. code-block:: html+django

      {% load static %}
      <link rel="stylesheet" href="{% static 'css/style.css' %}">

   Django queries the cached manifest in memory and renders:

   .. code-block:: html

      <link rel="stylesheet" href="/static/css/style.1a2b3c4d5e6f.css">

5. **Immutable Browser Caching:** Because every file change generates a brand new
   unique URL, production web servers (such as Nginx or Caddy) can serve static
   files with aggressive caching headers:

   .. code-block:: nginx

      location /static/ {
          alias /var/www/myproject/staticfiles/;
          expires max;
          add_header Cache-Control "public, max-age=31536000, immutable";
          access_log off;
      }

   Browsers cache the file indefinitely. Whenever you deploy updated code, the
   hash changes, forcing browsers to fetch the latest version immediately with zero
   stale-cache glitches.

Configuring User Media Files
----------------------------

Media files represent runtime content uploaded by end users.

Configure Media Settings
~~~~~~~~~~~~~~~~~~~~~~~~

In ``config/settings.py``:

.. code-block:: python

   # Public URL prefix for media uploads
   MEDIA_URL = "media/"

   # Filesystem directory where uploaded files are saved
   MEDIA_ROOT = BASE_DIR / "media"

Define Model File Fields
~~~~~~~~~~~~~~~~~~~~~~~~

Use ``models.FileField`` or ``models.ImageField`` in your application models:

.. code-block:: python

   from django.db import models


   class UserProfile(models.Model):
       username = models.CharField(max_length=150, unique=True)
       avatar = models.ImageField(upload_to="avatars/%Y/%m/", blank=True)
       resume = models.FileField(upload_to="documents/%Y/%m/", blank=True)

       def __str__(self):
           return self.username

Uploaded files are written directly into ``MEDIA_ROOT / "avatars/YYYY/MM/"``.
The database stores only the relative path string (such as ``avatars/2026/11/photo.jpg``).

Serve Media During Local Development
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Django's development server does not serve user media files by default. Enable
development serving in ``config/urls.py``:

.. code-block:: python

   from django.conf import settings
   from django.conf.urls.static import static
   from django.contrib import admin
   from django.urls import include, path

   urlpatterns = [
       path("admin/", admin.site.urls),
       path("", include("core.urls")),
   ]

   if settings.DEBUG:
       urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

.. warning::

   The ``static()`` helper is strictly for local development when ``DEBUG = True``.
   Never use Django to serve user uploads in production. Serve them directly through
   a reverse proxy (such as Nginx) or cloud object storage. Ensure executable script
   execution (such as PHP, Python, or shell scripts) is disabled in the upload directory.

Cloud Object Storage and Custom Backends
----------------------------------------

For containerized deployments (Docker, Kubernetes) or horizontal auto-scaling clusters
where local disk storage is ephemeral or not shared across instances, configure cloud
object storage such as AWS S3, Google Cloud Storage, or Cloudflare R2 using ``django-storages``.

Install django-storages and boto3:

.. code-block:: bash

   python -m pip install django-storages boto3

Configure S3 via STORAGES OPTIONS
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``STORAGES`` dictionary supports an ``"OPTIONS"`` sub-dictionary passed directly
to the backend class constructor:

.. code-block:: python

   from decouple import config

   STORAGES = {
       "default": {
           "BACKEND": "storages.backends.s3boto3.S3Boto3Storage",
           "OPTIONS": {
               "bucket_name": config("AWS_STORAGE_BUCKET_NAME"),
               "region_name": config("AWS_S3_REGION_NAME", default="us-east-1"),
               "default_acl": "private",
               "querystring_auth": True,
               "location": "media",
           },
       },
       "staticfiles": {
           "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
       },
   }

Custom Storage Aliases
~~~~~~~~~~~~~~~~~~~~~~

You can define additional custom aliases in ``STORAGES`` to segregate sensitive
uploads from public media:

.. code-block:: python

   STORAGES = {
       "default": {
           "BACKEND": "django.core.files.storage.FileSystemStorage",
       },
       "staticfiles": {
           "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
       },
       "private_reports": {
           "BACKEND": "django.core.files.storage.FileSystemStorage",
           "OPTIONS": {
               "location": BASE_DIR / "protected_reports",
               "base_url": None,  # Prevent public HTTP access
           },
       },
   }

Access custom storages directly in models or services:

.. code-block:: python

   from django.core.files.storage import storages
   from django.db import models


   class FinancialReport(models.Model):
       title = models.CharField(max_length=200)
       report_file = models.FileField(storage=storages["private_reports"])

Verification
------------

Confirm that your static and media storage configuration functions correctly:

1. Collect static assets into ``STATIC_ROOT``:

   .. code-block:: bash

      python manage.py collectstatic --noinput

2. Verify that ``staticfiles.json`` exists inside ``STATIC_ROOT``:

   .. code-block:: bash

      ls -la staticfiles/staticfiles.json

3. Inspect the manifest contents to verify hashed paths:

   .. code-block:: bash

      head -n 20 staticfiles/staticfiles.json

4. Check configuration settings with Django's system check:

   .. code-block:: bash

      python manage.py check --deploy

5. Verify rendered templates: inspect page source in your browser to confirm
   that references generated by ``{% static 'css/style.css' %}`` contain the
   12-character MD5 hash.

Troubleshooting
---------------

ValueError: Missing staticfiles manifest entry
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Symptom:**

.. code-block:: text

   ValueError: Missing staticfiles manifest entry for 'css/missing-image.png'

**Cause:**

``ManifestStaticFilesStorage`` raises this error during ``collectstatic`` or page
rendering when a CSS file references a file (e.g. ``url('../images/missing-image.png')``)
that does not exist in any static directory.

**Solution:**

1. Locate the missing file path identified in the error trace and ensure the asset
   exists in your static folder.
2. If working with third-party libraries that reference missing fonts or sample images
   and you cannot immediately resolve them, create a custom storage class that
   ignores missing references:

   .. code-block:: python

      # config/storage.py
      from django.contrib.staticfiles.storage import ManifestStaticFilesStorage


      class LenientManifestStaticFilesStorage(ManifestStaticFilesStorage):
          manifest_strict = False

   Then reference it in ``STORAGES["staticfiles"]["BACKEND"] = "config.storage.LenientManifestStaticFilesStorage"``.

The STATICFILES_DIRS setting should not contain STATIC_ROOT
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Symptom:**

.. code-block:: text

   django.core.management.base.CommandError: The STATICFILES_DIRS setting should not contain the STATIC_ROOT setting.

**Cause:**

``STATICFILES_DIRS`` (where source static files live) points to the same directory
as ``STATIC_ROOT`` (where ``collectstatic`` copies compiled files).

**Solution:**

Separate the source directory from the destination collection directory:

.. code-block:: python

   # Source static files for your project
   STATICFILES_DIRS = [BASE_DIR / "static"]

   # Destination where collectstatic outputs collected assets
   STATIC_ROOT = BASE_DIR / "staticfiles"

Stale Static Assets Served in Production
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Symptom:**

Users continue to see old styles or scripts even after redeploying.

**Solution:**

- Ensure you run ``python manage.py collectstatic --noinput`` during your CI/CD
  or deployment script.
- Confirm templates reference assets using ``{% static 'path/to/file' %}`` rather
  than hardcoded strings like ``/static/path/to/file``. Hardcoded URLs bypass the
  manifest lookup and do not include the MD5 cache-busting hash.

Media Uploads Return 404 in Development
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Symptom:**

Clicking uploaded avatar or document links in the Django admin returns a 404 Not Found
error during local testing.

**Solution:**

Verify that ``static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)`` is
appended to ``urlpatterns`` in ``config/urls.py``, and confirm that ``DEBUG = True``.

Related Topics
--------------

- :doc:`quick_start`
- :doc:`environment_variables`
- :doc:`application_directory`
- :doc:`commands/index`
- :doc:`../../devops/centos`
- :doc:`../../system_analysis_and_design/caching`
