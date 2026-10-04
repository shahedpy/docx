Web APIs
========

.. figure:: assets/web-apis-topic-map.svg
   :alt: JavaScript runs inside a browser. Fetch crosses to a server; localStorage and
         sessionStorage provide origin-scoped storage. Device APIs expose location or speech where
         supported. Clipboard and notifications integrate with the operating system, subject to
         permission and browser restrictions.
   :align: center
   :width: 100%
   :class: topic-infographic

   Browser capabilities connect page code to data, devices, and the operating system.

Browser APIs expose network, storage, device, and operating-system features.
Check browser support and handle denied permissions or unavailable capabilities.

.. _1-fetch-api:

Fetch API
---------

Fetch rejects on network failures, but HTTP errors such as 404 still return a
response. Check the status before parsing the body:

.. code-block:: javascript

   async function loadData() {
       const response = await fetch("/api/data");
       if (!response.ok) {
           throw new Error(`HTTP ${response.status}`);
       }
       return response.json();
   }
   loadData().then(console.log).catch(console.error);

.. _browser-cors:

Same Origin and CORS
~~~~~~~~~~~~~~~~~~~~

An origin is the combination of scheme, host, and port. Browsers restrict
script access to cross-origin responses. The destination server must send
appropriate CORS headers; some requests first send an OPTIONS preflight.
``mode: "no-cors"`` gives an opaque response and does not enable reading JSON.
CORS controls browser access to responses; it is not API authentication or
CSRF protection. For credentialed requests, allow explicit trusted origins
rather than a wildcard and configure cookie policy deliberately.

.. _2-geolocation-api:

Geolocation API
---------------

Location access requires a secure context and user permission. Handle failure:

.. code-block:: javascript

   if ("geolocation" in navigator) {
       navigator.geolocation.getCurrentPosition(
           ({ coords }) => console.log(coords.latitude, coords.longitude),
           error => console.error(error.message)
       );
   }

.. _3-localstorage-api:
.. _4-sessionstorage-api:
.. _8-web-storage-api:

Web Storage
-----------

``localStorage`` persists across sessions until cleared or evicted;
``sessionStorage`` is scoped to an origin and tab session. Both store strings
and can throw if storage is unavailable or its quota is exceeded.

.. code-block:: javascript

   try {
       localStorage.setItem("theme", "dark");
       console.log(localStorage.getItem("theme"));
       sessionStorage.setItem("draft", "Unsaved note");
   } catch (error) {
       console.error("Storage unavailable", error);
   }

A stored ``loggedIn`` flag cannot authorize a user. Scripts running in the
origin can read this storage; avoid storing sensitive data or treating it as
a secure token vault. See :doc:`../authentication/index`.

.. _5-clipboard-api:

Clipboard API
-------------

Run clipboard writes from a user action in a secure context and handle browser
restrictions. This example assumes a button with ``id="copy"`` exists:

.. code-block:: javascript

   document.querySelector("#copy")?.addEventListener("click", async () => {
       try {
           await navigator.clipboard.writeText("Copied text!");
       } catch (error) {
           console.error("Clipboard unavailable", error);
       }
   });

.. _6-notification-api:

Notification API
----------------

Request permission from a user action, not automatically on page load. This
example assumes a button with ``id="notify"`` exists and uses desktop browsers
supporting the Notification constructor:

.. code-block:: javascript

   document.querySelector("#notify")?.addEventListener("click", async () => {
       if (!("Notification" in window)) return;
       try {
           const permission = await Notification.requestPermission();
           if (permission === "granted") {
               new Notification("Task complete");
           }
       } catch (error) {
           console.error("Notifications unavailable", error);
       }
   });

Mobile browsers commonly require service-worker notifications. Do not assume
that permission grants support for every notification API.

.. _7-speech-recognition-api:

Speech Recognition API
----------------------

Support is limited. Start recognition from a user action, explain microphone
use, and check whether the implementation sends audio to a remote service:

.. code-block:: javascript

   const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
   if (Recognition) {
       const recognition = new Recognition();
       recognition.onresult = event => console.log(event.results[0][0].transcript);
       recognition.onerror = event => console.error(event.error);
       document.querySelector("#listen")?.addEventListener("click", () => {
           recognition.start();
       });
   }

References
----------

- `Fetch usage <https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch>`__
- `CORS <https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS>`__
- `Browser API reference <https://developer.mozilla.org/en-US/docs/Web/API>`__
