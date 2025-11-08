Backend Development
===================

Backend development covers server-side programming, databases, APIs, and application architecture.

API
---
What is API?
API stands for Application Programming Interface. It is a set of rules and protocols that allows one piece of software to interact with another. APIs define the methods and data formats that applications can use to communicate with each other. This enables different systems to exchange information and functionality seamlessly.


Databases
---------
Databases are essential for storing and managing data in backend applications. Common types of databases include relational databases (e.g., MySQL, PostgreSQL) and NoSQL databases (e.g., MongoDB, Redis).

Django
------
.. code-block:: bash

    mkdir <project_name>
    cd <project_name>
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install django
    django-admin startproject config .
    python manage.py runserver

