Model Base
==========

.. code:: python

   from django.db import models

   class AbstractBaseFields(models.Model):
     display_order = models.CharField(
       _("Display Order"),
       max_length=50,
       null=True,
       blank=True
     )
