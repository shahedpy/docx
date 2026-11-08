.. _django-inline-editing-detail-pages:

Inline Editing on Detail Pages
==============================

.. figure:: assets/inline-editing-topic-map.svg
   :alt: A citizen detail view provides pencil triggers for authorized users. Clicking a pencil switches static text into an input with explicit Save and Cancel controls. A PATCH request submits partial fields and expected revision to the API. The backend verifies permissions, checks concurrency, and restricts database updates using update_fields before returning refreshed data without a page reload.
   :align: center
   :width: 100%
   :class: topic-infographic

   Inline editing coordinates field-level UI interaction, partial REST APIs, and scoped backend persistence.

Overview
--------

Detail pages in administrative dashboards, citizen registries, and CRM portals
frequently present rich record summaries. When operators need to correct a
typo in a citizen's English name, update a phone number, or select a new status,
navigating to a separate, full-page edit form disrupts reading context, causes
unnecessary page reloads, and increases cognitive friction.

**Inline editing** allows authorized operators to edit individual fields
directly within the detail view. However, inline editing is not merely a client-side
cosmetic enhancement; it represents a strict full-stack contract:

1. **Focused Interaction:** Each editable field features an explicit pencil button
   trigger, switches to the appropriate input widget, and provides distinct **Save**
   and **Cancel** buttons.
2. **Contextual Validation:** Field-level validation errors render directly
   underneath the active input rather than inside disconnected toast banners or
   alerts.
3. **Live Metadata Refresh:** Successful updates refresh the displayed field and
   update timestamps dynamically without reloading the entire page.
4. **Scoped Database Persistence:** Exposing a REST API endpoint alone does not
   prevent accidental data corruption. The backend must explicitly restrict the
   SQL ``UPDATE`` statement to only the submitted fields using Django's
   ``update_fields`` parameter.
5. **Concurrency Protection:** Optimistic locking prevents race conditions and
   silent overwrites when two operators modify the same record concurrently.
6. **Full Form Fallback:** Operators entering extensive revisions or onboarding
   new records retain direct access to the comprehensive full-page edit form.

Prerequisites
-------------

- Django 5.2 or later with Python 3.12+.
- Django REST Framework (DRF) 3.15+ for serializer validation and JSON API endpoints.
- A base model with audit timestamps and an integer ``version`` field (see
  :doc:`model_base`).
- Django standard permissions configured for the target model (e.g.,
  ``citizens.change_citizen``).

Interaction Design and Client State Lifecycle
---------------------------------------------

Effective inline editing balances speed with safety. Automated "save on blur"
(saving as soon as an input loses focus) frequently leads to unintended
submissions when users accidentally click outside or switch tabs. An explicit
action flow provides predictable boundaries:

.. list-table::
   :widths: 15 25 35 25
   :header-rows: 1

   * - Lifecycle State
     - Visual Appearance
     - Operator Actions
     - System Behavior
   * - **1. Display (Read-Only)**
     - Formatted text value accompanied by a small pencil button.
     - Click pencil button (or press Enter when focused on the pencil).
     - Verifies user edit permission; replaces text with appropriate input widget.
   * - **2. Active Editing**
     - Input control (text, date picker, or select dropdown) with **Save** and **Cancel** buttons.
     - Enter new value; click **Save** (or press Enter); click **Cancel** (or press Escape).
     - Focuses input; tracks original value in memory; disables background hotkeys.
   * - **3. In-Flight Submission**
     - Disabled input and loading spinner on the **Save** button.
     - User interactions blocked on the active field.
     - Dispatches HTTP ``PATCH`` with field value and ``expected_version``.
   * - **4. Validation Error**
     - Red input border with error text placed directly below the field.
     - Correct the input and click **Save** again, or click **Cancel**.
     - Keeps operator input intact; focuses invalid input; renders HTTP 422 messages.
   * - **5. Live Success**
     - Display state restored with updated value and a brief green flash indicator.
     - Operator continues reviewing the detail page uninterrupted.
     - Updates stored baseline value; refreshes "Updated: Just now" metadata without page reload.

Permission Boundaries: UI Visibility vs. API Authorization
----------------------------------------------------------

Security must be enforced at both interface and API layers:

1. **Interface Layer:** In server-rendered templates or client applications,
   render pencil buttons only for users holding the appropriate change permission
   (e.g., ``request.user.has_perm('citizens.change_citizen', citizen)``). Users
   with read-only access observe clean static text with no editing affordances.
2. **API Layer:** UI gating is purely cosmetic. The REST endpoint must enforce
   authentication (``IsAuthenticated``) and model- or object-level authorization
   (``DjangoModelPermissions`` or custom ``has_object_permission``). A forged
   ``PATCH`` request from an unauthorized client must immediately return
   ``403 Forbidden``.

REST API Contract (HTTP PATCH)
------------------------------

Inline updates must use HTTP ``PATCH`` rather than ``PUT``. While ``PUT``
implies complete resource replacement, ``PATCH`` applies partial modifications.

Request Format
~~~~~~~~~~~~~~

Updating a citizen's English name dispatches a JSON payload containing only the
modified field and the client's current version token:

.. code-block:: http

   PATCH /api/citizens/c8b2f15a-4e2b-47e2-8b65-e97dc2bf29a1/ HTTP/1.1
   Host: example.com
   Content-Type: application/json
   Accept: application/json

   {
     "name_en": "Shahed Mohammad Hridoy",
     "expected_version": 3
   }

Response Formats
~~~~~~~~~~~~~~~~

**Success (200 OK):** Returns the refreshed representation, the new version number,
and the server-calculated timestamp:

.. code-block:: json

   {
     "id": "c8b2f15a-4e2b-47e2-8b65-e97dc2bf29a1",
     "name_en": "Shahed Mohammad Hridoy",
     "version": 4,
     "updated_at": "2026-11-08T12:24:00Z"
   }

**Field Validation Error (422 Unprocessable Content / 400 Bad Request):**
Returns structured field error messages for direct inline placement:

.. code-block:: json

   {
     "errors": {
       "name_en": ["English name may only contain Latin letters, hyphens, and spaces."]
     }
   }

**Version Conflict (409 Conflict):** Triggered when another operator updated the
record concurrently:

.. code-block:: json

   {
     "detail": "Record was modified by another operator. Reload latest data before editing.",
     "current_version": 4
   }

Backend Implementation: Restricting Database Updates
----------------------------------------------------

The Danger of Naive ORM Updates
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A common security and integrity pitfall in web APIs occurs when developers
blindly call ``serializer.save()`` or ``instance.save()`` without scoping.

Consider this scenario:

1. Operator A loads Citizen #100 (status: ``Active``, address: ``Dhaka``).
2. A background cron job updates Citizen #100's status to ``Suspended``.
3. Operator A clicks the pencil on English Name and saves ``"New Name"``.
4. If the backend loads Citizen #100 into memory, mutates ``name_en``, and executes
   a naive ``citizen.save()``, Django issues an SQL query updating **all columns**:

   .. code-block:: sql

      -- DANGEROUS: Stale in-memory status overwrites the background update!
      UPDATE citizens_citizen
      SET name_en = 'New Name',
          status = 'Active',
          address = 'Dhaka'
      WHERE id = 'c8b2f15a-4e2b-47e2-8b65-e97dc2bf29a1';

The background status change is silently wiped out.

Enforcing Scoped Updates with ``update_fields``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To guarantee that the backend modifies **only the submitted changes**, explicitly
restrict the fields written to the database using Django's ``update_fields``:

.. code-block:: python

   # backend/citizens/services.py
   from django.db import transaction
   from django.utils import timezone
   from rest_framework.exceptions import ValidationError


   class VersionConflict(Exception):
     """Raised when an optimistic concurrency check fails."""

     pass


   def update_citizen_field(
       *, citizen, validated_data, expected_version, modifier
   ):
     """Updates strictly the validated fields using optimistic concurrency."""
     allowed_fields = set(validated_data.keys())

     # Always include audit timestamp and version increment in the update scope
     update_scope = list(allowed_fields | {"updated_at", "version"})

     # Apply modifications to model instance
     for field, value in validated_data.items():
       setattr(citizen, field, value)

     citizen.updated_at = timezone.now()

     # Execute atomic compare-and-swap
     rows_updated = type(citizen).objects.filter(
         id=citizen.id,
         version=expected_version,
     ).update(
         **{field: getattr(citizen, field) for field in allowed_fields},
         version=expected_version + 1,
         updated_at=citizen.updated_at,
     )

     if rows_updated == 0:
       raise VersionConflict(
           "The record was modified by another user. Please reload."
       )

     citizen.version = expected_version + 1
     return citizen

This generates safe, focused SQL:

.. code-block:: sql

   -- SAFE: Modifies strictly the targeted field and revision tracking
   UPDATE citizens_citizen
   SET name_en = 'Shahed Mohammad Hridoy',
       version = version + 1,
       updated_at = '2026-11-08 12:24:00'
   WHERE id = 'c8b2f15a-4e2b-47e2-8b65-e97dc2bf29a1'
     AND version = 3;

Progressive Field Rollout Strategy
----------------------------------

When retrofitting an existing detail view with inline editing capabilities,
roll out field types incrementally according to architectural complexity:

1. **Phase 1: Simple Scalars (Identity):**
   - Text fields: English Name (``name_en``), Bengali Name (``name_bn``).
   - Date pickers: Date of Birth (``dob``).
   - Select dropdowns: Gender (``gender``), Blood Group (``blood_group``).
   - Validation is self-contained and operates purely on single-table attributes.
2. **Phase 2: Structured Groups (Addresses):**
   - District, Thana, Post Office, Village/Street.
   - Requires dependent dropdown reloading (e.g., selecting a District filters Thana choices).
3. **Phase 3: Media and File Uploads (Images):**
   - Citizen profile photograph and biometric signature images.
   - Asynchronous multipart upload, client-side thumbnail preview, and orphaned asset cleanup.

Complete Reference Implementation
---------------------------------

1. Model Definition
~~~~~~~~~~~~~~~~~~~

Inherit from the reusable base model defined in :doc:`model_base`:

.. code-block:: python

   # backend/citizens/models.py
   import uuid
   from django.db import models
   from django.utils.translation import gettext_lazy as _
   from common.models import AbstractBaseFields


   class SmartCitizen(AbstractBaseFields):
     nid = models.CharField(
         _("National ID"), max_length=17, unique=True, db_index=True
     )
     name_en = models.CharField(_("Full Name (EN)"), max_length=150)
     name_bn = models.CharField(
         _("Full Name (BN)"), max_length=150, blank=True
     )
     dob = models.DateField(_("Date of Birth"), null=True, blank=True)
     gender = models.CharField(
         _("Gender"),
         max_length=10,
         choices=[("M", "Male"), ("F", "Female"), ("O", "Other")],
         default="M",
     )
     photo = models.ImageField(upload_to="citizens/photos/", blank=True)

     class Meta:
       verbose_name = _("Citizen")
       verbose_name_plural = _("Citizens")

2. DRF Serializer and ViewSet
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # backend/citizens/api/serializers.py
   import re
   from rest_framework import serializers
   from citizens.models import SmartCitizen


   class CitizenPartialUpdateSerializer(serializers.ModelSerializer):
     expected_version = serializers.IntegerField(write_only=True)

     class Meta:
       model = SmartCitizen
       fields = [
           "id",
           "name_en",
           "name_bn",
           "dob",
           "gender",
           "version",
           "updated_at",
           "expected_version",
       ]
       read_only_fields = ["id", "version", "updated_at"]

     def validate_name_en(self, value):
       if not re.match(r"^[a-zA-Z\s\.\-]+$", value):
         raise serializers.ValidationError(
             "English name may only contain Latin letters, hyphens, and spaces."
         )
       return value.strip()

.. code-block:: python

   # backend/citizens/api/views.py
   from rest_framework import permissions, status, viewsets
   from rest_framework.response import Response
   from citizens.models import SmartCitizen
   from citizens.services import (
       VersionConflict,
       update_citizen_field,
   )
   from .serializers import CitizenPartialUpdateSerializer


   class CitizenViewSet(viewsets.ModelViewSet):
     queryset = SmartCitizen.objects.filter(is_deleted=False)
     serializer_class = CitizenPartialUpdateSerializer
     permission_classes = [permissions.IsAuthenticated]

     def partial_update(self, request, *args, **kwargs):
       instance = self.get_object()
       self.check_object_permissions(request, instance)

       serializer = self.get_serializer(
           instance, data=request.data, partial=True
       )
       serializer.is_valid(raise_exception=True)

       expected_version = serializer.validated_data.pop("expected_version")

       try:
         updated_instance = update_citizen_field(
             citizen=instance,
             validated_data=serializer.validated_data,
             expected_version=expected_version,
             modifier=request.user,
         )
       except VersionConflict as err:
         return Response(
             {
                 "detail": str(err),
                 "current_version": instance.version,
             },
             status=status.HTTP_409_CONFLICT,
         )

       response_serializer = self.get_serializer(updated_instance)
       return Response(response_serializer.data, status=status.HTTP_200_OK)

3. Frontend Detail Page Template with Accessible Inline Editing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: django

   <!-- templates/citizens/citizen_detail.html -->
   {% load static %}
   <div class="citizen-detail-card" data-citizen-id="{{ citizen.id }}" data-version="{{ citizen.version }}">
     <div class="card-header d-flex justify-content-between align-items-center">
       <h3>Citizen Profile: {{ citizen.nid }}</h3>
       <div>
         <span id="last-updated-text" class="text-muted small">Updated: {{ citizen.updated_at|date:"M d, Y H:i" }}</span>
         <a href="{% url 'citizen-full-edit' citizen.id %}" class="btn btn-outline-secondary btn-sm ms-2">Full Edit Form</a>
       </div>
     </div>

     <div class="card-body">
       <!-- Editable Field: English Name -->
       <div class="field-row mb-3" data-field-name="name_en" data-field-type="text">
         <label class="field-label text-muted d-block small">Full Name (English)</label>
         <div class="display-mode d-flex align-items-center">
           <span class="field-value fw-bold">{{ citizen.name_en }}</span>
           {% if perms.citizens.change_citizen %}
           <button type="button" class="btn btn-link btn-sm edit-trigger p-0 ms-2 text-primary" title="Edit English Name" aria-label="Edit English Name">
             <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 20h9M16.5 3.5a2.12 2.12 0 013 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>
           </button>
           {% endif %}
         </div>

         <!-- Active Input Container (hidden by default) -->
         <div class="edit-mode d-none mt-1">
           <div class="input-group input-group-sm" style="max-width: 400px;">
             <input type="text" class="form-control field-input" value="{{ citizen.name_en }}" required>
             <button type="button" class="btn btn-primary save-btn">Save</button>
             <button type="button" class="btn btn-outline-secondary cancel-btn">Cancel</button>
           </div>
           <div class="field-error text-danger small mt-1 d-none"></div>
         </div>
       </div>

       <!-- Editable Field: Gender Dropdown -->
       <div class="field-row mb-3" data-field-name="gender" data-field-type="select">
         <label class="field-label text-muted d-block small">Gender</label>
         <div class="display-mode d-flex align-items-center">
           <span class="field-value fw-bold">{{ citizen.get_gender_display }}</span>
           {% if perms.citizens.change_citizen %}
           <button type="button" class="btn btn-link btn-sm edit-trigger p-0 ms-2 text-primary" title="Edit Gender" aria-label="Edit Gender">
             <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 20h9M16.5 3.5a2.12 2.12 0 013 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>
           </button>
           {% endif %}
         </div>

         <div class="edit-mode d-none mt-1">
           <div class="input-group input-group-sm" style="max-width: 300px;">
             <select class="form-select field-input">
               <option value="M" {% if citizen.gender == 'M' %}selected{% endif %}>Male</option>
               <option value="F" {% if citizen.gender == 'F' %}selected{% endif %}>Female</option>
               <option value="O" {% if citizen.gender == 'O' %}selected{% endif %}>Other</option>
             </select>
             <button type="button" class="btn btn-primary save-btn">Save</button>
             <button type="button" class="btn btn-outline-secondary cancel-btn">Cancel</button>
           </div>
           <div class="field-error text-danger small mt-1 d-none"></div>
         </div>
       </div>
     </div>
   </div>

4. Client-Side JavaScript Controller
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: javascript

   // static/js/inline_edit.js
   document.addEventListener('DOMContentLoaded', () => {
     const card = document.querySelector('.citizen-detail-card');
     if (!card) return;

     const citizenId = card.dataset.citizenId;
     const getVersion = () => parseInt(card.dataset.version, 10);
     const setVersion = (v) => { card.dataset.version = v; };

     // Attach listeners to all field rows
     card.querySelectorAll('.field-row').forEach(row => {
       const fieldName = row.dataset.fieldName;
       const displayMode = row.querySelector('.display-mode');
       const editMode = row.querySelector('.edit-mode');
       const triggerBtn = row.querySelector('.edit-trigger');
       const saveBtn = row.querySelector('.save-btn');
       const cancelBtn = row.querySelector('.cancel-btn');
       const input = row.querySelector('.field-input');
       const displayValue = row.querySelector('.field-value');
       const errorBox = row.querySelector('.field-error');

       if (!triggerBtn) return; // User lacks change permission

       let previousValue = input.value;

       // Switch to Edit Mode
       triggerBtn.addEventListener('click', () => {
         previousValue = input.value;
         displayMode.classList.add('d-none');
         editMode.classList.remove('d-none');
         errorBox.classList.add('d-none');
         errorBox.textContent = '';
         input.focus();
         if (input.select) input.select();
       });

       // Cancel Action: Restore previous value
       const cancelEdit = () => {
         input.value = previousValue;
         editMode.classList.add('d-none');
         displayMode.classList.remove('d-none');
         errorBox.classList.add('d-none');
       };

       cancelBtn.addEventListener('click', cancelEdit);

       // Keyboard Shortcuts
       input.addEventListener('keydown', (e) => {
         if (e.key === 'Escape') {
           e.preventDefault();
           cancelEdit();
         } else if (e.key === 'Enter' && input.tagName !== 'TEXTAREA') {
           e.preventDefault();
           saveBtn.click();
         }
       });

       // Submit Action: HTTP PATCH
       saveBtn.addEventListener('click', async () => {
         const newValue = input.value.trim();
         saveBtn.disabled = true;
         cancelBtn.disabled = true;
         errorBox.classList.add('d-none');

         const payload = {
           [fieldName]: newValue,
           expected_version: getVersion()
         };

         try {
           const response = await fetch(`/api/citizens/${citizenId}/`, {
             method: 'PATCH',
             headers: {
               'Content-Type': 'application/json',
               'X-CSRFToken': getCsrfToken()
             },
             body: JSON.stringify(payload)
           });

           const data = await response.json();

           if (response.ok) {
             // 1. Update displayed text
             if (input.tagName === 'SELECT') {
               displayValue.textContent = input.options[input.selectedIndex].text;
             } else {
               displayValue.textContent = data[fieldName];
             }
             previousValue = input.value;

             // 2. Advance revision token
             setVersion(data.version);

             // 3. Refresh timestamp metadata dynamically
             const timestampEl = document.getElementById('last-updated-text');
             if (timestampEl) {
               timestampEl.textContent = 'Updated: Just now';
             }

             // 4. Return to display mode with brief highlight
             editMode.classList.add('d-none');
             displayMode.classList.remove('d-none');
             displayValue.classList.add('text-success');
             setTimeout(() => displayValue.classList.remove('text-success'), 1500);
           } else if (response.status === 409) {
             // Concurrency Conflict
             errorBox.textContent = data.detail || 'Record modified concurrently. Please reload.';
             errorBox.classList.remove('d-none');
           } else {
             // Validation Error
             const msg = (data.errors && data.errors[fieldName])
               ? data.errors[fieldName].join(' ')
               : (data.detail || 'Validation failed.');
             errorBox.textContent = msg;
             errorBox.classList.remove('d-none');
           }
         } catch (err) {
           errorBox.textContent = 'Network communication error. Try again.';
           errorBox.classList.remove('d-none');
         } finally {
           saveBtn.disabled = false;
           cancelBtn.disabled = false;
         }
       });
     });
   });

   function getCsrfToken() {
     const match = document.cookie.match(/csrftoken=([^;]+)/);
     return match ? match[1] : '';
   }

Verification
------------

Automate verification across authorization, partial persistence scoping,
and concurrency conflict boundaries:

.. code-block:: python

   # backend/citizens/tests/test_inline_editing.py
   from django.contrib.auth import get_user_model
   from django.test import TestCase
   from rest_framework import status
   from rest_framework.test import APIClient
   from citizens.models import SmartCitizen

   User = get_user_model()


   class InlineEditingTestCase(TestCase):

     def setUp(self):
       self.client = APIClient()
       self.user = User.objects.create_user(
           username="officer", password="secretpassword"
       )
       self.client.force_authenticate(user=self.user)
       self.citizen = SmartCitizen.objects.create(
           nid="19901234567890123",
           name_en="Old Name",
           name_bn="পুরাতন নাম",
           gender="M",
           version=1,
       )

     def test_scoped_database_update(self):
       """Ensure only submitted field is updated and other columns remain untouched."""
       response = self.client.patch(
           f"/api/citizens/{self.citizen.id}/",
           {"name_en": "Updated Name", "expected_version": 1},
           format="json",
       )
       self.assertEqual(response.status_code, status.HTTP_200_OK)

       self.citizen.refresh_from_db()
       self.assertEqual(self.citizen.name_en, "Updated Name")
       self.assertEqual(self.citizen.name_bn, "পুরাতন নাম")
       self.assertEqual(self.citizen.version, 2)

     def test_concurrent_conflict_rejection(self):
       """Stale expected_version must trigger HTTP 409 Conflict."""
       # Advance version out of band
       SmartCitizen.objects.filter(id=self.citizen.id).update(version=2)

       response = self.client.patch(
           f"/api/citizens/{self.citizen.id}/",
           {"name_en": "Conflicting Name", "expected_version": 1},
           format="json",
       )
       self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
       self.assertIn("current_version", response.data)

     def test_unauthorized_patch_rejection(self):
       """Unauthenticated request must return 401/403."""
       self.client.logout()
       response = self.client.patch(
           f"/api/citizens/{self.citizen.id}/",
           {"name_en": "Hacked Name", "expected_version": 1},
           format="json",
       )
       self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

Troubleshooting
---------------

.. list-table::
   :widths: 25 35 40
   :header-rows: 1

   * - Symptom
     - Root Cause
     - Resolution
   * - **Silent column overwrite**
     - Calling ``instance.save()`` without ``update_fields``, saving stale in-memory fields.
     - Pass explicit field names to ``save(update_fields=[...])`` or use atomic ``.update()``.
   * - **Accidental submissions on blur**
     - Saving automatically whenever the input triggers ``blur`` or loses focus.
     - Require an explicit click on the **Save** button (or an explicit Enter key press).
   * - **Pencil icons visible to unauthorized users**
     - Template rendering triggers without evaluating model change permissions.
     - Guard pencil HTML with ``{% if perms.app_label.change_model %}``.
   * - **Stale timestamps after inline save**
     - Updating field value in the DOM while ignoring audit timestamp elements.
     - Return ``updated_at`` in the PATCH response and update the header timestamp dynamically.

Related Topics
--------------

- :doc:`model_base`: Designing reusable Django base models with revision tracking and optimistic locking.
- :doc:`rest_framework/index`: Django REST Framework serializers and object-level validation.
- :doc:`../rest_api_design_patterns`: Essential REST API design patterns and HTTP PATCH semantics.
- :doc:`../../frontend/components`: Application interface components, inputs, and form feedback.
- :doc:`../../frontend/ui_ux_principles`: Usability laws, error placement, and motor efficiency in interface design.
