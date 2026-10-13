.. _code-quality-warning-signs:

Code Quality Warning Signs
==========================

.. figure:: assets/code-quality-warning-signs-topic-map.svg
   :alt: A code-review comparison contrasts a hardcoded unexplained value and missing failure
         behavior with a named configuration and explicit handling. Review checks focused purpose,
         data shape, secrets and environment assumptions, and meaningful tests. Refactor risks or
         document a justified trade-off.
   :align: center
   :width: 100%
   :class: topic-infographic

   Readable intent and controlled failure matter more than surface appearance.

Overview
--------

Code can pass tests, run locally, and still be difficult to maintain. These
warning signs help identify code that is likely to break during deployment,
environment changes, production traffic, or future edits.

Use this checklist during code review, refactoring, and before shipping a
feature.

Warning Signs
-------------

Missing Error Handling
~~~~~~~~~~~~~~~~~~~~~~

External systems fail. Network requests, database operations, file access,
payment providers, queues, and third-party APIs should be handled as unreliable
boundaries.

Prefer explicit failure paths:

- Catch expected exceptions around risky operations.
- Return useful errors instead of crashing the whole application.
- Log enough context to debug the failure.
- Avoid hiding failures with empty ``except`` or ``catch`` blocks.

Example:

.. code-block:: python

   try:
       response = payment_client.charge(customer_id, amount)
   except PaymentProviderTimeout:
       logger.warning("Payment provider timed out", extra={"customer_id": customer_id})
       raise PaymentUnavailable("Try again later")

Magic Numbers
~~~~~~~~~~~~~

A number is a magic number when its meaning is only clear to the person who
wrote it.

Avoid unexplained values such as:

.. code-block:: python

   cache.set("report", data, timeout=86400)

Prefer a named constant:

.. code-block:: python

   ONE_DAY_IN_SECONDS = 24 * 60 * 60

   cache.set("report", data, timeout=ONE_DAY_IN_SECONDS)

Use named constants for durations, retry limits, pagination sizes, thresholds,
status values, and business rules.

Functions Doing Too Much
~~~~~~~~~~~~~~~~~~~~~~~~

A function should have one clear job. If a function validates input, updates
the database, sends emails, writes logs, formats a response, and triggers a
background task, it is harder to test and harder to change safely.

Split large functions by responsibility:

- Validate data.
- Perform business logic.
- Persist changes.
- Trigger side effects.
- Format the response.

Good function names should make the responsibility obvious. If the function
needs a long explanation, it probably needs to be split.

Hardcoded Values
~~~~~~~~~~~~~~~~

Values that differ by environment should not live directly in application
logic. This includes API keys, service URLs, database names, feature flags, and
deployment-specific paths.

Prefer configuration from environment variables, settings files, or a secret
manager:

.. code-block:: python

   import os

   PAYMENT_API_URL = os.environ["PAYMENT_API_URL"]

.. warning::

   Never commit real secrets, tokens, private keys, or production credentials to
   the repository.

Missing Types or Data Shape
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Passing unstructured data through a codebase makes bugs appear later, often in
production. Use the type system or validation layer available in the project.

Common options include:

- TypeScript interfaces or types for JavaScript applications.
- Python type hints for function boundaries.
- Pydantic models, dataclasses, or serializers for structured Python data.
- Request schemas for API input.
- Database constraints for final integrity checks.

Example:

.. code-block:: python

   from dataclasses import dataclass


   @dataclass
   class UserSignup:
       email: str
       full_name: str
       marketing_opt_in: bool = False

Comments That Explain Nothing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Readable code reduces the need for comments that only repeat what the code
does. Complex decisions still need context.

Prefer comments that explain why:

.. code-block:: python

   # The provider can deliver duplicate webhooks, so keep this operation idempotent.
   if WebhookEvent.objects.filter(provider_event_id=event_id).exists():
       return

Avoid comments that restate the code:

.. code-block:: python

   # Check if user is active.
   if user.is_active:
       send_welcome_email(user)

Review Checklist
----------------

Before shipping code, check whether:

- Risky external calls have clear failure handling.
- Numeric values have names or nearby explanation.
- Each function has one primary responsibility.
- Environment-specific values are loaded from configuration.
- Secrets are kept outside source control.
- Important data passed between layers has a defined shape.
- Comments explain intent, tradeoffs, or unusual decisions.
- Tests cover the behavior most likely to break users or data.

Related Topics
--------------

- :doc:`fundamentals`
- :doc:`../system_analysis_and_design/architecture_patterns`
- :doc:`../backend/shipping_checklist`
