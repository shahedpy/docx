PWA (Progressive Web Apps)
==========================

Install django-pwa package

::

   pip install django-pwa==1.1.0

settings.py

.. code:: py

   INSTALLED_APPS = [
   ...
   'pwa',

   ]

.. figure:: assets/pwa-progressive-web-apps-topic-map.svg
   :alt: django-pwa is installed and enabled in INSTALLED_APPS. Settings define app name, icons,
         scope, start URL, and display. Template metadata links the browser to PWA resources.
         Installation and offline behavior depend on valid browser criteria and service-worker
         configuration, not metadata alone.
   :align: center
   :width: 100%
   :class: topic-infographic

   Django serves app metadata; the browser uses it to describe an installation.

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
