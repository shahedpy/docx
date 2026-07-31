Model Base
==========

Visual Summary
--------------

.. figure:: assets/model-base-topic-map.svg
   :alt: Topic map of the key areas covered by Model Base
   :align: center
   :width: 100%

   Key concepts and workflows covered in Model Base.

.. code:: python

   from django.db import models

   class AbstractBaseFields(models.Model):
     display_order = models.CharField(
       _("Display Order"),
       max_length=50,
       null=True,
       blank=True
     )
