Django Query Filters and Database Functions
===========================================

.. figure:: ../assets/django-query-filters-topic-map.svg
   :alt: Constrain a Django QuerySet showing Request office, User context, Q predicates, Record filters, Ordered QuerySet
   :align: center
   :width: 100%
   :class: topic-infographic

   Every predicate narrows the same QuerySet before the database returns records.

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
   :alt: Database Functions Through Django ORM showing QuerySet, Length expression, ORM compiler, Database, Result
   :align: center
   :width: 100%
   :class: topic-infographic

   Database functions avoid loading every row into Python just to compute a query value.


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
