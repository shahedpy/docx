Survey Model
============

Visual Summary
--------------

.. figure:: assets/survey-model-topic-map.svg
   :alt: Survey Response Data Model showing Survey, Question, Choice, Response, Relationships
   :align: center
   :width: 100%
   :class: topic-infographic

   Keep response records linked to the question and selected or entered answer for later
   analysis.

.. code:: python

   from django.db import models


   class Survey(models.Model):

   class Question(models.Model):
     survey=

   class Choice(models.Model):
     question=

   class Response(models.Model):
