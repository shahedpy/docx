Django Quick Start
==================

Overview
--------

Django is a high-level Python web framework focused on rapid development,
clean architecture, and secure defaults.


Quick Start
-----------

.. code-block:: bash

    mkdir <project_name>
    cd <project_name>
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install django
    django-admin startproject CONFIG .
    python manage.py runserver
