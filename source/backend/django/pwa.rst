PWA (Progressive Web Apps)
==========================

.. figure:: assets/pwa-progressive-web-apps-topic-map.svg
   :alt: django-pwa is installed and enabled in INSTALLED_APPS. Settings define app name, icons,
         scope, start URL, and display. Template metadata links the browser to PWA resources.
         Installation and offline behavior depend on valid browser criteria and service-worker
         configuration, not metadata alone.
   :align: center
   :width: 100%
   :class: topic-infographic

   Django serves app metadata; the browser uses it to describe an installation.

Use HTTPS (localhost is a development exception). Check the package's
compatibility with the project's Django version and pin a tested release in
its requirements file.

Setup
-----

.. code-block:: bash

   python -m pip install django-pwa

Add ``"pwa"`` to the existing ``INSTALLED_APPS``. In the project's URLconf:

.. code-block:: python

   from django.urls import include, path

   urlpatterns = [
       path("", include("pwa.urls")),
       # Existing application routes follow.
   ]

Configure ``settings.py`` with actual image files served at these URLs:

.. code-block:: python

   PWA_APP_NAME = "My App"
   PWA_APP_DESCRIPTION = "Application description"
   PWA_APP_THEME_COLOR = "#000000"
   PWA_APP_BACKGROUND_COLOR = "#ffffff"
   PWA_APP_DISPLAY = "standalone"
   PWA_APP_SCOPE = "/"
   PWA_APP_START_URL = "/"
   PWA_APP_ORIENTATION = "any"
   PWA_APP_STATUS_BAR_COLOR = "default"
   PWA_APP_ICONS = [
       {"src": "/static/images/icon-192.png", "sizes": "192x192", "type": "image/png"},
       {"src": "/static/images/icon-512.png", "sizes": "512x512", "type": "image/png"},
   ]
   PWA_APP_ICONS_APPLE = [
       {"src": "/static/images/icon-180.png", "sizes": "180x180"},
   ]
   PWA_APP_DIR = "ltr"
   PWA_APP_LANG = "en-US"

Optional ``PWA_APP_SPLASH_SCREEN`` entries must reference real images and
appropriate device media queries. Do not use empty image URLs.

Load the template library in the base template:

.. code-block:: django

   {% load pwa %}
   <head>
       {% progressive_web_app_meta %}
   </head>

Verification
------------

Check ``/manifest.json``, ``/serviceworker.js``, ``/offline``, and icon URLs.
Inspect the manifest and worker registration in browser developer tools. Test
installation, offline behavior, and an update in each target browser. Metadata
alone does not make application data available offline. Review worker caches
so private responses are not retained or shared unintentionally.

Reference: `django-pwa configuration <https://github.com/silviolleite/django-pwa>`__.
