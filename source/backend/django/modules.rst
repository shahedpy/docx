.. _popular-django-modules:

Django Package Directory
========================

This is a reference inventory, not an installation checklist. Check each
package's maintenance, license, security history, and compatibility with the
project before adopting it. Names alone do not establish current suitability.

.. figure:: assets/popular-django-modules-topic-map.svg
   :alt: A Django application cutaway separates the API and authentication edge, admin/content
         interface, data/search integrations, and background operations. Package examples are
         grouped by responsibility without implying every application needs all of them.
   :align: center
   :width: 100%
   :class: topic-infographic

   Attach optional packages to the responsibility they implement.

- Django
- Django REST framework
- Django Tenants
- Django Import Export
- Django CKEditor
- Cookiecutter Django
- Django Debug Toolbar
- Django Allauth
- Django ImageKit
- Django Baton
- Django Rest Framework JWT
- Django Rest Framework SimpleJWT
- Django Rest Framework Social OAuth2
- Django Rest Framework Docs
- Django Rest Framework Filters
- Django Rest Framework GIS
- Django Rest Framework XML
- Django Rest Framework YAML
- Django Rest Framework CSV
- Django Rest Framework JSON API
- Django Rest Framework Bulk
- Django Rest Framework Recursion
- Django Rest Framework Nested Routers
- Django Rest Framework Extensions
- :doc:`Django Rest Framework Spectacular <rest_framework/drf_spectacular>`
- Wagtail
- Mezzanine
- Oscar
- Saleor
- Django CMS
- Django Channels
- Django Crispy Forms
- Django Storages
- Django Haystack
- Celery
- Django Extensions
- Django Filter
- Django Compressor
- Django Guardian
- Django Rest Auth
- Django Simple History
- Django VersatileImageField
- Django MPTT
- Django Polymorphic
- Django Redis
- Django Taggit
- Django WYSIWYG
- Django Widget Tweaks
- Django CORS Headers
- Django Environ
- :doc:`Python Decouple <environment_variables>`
- Django Two-Factor Authentication

Built-in DRF Features
---------------------

Token authentication (``rest_framework.authtoken``), pagination, throttling,
and versioning are DRF features rather than four separate third-party modules.
Django Simple History is a separate history package, not a built-in DRF module.
The JWT/JSON Web Token entries referred to the same older integration; compare
its maintenance with SimpleJWT before using either.

- `Django REST framework documentation <https://www.django-rest-framework.org/>`__
- :doc:`rest_framework/index`
- :doc:`rest_framework/drf_spectacular`

