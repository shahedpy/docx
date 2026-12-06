=======
Flutter
=======

Version & Info
--------------

.. code-block:: bash

   dart --version # Displays the Dart SDK version and other related information.
   flutter --version # Displays the Flutter version and other related information.
   flutter doctor # Checks your environment and displays a report of the status of your Flutter installation, including any missing dependencies or issues that need to be addressed.
   flutter doctor -v # Provides a more detailed report of the status of your Flutter installation, including additional information about the tools and dependencies installed on your system.

Project Setup & Management
--------------------------

.. code-block:: bash
   
   flutter create my_app
   flutter create --platforms=android,ios,web my_app
   flutter channel
   flutter channel stable
   flutter upgrade
   flutter downgrade

Dependencies
------------

Use Flutter's package manager (Pub) to manage project dependencies:

.. code-block:: bash

   flutter pub get
   flutter pub upgrade
   flutter pub outdated
   flutter pub add PACKAGE_NAME
   flutter pub add http # Add a regular runtime dependency
   flutter pub add --dev flutter_lints # Add a development dependency
   flutter pub remove PACKAGE_NAME
   flutter pub cache repair
   flutter pub cache clear
   flutter pub cache add PACKAGE_NAME

.. _flutter-http-package:

HTTP Requests with the http Package
-----------------------------------

The official Dart ``http`` package provides composable Future-based utilities
for sending HTTP requests, parsing server responses, and communicating with
REST APIs.

Add the package to the project:

.. code-block:: bash

   flutter pub add http

This declares the dependency in ``pubspec.yaml``:

.. code-block:: yaml

   dependencies:
     flutter:
       sdk: flutter
     http: ^1.2.2

Platform Permissions & Network Security
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Operating systems restrict outgoing network traffic and cleartext (unencrypted HTTP)
connections by default. Configure permissions and transport security for your
target platforms:

- **Android (``android/app/src/main/AndroidManifest.xml``)**:
  Declare the internet permission directly inside the ``<manifest>`` tag. To allow
  unencrypted HTTP traffic during local development (Android 9+ blocks cleartext
  traffic by default), set ``android:usesCleartextTraffic="true"`` on the
  ``<application>`` tag:

  .. code-block:: xml

     <manifest xmlns:android="http://schemas.android.com/apk/res/android">
         <uses-permission android:name="android.permission.INTERNET" />

         <application
             android:label="my_app"
             android:usesCleartextTraffic="true">
             <!-- Application components -->
         </application>
     </manifest>

  .. note::

     Only enable ``android:usesCleartextTraffic="true"`` when connecting to local
     or development servers that do not support HTTPS. Production apps should
     always communicate over encrypted HTTPS endpoints.

- **iOS (``ios/Runner/Info.plist``)**:
  Apple Transport Security (ATS) blocks insecure HTTP connections by default.
  To allow plain HTTP requests during local development or testing against a local
  server, add the ``NSAppTransportSecurity`` dictionary inside the main ``<dict>``
  tag in ``ios/Runner/Info.plist``:

  .. code-block:: xml

     <key>NSAppTransportSecurity</key>
     <dict>
         <key>NSAllowsArbitraryLoads</key>
         <true/>
     </dict>

  .. warning::

     App Store review may require justification or reject apps with global
     ``NSAllowsArbitraryLoads`` enabled in production releases. Use HTTPS for
     production builds.

- **macOS (``macos/Runner/*.entitlements``)**:
  Flutter desktop on macOS runs inside an App Sandbox. Enable client network access
  in both ``macos/Runner/DebugProfile.entitlements`` and
  ``macos/Runner/Release.entitlements``:

  .. code-block:: xml

     <key>com.apple.security.network.client</key>
     <true/>

Core Requests and JSON Parsing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Import ``package:http/http.dart`` with a namespace prefix and ``dart:convert``
for JSON serialization:

.. code-block:: dart

   import 'dart:convert';
   import 'package:http/http.dart' as http;

GET Request
^^^^^^^^^^^

Send a GET request, verify the HTTP status code, and deserialize the JSON body:

.. code-block:: dart

   Future<Map<String, dynamic>> fetchItem(int id) async {
     final url = Uri.parse('https://api.example.com/items/$id');
     final response = await http.get(
       url,
       headers: {
         'Accept': 'application/json',
       },
     ).timeout(const Duration(seconds: 10));

     if (response.statusCode == 200) {
       return jsonDecode(response.body) as Map<String, dynamic>;
     } else {
       throw Exception('Failed to load item: ${response.statusCode}');
     }
   }

POST Request
^^^^^^^^^^^^

Encode a Dart map as JSON and include the ``Content-Type`` header:

.. code-block:: dart

   Future<Map<String, dynamic>> createItem(Map<String, dynamic> data) async {
     final url = Uri.parse('https://api.example.com/items');
     final response = await http.post(
       url,
       headers: {
         'Content-Type': 'application/json; charset=UTF-8',
         'Accept': 'application/json',
       },
       body: jsonEncode(data),
     ).timeout(const Duration(seconds: 10));

     if (response.statusCode == 201 || response.statusCode == 200) {
       return jsonDecode(response.body) as Map<String, dynamic>;
     } else {
       throw Exception('Failed to create item: ${response.statusCode}');
     }
   }

Connection Reuse with http.Client
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When executing multiple requests against the same origin, instantiate a shared
``http.Client`` to reuse persistent TCP connections rather than opening and
closing sockets on every call. Close the client when finished:

.. code-block:: dart

   Future<void> fetchDashboardData() async {
     final client = http.Client();
     try {
       final userRes = await client.get(Uri.parse('https://api.example.com/user'));
       final statsRes = await client.get(Uri.parse('https://api.example.com/stats'));
       // Process responses...
     } finally {
       client.close();
     }
   }

Error Handling and Resilience
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Production networking must handle connectivity losses, server timeouts, and
malformed responses:

.. code-block:: dart

   import 'dart:async';
   import 'dart:io';

   try {
     final response = await http
         .get(Uri.parse('https://api.example.com/items'))
         .timeout(const Duration(seconds: 10));

     if (response.statusCode == 200) {
       final data = jsonDecode(response.body);
     } else {
       // Server returned a 4xx or 5xx HTTP response
       print('Server error: ${response.statusCode}');
     }
   } on SocketException {
     // Offline device, DNS failure, or connection refused
     print('No network connectivity');
   } on TimeoutException {
     // Request exceeded the timeout threshold
     print('Connection timed out');
   } on http.ClientException catch (e) {
     // HTTP transport failure
     print('Client error: $e');
   } on FormatException {
     // Failed to parse JSON response
     print('Invalid response format');
   }

Displaying Network Data in Widgets
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``FutureBuilder`` to bind asynchronous HTTP calls to widget trees while
handling loading, error, and completed states:

.. code-block:: dart

   class ItemDetailScreen extends StatelessWidget {
     final int itemId;

     const ItemDetailScreen({super.key, required this.itemId});

     @override
     Widget build(BuildContext context) {
       return Scaffold(
         appBar: AppBar(title: const Text('Item Detail')),
         body: FutureBuilder<Map<String, dynamic>>(
           future: fetchItem(itemId),
           builder: (context, snapshot) {
             if (snapshot.connectionState == ConnectionState.waiting) {
               return const Center(child: CircularProgressIndicator());
             }
             if (snapshot.hasError) {
               return Center(child: Text('Error: ${snapshot.error}'));
             }
             if (snapshot.hasData) {
               final item = snapshot.data!;
               return ListTile(
                 title: Text(item['name'] as String? ?? 'Unnamed'),
                 subtitle: Text(item['description'] as String? ?? ''),
               );
             }
             return const Center(child: Text('No data found'));
           },
         ),
       );
     }
   }

References:

- `http package on pub.dev <https://pub.dev/packages/http>`__
- `Fetch data from the internet (Flutter Docs) <https://docs.flutter.dev/cookbook/networking/fetch-data>`__
- `Send data to the internet (Flutter Docs) <https://docs.flutter.dev/cookbook/networking/send-data>`__

Firebase Setup
--------------

Use FlutterFire when a Flutter app needs Firebase services such as
Authentication, Cloud Firestore, Realtime Database, Cloud Messaging,
Crashlytics, or Remote Config.

Install the Firebase CLI and FlutterFire CLI:

.. code-block:: bash

   npm install -g firebase-tools
   dart pub global activate flutterfire_cli

Configure Firebase from the Flutter project directory:

.. code-block:: bash

   firebase login
   flutter pub add firebase_core
   flutterfire configure

The configuration command generates ``lib/firebase_options.dart`` for the
selected platforms. Re-run it when adding a new platform or a Firebase product
that needs platform-specific configuration.

Initialize Firebase before using other Firebase plugins:

.. code-block:: dart

   import 'package:flutter/material.dart';
   import 'package:firebase_core/firebase_core.dart';
   import 'firebase_options.dart';

   Future<void> main() async {
     WidgetsFlutterBinding.ensureInitialized();
     await Firebase.initializeApp(
       options: DefaultFirebaseOptions.currentPlatform,
     );
     runApp(const MyApp());
   }

Common package examples:

.. code-block:: bash

   flutter pub add firebase_auth
   flutter pub add cloud_firestore
   flutter pub add firebase_messaging
   flutter pub add firebase_crashlytics

References:

- `Firebase for Flutter setup
  <https://firebase.google.com/docs/flutter/setup>`__

Hot Reload & Restart
--------------------

While ``flutter run`` is active in a terminal, press ``r`` for hot reload or
``R`` for hot restart. These are interactive keys, not shell commands. Reload
preserves state; restart reinitializes it. Some native or initialization changes
require stopping and rebuilding the application.

Devices & Emulators
----------------------------

.. code-block:: bash

   flutter emulators # Lists emulators available to Flutter.
   # --launch <emulator id> is used to launch an emulator by its id, which can be obtained from the list of available emulators using `flutter emulators`.
   flutter devices # Lists connected and emulated devices available to Flutter.

Testing & Analysis
------------------

.. code-block:: bash

   flutter test
   flutter analyze
   dart format .

Running & Building the App
--------------------------

.. figure:: assets/flutter-topic-map.svg
   :alt: Flutter project configuration supports Dart code, widget composition, state, and
         navigation. A device feedback loop uses run and hot reload during development. Release
         validation checks tests, analysis, version, production settings, and signing before
         Android/iOS artifacts are delivered to stores.
   :align: center
   :width: 100%
   :class: topic-infographic

   Iterate on devices before preparing signed release artifacts.

.. code-block:: bash

   flutter run # Run the app on the default (first available) connected or emulated device.
   # --release builds the app in release mode, which is optimized for performance and does not include debugging information. This is the mode you should use when distributing your app to users.
   # --debug builds the app in debug mode, which includes debugging information and is not optimized for performance. This is the default mode when running the app without specifying a build mode.
   # --profile builds the app in profile mode, which is optimized for performance and includes profiling information. This mode is useful for analyzing the performance of your app while still allowing you to debug it.
   # --flavor <flavor> is used to specify a custom build configuration, which can be defined in the project's build files (e.g., build.gradle for Android or Xcode project for iOS) when running the app.
   # --target <target file> is used to specify the main entry point file of the application, which defaults to lib/main.dart if not provided when running the app.
   # -d <device id> specifies the target device to run the app on (use `flutter devices` to get the device id).
   
   flutter build apk
   flutter build appbundle
   flutter build ios
   flutter build web
   flutter build windows
   flutter build macos
   flutter build linux
   # Builds normally default to release; use supported --debug or --profile flags when needed.
   # --flavor is used to specify a custom build configuration, which can be defined in the project's build files (e.g., build.gradle for Android or Xcode project for iOS).
   # --target is used to specify the main entry point file of the application, which defaults to lib/main.dart if not provided.

.. _flutter-app-release-checklist:

App Release Checklist
---------------------

Use this checklist before submitting a Flutter app to Google Play or the App
Store.

1. **Confirm the production environment.** Verify that the release
   configuration uses the production API URL and production service settings.
   Check for development values such as ``localhost``, staging domains, test
   credentials, debug flags, and sandbox payment configuration. Run a release
   build on a physical device and smoke-test sign-in, API requests, payments,
   notifications, and deep links that the app uses.

2. **Increase the version name and build number.** Update ``version`` in
   ``pubspec.yaml`` before every store upload. The value before ``+`` is the
   user-visible version name; the value after ``+`` is the internal build
   number.

   .. code-block:: yaml

      version: 1.4.0+42

   Flutter maps these values to Android ``versionName`` and ``versionCode`` and
   to the corresponding iOS version and build values. Ensure the build number
   is valid for a new upload and has not already been used for that release.

3. **Verify signing credentials.** For Android, confirm that
   ``android/key.properties`` references the correct JKS keystore, key alias,
   store password, and key password, and that the release Gradle configuration
   uses that signing configuration. Inspect the certificate without printing
   passwords:

   .. code-block:: bash

      keytool -list -v \
        -keystore /path/to/upload-keystore.jks \
        -alias YOUR_KEY_ALIAS

   Keep the JKS file and ``key.properties`` private and backed up. Do not commit
   either file or replace the upload key for an existing app without following
   the store's key-recovery process. For iOS, confirm the bundle identifier,
   distribution certificate, and provisioning profile in Xcode.

4. **Run the release checks.** Resolve analysis and test failures before
   producing the store artifacts.

   .. code-block:: bash

      flutter pub get
      flutter analyze
      flutter test

5. **Generate the Android App Bundle.** Build the signed production AAB, then
   upload it to the appropriate Google Play track. Use an internal testing track
   for final verification before promoting the release to production.

   .. code-block:: bash

      flutter build appbundle --release

   Flutter writes the bundle under
   ``build/app/outputs/bundle/release/``.

6. **Archive and distribute the iOS app.** Create the Xcode archive and IPA:

   .. code-block:: bash

      flutter build ipa --release

   Flutter writes the archive under ``build/ios/archive/`` and the IPA under
   ``build/ios/ipa/``. Open the archive in Xcode, select **Validate App**, fix
   any reported problems, and then select **Distribute App**. After the upload
   is processed in App Store Connect, verify the build through TestFlight.

7. **Write the release notes.** Summarize user-visible features, improvements,
   and bug fixes in clear language. Update the store listing, screenshots,
   privacy details, review notes, and reviewer test credentials when the
   release changes them. Never put production credentials in public release
   notes.

8. **Submit the release for review.** In Google Play Console, select the tested
   AAB, complete the release details, review warnings, and send the changes for
   review. In App Store Connect, select the processed build and complete all
   required metadata, click **Add for Review**, inspect the draft submission,
   and then click **Submit for Review**. Confirm that the resulting status shows
   that the submission is waiting for review.

References:

- `Build and release an Android app
  <https://docs.flutter.dev/deployment/android>`__
- `Build and release an iOS app
  <https://docs.flutter.dev/deployment/ios>`__
- `Submit an app to App Review
  <https://developer.apple.com/help/app-store-connect/manage-submissions-to-app-review/submit-an-app>`__

.. _flutter-in-app-updates:

In-App Updates
--------------

An in-app update lets an installed Flutter app prompt the user when a newer
store release is available. Follow the :ref:`flutter-app-release-checklist`
for signing and versioning before testing the update flow.

Android Update Flows
~~~~~~~~~~~~~~~~~~~~

The ``in_app_update`` package connects Flutter to Google's update API. Google
Play determines eligibility, downloads the release, and installs it. See
`Google Play In-App Updates
<https://developer.android.com/guide/playcore/in-app-updates>`__ and the
`in_app_update API reference
<https://pub.dev/documentation/in_app_update/latest/in_app_update/InAppUpdate-class.html>`__.

- **Flexible update.** Call ``checkForUpdate()`` and confirm that an update is
  available and ``flexibleUpdateAllowed`` is true. Call ``startFlexibleUpdate()``
  to open Google Play's consent prompt. The app stays usable during the download.
  When Play reports ``InstallStatus.downloaded``, offer a restart and call
  ``completeFlexibleUpdate()`` when the user accepts.
- **Immediate update.** Confirm that an update is available and
  ``immediateUpdateAllowed`` is true before calling ``performImmediateUpdate()``.
  Once the user accepts, Play presents a full-screen update and restarts the app
  after installation. This flow suits releases critical to the app's operation.

Check Play's status when the app launches or returns to the foreground during
an update so a completed download can still be installed after an interruption.
See `Google Play's update lifecycle guide
<https://developer.android.com/guide/playcore/in-app-updates/kotlin-java>`__.

Skyhawk Mobile Implementation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Skyhawk checks for flexible updates after the splash screen and from
**Check for update** in the user's profile. Both entry points share an
app-wide service. The update UI sits above the navigator, so users can change
screens while the download runs. Once the download finishes, users can choose
**Install and restart** or defer it.

Skyhawk uses ``in_app_update`` 5.0.0 to check availability and start downloads.
A small Kotlin bridge calls Play's ``completeUpdate()`` and passes success or
failure back to Dart. In 5.0.0, the plugin's Android handler leaves its own
``completeFlexibleUpdate()`` call pending. The bridge also listens for Play
status events so Skyhawk can pick up a download after the app reopens.

On iOS, Skyhawk uses ``upgrader`` to prompt the user and open the App Store
listing. The user installs the update through the App Store. See the
`upgrader package documentation <https://pub.dev/packages/upgrader>`__.

Verification with Internal App Sharing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Install a build that already includes the update flow through a Google Play
   Internal App Sharing link.
2. Upload a second build with the same application ID and a higher
   ``versionCode``. On the same device and Play account, open the new sharing
   link and leave the Play Store page without installing the newer build.
3. Open the older build. Confirm that the prompt appears, that navigation still
   works during the download, and that **Install and restart** relaunches the app
   on the newer build. Also verify that a downloaded update is still available
   after closing and reopening the app before installation.

If Play offers no update, check that the Play account has downloaded the app,
that both builds have the same application ID and signing key, and that the
shared build's ``versionCode`` is higher. See
`Google Play's in-app update testing guide
<https://developer.android.com/guide/playcore/in-app-updates/test>`__.

Cleaning & Repairing
--------------------

.. code-block:: bash

   flutter clean # Deletes the build/ and .dart_tool/ directories, which can help resolve build issues.
   flutter pub cache repair # Repairs the Pub cache by re-downloading all packages, which can help resolve issues with corrupted packages.
   flutter pub cache clear # Clears the Pub cache, which can help resolve issues with corrupted packages but will require re-downloading all packages when needed again.

Top Flutter Widgets
-------------------

- Container: A versatile widget that can be used for layout, styling, and positioning of child widgets.
- Row: A widget that arranges its children in a horizontal line.
- Column: A widget that arranges its children in a vertical line.
- Stack: A widget that allows you to stack its children on top of each other.
- Stacked: A widget that allows you to stack its children on top of each other, similar to Stack, but with additional features for controlling the layout and positioning of the children.
- ListView: A scrollable list of widgets that can be arranged vertically or horizontally.
- GridView: A scrollable grid of widgets that can be arranged in a two-dimensional layout.
- Scaffold: A widget that provides a basic structure for a screen, including an app bar, body, and floating action button.
- AppBar: A widget that provides a material design app bar, which typically contains a title and actions.
- Text: A widget that displays a string of text with a single style.
- Image: A widget that displays an image from various sources, such as assets, network, or file.
- Icon: A widget that displays a material design icon.
- ElevatedButton: A widget that represents a material design elevated button, which can be used for user interactions.
- TextField: A widget that allows the user to enter and edit text.
- GestureDetector: A widget that detects gestures, such as taps, drags, and swipes, and allows you to respond to them with custom behavior.
- FutureBuilder: A widget that builds itself based on the latest snapshot of interaction with a Future, which is useful for handling asynchronous data.
- StreamBuilder: A widget that builds itself based on the latest snapshot of interaction with a Stream, which is useful for handling real-time data.
- AnimatedContainer: A widget that automatically animates changes to its properties, such as size, color, and alignment, over a specified duration.
- Hero: A widget that provides a hero animation between two screens, allowing for smooth transitions of shared elements.
- CustomPaint: A widget that provides a canvas on which to draw custom graphics, allowing for highly customizable and complex visual designs.
- ClipRRect: A widget that clips its child using a rounded rectangle, which can be used to create rounded corners on images or other widgets.
- Opacity: A widget that makes its child partially transparent, allowing you to control the visibility of the child widget.
- SizedBox: A widget that has a specific size and can be used to create space between widgets or to constrain the size of a child widget.
- Padding: A widget that insets its child by a specified amount of padding, which can be used to create space around a widget.
- Align: A widget that aligns its child within itself and optionally sizes itself based on the child's size, which can be used to control the position of a child widget within its parent.
- Flexible: A widget that controls how a child of a Row, Column, or Flex flexes, allowing you to create flexible layouts that adapt to different screen sizes and orientations.
- Expanded: A widget that expands a child of a Row, Column, or Flex to fill the available space, which is a shorthand for Flexible with flex set to 1.
- Wrap: A widget that displays its children in multiple horizontal or vertical runs, which is useful for creating responsive layouts that adapt to different screen sizes.
- ListTile: A widget that represents a single fixed-height row that typically contains some text and an optional leading or trailing icon, which is commonly used in lists.
- Card: A widget that represents a material design card, which can be used to create visually distinct sections of content.
- Divider: A widget that creates a horizontal or vertical line to separate content, which can be used to visually divide sections of a layout.
- Checkbox: A widget that represents a material design checkbox, which can be used for user input and selection.
- Radio: A widget that represents a material design radio button, which can be used for user input and selection in a group of options.
- Switch: A widget that represents a material design switch, which can be used for user input and selection of a binary option.
- Slider: A widget that represents a material design slider, which can be used for user input and selection of a value from a range.
- DataTable: A widget that displays data in a tabular format, which can be used for presenting structured data in rows and columns.
- PaginatedDataTable: A widget that displays data in a paginated tabular format, which is useful for presenting large datasets that require pagination.
- ExpansionTile: A widget that represents a single-line ListTile with a trailing expansion arrow, which can be used to create expandable and collapsible sections of content.
- Stepper: A widget that displays progress through a sequence of steps, which can be used for multi-step forms or processes.
- ReorderableListView: A widget that allows the user to reorder items in a list by dragging and dropping, which is useful for creating customizable lists.
- Draggable: A widget that can be dragged by the user, which can be used to create interactive and dynamic user interfaces.
- DragTarget: A widget that receives data when a Draggable widget is dropped onto it, which can be used to create drag-and-drop interactions.
- Dismissible: A widget that can be dismissed by swiping, which is commonly used in lists to allow users to remove items with a swipe gesture.
- RepaintBoundary: A widget that creates a separate layer for its child, which can improve performance by reducing the number of widgets that need to be repainted when changes occur.
- AbsorbPointer: A widget that prevents its child from receiving pointer events, which can be used to disable user interactions with a widget while still allowing it to be visible.
- IgnorePointer: A widget that prevents its child from receiving pointer events and also prevents it from being hit-tested, which can be used to make a widget completely non-interactive.
- Offstage: A widget that lays out its child but does not paint it or make it available for hit testing, which can be used to hide a widget while still keeping it in the layout.
- Visibility: A widget that controls whether its child is visible or hidden, which can be used to show or hide a widget based on certain conditions.
- LayoutBuilder: A widget that builds itself based on the constraints passed by its parent, which can be used to create responsive layouts that adapt to different screen sizes and orientations.
- MediaQuery: A widget that provides information about the size and orientation of the screen, which can be used to create responsive layouts that adapt to different screen sizes and orientations.
- Theme: A widget that provides theme data to its descendants, which can be used to customize the appearance of the app and maintain a consistent look and feel across different screens.
- ThemeData: A class that holds the color and typography values for a material design theme, which can be used to customize the appearance of the app.
- ColorScheme: Defines semantic Material color roles used to theme the application.
- Typography: A class that defines the text styles for a material design theme, which can be used to customize the appearance of text in the app.
- IconData: A class that holds the data for a material design icon, which can be used to display icons in the app.
- IconDataProperty: A diagnostics property for inspecting IconData; it is not a UI widget.
- Placeholder: A widget that draws a box that represents where other widgets will one day be added, which can be used during development to visualize the layout of the app before the actual content is added.
- AspectRatio: A widget that attempts to size the child to a specific aspect ratio, which can be used to maintain a consistent aspect ratio for images or other content.
- Chip: A widget that represents a material design chip, which can be used to display information in a compact form, such as tags or categories.
- ToggleButtons: A widget that represents a group of toggle buttons, which can be used for user input and selection of multiple options.
- Tooltip: A widget that displays a message when the user hovers over or long-presses on a widget, which can be used to provide additional information about a widget or its functionality.
- ProgressIndicator: A widget that represents a material design progress indicator, which can be used to indicate that a task is in progress or to show the progress of a task.
- showTimePicker: Opens a Material time-picker dialog and returns the selected time.
- showDatePicker: Opens a Material date-picker dialog and returns the selected date.
- showDateRangePicker: Opens a Material dialog for selecting a date range.
- DropdownButton: A widget that represents a material design dropdown button, which can be used for user input and selection of a single option from a list of options.
- DropdownMenuItem: A widget that represents an item in a DropdownButton, which can be used to define the options available in a dropdown menu.
- PopupMenuButton: A widget that represents a material design popup menu button, which can be used to display a menu of options when the user taps on the button.
- PopupMenuItem: A widget that represents an item in a PopupMenuButton, which can be used to define the options available in a popup menu.
- AlertDialog: A widget that represents a material design alert dialog, which can be used to display important information or prompt the user for a decision.
- SimpleDialog: A widget that represents a material design simple dialog, which can be used to display a list of options for the user to choose from.
- Dialog: A widget that represents a material design dialog, which can be used to create custom dialog boxes with a specific layout and content.
- BottomSheet: A widget that represents a material design bottom sheet, which can be used to display additional content or options from the bottom of the screen.
- SnackBar: A widget that represents a material design snack bar, which can be used to display brief messages at the bottom of the screen, often used for notifications or feedback after an action is performed.
- Banner: A widget that represents a material design banner, which can be used to display a message at the top of the screen, often used for important announcements or warnings.
- Spacer: A widget that creates an adjustable, empty space in a Flex container, which can be used to control the spacing between widgets in a Row, Column, or Flex.
- Flow: A widget that implements the flow layout algorithm, which can be used to create custom layouts that are not easily achieved with other layout widgets.
- RichText: A widget that displays text with multiple styles, which can be used to create complex text layouts with different fonts, colors, and other styling options.
- TextSpan: A class that represents a segment of text with a single style, which can be used to create complex text layouts with different styles for different segments of text.
- WidgetSpan: A class that represents a segment of text that contains a widget, which can be used to include widgets within a RichText layout.
- CustomMultiChildLayout: A widget that uses a delegate to control the layout of multiple children, which can be used to create highly customized layouts that are not easily achieved with other layout widgets.
- CustomSingleChildLayout: A widget that uses a delegate to control the layout of a single child, which can be used to create highly customized layouts for a single widget.
- PageView: A widget that allows the user to swipe between different pages of content, which can be used for onboarding screens, tutorials, or any situation where you want to present multiple pages of content in a swipeable format.
- Drawer: A widget that represents a material design drawer, which can be used to create a navigation menu that slides in from the side of the screen.
- NavigationRail: A widget that represents a material design navigation rail, which can be used to create a navigation menu that is displayed vertically on the side of the screen, typically used for larger screens such as tablets and desktops.
- BottomNavigationBar: A widget that represents a material design bottom navigation bar, which can be used to create a navigation menu that is displayed at the bottom of the screen, typically used for mobile devices.
- TabBar: A widget that represents a material design tab bar, which can be used to create a navigation menu that is displayed at the top of the screen and allows the user to switch between different tabs of content.
- TabBarView: A widget that represents a material design tab bar view, which can be used in conjunction with TabBar to display the content for each tab when it is selected.
- DefaultTabController: A widget that provides a default tab controller for TabBar and TabBarView, which can be used to manage the state of the tabs and their content.
- NestedScrollView: A widget that allows you to create a scrollable view that contains multiple scrollable children, which can be used to create complex scrolling layouts with nested scroll views.
- SliverAppBar: A widget that represents a material design app bar that can be used in a CustomScrollView, which can be configured to expand, collapse, and float as the user scrolls.
- SliverList: A widget that represents a sliver that displays multiple box children in a linear array, which can be used in a CustomScrollView to create a scrollable list of items.
- SliverGrid: A widget that represents a sliver that displays multiple box children in a grid, which can be used in a CustomScrollView to create a scrollable grid of items.
- SliverToBoxAdapter: A widget that represents a sliver that contains a single box child, which can be used in a CustomScrollView to include a non-sliver widget within the scrollable area.
- SliverFillRemaining: A widget that represents a sliver that fills the remaining space in the viewport, which can be used in a CustomScrollView to create a scrollable area that fills the remaining space after other slivers have been laid out.
- RadioListTile: A widget that represents a material design radio list tile, which can be used to create a list of radio buttons with associated labels.
- Form: A widget that represents a material design form, which can be used to group multiple form fields together and manage their state.
- TextFormField: A widget that combines a TextField with form validation capabilities, which can be used in a Form to create form fields that validate user input and display error messages when the input is invalid.
- FloatingActionButton: A prominent button for the screen's primary action.
- IconButton: An icon-based action; provide a tooltip and an accessible label.

Server-Driven UI in Flutter
---------------------------

Flutter's declarative widget tree and compositional architecture make it an
ideal framework for Server-Driven UI (SDUI). In an SDUI architecture, a remote
backend transmits a hierarchical JSON component schema over HTTP, which the
mobile app dynamically deserializes and maps into native Flutter widgets
(such as ``Column``, ``Card``, ``Text``, and ``ElevatedButton``) at runtime.
This enables instant layout updates, seasonal promotions, and dynamic A/B
testing without triggering mobile app store review cycles.

For complete architectural patterns, wire JSON schemas, Django REST Framework
backend endpoints, recursive ``UiRenderer`` implementations, and defensive
fallback strategies, see :doc:`Server-Driven UI (SDUI) <server_driven_ui>`.

For current commands and platform flags, use ``flutter COMMAND --help`` and
the `Flutter CLI reference <https://docs.flutter.dev/reference/flutter-cli>`__.
