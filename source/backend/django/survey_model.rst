Survey Model
============

Visual Summary
--------------

.. figure:: assets/survey-model-topic-map.svg
   :alt: Topic map of the key areas covered by Survey Model
   :align: center
   :width: 100%

   Key concepts and workflows covered in Survey Model.

.. code:: python

   from django.db import models


   class Survey(models.Model):

   class Question(models.Model):
     survey=

   class Choice(models.Model):
     question=

   class Response(models.Model):
