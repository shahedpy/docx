Django Survey Models
====================

.. figure:: assets/survey-model-topic-map.svg
   :alt: Survey has many Questions, and each Question has many Choices. Response stores foreign keys
         to both Question and Choice. Validate that the choice belongs to that question. Question
         deletion cascades responses; PROTECT prevents deleting a selected choice while responses
         reference it.
   :align: center
   :width: 100%
   :class: topic-infographic

   Keep every selected choice linked to its own question.

A minimal single-choice survey links questions to a survey, choices to a
question, and responses to a selected choice. This example replaces an
unfinished schema sketch; adapt identity and uniqueness rules to the product.

.. code-block:: python

   from django.core.exceptions import ValidationError
   from django.db import models


   class Survey(models.Model):
       title = models.CharField(max_length=200)


   class Question(models.Model):
       survey = models.ForeignKey(Survey, on_delete=models.CASCADE, related_name="questions")
       text = models.CharField(max_length=500)


   class Choice(models.Model):
       question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="choices")
       text = models.CharField(max_length=200)


   class Response(models.Model):
       question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="responses")
       choice = models.ForeignKey(Choice, on_delete=models.PROTECT)
       created_at = models.DateTimeField(auto_now_add=True)

       def clean(self):
           super().clean()
           if self.choice_id and self.question_id and self.choice.question_id != self.question_id:
               raise ValidationError({"choice": "Choose an answer for this question."})

``save()`` does not call ``full_clean()`` automatically. Validate through a
``ModelForm`` or call ``full_clean()`` before saving through other paths; bulk
writes bypass this check. For multiple questions, group responses with a
submission model. Add respondent identity and a uniqueness constraint only if
one response per respondent and question is required.

Verification
------------

Run Django's model checks and review migrations. Test a valid choice and reject
a choice belonging to another question. Confirm the intended deletion policy:
``PROTECT`` retains a selected choice while responses reference it.
