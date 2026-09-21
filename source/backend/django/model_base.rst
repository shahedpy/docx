Reusable Django Model Fields
============================

.. figure:: assets/model-base-topic-map.svg
   :alt: Reusable Django Model Fields showing AbstractBaseFields, Meta.abstract, Concrete model A, Concrete model B, Database
   :align: center
   :width: 100%
   :class: topic-infographic

   Abstract model inheritance removes duplicated field declarations across related models.


Put shared fields in an abstract model. Django copies those fields into each
concrete subclass without creating a separate table for the abstract base.

.. code-block:: python

   from django.db import models
   from django.utils.translation import gettext_lazy as _


   class AbstractBaseFields(models.Model):
       display_order = models.CharField(
           _("Display Order"), max_length=50, null=True, blank=True
       )
       created = models.DateTimeField(auto_now_add=True)

       class Meta:
           abstract = True


   class Category(AbstractBaseFields):
       name = models.CharField(max_length=100)

``auto_now_add`` records creation time. The retained ``display_order`` field
stores text; use a numeric field if numeric sorting is required, with a data
migration for existing records. Do not convert an existing concrete base into
an abstract one without reviewing the generated schema and data migrations.

.. _django-model-naming:

Model and Application Naming
----------------------------

.. figure:: standard/assets/following-standard-topic-map.svg
   :alt: Singular Domain Naming in Django showing Application, Model, Database rows, Consistency
   :align: center
   :width: 100%
   :class: topic-infographic

   Consistent singular names reduce ambiguity between a type, an instance, and a collection.


Use singular model class names such as ``Category`` because each instance
represents one record. Prefer consistent application names; singular app names
are a project convention, not a Django requirement. Existing plural app names
are valid and need not be renamed.

Verification
------------

Run ``python manage.py makemigrations --dry-run`` to inspect planned changes,
then create and review the migration before applying it. An abstract base
should not produce a separate model table.

- `Django abstract base classes <https://docs.djangoproject.com/en/5.2/topics/db/models/#abstract-base-classes>`__
