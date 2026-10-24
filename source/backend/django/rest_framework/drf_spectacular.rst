.. _drf-spectacular:

OpenAPI 3 Documentation with drf-spectacular
============================================

.. figure:: assets/drf-spectacular-topic-map.svg
   :alt: drf-spectacular inspects Django REST Framework serializers, viewsets, and models to generate an OpenAPI 3.0 specification for interactive Swagger UI, ReDoc, and CI contract validation.
   :align: center
   :width: 100%
   :class: topic-infographic

   AutoSchema inspects views and serializers, builds OpenAPI 3, and feeds interactive UIs and CI validation.

Overview
--------

``drf-spectacular`` is the standard OpenAPI 3.0 schema generation library for
Django REST Framework (DRF). It replaces legacy OpenAPI 2.0 / Swagger tools
such as ``drf-yasg`` and ``django-rest-swagger``, providing native support for
OpenAPI 3.0+ features including modular component schemas, request and
response body separation, complex parameter schemas, and multi-authentication
flows.

Key capabilities include:

- **Automated AST and Reflection Inspection**: Inspects DRF ViewSets, generic
  views, serializers, validators, model constraints, and field ``help_text``
  with zero required boilerplate.
- **Interactive API Explorers**: Ships built-in views for Swagger UI (with
  interactive *Try It Out* testing) and ReDoc (clean three-panel documentation).
- **Offline Self-Hosted Assets**: Supports ``drf-spectacular-sidecar`` to bundle
  all Swagger UI and ReDoc JavaScript and CSS assets locally, eliminating
  external CDN dependencies in air-gapped or strict Content Security Policy
  (CSP) environments.
- **Static Schema Generation & CI Gates**: Exposes the ``manage.py spectacular``
  command to dump static schema files (YAML/JSON) and enforce schema validity
  with ``--fail-on-warn`` in continuous integration pipelines.
- **Frontend Code Generation**: Emits strict OpenAPI 3 schemas ready for
  client SDK generators such as ``openapi-typescript`` or OpenAPI Generator.

Prerequisites
-------------

- Python 3.10+
- Django 4.2+ or 5.x
- Django REST Framework 3.14+
- An activated virtual environment with a working DRF application

Installation and Registration
-----------------------------

Install ``drf-spectacular`` from PyPI. To bundle Swagger UI and ReDoc static
assets locally without external CDN requests, include the optional sidecar:

.. code-block:: bash

   pip install drf-spectacular
   # Optional: include self-hosted Swagger UI and ReDoc static assets
   pip install "drf-spectacular[sidecar]"

Add ``drf_spectacular`` (and ``drf_spectacular_sidecar`` if installed) to
``INSTALLED_APPS`` in your Django settings:

.. code-block:: python

   # settings.py
   INSTALLED_APPS = [
       # ...
       'django.contrib.staticfiles',
       'rest_framework',
       'drf_spectacular',
       'drf_spectacular_sidecar',  # Optional: self-hosted Swagger/ReDoc assets
       # Your project applications
       'apps.accounts',
       'apps.billing',
   ]

Configure DRF to use ``drf-spectacular`` as its default schema generator class:

.. code-block:: python

   # settings.py
   REST_FRAMEWORK = {
       'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
       'DEFAULT_AUTHENTICATION_CLASSES': [
           'rest_framework_simplejwt.authentication.JWTAuthentication',
           'rest_framework.authentication.SessionAuthentication',
       ],
       'DEFAULT_PERMISSION_CLASSES': [
           'rest_framework.permissions.IsAuthenticated',
       ],
   }

Configuration in Settings
-------------------------

Define ``SPECTACULAR_SETTINGS`` in ``settings.py`` to configure metadata,
security schemes, component separation, and UI behavior:

.. code-block:: python

   # settings.py
   SPECTACULAR_SETTINGS = {
       'TITLE': 'Acme Enterprise API',
       'DESCRIPTION': (
           'Production REST API with token authentication, tenant isolation, '
           'and transactional contract management.'
       ),
       'VERSION': '1.0.0',
       'SERVE_INCLUDE_SCHEMA': False,

       # Separate input and output schemas so write-only fields (e.g. passwords)
       # do not appear in responses, and read-only fields (e.g. id, created_at)
       # do not appear in request bodies.
       'COMPONENT_SPLIT_REQUEST': True,

       # Use self-hosted sidecar assets instead of public CDNs
       'SWAGGER_UI_DIST': 'SIDECAR',
       'SWAGGER_UI_FAVICON_HREF': 'SIDECAR',
       'REDOC_DIST': 'SIDECAR',

       # Swagger UI interactive settings
       'SWAGGER_UI_SETTINGS': {
           'deepLinking': True,
           'persistAuthorization': True,
           'displayOperationId': False,
           'displayRequestDuration': True,
           'filter': True,
           'defaultModelsExpandDepth': 2,
           'defaultModelExpandDepth': 2,
       },

       # Semantic endpoint grouping tags
       'TAGS': [
           {'name': 'Authentication', 'description': 'Token pair issuance and refresh'},
           {'name': 'Accounts', 'description': 'User profiles and organization memberships'},
           {'name': 'Contracts', 'description': 'Contract management and share validation'},
       ],

       # Prepend server URLs or configure security schemes if not auto-detected
       'SCHEMA_PATH_PREFIX': r'/api/v[0-9]+',
   }

Routing Schema and UI Endpoints
-------------------------------

Expose the OpenAPI raw schema endpoint and interactive documentation views in
your root ``urls.py``. In production environments, protect the documentation
routes using Django permission classes or access decorators.

.. code-block:: python

   # urls.py
   from django.contrib import admin
   from django.urls import include, path
   from rest_framework import permissions
   from drf_spectacular.views import (
       SpectacularAPIView,
       SpectacularRedocView,
       SpectacularSwaggerView,
   )

   urlpatterns = [
       path('admin/', admin.site.urls),
       path('api/v1/', include('apps.billing.urls')),

       # Raw OpenAPI 3 schema download (YAML by default; pass ?format=json for JSON)
       path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

       # Interactive Swagger UI (with 'Try It Out' live requests)
       path(
           'api/schema/swagger-ui/',
           SpectacularSwaggerView.as_view(url_name='schema'),
           name='swagger-ui',
       ),

       # ReDoc three-panel technical reference
       path(
           'api/schema/redoc/',
           SpectacularRedocView.as_view(url_name='schema'),
           name='redoc',
       ),
   ]

To restrict access in production environments (e.g. staff-only):

.. code-block:: python

   path(
       'api/schema/swagger-ui/',
       SpectacularSwaggerView.as_view(
           url_name='schema',
           permission_classes=[permissions.IsAdminUser],
       ),
       name='swagger-ui',
   ),

Decorating Views with @extend_schema
------------------------------------

Use ``@extend_schema`` to document summary descriptions, request bodies, custom
query parameters, status code responses, and mock examples.

Method Decoration for APIView and @api_view
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from rest_framework import status
   from rest_framework.response import Response
   from rest_framework.views import APIView
   from drf_spectacular.utils import OpenApiExample, OpenApiParameter, extend_schema
   from drf_spectacular.types import OpenApiTypes
   from .serializers import ContractSerializer, ContractCreateSerializer

   class ContractListCreateAPIView(APIView):

       @extend_schema(
           summary="List active contracts",
           description="Returns a paginated list of contracts filtered by status and tenant.",
           tags=["Contracts"],
           parameters=[
               OpenApiParameter(
                   name="status",
                   type=OpenApiTypes.STR,
                   location=OpenApiParameter.QUERY,
                   description="Filter by contract lifecycle status",
                   enum=["draft", "active", "completed", "terminated"],
                   required=False,
               ),
               OpenApiParameter(
                   name="min_value",
                   type=OpenApiTypes.DECIMAL,
                   location=OpenApiParameter.QUERY,
                   description="Minimum contract value in USD",
                   required=False,
               ),
           ],
           responses={
               200: ContractSerializer(many=True),
               401: OpenApiTypes.OBJECT,
           },
       )
       def get(self, request):
           contracts = Contract.objects.filter(tenant=request.user.tenant)
           serializer = ContractSerializer(contracts, many=True)
           return Response(serializer.data)

       @extend_schema(
           summary="Create a new contract",
           description="Creates a new contract record and initializes contractor shares.",
           tags=["Contracts"],
           request=ContractCreateSerializer,
           responses={
               201: ContractSerializer,
               400: OpenApiTypes.OBJECT,
           },
           examples=[
               OpenApiExample(
                   "Valid Contract Creation Payload",
                   value={
                       "title": "Subsea Pipeline Modernization",
                       "client_code": "CL-8902",
                       "total_value": "1250000.00",
                       "start_date": "2026-11-01",
                   },
                   request_only=True,
               ),
           ],
       )
       def post(self, request):
           serializer = ContractCreateSerializer(data=request.data)
           serializer.is_valid(raise_exception=True)
           instance = serializer.save(tenant=request.user.tenant)
           return Response(ContractSerializer(instance).data, status=status.HTTP_201_CREATED)

ViewSet Decoration with @extend_schema_view
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When using DRF ``ModelViewSet`` or ``ReadOnlyModelViewSet``, decorate standard
actions (``list``, ``retrieve``, ``create``, ``update``, ``partial_update``,
``destroy``) or custom ``@action`` endpoints using ``@extend_schema_view``:

.. code-block:: python

   from rest_framework import viewsets
   from rest_framework.decorators import action
   from rest_framework.response import Response
   from drf_spectacular.utils import extend_schema, extend_schema_view
   from .models import Contract
   from .serializers import ContractSerializer, ContractShareAllocationSerializer

   @extend_schema_view(
       list=extend_schema(
           summary="List organization contracts",
           tags=["Contracts"],
       ),
       retrieve=extend_schema(
           summary="Get contract details by ID",
           tags=["Contracts"],
       ),
       create=extend_schema(
           summary="Register a new contract",
           tags=["Contracts"],
       ),
   )
   class ContractViewSet(viewsets.ModelViewSet):
       queryset = Contract.objects.all()
       serializer_class = ContractSerializer

       @extend_schema(
           summary="Recalculate contractor share allocations",
           description="Validates that total contractor allocations sum to 100%.",
           tags=["Contracts"],
           request=ContractShareAllocationSerializer,
           responses={200: ContractSerializer},
       )
       @action(detail=True, methods=['post'], url_path='allocate-shares')
       def allocate_shares(self, request, pk=None):
           contract = self.get_object()
           serializer = ContractShareAllocationSerializer(data=request.data)
           serializer.is_valid(raise_exception=True)
           contract = serializer.save(contract=contract)
           return Response(ContractSerializer(contract).data)

Documenting Serializers and Custom Fields
-----------------------------------------

drf-spectacular automatically extracts field constraints (such as ``max_length``,
``min_value``, ``regex``, ``choices``, and ``help_text``) from Django model
definitions.

Typing SerializerMethodField
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A ``SerializerMethodField`` has no explicit type information. Without an
annotation, ``drf-spectacular`` emits a warning during schema generation and
types the field as ``Any``.

Use ``@extend_schema_field`` to provide explicit return types:

.. code-block:: python

   import math
   from rest_framework import serializers
   from drf_spectacular.utils import extend_schema_field
   from drf_spectacular.types import OpenApiTypes
   from .models import Article
   from .serializers import AuthorSummarySerializer

   class ArticleDetailSerializer(serializers.ModelSerializer):
       estimated_reading_minutes = serializers.SerializerMethodField()
       author_summary = serializers.SerializerMethodField()

       class Meta:
           model = Article
           fields = [
               'id',
               'title',
               'content',
               'estimated_reading_minutes',
               'author_summary',
               'created_at',
           ]

       @extend_schema_field(OpenApiTypes.INT)
       def get_estimated_reading_minutes(self, obj) -> int:
           word_count = len(obj.content.split())
           return max(1, math.ceil(word_count / 200))

       @extend_schema_field(AuthorSummarySerializer)
       def get_author_summary(self, obj):
           return AuthorSummarySerializer(obj.author).data

Authentication Integration (JWT and Sessions)
---------------------------------------------

When using ``rest_framework_simplejwt``, ``drf-spectacular`` automatically
discovers ``JWTAuthentication`` and renders the **Authorize** lock button in
Swagger UI.

Users can click **Authorize** in Swagger UI, enter ``Bearer <access_token>``,
and execute authorized requests directly in the browser:

.. code-block:: text

   Value: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...

To explicitly register token refresh and verification endpoints in Swagger:

.. code-block:: python

   # urls.py
   from django.urls import path
   from rest_framework_simplejwt.views import (
       TokenObtainPairView,
       TokenRefreshView,
       TokenVerifyView,
   )

   urlpatterns += [
       path('api/v1/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
       path('api/v1/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
       path('api/v1/auth/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
   ]

Command-Line Schema Generation & CI Validation
----------------------------------------------

Export the complete schema without running a development server:

.. code-block:: bash

   # Generate OpenAPI 3 YAML specification
   python manage.py spectacular --file schema.yml

   # Generate OpenAPI 3 JSON specification
   python manage.py spectacular --format json --file schema.json

Enforce Schema Quality in CI Pipelines
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Add schema validation to your continuous integration workflow (e.g. GitHub Actions).
The ``--fail-on-warn`` flag causes ``manage.py spectacular`` to exit with code
1 if any untyped serializer methods, ambiguous parameters, or unresolvable views
are detected:

.. code-block:: bash

   python manage.py spectacular --fail-on-warn --validate --file /dev/null

Generating Frontend TypeScript Contracts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Feed the exported ``schema.yml`` into ``openapi-typescript`` to maintain
synchronized, type-safe API client contracts in frontend web applications:

.. code-block:: bash

   # In frontend client project
   npx openapi-typescript ../backend/schema.yml -o src/types/api.d.ts

Verification
------------

1. **Verify Static Schema Compilation**:
   Run the static exporter with warning enforcement:

   .. code-block:: bash

      python manage.py spectacular --fail-on-warn --file schema.yml

   Confirm that the command exits cleanly without warnings and that ``schema.yml``
   contains valid OpenAPI 3 definitions.

2. **Verify Interactive Swagger UI**:
   Start the local development server:

   .. code-block:: bash

      python manage.py runserver

   Open ``http://127.0.0.1:8000/api/schema/swagger-ui/`` in your browser. Verify
   that all registered endpoints, tags, models, and authentication buttons render.

3. **Verify Interactive Test Request**:
   In Swagger UI, expand an authenticated endpoint, click **Authorize**, input
   a test JWT token, click **Try It Out**, and execute a request. Verify that the
   server returns a valid JSON response with the appropriate HTTP status.

4. **Verify ReDoc Reference**:
   Open ``http://127.0.0.1:8000/api/schema/redoc/`` to confirm the three-panel
   technical reference renders clean request/response schemas.

Troubleshooting
---------------

Unresolved SerializerMethodField Warning
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Symptom**: CLI or schema generation emits ``UserWarning: unable to resolve type hint for function "get_field_name". Please use @extend_schema_field``.
- **Cause**: DRF does not know the return type of a method field without runtime execution.
- **Solution**: Annotate the method with ``@extend_schema_field(OpenApiTypes.TYPE)`` or ``@extend_schema_field(TargetSerializer)``.

Broken Swagger Assets in Restricted Environments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Symptom**: Swagger UI or ReDoc displays blank pages or fails to load CSS/JS in corporate intranets or air-gapped environments.
- **Cause**: Browser Content Security Policy (CSP) blocks external CDNs (such as ``cdn.jsdelivr.net``).
- **Solution**: Install ``drf-spectacular-sidecar``, add ``'drf_spectacular_sidecar'`` to ``INSTALLED_APPS``, and set ``SWAGGER_UI_DIST: 'SIDECAR'`` and ``REDOC_DIST: 'SIDECAR'`` in ``SPECTACULAR_SETTINGS``.

Read-Only Fields Appearing in Request Payloads
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Symptom**: Read-only fields like ``id``, ``created_at``, or computed properties appear as editable parameters in Swagger UI POST/PUT request bodies.
- **Cause**: A single component schema is shared between requests and responses.
- **Solution**: Set ``'COMPONENT_SPLIT_REQUEST': True`` in ``SPECTACULAR_SETTINGS``. Spectacular will generate separate ``Request`` and ``Response`` schemas for each serializer.

CSRF Verification Failed in Swagger UI
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Symptom**: POST, PUT, or DELETE requests executed from Swagger UI return HTTP 403 Forbidden with ``{"detail": "CSRF Failed: CSRF cookie not set."}``.
- **Cause**: ``SessionAuthentication`` enforces Django's CSRF token check on mutating requests.
- **Solution**: Use Token or JWT Bearer authentication for API endpoints, or ensure the CSRF cookie is initialized and Swagger UI sends the ``X-CSRFToken`` header.

Related Topics
--------------

- :doc:`index`: Django REST Framework core serializers, validators, and patterns.
- :doc:`../index`: Django architecture, routing, settings, and project setup.
- :doc:`../../rest_api_design_patterns`: Resource modeling, status codes, and API guidelines.
- :doc:`../../api`: General API architecture and documentation standards.
- :doc:`../../../authentication/index`: Token vaults, JWT architecture, and authentication workflows.
