Django REST Framework
=====================

.. figure:: assets/django-rest-framework-topic-map.svg
   :alt: Django REST Framework Validation Path showing API request, Serializer, Cross-field rule, View and ORM, API response
   :align: center
   :width: 100%
   :class: topic-infographic

   Put reusable input rules in serializers so every endpoint receives the same validation
   behavior.

Reusable Django REST Framework snippets and validation patterns.

Contract Contractor Share Validation
------------------------------------

The project model must expose the fields shown below. This cross-field
validator handles creates, partial updates, contract changes, and excludes the
current row when updating a share.

.. warning::

   Serializer validation alone cannot enforce this aggregate under concurrent
   writes. In the save service, start ``transaction.atomic()``, lock the parent
   contract with ``select_for_update()``, then recheck the total and save in the
   same transaction. Every writer must use that protocol. When moving a row,
   lock both parents in a consistent order to avoid deadlocks.

.. literalinclude:: contract_contractor_serializer.py
   :language: python

Verification
------------

Test totals below, at, and above 100; a partial update; an unchanged share;
a move between contracts; and simultaneous writes. Keep shares in an exact
numeric field such as ``DecimalField``. Adapt the model import to the real app.

- `DRF object-level validation <https://www.django-rest-framework.org/api-guide/serializers/#object-level-validation>`__
- `Django row locking <https://docs.djangoproject.com/en/5.2/ref/models/querysets/#select-for-update>`__
