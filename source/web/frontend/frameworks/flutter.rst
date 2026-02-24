Flutter
=======

Device & Emulator Management
----------------------------

Lists emulators available to Flutter.

.. code-block:: bash

   flutter emulators

Launches an emulator by id (use `flutter emulators` to get the emulator id).

.. code-block:: bash

   flutter emulators --launch <emulator id>

Lists connected and emulated devices available to Flutter.

.. code-block:: bash

   flutter devices

Run the app on the default (first available) connected or emulated device.

.. code-block:: bash

   flutter run

Run the app on the specified connected or emulated device (use `flutter devices` to get the device id).

.. code-block:: bash

   flutter run -d <device id>

To run the app in release mode, add the `--release` flag to the `flutter run` command.

.. code-block:: bash

   flutter run --release

To run the app in profile mode, add the `--profile` flag to the `flutter run` command.

.. code-block:: bash

   flutter run --profile

To run the app in debug mode, add the `--debug` flag to the `flutter run` command.

.. code-block:: bash

   flutter run --debug

To run the app in a specific mode, add the `--mode` flag followed by the desired mode (debug, profile, or release) to the `flutter run` command.

.. code-block:: bash

   flutter run --mode <mode>

To run the app with a specific flavor, add the `--flavor` flag followed by the desired flavor to the `flutter run` command.

.. code-block:: bash

   flutter run --flavor <flavor>

To run the app with a specific target, add the `--target` flag followed by the desired target file to the `flutter run` command.

.. code-block:: bash

   flutter run --target <target file>


Adding packages
---------------

Add a package to your project's dependencies:

.. code-block:: bash

   flutter pub add <package>

Add a package to your `dev_dependencies`:

.. code-block:: bash

   flutter pub add --dev <package>


<<<<<<< HEAD
=======
Build APK
---------

Build a release APK for Android (optimized and signed with your release keystore if configured):

.. code-block:: bash

   flutter build apk --release
>>>>>>> 8e389709a535012afc257b59d67a2063db53c759
