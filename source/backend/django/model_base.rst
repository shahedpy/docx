Model Base
==========

Visual Summary
--------------

.. figure:: assets/model-base-topic-map.svg
   :alt: Reusable Django Model Fields showing AbstractBaseFields, Meta.abstract, Concrete model A, Concrete model B, Database
   :align: center
   :width: 100%
   :class: topic-infographic

   Abstract model inheritance removes duplicated field declarations across related models.

.. code:: python

   from django.db import models

   class AbstractBaseFields(models.Model):
     display_order = models.CharField(
       _("Display Order"),
       max_length=50,
       null=True,
       blank=True
     )
