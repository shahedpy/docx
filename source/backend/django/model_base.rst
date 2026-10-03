Reusable Django Model Fields
============================

.. figure:: assets/model-base-topic-map.svg
   :alt: AbstractBaseFields declares display_order and created with Meta.abstract=True. Concrete
         subclasses inherit those fields and add their own. Migrations create tables for concrete
         models only, with the inherited columns physically present in each table.
   :align: center
   :width: 100%
   :class: topic-infographic

   Abstract fields are copied into concrete tables; the base has no table.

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
   :alt: A project application contains a singular Category model class. Category.objects.all yields
         a collection of category instances mapped to database rows. Singular application names are
         a project convention, while plural app names are valid in Django.
   :align: center
   :width: 100%
   :class: topic-infographic

   A model class names one entity; a QuerySet represents a collection.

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
