Backend Shipping Checklist
==========================

.. figure:: assets/backend-shipping-checklist-topic-map.svg
   :alt: A release checklist groups concrete checks for request behavior, access and secrets, data
         and scaling, operational visibility, and deployment verification with rollback. A
         deployment artifact reaches production only after the relevant gates pass.
   :align: center
   :width: 100%
   :class: topic-infographic

   Release readiness spans behavior, security, operations, and recovery.

Use this checklist before shipping a backend service. It follows the usual
request path from frontend to response, then expands into security,
scalability, and production readiness. For concrete, adversarial pre-launch
verification checks—including database row-level security, client bundle secret
scans, spend limits, live payment webhooks, and disaster recovery restore drills—see
:doc:`Production Launch Checklist <production_launch_checklist>`.

Request Path
------------

Every request normally moves through these layers:

1. Frontend sends an HTTP request.
2. API route receives the request.
3. Authentication identifies the caller.
4. Authorization checks what the caller can access.
5. Validation rejects malformed or unsafe input.
6. Business logic performs the application work.
7. Database, cache, storage, or job queue handles persistence and side effects.
8. Response returns a clear status code and payload.

Core Backend Choices
--------------------

API Framework
~~~~~~~~~~~~~

Pick a framework that matches the language, team, runtime, and deployment
model.

- Next.js API routes for full-stack React applications
- Express for flexible Node.js services
- FastAPI for typed Python APIs and automatic docs
- Hono for lightweight edge and serverless APIs

ORM and Query Layer
~~~~~~~~~~~~~~~~~~~

Choose how the application talks to the database.

- `Prisma <https://www.prisma.io/>`__ for typed, schema-first application
  development
- Drizzle for lightweight TypeScript SQL workflows
- Django ORM for Django applications
- SQLAlchemy for Python services that need explicit database control

Database
~~~~~~~~

Select the database based on data shape, consistency needs, and scale.

- PostgreSQL for relational data, transactions, JSON support, and strong
  consistency. `Neon <https://neon.com/>`__ provides serverless PostgreSQL;
  `Supabase <https://supabase.com/>`__ combines PostgreSQL with hosted auth,
  storage, and realtime features.
- `MongoDB Atlas <https://www.mongodb.com/atlas>`__ for a managed MongoDB
  service when document-style data fits the application.
- `Firebase <https://firebase.google.com/>`__ when its managed application
  services match the data, authentication, and hosting requirements.

API Testing
~~~~~~~~~~~

Test API behavior before connecting clients or deploying changes.

- Postman for collections, environments, manual checks, and collaboration
- Bruno for file-based API collections that fit well in Git
- Contract tests for preventing client/server drift
- Integration tests for full request and database behavior

Security
--------

Authentication
~~~~~~~~~~~~~~

Make identity explicit and consistent across the app.

- Clerk
- Better Auth
- Auth.js
- Firebase Auth
- Session-cookie authentication
- JWT-based authentication
- Email verification for account flows that depend on a reachable address;
  see :ref:`authentication-account-verification`
- Password-reset and verification tokens that are single-use, expire quickly,
  and are stored safely
- Role- or permission-based authorization enforced on the server for every
  protected action

Validation
~~~~~~~~~~

Validate all input at the API boundary.

- Zod
- Valibot
- Joi
- Framework serializers or request schemas
- Database constraints for final data integrity

Backend Protection
~~~~~~~~~~~~~~~~~~

Add protection before the service is exposed to real users.

- Rate limiting for public endpoints
- CORS configuration for browser clients
- Security headers, commonly with Helmet in Node.js apps
- :doc:`CSRF protection for cookie-based browser sessions <web_security_threats>`
- :doc:`XSS protection through output escaping and content security policy <web_security_threats>`
- :doc:`SQL injection protection through parameterized queries and ORM query APIs <web_security_threats>`
- Request size limits for JSON, files, and form submissions

Security Documentation and Audit Artifacts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Keep lightweight records that make security decisions reviewable:

- Access rights and permissions matrix
- Data classification register
- Network device or cloud asset inventory
- IP allowlist and blocklist tracker when allowlists are used
- Incident response log and incident priority checklist
- Backup and recovery test log
- Encryption key ownership and rotation record
- Patch and update tracker
- Secure coding checklist
- Application risk assessment matrix
- Authentication and authorization control review
- Cloud security configuration baseline

Secrets and Environment
~~~~~~~~~~~~~~~~~~~~~~~

Keep secrets outside the repository and outside client bundles.

- ``.env`` files for local development
- Doppler for centralized secret management
- Infisical for team-based secrets and environment sync
- Cloud secret managers for production infrastructure

Scalability
-----------

Database Scaling
~~~~~~~~~~~~~~~~

Design data access before traffic grows.

- Add indexes for common filters, joins, and ordering.
- Use connection pooling to avoid exhausting database connections.
- Prefer cursor pagination for large tables.
- Keep transactions short.
- Track slow queries and query plans.

Caching
~~~~~~~

Cache repeated or expensive reads.

- Redis for shared in-memory caching
- Upstash Redis for serverless or managed Redis workflows
- HTTP caching for public or semi-static API responses
- Cache invalidation rules for writes that change cached data

Background Jobs
~~~~~~~~~~~~~~~

Move slow or retryable work out of the request path.

- BullMQ for Redis-backed Node.js queues
- Trigger.dev for background tasks and workflow orchestration
- Inngest for event-driven jobs and durable functions
- Scheduled jobs for cleanup, sync, and reporting tasks

File Storage
~~~~~~~~~~~~

Store user files outside the application server.

- Cloudinary for image and media workflows
- AWS S3 for general object storage
- UploadThing for application-level upload flows
- Signed URLs for direct upload and controlled downloads
- Server-generated object keys instead of trusting user-supplied paths
- File type, size, and count limits enforced independently of the filename
- Malware scanning or quarantine for untrusted files when the risk warrants it
- Private-by-default access and explicit retention or deletion rules

Production Readiness
--------------------

Logging
~~~~~~~

Logs should explain what happened without exposing secrets.

- Pino
- Winston
- Request IDs for tracing one request across services
- Structured JSON logs in production

Monitoring
~~~~~~~~~~

Monitor application health and user-facing failures.

- Sentry for error tracking
- Better Stack for logs, uptime, and incident workflows
- Grafana for metrics dashboards
- Alerts for latency, error rate, queue depth, and database pressure

API Documentation
~~~~~~~~~~~~~~~~~

Keep the API understandable for humans and tools.

- Swagger / OpenAPI
- Scalar
- Postman or Bruno collections
- Versioned docs when APIs have multiple live versions

Testing
~~~~~~~

Cover the behavior that would break users or data.

- Vitest for TypeScript unit and integration tests
- Jest for JavaScript and TypeScript test suites
- Playwright for browser-driven end-to-end tests
- API integration tests for auth, validation, and database writes

Deployment and CI/CD
~~~~~~~~~~~~~~~~~~~~

Deployment should be repeatable and observable.

- Docker for packaging services consistently
- GitHub Actions for tests, checks, and deployment workflows
- Railway, Render, and Fly.io for hosted app deployment
- Health checks and rollback plans for production releases

Final Checklist
---------------

- API framework selected
- Authentication configured
- Authorization rules defined
- Validation added at request boundaries
- Database selected and modeled
- ORM or query layer selected
- Environment variables documented
- Secrets stored outside Git
- File storage configured
- Caching strategy defined
- Background jobs moved out of request handlers
- Logging added
- Monitoring and alerting configured
- API docs published
- Unit, integration, and API tests added
- CI/CD pipeline configured
- Deployment target selected
- Health checks and rollback path ready

Related Guides
--------------

- :doc:`Production Launch Checklist <production_launch_checklist>`
- :doc:`API <api>`
- :doc:`REST API Design Patterns <rest_api_design_patterns>`
- :doc:`Database <../system_analysis_and_design/database>`
- :doc:`PostgreSQL <../postgres/index>`
- :doc:`Authentication <../authentication/index>`
- :doc:`Docker <../devops/docker>`
- :doc:`Server Health Checks <../devops/server_health_checks>`
