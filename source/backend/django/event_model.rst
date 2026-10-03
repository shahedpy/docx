Event Model
===========

.. figure:: assets/event-model-topic-map.svg
   :alt: One event can be linked to many attendees; an attendee may have no event because the
         example permits null. Deleting an event cascades linked attendees. Optional event and
         attendee context uses SET_NULL, preserving the referencing row if context is removed.
   :align: center
   :width: 100%
   :class: topic-infographic

   Foreign keys connect attendees to events and optional domain context.

This is a project-specific schema excerpt. It depends on ``AbstractBaseFields``
(:doc:`model_base`), the related domain models, ``EventManager``,
``media_upload_path``, and ``PhoneNumberField`` from ``django-phonenumber-field``.
Import or implement these in the target project before using the example. The
legacy ``modifiers`` relation is retained for compatibility; migrate existing
data before removing it. Validate that an event's end time follows its start.

.. code-block:: python

   import uuid

   from django.db import models
   from django.utils.translation import gettext_lazy as _
   from phonenumber_field.modelfields import PhoneNumberField


   class EventStatus(AbstractBaseFields):
     status_code = models.PositiveIntegerField()
     status = models.CharField(
       max_length=100,
       null=True, blank=True
     )
     
   class Event(AbstractBaseFields):
     title = models.CharField(
       _("Title"), max_length=255,
       null=True, blank=True
     )
     description = models.TextField(
       blank=True, null=True
     )
     start_date = models.DateTimeField(
       _("Start"), null=True, blank=True
     )
     end_date = models.DateTimeField(
       _("End"), null=True, blank=True
     )
     event_type = models.ForeignKey(
       EventType, on_delete=models.SET_NULL,
       blank=True, null=True
     )
     online_link = models.TextField(
       blank=True, null=True
     )
     venue = models.ForeignKey(
       Venue, on_delete=models.SET_NULL, null=True
     )
     color = models.CharField(
       _("Color"), max_length=100, blank=True, null=True
     )
     reference = models.ForeignKey(
       EventReference, on_delete=models.SET_NULL,
       blank=True, null=True
     )
     signature = models.FileField(
       _("Signature"), upload_to="signature/%Y/%m/%d/",
       null=True, blank=True
     )
     file = models.FileField(
       _('File'), blank=True, null=True,
       upload_to=media_upload_path
     )
     owner = models.ForeignKey(
       SmartCitizen, on_delete=models.SET_NULL,
       blank=True, null=True, related_name="schedules"
     )
     status = models.ForeignKey(
       EventStatus, on_delete=models.SET_NULL,
       blank=True, null=True, related_name="event_status"
     )
     
     # Deprecated
     modifiers = models.ManyToManyField(
       SmartCitizen, blank=True,
       related_name="modifiers"
     )
     objects = EventManager()

   class AttendeeStatus(AbstractBaseFields):
     status_code = models.PositiveIntegerField()
     status = models.CharField(
           max_length=100,
           null=True, blank=True
       )

   class Attendee(AbstractBaseFields):
     id = models.UUIDField(
       primary_key=True,
       default=uuid.uuid4,
       editable=False
     )
     event = models.ForeignKey(
       Event, on_delete=models.CASCADE,
       null=True, blank=True,
       related_name="event_attendee"
     )
     name = models.CharField(
       _("Name"), max_length=255,
       null=True, blank=True
     )
     email = models.EmailField(
       _("Email"), max_length=255,
       null=True, blank=True
     )
     phone = PhoneNumberField(
       _('Phone Number'),
       blank=True, null=True
     )
     citizen = models.ForeignKey(
       SmartCitizen, on_delete=models.SET_NULL,
       blank=True, null=True, related_name="attendee"
     )
     attendee_type = models.ForeignKey(
       AttendeeType, on_delete=models.SET_NULL,
       blank=True, null=True
     )
     attendee_status = models.ForeignKey(
       AttendeeStatus, on_delete=models.SET_NULL,
       blank=True, null=True
     )
