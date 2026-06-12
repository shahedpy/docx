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
   flutter create -platform-android,ios,web my_app
   flutter channel
   flutter channel stable
   flutter upgrade
   flutter downgrade

Dependencies
------------

.. code-block:: bash

   flutter pub get
   flutter pub upgrade
   flutter pub outdated
   flutter pub add <package>
   flutter pub add --dev <package> # Add a package to your `dev_dependencies`:
   flutter pub remove <package>
   flutter pub cache repair
   flutter pub cache clear
   flutter pub cache add <package>
   flutter pub cache remove <package>
   flutter pub cache list
   
Hot Reload & Restart
--------------------

.. code-block:: bash

   r # Hot reload: updates the app's code and UI without restarting the app, preserving the app's state.
   R # Hot restart: restarts the app and reinitializes the state, useful for changes that require a full restart (e.g., changes to the main function or global variables).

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
   flutter format .

Running & Building the App
--------------------------

.. code-block:: bash
   .. code-block:: bash
   flutter run # Run the app on the default (first available) connected or emulated device.
   # --release builds the app in release mode, which is optimized for performance and does not include debugging information. This is the mode you should use when distributing your app to users.
   # --debug builds the app in debug mode, which includes debugging information and is not optimized for performance. This is the default mode when running the app without specifying a build mode.
   # --profile builds the app in profile mode, which is optimized for performance and includes profiling information. This mode is useful for analyzing the performance of your app while still allowing you to debug it.
   # --mode <mode> is used to specify the build mode (debug, profile, or release) for the application when running it.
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
   # --profile, --debug, and --release are used to specify the build mode for the application. The default mode is debug if not specified.
   # --mode is used to specify the build mode (debug, profile, or release) for the application.
   # --flavor is used to specify a custom build configuration, which can be defined in the project's build files (e.g., build.gradle for Android or Xcode project for iOS).
   # --target is used to specify the main entry point file of the application, which defaults to lib/main.dart if not provided.

Cleaning & Repairing
--------------------

.. code-block:: bash

   flutter clean # Deletes the build/ and .dart_tool/ directories, which can help resolve build issues.
   flutter pub cache repair # Repairs the Pub cache by re-downloading all packages, which can help resolve issues with corrupted packages.
   flutter pub cache clear # Clears the Pub cache, which can help resolve issues with corrupted packages but will require re-downloading all packages when needed again.
