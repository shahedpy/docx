.. _reusable-django-model-fields:
.. _django-base-model:

Designing a Reusable Django Base Model
======================================

Share identity, timestamps, state, and a revision number across related Django
models. This guide belongs to **Backend Development → Django → Model Design**
within the software engineering knowledge base.

Prerequisites: follow :doc:`quick_start` and review relational constraints
and transactions in :doc:`../../sql/index`.
The examples use an installed ``catalog`` application, ``USE_TZ = True``, and
Django 5.2 APIs. Python 3.14 requires Django 5.2.8 or later in the 5.2 series;
check the `Django/Python compatibility table
<https://docs.djangoproject.com/en/5.2/faq/install/#what-python-version-can-i-use-with-django>`__
for your release and dependencies.

.. important::

   These fields describe stored state. Declaring ``version`` does not increment
   it or prevent lost updates. Declaring ``is_deleted`` and ``deleted_at`` does
   not implement soft deletion. The explicit write services below provide
   those behaviors; every writer must follow the same contract.

Why use an abstract model?
--------------------------

With ``Meta.abstract = True``, Django copies the fields into each concrete
subclass. The base has no table and cannot be queried or saved directly.
A concrete ``Product`` gets its own table, without a join to a base table.
This differs from multi-table inheritance, where a concrete parent has a table.

A shared declaration keeps field names and defaults consistent and reduces
repeated model code. It also lets services rely on a common revision contract.
Changing the base can require migrations for every concrete subclass, so review
all affected tables. See `Django abstract base classes
<https://docs.djangoproject.com/en/5.2/topics/db/models/#abstract-base-classes>`__.

Reference implementation
------------------------

Put this declaration in ``common/models.py``:

.. code-block:: python

   import uuid

   from django.db import models


   class BaseModel(models.Model):
       """
       Base model that provides common fields and behaviors
       for all models in the application.
       """

       id = models.UUIDField(
           primary_key=True,
           default=uuid.uuid7,
           editable=False,
       )

       created_at = models.DateTimeField(auto_now_add=True)
       updated_at = models.DateTimeField(auto_now=True)

       is_active = models.BooleanField(default=True)

       version = models.PositiveBigIntegerField(
           default=1,
           editable=False,
       )

       is_deleted = models.BooleanField(default=False)
       deleted_at = models.DateTimeField(
           null=True,
           blank=True,
           editable=False,
       )

       class Meta:
           abstract = True

Field responsibilities
----------------------

.. list-table:: Shared fields and their contracts
   :header-rows: 1
   :widths: 20 35 45

   * - Field
     - Purpose
     - Recommended usage
   * - ``id``
     - Stable UUID primary key, generated in Python.
     - Use in resource URLs and cross-system references. Pass the callable
       ``uuid.uuid7``, without parentheses, so each new instance gets an ID.
   * - ``created_at``
     - Time of initial Django insertion.
     - Record local creation; keep an external source's creation time in a
       separate field when importing records.
   * - ``updated_at``
     - Time of the latest covered write.
     - Set explicitly in bulk and conditional writes. It is useful metadata,
       but is not a reliable concurrency token or synchronization cursor.
   * - ``is_active``
     - Business availability, such as a disabled product.
     - Keep separate from deletion. A disabled record may still be live.
   * - ``version``
     - Per-record revision, starting at 1.
     - Require the observed revision for a write and increment on success.
       It is neither an API schema version nor a global event sequence.
   * - ``is_deleted``
     - Logical removal while retaining the row.
     - Exclude tombstones from ordinary reads and writes explicitly.
   * - ``deleted_at``
     - Time of the current logical deletion, or ``NULL`` while live.
     - Set with the deletion flag in the same update; clear on restoration.
       It does not retain earlier delete/restore history.

``editable=False`` affects Django-generated forms; it is not an authorization
boundary. Mark server-owned fields read-only in API serializers and reject
unexpected input. A UUID also does not grant access: scope reads and writes to
the authenticated owner or tenant.

Choosing UUIDv4, UUIDv7, or BigAutoField
----------------------------------------

.. list-table:: Primary-key trade-offs
   :header-rows: 1
   :widths: 18 27 30 25

   * - Choice
     - Generation and ordering
     - Performance considerations
     - Useful when
   * - UUIDv4
     - Random 128-bit UUID; application-generated.
     - Random index insertion can reduce B-tree locality and increase page
       splits or cache misses compared with ordered keys.
     - Independent systems need IDs without a shared sequence and no embedded
       creation timestamp is desired.
   * - UUIDv7
     - 128-bit UUID with a leading Unix-millisecond timestamp.
     - Usually improves insertion locality relative to v4 when the database's
       UUID ordering follows that prefix. Still wider than a 64-bit integer.
     - Distributed ID generation and roughly time-ordered keys are useful.
   * - ``BigAutoField``
     - Database-generated 64-bit integer, normally increasing.
     - Compact keys and foreign keys; often efficient for indexes and joins.
       Distributed writers need coordination or an allocation strategy.
     - One authoritative database owns identity and compact keys matter.

Both UUID formats use the same storage width in a native UUID column. UUIDv7
is not a universal speed guarantee: benchmark insertion rate, index size,
join latency, cache behavior, and replication on your database and workload.
Clustered primary keys can make locality especially significant. Ordered keys
can also concentrate concurrent inserts at the end of an index.

Do not treat UUIDv7 order as a global commit order: clocks, independent
processes, and transaction delays can change the observed sequence. It exposes
an approximate generation time. UUIDs are not secrets; integer IDs are also
predictable. One alternative is an internal ``BigAutoField`` plus a unique
public UUID, at the cost of another column and index.

For the underlying formats and locality guidance, see `RFC 9562
<https://www.rfc-editor.org/rfc/rfc9562.html#section-6.11>`__;
PostgreSQL documents its `native UUID storage
<https://www.postgresql.org/docs/current/datatype-uuid.html>`__.

Python 3.14 and older Python versions
-------------------------------------

The standard-library ``uuid.uuid7`` was added in **Python 3.14**. On older
versions, importing the reference model fails with ``AttributeError``. Django
stores a UUID value; generation does not require database-side UUIDv7 support.
See the `Python uuid reference
<https://docs.python.org/3.14/library/uuid.html#uuid.uuid7>`__.

Choose one explicit alternative for older runtimes:

* Use ``default=uuid.uuid4`` if time ordering is unnecessary. The field remains
  a ``UUIDField``; existing UUID values remain valid.
* Use a compatible UUIDv7 package, such as `uuid6
  <https://github.com/oittaa/uuid6-python>`__. Pin and verify the selected release
  against your Python version, database driver, and deployment environment.

For a project that selects ``uuid6``, keep a stable callable import path:

.. code-block:: python

   # common/identifiers.py
   from uuid6 import uuid7


   def new_uuid():
       return uuid7()

.. code-block:: python

   # In common/models.py, replace the id field's default:
   from common.identifiers import new_uuid

   # id = models.UUIDField(
   #     primary_key=True, default=new_uuid, editable=False
   # )

Keep callables referenced by historical migrations importable. When upgrading
the generator, review the new migration and test migration replay; changing
the default does not rewrite existing IDs. Do not use a lambda or generate an
ID once at module import time.

A concrete Product model
------------------------

Put the following in ``catalog/models.py``. The ordinary manager intentionally
includes all rows; ``alive()`` makes the read policy visible. Admin and repair
tools can still inspect tombstones. Production endpoints must use the
appropriate scope consistently.

.. code-block:: python

   from django.conf import settings
   from django.db import models

   from common.models import BaseModel


   class ProductQuerySet(models.QuerySet):
       def alive(self):
           return self.filter(is_deleted=False)


   class Product(BaseModel):
       owner = models.ForeignKey(
           settings.AUTH_USER_MODEL,
           on_delete=models.PROTECT,
       )
       name = models.CharField(max_length=200)
       sku = models.CharField(max_length=64)

       objects = ProductQuerySet.as_manager()

       class Meta:
           constraints = [
               models.UniqueConstraint(
                   fields=["owner", "sku"],
                   condition=models.Q(is_deleted=False),
                   name="catalog_product_live_sku",
               ),
               models.CheckConstraint(
                   condition=(
                       models.Q(is_deleted=False, deleted_at__isnull=True)
                       | models.Q(is_deleted=True, deleted_at__isnull=False)
                   ),
                   name="catalog_product_deletion_state",
               ),
           ]

Example creation and read, after migrations, with an authenticated ``user``:

.. code-block:: python

   from catalog.models import Product

   product = Product.objects.create(
       owner=user, name="Notebook", sku="NOTE-001"
   )
   visible_products = Product.objects.alive().filter(
       owner=user, is_active=True
   )

The conditional unique constraint is suitable for PostgreSQL and databases
supporting partial unique indexes. MySQL/MariaDB do not enforce conditional
indexes this way; choose a supported database or redesign the uniqueness rule
before relying on it. Review migration warnings and generated SQL.

Optimistic concurrency: compare and update atomically
-----------------------------------------------------

Two systems may read revision 1 and independently edit a product. Accepting
both writes without checking the revision silently loses the first edit.
Optimistic concurrency allows only a write whose expected version still
matches the stored version. The other writer must reload and reconcile.

Put this service in ``catalog/services.py``:

.. code-block:: python

   from django.db.models import F
   from django.utils import timezone

   from catalog.models import Product


   class VersionConflict(Exception):
       """The requested state is no longer writable at this revision."""


   def rename_product(*, product_id, owner_id, expected_version, name):
       # Validate request data before using QuerySet.update().
       name = name.strip()
       if not name or len(name) > 200:
           raise ValueError("Name must contain 1 to 200 characters.")

       matched = Product.objects.filter(
           pk=product_id,
           owner_id=owner_id,
           version=expected_version,
           is_deleted=False,
       ).update(
           name=name,
           version=F("version") + 1,
           updated_at=timezone.now(),
       )
       if matched != 1:
           raise VersionConflict("Reload the product before editing.")
       return expected_version + 1

Pass ``owner_id`` from the authenticated context, never from an untrusted
payload. Validate the ID and a positive integer ``expected_version`` at the
request boundary. ``update()`` skips model validation, so validate each allowed
business field explicitly or in a serializer; do not pass arbitrary request
data as update keywords.

The database evaluates the version predicate and increment together. Conceptually:

.. code-block:: sql

   UPDATE catalog_product
   SET name = :name, version = version + 1, updated_at = :now
   WHERE id = :id AND owner_id = :owner_id
     AND version = :expected_version AND is_deleted = FALSE;

The primary key limits the write to one row. One matching row means success;
zero can mean a stale version, deletion, absence, or a different owner. Resolve
HTTP 404 versus conflict responses using an authorized lookup without leaking
another owner's record. On databases/isolation levels that raise serialization
or lock errors, handle those separately with a bounded retry policy.

A single conditional SQL update is atomic on a transactional database; it does
not need a surrounding ``transaction.atomic()`` just for this one statement.
Keep predicates on local columns, as above: related-table filters can cause
MySQL to perform a separate select before updating. See `QuerySet.update()
<https://docs.djangoproject.com/en/5.2/ref/models/querysets/#update>`__.

Wrapping a Python read/compare/``save()`` sequence in ``atomic()`` alone does
not prevent lost updates. Use the conditional update, or deliberately acquire
a row lock with ``select_for_update()`` inside a transaction. If one action
also writes related rows or an outbox event, wrap **all** those writes in
``transaction.atomic()`` and raise on conflict to roll them back together.
See `Django transactions
<https://docs.djangoproject.com/en/5.2/topics/db/transactions/>`__.

Mermaid: two systems editing the same revision
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On narrow screens, scroll the diagram sideways or use **Read diagram text**.

.. container:: model-locking-diagram

   .. figure:: assets/base-model-optimistic-locking.svg
      :alt: System A and System B read version 1. A's conditional write succeeds
            and advances the version to 2. B's write expecting version 1 affects
            zero rows. B reloads version 2, merges its edit, and retries successfully.
      :align: center
      :width: 100%
      :class: topic-infographic

      Both systems write through one authoritative Django service and database.
      A stale writer reloads and merges before retrying.

The figure is rendered from this Mermaid source. Expand the generated
**Read diagram text** view above for labels at normal reading size.

.. literalinclude:: assets/base-model-optimistic-locking.mmd
   :language: text
   :caption: Mermaid sequence diagram

The returned revision is the revision committed by this operation, rather than
a later value fetched in a separate query. Existing Python instances remain
stale after ``update()``; reload before further decisions. Every writer,
including admin actions, jobs, imports, and raw SQL, must implement the same
version contract. Merely incrementing a version with ``F()`` without checking
the expected version does not reject stale edits.

Safe soft deletion and restoration
----------------------------------

Add these functions to the same ``catalog/services.py`` module. They reuse
``VersionConflict``, ``Product``, ``F``, and ``timezone`` from above:

.. code-block:: python

   def soft_delete_product(*, product_id, owner_id, expected_version):
       now = timezone.now()
       matched = Product.objects.filter(
           pk=product_id,
           owner_id=owner_id,
           version=expected_version,
           is_deleted=False,
       ).update(
           is_deleted=True,
           deleted_at=now,
           is_active=False,
           updated_at=now,
           version=F("version") + 1,
       )
       if matched != 1:
           raise VersionConflict("Product is unavailable at this revision.")
       return expected_version + 1


   def restore_product(*, product_id, owner_id, expected_version):
       matched = Product.objects.filter(
           pk=product_id,
           owner_id=owner_id,
           version=expected_version,
           is_deleted=True,
       ).update(
           is_deleted=False,
           deleted_at=None,
           is_active=False,
           updated_at=timezone.now(),
           version=F("version") + 1,
       )
       if matched != 1:
           raise VersionConflict("Product is not restorable at this revision.")
       return expected_version + 1

The first successful deletion records one timestamp. A repeated deletion
matches no live row, raises a conflict, and leaves that timestamp and revision
unchanged. Restoration clears ``deleted_at`` atomically and keeps the product
disabled until an explicit, version-checked activation. A later deletion records
a new time. Use an audit/event table if all deletion cycles must be retained.
The database check constraint prevents mismatched deletion flags and timestamps;
it does not implement transitions or version increments.

.. warning::

   These services do not override Django deletion. ``instance.delete()``,
   ``QuerySet.delete()``, and the default admin delete actions still physically
   remove rows. Route API, admin, and job deletion through the service and
   disable ordinary delete actions where retention is required. An instance
   ``delete()`` override alone does not cover bulk deletion or cascade collection.

Ordinary reads should filter ``is_deleted=False``; active-only reads also
filter ``is_active=True``. Do not hide rows in Django's base manager: relation
resolution may need them. A filtered default manager is optional, but is not
a universal deletion policy and does not automatically filter every join or
related-object access. See `Django base managers
<https://docs.djangoproject.com/en/5.2/topics/db/managers/#base-managers>`__.

Uniqueness, relationships, and retention
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* An unconditional ``unique=True`` still reserves a deleted row's value.
  The example instead reserves ``(owner, sku)`` only for live products.
  Restoring a product after its SKU has been reused raises ``IntegrityError``;
  report a business conflict and choose a new SKU or resolve the live record.
  Catch the error outside any enclosing ``atomic()`` block so the failed
  transaction rolls back before further queries.
* Do not use ``unique(owner, sku, is_deleted)`` as a general substitute: it
  permits only one deleted row per owner/SKU combination. See `Django conditional
  constraints <https://docs.djangoproject.com/en/5.2/ref/models/constraints/#uniqueconstraint>`__.
* Soft deletion performs an update, so Django's ``on_delete=CASCADE`` and
  ``PROTECT`` deletion rules do not run. Existing child rows and foreign keys
  remain. Define whether children are hidden, retained, or explicitly
  soft-deleted; coordinate parent/child writes in one transaction and handle
  concurrent child creation. The example protects a product's owner from hard
  deletion; it does not define a universal cascade policy.
* A physical purge can invoke normal Django cascades. Give purging an explicit
  retention policy, authorization, and tests for affected relationships.
  Tombstones consume storage and retain data; soft deletion alone is not
  permanent erasure or an audit trail.

Timestamps and bulk-write limitations
-------------------------------------

``auto_now=True`` is Django save-time behavior, not a database trigger. It does
not run for ``QuerySet.update()``, ``bulk_update()``, or external SQL writes.
The services above therefore assign ``updated_at`` themselves. Updates also
skip ``save()``, ``pre_save``/``post_save`` signals, and ``full_clean()``.
Put required side effects in the service/transaction rather than relying on
signals for these paths.

With ``save(update_fields=[...])``, an ``auto_now`` field changes only when it
is included in ``update_fields``. For an unversioned model, include
``"updated_at"`` explicitly; for this versioned design, use the conditional
service instead. ``auto_now_add`` records local insertion time and is unsuitable
for preserving a provider's original creation time; use a separate source
field or an explicitly managed ``default=timezone.now`` field when needed.
See `Django timestamp fields
<https://docs.djangoproject.com/en/5.2/ref/models/fields/#django.db.models.DateField.auto_now>`__
and `saving selected fields
<https://docs.djangoproject.com/en/5.2/ref/models/instances/#specifying-which-fields-to-save>`__.

External APIs and data synchronization
--------------------------------------

A stable UUID identifies the same local entity across APIs, webhooks, imports,
and background jobs. Send UUIDs as strings and large revisions as decimal
strings when clients cannot represent 64-bit integers exactly. Keep a provider's
ID and revision in a separate integration mapping, for example a unique
``(provider, external_id)`` linked to ``Product``; do not replace the local
primary key or assume two systems' revision counters are comparable.

A practical integration contract is:

1. Read an authorized product representation with ``id`` and ``version``.
   For example, ``GET /products/{id}`` returns a strong ETag ``"product-r1"``.
   This is valid only if every representation-affecting change advances the
   revision, including related data included in the representation.
2. Send ``PATCH`` with ``If-Match: "product-r1"``. The server validates the
   token, derives the authorized owner, and calls ``rename_product`` with
   ``expected_version=1``. On success return revision 2 and ``"product-r2"``.
   A failed HTTP precondition yields **412 Precondition Failed**; an API using
   a version field in its body can use **409 Conflict** instead. Reload and
   reconcile rather than blindly resubmitting an old payload with a new version.
3. Use the same conditional-write contract for soft deletion and restoration.
   Publish tombstones containing ``id``, ``version``, and ``deleted_at`` so
   consumers can remove their local copies. Retain tombstones long enough for
   offline consumers to catch up.
4. Persist an outbox event with the product update in one database transaction.
   A worker delivers events and retries safely; consumers deduplicate event
   IDs and track the latest applied revision per entity. With full-state events
   they can ignore older revisions; with delta events they must detect gaps
   and reload or replay missing changes.

``updated_at > last_sync`` alone can miss equal timestamps, late commits,
clock differences, or writers that omitted the timestamp. ``version`` is
per row, so ``version > last_sync`` is not a global cursor either. Prefer a
durable ordered change feed/CDC or outbox delivery with replay and per-consumer
acknowledgments. Do not assume an auto-increment outbox ID is commit order;
ensure delayed/unacknowledged events remain deliverable. For polling, use overlap,
stable pagination, and deduplication, and document its remaining guarantees.

This example has one authoritative database. Multi-master synchronization needs
an explicit ownership and conflict-resolution strategy; a BaseModel cannot
merge independently edited replicas. See :doc:`../rest_api_design_patterns`
for API design and idempotency conventions,
:doc:`../third_party_api_examples` for integration boundaries, and
:doc:`../../system_analysis_and_design/event_driven_systems` for event delivery.
HTTP precondition semantics are specified in `RFC 9110, If-Match
<https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1>`__.

When to split the base into mixins
----------------------------------

Use the full base only when every concrete model needs these contracts.
Append-only audit events may not need mutable revisions or soft deletion;
lookup tables may need compact integer keys; temporary data may need physical
expiry. Extra columns, indexes, filtering rules, and migration fan-out have a
maintenance and storage cost.

Separate abstract mixins such as ``UUIDIdentityMixin``, ``TimestampMixin``,
``VersionedMixin``, and ``SoftDeleteMixin`` let each model opt in. Keep their
behavioral services alongside them; moving fields alone does not add behavior.
Resolve conflicting fields and explicitly combine ``Meta`` constraints and
indexes when inheriting multiple abstract bases. Use ``%(app_label)s`` and
``%(class)s`` in abstract constraint and reverse-relation names to avoid
collisions. Add indexes for measured queries, rather than indexing every
boolean column by default.

Legacy reusable-field example
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The existing :doc:`event_model` excerpt uses this smaller
``AbstractBaseFields`` pattern. It remains a separate, project-specific example,
not a second implementation of the revision/deletion policy above.

.. figure:: assets/model-base-topic-map.svg
   :alt: AbstractBaseFields declares display_order and created with Meta.abstract=True. Concrete
         subclasses inherit those fields and add their own. Migrations create tables for concrete
         models only, with the inherited columns physically present in each table.
   :align: center
   :width: 100%
   :class: topic-infographic

   Abstract fields are copied into concrete tables; the base has no table.

Put shared fields in an abstract model. Django copies those fields into each
concrete subclass without creating a separate table for the abstract base.

.. code-block:: python

   from django.db import models
   from django.utils.translation import gettext_lazy as _


   class AbstractBaseFields(models.Model):
       display_order = models.CharField(
           _("Display Order"), max_length=50, null=True, blank=True
       )
       created = models.DateTimeField(auto_now_add=True)

       class Meta:
           abstract = True


   class Category(AbstractBaseFields):
       name = models.CharField(max_length=100)

``auto_now_add`` records creation time. The retained ``display_order`` field
stores text; use a numeric field if numeric sorting is required, with a data
migration for existing records. Do not convert an existing concrete base into
an abstract one without reviewing the generated schema and data migrations.

Keep these inherited columns and their migrations stable when adopting a
new base. In particular, do not silently replace a concrete parent's table
with abstract inheritance or change existing primary keys.

.. _django-model-naming:

Model and Application Naming
----------------------------

.. figure:: assets/following-standard-topic-map.svg
   :alt: A project application contains a singular Category model class. Category.objects.all yields
         a collection of category instances mapped to database rows. Singular application names are
         a project convention, while plural app names are valid in Django.
   :align: center
   :width: 100%
   :class: topic-infographic

   A model class names one entity; a QuerySet represents a collection.

Use singular model class names such as ``Category`` because each instance
represents one record. Prefer consistent application names; singular app names
are a project convention, not a Django requirement. Existing plural app names
are valid and need not be renamed.

Verification
------------

Create and review migrations in the Django application before applying them:

.. code-block:: bash

   python manage.py makemigrations catalog
   python manage.py sqlmigrate catalog 0001
   python manage.py migrate
   python manage.py check
   python manage.py test catalog

Replace ``0001`` with the generated migration name. Confirm there is a
``catalog_product`` table with inherited columns and no ``BaseModel`` table.
Review constraints on the actual production database backend.

Include these behavioral cases in the application's database tests:

* Two readers observe revision 1. The first rename returns 2; the second raises
  ``VersionConflict`` and cannot overwrite the winning name. Test real parallel
  writers with separate connections on the production database as well.
* A writer using another owner's ID affects no row. Unauthorized reads cannot
  expose tombstones or revision details.
* Deletion advances the revision, sets both timestamps, disables the row, and
  removes it from ``alive()``. Repeating it changes nothing and raises a conflict.
* Restoration clears the deletion timestamp, stays disabled, and advances the
  revision. A reused live SKU blocks restoration without partial changes.
* A raw update with a mismatched deletion flag/timestamp fails the check
  constraint. Valid bulk writes set timestamps and enforce the revision policy.
* Product and outbox writes roll back together if either fails. Duplicate and
  out-of-order integration events do not apply an obsolete state.

If a field default raises ``AttributeError: module 'uuid' has no attribute
'uuid7'``, check the interpreter actually used by the application and migration
runner, then select the compatibility option above. If revisions or timestamps
stop advancing, inspect every write path for direct ``save()``, bulk updates,
admin actions, or external SQL that bypasses the service.

Related topics
--------------

- :doc:`query_filters`: ordinary filtering and database functions.
- :doc:`event_model`: an existing model schema using shared abstract fields.
- :doc:`rest_framework/index`: API serializers and framework integration.
- :doc:`../../sql/index`: constraints, transactions, and relational design.
