Implementing Multilanguage Support in a Django Application
==========================================================

.. figure:: assets/implementing-multilanguage-support-in-a-django-applica-topic-map.svg
   :alt: Translation-marked source strings are extracted by makemessages into PO catalogs.
         Translators supply msgstr values, then compilemessages creates MO catalogs. Locale
         selection chooses a compiled catalog when Django renders a localized response.
   :align: center
   :width: 100%
   :class: topic-infographic

   Source strings become locale catalogs used at response time.

This guide will help you add multilingual support to your Django project
using Django's translation utilities and GNU gettext tools.

Example Project Archive
-----------------------

- :download:`Download the example project archive <assets/project.zip>`

The archive contains source and translation catalogs, without a database or
bytecode caches. Create an isolated environment, install its requirements, then
generate a local secret and initialize the database:

.. code-block:: bash

   export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(50))')"
   python manage.py migrate
   python manage.py runserver

This is a local learning project with ``DEBUG=True``, not a production deployment.

Install gettext
---------------

First, you need to install ``gettext`` on your machine. This is required
for generating and compiling translation files.

.. code:: bash

   sudo apt-get install gettext

Configure Settings for Multilanguage Support
--------------------------------------------

Open the ``settings.py`` file and configure the following settings to
enable language support.

Configure Locale Paths: Set the ``LOCALE_PATHS`` to specify where Django
will look for translation files.

.. code:: python

   LOCALE_PATHS = [BASE_DIR / 'locale']

Add Supported Languages: Define the languages you want to support in the
``LANGUAGES`` setting.

.. code:: python

   from django.utils.translation import gettext_lazy as _

   LANGUAGES = [
       ('en', _('English')),
       ('bn', _('Bangla')),
   ]

Enable Locale Middleware: Add the ``LocaleMiddleware`` to your
middleware stack. It is essential for handling language detection and
switching.

.. code:: python

   MIDDLEWARE = [
       # Keep the rest of the generated middleware in its existing order.
       'django.middleware.security.SecurityMiddleware',
       'django.contrib.sessions.middleware.SessionMiddleware',
       'django.middleware.locale.LocaleMiddleware',
       'django.middleware.common.CommonMiddleware',
       'django.middleware.csrf.CsrfViewMiddleware',
       'django.contrib.auth.middleware.AuthenticationMiddleware',
       'django.contrib.messages.middleware.MessageMiddleware',
       'django.middleware.clickjacking.XFrameOptionsMiddleware',
   ]

Place ``LocaleMiddleware`` after ``SessionMiddleware`` and before
``CommonMiddleware``. Enable translation with ``USE_I18N``. ``USE_L10N`` was
removed in Django 5.0; localized formatting is enabled by default.

.. code:: python

   USE_I18N = True

Create Locale Directory
-----------------------

Create a ``locale`` directory in the root folder of your project. This
will store translation files.

.. code:: bash

   mkdir locale

Create a Template with Translations
-----------------------------------

In your app, create an HTML template that will use translations.

**home.html:**

.. code-block:: django

   {% load i18n %}

   <h1>{{ title }}</h1>

   <p>{% trans "Welcome to the home page." %}</p>

Create a View with Translations
-------------------------------

Create a view in your app that utilizes the ``gettext`` function for
translations.

**views.py:**

.. code:: python

   from django.shortcuts import render
   from django.utils.translation import gettext as _

   def home(request):
       title = _('Home')
       return render(request, 'home.html', {'title': title})

Define URLs
-----------

Configure the project URLconf using ``i18n_patterns``. This example assumes
the application is named ``core``.

**urls.py:**

.. code:: python

   from django.conf.urls.i18n import i18n_patterns
   from django.contrib import admin
   from django.urls import path
   from core.views import home

   urlpatterns = i18n_patterns(
       path('', home, name='home'),
       path('admin/', admin.site.urls),
   )

Generate and Compile Translation Files
--------------------------------------

To add the actual translation strings for each supported language, use
the makemessages command. This will generate .po files where you can add
translations.

1. Generate translation files:

.. code:: bash

   django-admin makemessages -l en --ignore "venv/*"
   django-admin makemessages -l bn --ignore "venv/*"

After running the above commands, you’ll see .po files in the locale
directory for each language. Open them and provide the translations.

2. Compile translation files: Once you have added translations, compile
   the .po files into .mo files, which Django uses for runtime
   translation.

.. code:: bash

   django-admin compilemessages --ignore=venv

Now, you should be able to see the content in different languages by
switching between them in your URLs (e.g., /en/ or /bn/).

References
----------

- `Django translation and middleware order <https://docs.djangoproject.com/en/5.2/topics/i18n/translation/>`__
- `Django 5.0 removed settings <https://docs.djangoproject.com/en/5.2/releases/5.0/#features-removed-in-5-0>`__
