.. _third-party-api-examples:

Third-Party API Examples
========================

.. figure:: assets/third-party-api-examples-topic-map.svg
   :alt: Application code loads scoped credentials and calls a provider API with timeouts and safe
         retry rules. The synchronous response returns to the application. Separately, an inbound
         provider webhook must pass signature and payload validation before it updates data.
   :align: center
   :width: 100%
   :class: topic-infographic

   External calls and inbound webhooks cross a trust boundary.

Overview
--------

Many product features are built by integrating a specialized external API
instead of creating the whole capability from scratch. Use this page as a
quick reference when choosing an API for maps, payments, messaging, AI,
developer automation, video, or weather data.

Common APIs
-----------

Google Maps Platform
~~~~~~~~~~~~~~~~~~~~

Google Maps Platform is commonly used for location-aware features.

Typical use cases:

- Display an interactive map.
- Search for places and addresses.
- Convert addresses to coordinates with geocoding.
- Calculate routes, distance, and travel time.

Documentation:

- `Google Maps Platform documentation <https://developers.google.com/maps/documentation>`__

Stripe
~~~~~~

Stripe is commonly used for online payments and billing workflows.

Typical use cases:

- Accept card and wallet payments.
- Create checkout flows.
- Manage customers, subscriptions, invoices, and refunds.
- Receive payment status changes through webhooks.

Documentation:

- `Stripe API documentation <https://stripe.com/docs/api>`__

Twilio
~~~~~~

Twilio is commonly used for communication features.

Typical use cases:

- Send SMS and WhatsApp messages.
- Send login OTPs and verification codes.
- Make or receive voice calls.
- Receive delivery and message status updates through webhooks.

Documentation:

- `Twilio API documentation <https://www.twilio.com/docs/usage/api>`__

OpenAI
~~~~~~

OpenAI APIs are commonly used for AI-powered product features.

Typical use cases:

- Generate, summarize, classify, or transform text.
- Build chat and assistant-style workflows.
- Analyze images, documents, or other multimodal inputs.
- Create embeddings for semantic search and retrieval-augmented generation.

Documentation:

- `OpenAI platform documentation <https://platform.openai.com/docs>`__

For model inputs, output validation, and other providers, see
:ref:`ai-api-integration`.

CRM and Social Platforms
~~~~~~~~~~~~~~~~~~~~~~~~

A CRM API can sync contacts, companies, and deals into business applications
and reporting systems. Preserve provider record IDs when reconciling changes
or joining CRM data with internal records. Social APIs can publish approved
content or retrieve engagement metrics when the app has the required scopes.
For sign-in, use the provider's supported identity flow, such as OpenID Connect.

- `HubSpot developer documentation <https://developers.hubspot.com/docs/api/overview>`__
- `LinkedIn Posts API <https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api>`__
- :doc:`Authentication and credential management <../authentication/index>`

GitHub REST API
~~~~~~~~~~~~~~~

The GitHub REST API is commonly used to automate developer workflows.

Typical use cases:

- Read repository metadata, commits, issues, and pull requests.
- Create or update issues and pull requests.
- Trigger workflow or release automation.
- Build internal dashboards for engineering activity.

Documentation:

- `GitHub REST API documentation <https://docs.github.com/rest>`__

YouTube Data API
~~~~~~~~~~~~~~~~

The YouTube Data API is commonly used to integrate YouTube content into an
application.

Typical use cases:

- Search for videos, channels, and playlists.
- Read video metadata and statistics.
- Create and manage playlists.
- Upload videos when the application has the required permissions.

Documentation:

- `YouTube Data API documentation <https://developers.google.com/youtube/v3>`__

OpenWeatherMap
~~~~~~~~~~~~~~

OpenWeatherMap is commonly used for weather data in learning projects,
dashboards, and location-aware applications.

Typical use cases:

- Show current weather by city or coordinates.
- Display short-term or long-term forecasts.
- Use weather conditions in travel, logistics, or outdoor planning features.
- Add simple weather examples to API learning projects.

Documentation:

- `OpenWeatherMap API documentation <https://openweathermap.org/api>`__

Integration Checklist
---------------------

Before adding a third-party API to an application:

1. Check pricing, quotas, and rate limits.
2. Confirm the authentication method, such as API key, OAuth 2.0, or signed
   webhook secret.
3. Store credentials in environment variables or a secret manager.
4. Add timeout, retry, and error handling for remote API calls.
5. Validate webhook signatures before trusting incoming events.
6. Log enough request context to debug failures without storing secrets.
7. Review data privacy, retention, and compliance requirements.

Related Topics
--------------

- :doc:`API <api>`
- :doc:`REST API Design Patterns <rest_api_design_patterns>`
- :doc:`Authentication <../authentication/index>`
- :doc:`Caching <../system_analysis_and_design/caching>`
- :ref:`api-data-ingestion`
