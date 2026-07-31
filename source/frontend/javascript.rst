JavaScript
==========

Visual Summary
--------------

.. figure:: assets/javascript-topic-map.svg
   :alt: Topic map of the key areas covered by JavaScript
   :align: center
   :width: 100%

   Key concepts and workflows covered in JavaScript.

Select2
--------

Hide search box in select2 dropdown when there are less than 5 options.

.. code-block:: javascript

   $("#id_payment_status").select2({
	   placeholder: "Payment Status",
	   minimumResultsForSearch: Infinity,
      // minimumResultsForSearch: -1,
   });
