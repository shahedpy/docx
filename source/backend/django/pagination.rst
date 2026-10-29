Django Pagination with Preserved Filters
========================================

.. figure:: assets/pagination-topic-map.svg
   :alt: An ordered filtered QuerySet is split by Paginator into page objects. A browser table
         displays one bounded slice and controls link to other pages while preserving non-page query
         parameters. Serial numbering adds the page start offset to the row position.
   :align: center
   :width: 100%
   :class: topic-infographic

   Keep filters stable while the page number changes.

This Bootstrap 4 template requires Django 5.1 or newer, a paginated ordered
queryset, ``django.contrib.humanize``, and the request context processor.
``querystring`` encodes query parameters and preserves repeated filter values.
The controls assume ``page_obj``, ``is_paginated``, and ``request`` are in the
context. On older Django versions, build the query string from a copied
``QueryDict`` in the view or a custom template tag.

Full pagination component:

.. code-block:: django

   {% load humanize %}
   {% if is_paginated %}
   <style>
       .page-number-input::-webkit-inner-spin-button,
       .page-number-input::-webkit-outer-spin-button {
           -webkit-appearance: none;
           margin: 0;
       }
   </style>
   <div class="row px-3 mt-2">
       <!-- Pagination Info - Full on desktop, compact on mobile -->
       <div class="col-12 col-md-4 mb-2 mb-md-0">
           <p class="text-muted mb-0">
               <span class="d-none d-md-inline">Showing {{ page_obj.start_index|intcomma }} to {{ page_obj.end_index|intcomma }} of {{ page_obj.paginator.count|intcomma }} entries</span>
               <span class="d-md-none">{{ page_obj.start_index|intcomma }}-{{ page_obj.end_index|intcomma }} of {{ page_obj.paginator.count|intcomma }}</span>
           </p>
       </div>
       
       <!-- Go to Page Form - Center on desktop, full width on mobile -->
       <div class="col-12 col-md-4 mb-2 mb-md-0 text-center">
           <form method="GET" class="page-navigation-form d-inline-flex align-items-center flex-wrap justify-content-center" style="gap: 6px;">
               {% for key, values in request.GET.lists %}
                   {% if key != 'page' %}
                       {% for value in values %}
                           <input type="hidden" name="{{ key }}" value="{{ value }}">
                       {% endfor %}
                   {% endif %}
               {% endfor %}
               <label for="page_input" class="mb-0 small">Page</label>
               <input type="number" id="page_input" name="page" min="1" max="{{ page_obj.paginator.num_pages }}" 
                      value="{{ page_obj.number }}" class="form-control form-control-sm page-number-input" style="width: 70px; min-width: 60px;">
               <small class="text-muted">of {{ page_obj.paginator.num_pages|intcomma }}</small>
               <button type="submit" class="btn btn-sm btn-primary">Go</button>
           </form>
       </div>
       
       <!-- Pagination Links - Right aligned on desktop, centered on mobile -->
       <div class="col-12 col-md-4 text-center text-md-right">
           <ul class="pagination justify-content-center justify-content-md-end mb-0 flex-wrap">
               {% if page_obj.has_previous %}
                   <li class="page-item">
                       <a class="page-link" href="{% querystring page=page_obj.previous_page_number %}">
                           <span class="d-none d-sm-inline">Previous</span>
                           <span class="d-sm-none">&laquo;</span>
                       </a>
                   </li>
               {% else %}
                   <li class="page-item disabled">
                       <a class="page-link" href="#">
                           <span class="d-none d-sm-inline">Previous</span>
                           <span class="d-sm-none">&laquo;</span>
                       </a>
                   </li>
               {% endif %}
               
               <!-- Always show first page -->
               {% if page_obj.paginator.num_pages > 1 %}
                   <li class="page-item {% if page_obj.number == 1 %}active{% endif %}">
                       <a class="page-link" href="{% querystring page=1 %}">1</a>
                   </li>
               {% endif %}
               
               <!-- Show ellipsis if current page is far from start -->
               {% if page_obj.number > 4 %}
                   <li class="page-item disabled d-none d-sm-inline-block"><span class="page-link">...</span></li>
               {% endif %}
               
               <!-- Show up to two neighboring pages on each side -->
               {% for num in page_obj.paginator.page_range %}
                   {% if num != 1 and num != page_obj.paginator.num_pages %}
                       {% if num == page_obj.number %}
                           <li class="page-item active">
                               <a class="page-link" href="{% querystring page=num %}">{{ num|intcomma }}</a>
                           </li>
                       {% elif num >= page_obj.number|add:'-2' and num <= page_obj.number|add:'2' %}
                           <!-- Neighbors remain available on mobile. -->
                           <li class="page-item">
                               <a class="page-link" href="{% querystring page=num %}">{{ num|intcomma }}</a>
                           </li>
                       {% endif %}
                   {% endif %}
               {% endfor %}

               <!-- Show ellipsis if current page is far from end -->
               {% if page_obj.number < page_obj.paginator.num_pages|add:'-3' %}
                   <li class="page-item disabled d-none d-sm-inline-block"><span class="page-link">...</span></li>
               {% endif %}
               
               <!-- Always show last page (if more than 1 page) -->
               {% if page_obj.paginator.num_pages > 1 %}
                   <li class="page-item {% if page_obj.number == page_obj.paginator.num_pages %}active{% endif %}">
                       <a class="page-link" href="{% querystring page=page_obj.paginator.num_pages %}">{{ page_obj.paginator.num_pages|intcomma }}</a>
                   </li>
               {% endif %}
               
               {% if page_obj.has_next %}
                   <li class="page-item">
                       <a class="page-link" href="{% querystring page=page_obj.next_page_number %}">
                           <span class="d-none d-sm-inline">Next</span>
                           <span class="d-sm-none">&raquo;</span>
                       </a>
                   </li>
               {% else %}
                   <li class="page-item disabled">
                       <a class="page-link" href="#">
                           <span class="d-none d-sm-inline">Next</span>
                           <span class="d-sm-none">&raquo;</span>
                       </a>
                   </li>
               {% endif %}
           </ul>
       </div>
   </div>

   <!-- Custom CSS for better mobile experience -->
   <style>
   @media (max-width: 575.98px) {
       .pagination .page-link {
           padding: 0.375rem 0.5rem;
           font-size: 0.875rem;
       }
       
       .page-navigation-form {
           font-size: 0.875rem;
       }
       
       .page-navigation-form .form-control-sm {
           font-size: 0.875rem;
       }
   }

   @media (max-width: 767.98px) {
       .pagination {
           margin-bottom: 0.5rem;
       }
   }
   </style>
   {% endif %}

Serial Number Snippet
---------------------

Use this helper when displaying table serial numbers across paginated results.

.. code-block:: django

   {% if page_obj %}
     {{ forloop.counter0|add:page_obj.start_index }}
   {% else %}
     {{ forloop.counter }}
   {% endif %}

Verification
------------

Test the first, middle, and last page, a one-page result, invalid page numbers,
and filters containing spaces, ``&``, and repeated keys. Confirm the Go form
and all links preserve filters. Test with a narrow viewport and keyboard input.

- `Django querystring tag <https://docs.djangoproject.com/en/5.2/ref/templates/builtins/#querystring>`__
