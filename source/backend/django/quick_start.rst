Django Quick Start
==================

Visual Summary
--------------

.. figure:: assets/django-quick-start-topic-map.svg
   :alt: Django Quick Start showing Environment, startproject, startapp, migrate, runserver
   :align: center
   :width: 100%
   :class: topic-infographic

   Run framework checks and migrations before treating the development server as ready.

Overview
--------

Django is a high-level Python web framework focused on rapid development,
clean architecture, and secure defaults.


Quick Start
-----------

.. code-block:: bash

    mkdir PROJECT_NAME
    cd PROJECT_NAME
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install django
    django-admin startproject CONFIG .
    python manage.py runserver
