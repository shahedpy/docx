Grouper
=======

Visual Summary
--------------

.. figure:: assets/grouper-topic-map.svg
   :alt: Group Attendees in a Django Template showing Attendees, regroup, group.grouper, group.list, Profile cards
   :align: center
   :width: 100%
   :class: topic-infographic

   The template groups presentation data without changing the underlying QuerySet records.

.. code:: html

   <div class="card">
       <div class="card-body">
           <b>Attendees</b>
           {% regroup object.event_attendee.all by attendee_type as attendee_groups %}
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
