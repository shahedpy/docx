Web APIs
=========

.. figure:: assets/web-apis-topic-map.svg
   :alt: JavaScript runs inside a browser. Fetch crosses to a server; localStorage and
         sessionStorage provide origin-scoped storage. Device APIs expose location or speech where
         supported. Clipboard and notifications integrate with the operating system, subject to
         permission and browser restrictions.
   :align: center
   :width: 100%
   :class: topic-infographic

   Browser capabilities connect page code to data, devices, and the operating system.

1. Fetch API
------------

Used to make HTTP requests (GET, POST, etc.).

.. code-block:: javascript

   fetch('https://api.example.com/data')
     .then(res => res.json())
     .then(data => console.log(data));


2. Geolocation API
------------------

Gets the user's geographical location.

.. code-block:: javascript

   navigator.geolocation.getCurrentPosition(position => {
       console.log(
           position.coords.latitude,
           position.coords.longitude
       );
   });


3. LocalStorage API
-------------------

Stores data in the browser with no expiration.

.. code-block:: javascript

   localStorage.setItem("name", "John");
   console.log(localStorage.getItem("name")); // John


4. SessionStorage API
---------------------

Stores data for a session (cleared when the browser tab is closed).

.. code-block:: javascript

   sessionStorage.setItem("theme", "dark");


5. Clipboard API
----------------

Reads from and writes text to the system clipboard.

.. code-block:: javascript

   navigator.clipboard.writeText("Copied text!");


6. Notification API
-------------------

Displays system-level notifications.

.. code-block:: javascript

   Notification.requestPermission().then(permission => {
       if (permission === "granted") {
           new Notification("Hello from the Web!");
       }
   });


7. Speech Recognition API
-------------------------

Converts spoken words into text.

.. code-block:: javascript

   let recognition = new webkitSpeechRecognition();

   recognition.onresult = event => {
       console.log(event.results[0][0].transcript);
   };

   recognition.start();


8. Web Storage API
------------------

Provides LocalStorage and SessionStorage for storing key-value pairs.

.. code-block:: javascript

   // LocalStorage
   localStorage.setItem("theme", "dark");
   console.log(localStorage.getItem("theme"));

   // SessionStorage
   sessionStorage.setItem("loggedIn", "true");
   console.log(sessionStorage.getItem("loggedIn"));
