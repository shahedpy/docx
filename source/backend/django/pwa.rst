PWA (Progressive Web Apps)
==========================

Visual Summary
--------------

.. figure:: assets/pwa-progressive-web-apps-topic-map.svg
   :alt: Add PWA Metadata to Django showing Install django-pwa, INSTALLED_APPS, PWA settings, Template tag, Browser
   :align: center
   :width: 100%
   :class: topic-infographic

   Icons, scope, start URL, and display mode define how the installed application appears and
   launches.

Install django-pwa package

::

   pip install django-pwa==1.1.0

settings.py

.. code:: py

   INSTALLED_APPS = [
   ...
   'pwa',

   ]

Settings

::

   PWA_APP_NAME = 'My Rajshahi'
   PWA_APP_DESCRIPTION = "Apps for Rajshahi City Corporation"
   PWA_APP_THEME_COLOR = '#000000'
   PWA_APP_BACKGROUND_COLOR = '#ffffff'
   PWA_APP_DISPLAY = 'standalone'
   PWA_APP_SCOPE = '/'
   PWA_APP_ORIENTATION = 'any'
   PWA_APP_START_URL = '/'
   PWA_APP_STATUS_BAR_COLOR = 'default'
   PWA_APP_ICONS = [
       {
           'src': '',
           'sizes': '160x160'
       }
   ]
   PWA_APP_ICONS_APPLE = [
       {
           'src': '',
           'sizes': '160x160'
       }
   ]
   PWA_APP_SPLASH_SCREEN = [
       {
           'src': '',
           'media': '(device-width: 640px) and (device-height: 568px) and (-webkit-device-pixel-ratio: 2)' # noqa
       }
   ]
   PWA_APP_DIR = 'ltr'
   PWA_APP_LANG = 'en-US'

base_template.html

::

   {% progressive_web_app_meta %}
