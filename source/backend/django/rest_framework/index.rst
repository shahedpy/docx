Django REST Framework
=====================

.. figure:: assets/django-rest-framework-topic-map.svg
   :alt: A DRF serializer validates JSON fields and contractor-share rules. Invalid input yields
         structured errors. Valid data reaches a save service that locks the contract, rechecks the
         aggregate, and writes atomically. The API then serializes a response; serializer checks
         alone do not prevent concurrent over-allocation.
   :align: center
   :width: 100%
   :class: topic-infographic

   Input validation and transactional save checks protect different boundaries.

Django REST Framework provides serializers, viewsets, authentication, and
schema generation tools for building maintainable web APIs.

.. toctree::
   :maxdepth: 1
   :caption: REST Framework Topics

   drf_spectacular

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

Related Topics
--------------

- :doc:`drf_spectacular`: OpenAPI 3 schema and interactive API documentation generation.
- :doc:`../index`: Django architecture and project configuration.

