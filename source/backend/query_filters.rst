Django Query Filters
====================

Visual Summary
--------------

.. figure:: assets/django-query-filters-topic-map.svg
   :alt: Constrain a Django QuerySet showing Request office, User context, Q predicates, Record filters, Ordered QuerySet
   :align: center
   :width: 100%
   :class: topic-infographic

   Every predicate narrows the same QuerySet before the database returns records.

Example of combining request context, user context, and ``Q`` objects to build
a constrained Django queryset.

.. code:: python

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
