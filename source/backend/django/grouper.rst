Group Attendees in Django Templates
===================================

.. figure:: assets/grouper-topic-map.svg
   :alt: Group Attendees in a Django Template showing Attendees, regroup, group.grouper, group.list, Profile cards
   :align: center
   :width: 100%
   :class: topic-infographic

   The template groups presentation data without changing the underlying QuerySet records.

``regroup`` groups adjacent values; it does not sort them. Supply an ordered
queryset from the view so attendees of the same type form one group:

.. code-block:: python

   context["attendees"] = object.event_attendee.select_related(
       "attendee_type", "citizen"
   ).order_by("attendee_type_id", "pk")

Here ``object`` is the event loaded by the view. The template assumes the
project's Bootstrap styles and profile fields are available.

.. code-block:: django

   {% load static %}

   <div class="card">
       <div class="card-body">
           <b>Attendees</b>
           {% regroup attendees by attendee_type as attendee_groups %}
           {% for group in attendee_groups %}
           <p><b>{{ group.grouper }}</b></p>
           <div class="row">
               {% for attendee in group.list %}
               <div class="col-md-4">
                   <div class="profile-card">
                       {% if attendee.citizen %}
                           <div class="profile-photo">
                               <img class="profile-img-sm" src="{% if attendee.citizen.photo %}{{ attendee.citizen.photo.url }}{% else %}{% static 'images/admin.png' %}{% endif %}">
                           </div>
                           <div class="profile-details">
                               <p style="font-weight: bold; margin: 0; color: #000;">{{ attendee.citizen.name_en }}</p>
                               <p style="margin: 0;">{{ attendee.citizen.email }}</p>
                           </div>
                       {% else %}
                           <div class="profile-photo">
                               <img class="profile-img-sm" src="{% static 'images/admin.png' %}">
                           </div>
                           <div class="profile-details">
                               <p style="font-weight: bold; margin: 0; color: #000;">{{ attendee.name }}</p>
                               <p style="margin: 0;">{{ attendee.email }}</p>
                           </div>
                       {% endif %}
                   </div>
               </div>
               {% endfor %}
           </div>
           {% if not forloop.last %}
               <hr>
           {% endif %}
           {% endfor %}
       </div>
   </div>
