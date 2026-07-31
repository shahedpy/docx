JavaScript
==========

Visual Summary
--------------

.. figure:: assets/javascript-topic-map.svg
   :alt: Hide Select2 Search for a Small List showing Select element, Initialize Select2, Set placeholder, Disable search, Dropdown
   :align: center
   :width: 100%
   :class: topic-infographic

   Hiding search is appropriate when scanning the complete list is faster than typing a query.

Select2
--------

Hide search box in select2 dropdown when there are less than 5 options.

.. code-block:: javascript

   $("#id_payment_status").select2({
	   placeholder: "Payment Status",
	   minimumResultsForSearch: Infinity,
      // minimumResultsForSearch: -1,
   });
