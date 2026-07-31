Implementing Multilanguage Support in a Django Application
==========================================================

Visual Summary
--------------

.. figure:: assets/implementing-multilanguage-support-in-a-django-applica-topic-map.svg
   :alt: Django Translation Pipeline showing Mark text, makemessages, Translate, compilemessages, Localized response
   :align: center
   :width: 100%
   :class: topic-infographic

   Locale middleware and language selection determine which compiled catalog Django uses.

This guide will help you add multilingual support to your Django project
using the built-in gettext module.

Example Project Archive
-----------------------

- :download:`Download the example project archive <assets/project.zip>`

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
will look for translation files. import os

.. code:: python

   LOCALE_PATHS = [
       os.path.join(BASE_DIR, 'locale'),
   ]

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
       # Other middleware
       'django.middleware.locale.LocaleMiddleware',
       # Remaining middleware
   ]

Set Language Options: Ensure that the ``USE_I18N`` and ``USE_L10N``
options are set to ``True``.

.. code:: python

   USE_I18N = True
   USE_L10N = True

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

.. code:: html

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

Configure the URLs of your project to support multilingual patterns
using i18n_patterns.

**urls.py:**

.. code:: python

   from django.conf.urls.i18n import i18n_patterns
   from django.contrib import admin
   from django.urls import path
   from <AppName>.views import home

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
