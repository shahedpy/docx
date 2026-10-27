JavaScript
==========

Runtime Fundamentals
--------------------

Use ``const`` for bindings that are not reassigned and ``let`` when reassignment
is needed. Both are block-scoped. A ``const`` object can still be mutated;
``const`` prevents rebinding, not changes to its properties.

Functions capture their surrounding lexical scope. A closure can keep state
private between calls:

.. code-block:: javascript

   function makeCounter() {
       let count = 0;
       return () => ++count;
   }
   const next = makeCounter();
   console.log(next(), next()); // 1 2

Promises represent a future result. Use ``async``/``await`` with ``try``/``catch``
for asynchronous failures. Async functions return promises; awaiting one does
not make CPU-heavy work run in another thread.

Event Loop
~~~~~~~~~~

Synchronous code runs first. Promise callbacks queued by this example run as
microtasks before the timer callback:

.. code-block:: javascript

   console.log(1);
   setTimeout(() => console.log(2), 0);
   Promise.resolve().then(() => console.log(3));
   console.log(4); // Output: 1, 4, 3, 2

A zero-delay timer is scheduled for later; it does not interrupt the current
call stack. Long synchronous work blocks browser interaction. Split it into
small tasks or use a Web Worker when appropriate.

DOM and Events
~~~~~~~~~~~~~~

Attach behavior to an existing element and insert untrusted text with
``textContent`` rather than parsing it as HTML:

.. code-block:: javascript

   const button = document.querySelector("#save");
   const status = document.querySelector("#status");
   if (button && status) {
       button.addEventListener("click", () => {
           status.textContent = "Saved locally";
       });
   }

For network requests, storage, and permission-controlled browser capabilities,
see :doc:`web_api`.

Select2
-------

Load jQuery and Select2 before this snippet. Hide the search box in a single
select when fewer than five options are available:

.. code-block:: javascript

   $("#id_payment_status").select2({
       placeholder: "Payment Status",
       minimumResultsForSearch: 5,
   });

Use ``Infinity`` to hide search regardless of the option count. See the
`Select2 search documentation <https://select2.org/searching>`__.

CKEditor
--------

Replace a ``<textarea>`` element by its ID (such as a form or admin field ID)
with a CKEditor instance and remove specific toolbar buttons:

.. code-block:: javascript

   CKEDITOR.replace('id_footer', {removeButtons: 'Font'});

To remove multiple buttons, separate them with commas (for example,
``{removeButtons: 'Font,Italic'}``). See the
`CKEditor 4 replace() method <https://ckeditor.com/docs/ckeditor4/latest/api/CKEDITOR.html#method-replace>`__.

References
----------

- `JavaScript guide <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide>`__
- `JavaScript execution model <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model>`__
- `CKEditor 4 API documentation <https://ckeditor.com/docs/ckeditor4/latest/api/CKEDITOR.html#method-replace>`__
