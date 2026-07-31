Django Quick Start
==================

Visual Summary
--------------

.. figure:: assets/django-quick-start-topic-map.svg
   :alt: Topic map of the key areas covered by Django Quick Start
   :align: center
   :width: 100%

   Key concepts and workflows covered in Django Quick Start.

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
