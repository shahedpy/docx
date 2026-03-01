Django
------

Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. It provides a robust set of tools and features for building web applications efficiently.

.. code-block:: bash

    mkdir <project_name>
    cd <project_name>
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install django
    django-admin startproject CONFIG .
    python manage.py runserver
