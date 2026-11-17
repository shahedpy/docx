.. _server-driven-ui:

=========================
Server-Driven UI (SDUI)
=========================

.. figure:: assets/server-driven-ui-architecture.svg
   :alt: A Django REST Framework backend delivers structured JSON component trees over HTTP to a Flutter mobile application. The client deserializes the payload and uses a recursive UiRenderer widget engine to construct native Column, Text, Card, and Button widgets while safely falling back to SizedBox.shrink for unsupported types.
   :align: center
   :width: 100%
   :class: topic-infographic

   A backend-driven component schema dynamically directs native client rendering and actions.

Overview
--------

Server-Driven UI (SDUI) is an architectural pattern where the backend server
determines the structure, layout, content, and interactive actions of client
interfaces. Instead of shipping static screens compiled into client binaries,
the client acts as an intelligent rendering engine that parses structured
JSON payloads and instantiates native platform widgets dynamically.

This approach addresses a fundamental constraint in mobile and multi-platform
development: native application releases depend on third-party app store review
processes (Apple App Store, Google Play Store), creating multi-day release
latencies for simple interface updates, seasonal promotions, or experimental
layouts.

Core Advantages
~~~~~~~~~~~~~~~

- **Instant Zero-Deployment Updates**: Modify screen hierarchy, copy, card
  ordering, and visual components directly on the backend without requiring
  users to download an app update.
- **Cross-Platform Uniformity**: iOS, Android, and web clients consume the same
  JSON contract, ensuring visual parity and reducing duplicated layout logic.
- **Dynamic Experimentation and A/B Testing**: Serve distinct layout trees to
  different user segments or cohorts on the server without shipping competing
  hardcoded views inside client builds.
- **Operational Rollback Safety**: If a newly published banner or component
  introduces layout issues, backend teams can immediately revert the JSON
  response to eliminate the issue globally in real time.

When to Use Server-Driven UI
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - Well-Suited for SDUI
     - Poor Fit for SDUI
   * - E-commerce home screens and campaign feeds
     - High-frequency gesture-driven tools (e.g., photo editors, canvas drawing)
   * - Dynamic user dashboards and onboarding flows
     - Offline-first standalone utilities (e.g., calculators, local notes)
   * - Multi-step checkout funnels and dynamic forms
     - High-performance 60/120 FPS games and physics simulations
   * - Content-heavy landing pages with frequent promotions
     - Core navigation shells (e.g., root tabs, OS system bars)

Architecture and Request Lifecycle
----------------------------------

In a Server-Driven UI architecture, the client delegates layout composition to
the server while retaining ownership of native rendering, platform styling, and
lifecycle state.

1. **Client Request**: The mobile application initializes or refreshes a screen
   by dispatching an HTTP GET request to the backend endpoint (e.g.,
   ``/api/ui/home/``).
2. **Backend Composition**: The backend retrieves domain data, applies user
   targeting, A/B test parameters, or tenant permissions, and serializes a
   hierarchical JSON component tree.
3. **Payload Transport**: The server returns the JSON document with appropriate
   cache headers (``ETag``, ``Cache-Control``).
4. **Client Deserialization**: The mobile network layer (e.g., ``UiService`` in
   Flutter) validates the HTTP response, handles errors and timeouts, and
   deserializes the payload into in-memory dictionaries.
5. **Recursive Tree Traversal**: The client rendering engine (e.g.,
   ``UiRenderer``) inspects each node's ``type`` attribute, mapping container
   nodes to layout widgets (e.g., ``Column``) and leaf nodes to display widgets
   (e.g., ``Text``, ``Card``, ``ElevatedButton``).
6. **Action Dispatch**: When a user taps an interactive element, the client
   intercepts the declared ``action`` token (e.g., ``show_message``) and executes
   the corresponding native handler (such as displaying a ``SnackBar``, opening a
   modal, or navigating to a sub-route).

Component Schema Design
-----------------------

A robust SDUI implementation requires a strict, deterministic schema contract.
Nodes are grouped into three primary categories:

- **Container Nodes**: Nodes that hold and position other components
  (``column``, ``row``, ``grid``, ``stack``). These nodes contain a
  ``children`` array of child node objects.
- **Leaf Nodes**: Pure presentation components that render textual or visual
  elements (``text``, ``card``, ``image``, ``divider``).
- **Interactive Nodes**: Components that accept user input and trigger
  actions (``button``, ``text_input``, ``switch``).

JSON Contract Example
~~~~~~~~~~~~~~~~~~~~~

Below is the canonical JSON component tree delivered by the backend endpoint:

.. code-block:: json

   {
     "type": "column",
     "children": [
       {
         "type": "text",
         "value": "Welcome to My Dynamic App",
         "fontSize": 28
       },
       {
         "type": "card",
         "title": "Dashboard",
         "description": "This card is coming from Django DRF."
       },
       {
         "type": "button",
         "label": "Click Me",
         "action": "show_message"
       }
     ]
   }

Backend Implementation with Django REST Framework
-------------------------------------------------

The backend server constructs and serves the component hierarchy. Using
Django and Django REST Framework (DRF), views can return structured layout
definitions tailored to requests.

URL Routing
~~~~~~~~~~~

Register the UI endpoint in the Django URL configuration:

.. code-block:: python

   # config/urls.py
   from django.contrib import admin
   from django.urls import include, path

   urlpatterns = [
       path("admin/", admin.site.urls),
       path("api/", include("api.urls")),
   ]

.. code-block:: python

   # api/urls.py
   from django.urls import path
   from .views import HomeScreenAPIView

   urlpatterns = [
       path("ui/home/", HomeScreenAPIView.as_view(), name="ui-home"),
   ]

API View Implementation
~~~~~~~~~~~~~~~~~~~~~~~

The API view encapsulates layout assembly and dynamic child generation:

.. code-block:: python

   # api/views.py
   from rest_framework.response import Response
   from rest_framework.views import APIView


   class HomeScreenAPIView(APIView):
       """
       Delivers the server-driven UI configuration for the home dashboard.
       """

       def get(self, request):
           ui_payload = {
               "type": "column",
               "children": [
                   {
                       "type": "text",
                       "value": "Welcome to My Dynamic App",
                       "fontSize": 28,
                   },
                   {
                       "type": "card",
                       "title": "Dashboard",
                       "description": "This card is coming from Django DRF.",
                   },
                   {
                       "type": "button",
                       "label": "Click Me",
                       "action": "show_message",
                   },
               ],
           }
           return Response(ui_payload)

In production systems, this payload is dynamically assembled by querying
database models, user preferences, feature flags, or CMS entries rather than
being hardcoded.

Mobile Client Implementation with Flutter
-----------------------------------------

The Flutter client contains three distinct architectural layers:

1. **Network Service Layer** (``UiService``): Manages HTTP transport, timeouts,
   and JSON parsing.
2. **Screen Orchestrator Layer** (``HomeScreen`` with ``FutureBuilder``):
   Coordinates async state transitions (loading, error, content, and refresh).
3. **Recursive Rendering Engine** (``UiRenderer``): Maps component dictionaries
   to native Flutter widgets.

Network Service
~~~~~~~~~~~~~~~

The service queries the backend with a defined timeout and explicit HTTP status
validation:

.. code-block:: dart

   // lib/services/ui_service.dart
   import 'dart:convert';
   import 'package:http/http.dart' as http;

   class UiService {
     static const String baseUrl = 'http://10.0.2.2:8000'; // Android emulator host alias

     static Future<Map<String, dynamic>> getHomeScreen() async {
       final uri = Uri.parse('$baseUrl/api/ui/home/');

       final response = await http
           .get(uri, headers: {'Accept': 'application/json'})
           .timeout(const Duration(seconds: 10));

       if (response.statusCode != 200) {
         throw Exception('Failed to load UI: ${response.statusCode}');
       }

       return jsonDecode(response.body) as Map<String, dynamic>;
     }
   }

Screen Orchestration and State
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The screen widget uses a ``FutureBuilder`` to manage loading indicators, error
states, and on-demand refresh triggers:

.. code-block:: dart

   // lib/main.dart
   import 'package:flutter/material.dart';
   import 'services/ui_service.dart';
   import 'widgets/ui_renderer.dart';

   void main() {
     runApp(const MyApp());
   }

   class MyApp extends StatelessWidget {
     const MyApp({super.key});

     @override
     Widget build(BuildContext context) {
       return MaterialApp(
         title: 'SDUI Practice',
         debugShowCheckedModeBanner: false,
         theme: ThemeData(
           colorScheme: ColorScheme.fromSeed(seedColor: Colors.deepPurple),
           useMaterial3: true,
         ),
         home: const HomeScreen(),
       );
     }
   }

   class HomeScreen extends StatefulWidget {
     const HomeScreen({super.key});

     @override
     State<HomeScreen> createState() => _HomeScreenState();
   }

   class _HomeScreenState extends State<HomeScreen> {
     late Future<Map<String, dynamic>> screenFuture;

     @override
     void initState() {
       super.initState();
       screenFuture = UiService.getHomeScreen();
     }

     void refreshScreen() {
       setState(() {
         screenFuture = UiService.getHomeScreen();
       });
     }

     @override
     Widget build(BuildContext context) {
       return Scaffold(
         appBar: AppBar(
           title: const Text('SDUI Practice'),
           actions: [
             IconButton(
               icon: const Icon(Icons.refresh),
               tooltip: 'Refresh Screen',
               onPressed: refreshScreen,
             ),
           ],
         ),
         body: FutureBuilder<Map<String, dynamic>>(
           future: screenFuture,
           builder: (context, snapshot) {
             if (snapshot.connectionState != ConnectionState.done) {
               return const Center(child: CircularProgressIndicator());
             }

             if (snapshot.hasError) {
               return Center(child: Text('Error: ${snapshot.error}'));
             }

             if (!snapshot.hasData) {
               return const Center(child: Text('No UI configuration available'));
             }

             return SafeArea(
               child: SingleChildScrollView(
                 padding: const EdgeInsets.all(16),
                 child: UiRenderer(config: snapshot.data!),
               ),
             );
           },
         ),
       );
     }
   }

Recursive Component Renderer Engine
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The core of SDUI on Flutter is the recursive widget renderer. When a container
node (such as ``column``) is encountered, the renderer maps each child object
back through ``UiRenderer``:

.. code-block:: dart

   // lib/widgets/ui_renderer.dart
   import 'package:flutter/material.dart';

   class UiRenderer extends StatelessWidget {
     final Map<String, dynamic> config;

     const UiRenderer({
       super.key,
       required this.config,
     });

     @override
     Widget build(BuildContext context) {
       switch (config['type']) {
         case 'column':
           final children = config['children'] as List? ?? [];

           return Column(
             mainAxisSize: MainAxisSize.min,
             crossAxisAlignment: CrossAxisAlignment.start,
             children: children.map((item) {
               return Padding(
                 padding: const EdgeInsets.only(bottom: 12),
                 child: UiRenderer(
                   config: Map<String, dynamic>.from(item as Map),
                 ),
               );
             }).toList(),
           );

         case 'text':
           return Text(
             config['value'] as String? ?? '',
             style: TextStyle(
               fontSize: (config['fontSize'] as num?)?.toDouble() ?? 16,
             ),
           );

         case 'card':
           return Card(
             child: Padding(
               padding: const EdgeInsets.all(16),
               child: Column(
                 crossAxisAlignment: CrossAxisAlignment.start,
                 children: [
                   Text(
                     config['title'] as String? ?? '',
                     style: Theme.of(context).textTheme.titleLarge,
                   ),
                   const SizedBox(height: 8),
                   Text(config['description'] as String? ?? ''),
                 ],
               ),
             ),
           );

         case 'button':
           return ElevatedButton(
             onPressed: config['action'] == 'show_message'
                 ? () {
                     ScaffoldMessenger.of(context).showSnackBar(
                       const SnackBar(
                         content: Text('Hello from Django SDUI!'),
                       ),
                     );
                   }
                 : null,
             child: Text(config['label'] as String? ?? ''),
           );

         default:
           // Safe fallback: ignores unrecognized widget types without crashing
           return const SizedBox.shrink();
       }
     }
   }

Action Dispatching and Event Handling
-------------------------------------

In production SDUI architectures, actions should not be hardcoded inside
widget build methods. Instead, separate UI rendering from action dispatching
using an event coordinator or dispatcher pattern.

Action Payload Structure
~~~~~~~~~~~~~~~~~~~~~~~~

Standardize action payloads with an action identifier and contextual parameters:

.. code-block:: json

   {
     "type": "button",
     "label": "View Order",
     "action": {
       "type": "navigate",
       "target": "/orders/detail",
       "params": { "orderId": 4821 }
     }
   }

Action Whitelisting and Security
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Because action tokens originate from remote API responses, clients must enforce
strict whitelisting to prevent unauthorized deep links, arbitrary external URL
navigation, or state tampering:

.. code-block:: dart

   void handleAction(BuildContext context, Map<String, dynamic> actionData) {
     final actionType = actionData['type'] as String?;
     switch (actionType) {
       case 'navigate':
         final target = actionData['target'] as String?;
         if (isValidInternalRoute(target)) {
           Navigator.of(context).pushNamed(target!, arguments: actionData['params']);
         }
         break;

       case 'snack_bar':
         final message = actionData['message'] as String? ?? '';
         ScaffoldMessenger.of(context).showSnackBar(
           SnackBar(content: Text(message)),
         );
         break;

       default:
         debugPrint('Unsupported action type: $actionType');
     }
   }

Schema Evolution and Version Compatibility
------------------------------------------

A primary risk in SDUI is version skew: older app versions installed on user
devices communicating with an evolving backend. Without defensive handling,
introducing a new component type on the server can crash legacy clients.

Defensive Design Principles
~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **The Unknown Component Fallback Rule**:
   The client switch statement must always provide a safe default branch
   (such as ``return const SizedBox.shrink();``). Unrecognized widgets are
   silently omitted rather than throwing uncaught exceptions.
2. **Client Capability Headers**:
   Clients should send their app version and supported component capabilities
   in HTTP request headers:

   .. code-block:: http

      GET /api/ui/home/ HTTP/1.1
      Host: api.example.com
      X-App-Version: 2.4.0
      X-Supported-Widgets: column,row,text,card,button

   The backend uses these headers to conditionally omit or polyfill newer
   components for legacy clients.
3. **Additive Schema Changes**:
   Never remove or rename existing attributes. Add optional new attributes with
   sensible client-side defaults.
4. **Endpoint Versioning**:
   When breaking layout models or structural assumptions are unavoidable,
   introduce a new versioned route (e.g., ``/api/v2/ui/home/``).

Performance, Caching, and Resilience
------------------------------------

Because the UI tree is delivered over the network, latency and offline
resilience are critical concerns.

HTTP Caching and ETags
~~~~~~~~~~~~~~~~~~~~~~

Configure the backend to return standard HTTP caching headers. If the layout has
not changed since the last fetch, the server returns ``304 Not Modified``,
saving bandwidth and CPU cycles:

.. code-block:: python

   from django.utils.decorators import method_decorator
   from django.views.decorators.http import condition


   def home_screen_etag(request, *args, **kwargs):
       return "ui-home-v1.0"  # Generated based on layout revision hash


   @method_decorator(condition(etag_func=home_screen_etag), name="dispatch")
   class HomeScreenAPIView(APIView):
       # View implementation...
       pass

Local Disk Caching for Offline Launch
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To prevent empty screens when opening the app without an active internet
connection, cache the last successfully parsed JSON response to device storage
(e.g., ``SharedPreferences`` or SQLite). On launch, render the cached
configuration immediately while fetching the latest tree in the background.

Image and Asset Strategy
~~~~~~~~~~~~~~~~~~~~~~~~

Never send raw binary image data inside the SDUI JSON payload. Provide remote
asset URLs and let the client manage image caching using dedicated libraries
(such as ``cached_network_image`` in Flutter).

Verification and Testing
------------------------

Backend Contract Test
~~~~~~~~~~~~~~~~~~~~~

Verify that the Django REST Framework endpoint produces the expected component
hierarchy:

.. code-block:: python

   # api/tests.py
   from django.test import TestCase
   from rest_framework.test import APIClient


   class HomeScreenSDUITest(TestCase):
       def setUp(self):
           self.client = APIClient()

       def test_home_screen_returns_valid_sdui_tree(self):
           response = self.client.get("/api/ui/home/")
           self.assertEqual(response.status_code, 200)

           data = response.json()
           self.assertEqual(data.get("type"), "column")
           self.assertIn("children", data)

           children = data["children"]
           self.assertGreaterEqual(len(children), 1)

           types = [child.get("type") for child in children]
           self.assertIn("text", types)
           self.assertIn("card", types)
           self.assertIn("button", types)

Flutter Widget Test
~~~~~~~~~~~~~~~~~~~

Verify that the ``UiRenderer`` accurately instantiates widgets and safely
handles unrecognized components:

.. code-block:: dart

   // test/widget_test.dart
   import 'package:flutter/material.dart';
   import 'package:flutter_test/flutter_test.dart';
   import 'package:sdui/widgets/ui_renderer.dart';

   void main() {
     testWidgets('UiRenderer renders text and card correctly', (tester) async {
       final config = {
         'type': 'column',
         'children': [
           {'type': 'text', 'value': 'Hello SDUI', 'fontSize': 20},
           {'type': 'card', 'title': 'Test Card', 'description': 'Description text'},
         ],
       };

       await tester.pumpWidget(
         MaterialApp(
           home: Scaffold(
             body: UiRenderer(config: config),
           ),
         ),
       );

       expect(find.text('Hello SDUI'), findsOneWidget);
       expect(find.text('Test Card'), findsOneWidget);
       expect(find.text('Description text'), findsOneWidget);
     });

     testWidgets('UiRenderer gracefully ignores unknown widget types', (tester) async {
       final config = {
         'type': 'column',
         'children': [
           {'type': 'future_experimental_widget', 'data': 123},
           {'type': 'text', 'value': 'Fallback Succeeded'},
         ],
       };

       await tester.pumpWidget(
         MaterialApp(
           home: Scaffold(
             body: UiRenderer(config: config),
           ),
         ),
       );

       expect(find.text('Fallback Succeeded'), findsOneWidget);
     });
   }

Related Topics
--------------

- For Flutter CLI workflows, SDK setup, and HTTP client integration, see
  :doc:`Flutter <flutter>`.
- For standard interface structures and UI component hierarchies, see
  :doc:`Application Interface Components <components>`.
- For building reliable REST endpoints with Django, see
  :doc:`Django <../backend/django/index>`.
- For API contract design, versioning, and HTTP semantics, see
  :doc:`REST API Design Patterns <../backend/rest_api_design_patterns>`.
- For architectural system patterns including feature flags and service boundaries,
  see :doc:`Architecture Patterns <../system_analysis_and_design/architecture_patterns>`.
