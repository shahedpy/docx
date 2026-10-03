Django Query Filters and Database Functions
===========================================

.. figure:: ../assets/django-query-filters-topic-map.svg
   :alt: A request office and user office/designation provide scope inputs to Q predicates. Record
         filters restrict active, current, unverified rows with an employee. Database ordering by
         designation yields the constrained QuerySet.
   :align: center
   :width: 100%
   :class: topic-infographic

   Build the predicates before evaluating the ordered QuerySet.

Example of combining request context, user context, and ``Q`` objects to build
a constrained Django queryset.

The example assumes project-specific ``Office`` and ``EmploymentRecord``
models and the ``user_to_job_position`` and ``user_to_office`` helpers. Handle
users with no office or designation explicitly before building the query.

.. code-block:: python

   from django.db.models import Q
   from django.shortcuts import get_object_or_404


   def get_queryset(self):
       office_obj = get_object_or_404(Office, pk=self.kwargs['pk'])
       user_designation_order = user_to_job_position(self.request.user).designation.main_order # noqa
       user_office = user_to_office(self.request.user)
       return EmploymentRecord.objects.filter(
           Q(
               job_position__office=office_obj
           ) & Q(
               job_position__office=user_office
           ),
           is_active=True,
           employee__isnull=False, end_date__isnull=True,
           employee__is_verified=False,
           job_position__designation__main_order__gt=user_designation_order,
       ).order_by('job_position__designation__main_order')

.. _django-database-functions:

Calculate Values in the Database
---------------------------------

.. figure:: assets/django-db-models-functions-topic-map.svg
   :alt: A Django QuerySet annotates a name field with Length. The ORM compiles the expression to
         backend-specific SQL; the database computes it on rows. The returned QuerySet exposes the
         calculated length for annotation, filtering, or ordering.
   :align: center
   :width: 100%
   :class: topic-infographic

   An ORM expression becomes a database-side calculation.

Use ``Length`` to annotate a text field without loading every row into Python.
This assumes a project model named ``Item`` with a ``name`` field:

.. code-block:: python

   from django.db.models.functions import Length

   from .models import Item

   items = Item.objects.annotate(name_length=Length("name"))
   long_names = items.filter(name_length__gt=40).order_by("name_length", "pk")

Verification
------------

Test a permitted user, a user from another office, and a user with missing
profile data. Confirm that the two office predicates intentionally require the
requested office to match the user's office. Inspect query counts and results
with representative data before changing permission-related filters.

- `Django database functions <https://docs.djangoproject.com/en/5.2/ref/models/database-functions/#length>`__
