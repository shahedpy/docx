Django
======

Visual Summary
--------------

.. figure:: assets/django-topic-map.svg
   :alt: From Python Environment to Django Server showing Virtual environment, Install Django, Project and app, Database setup, Development server
   :align: center
   :width: 100%
   :class: topic-infographic

   A project holds configuration; apps group reusable application features.

Python web framework

Introduction
------------

Django, a high-level Python web framework, is known for its
“batteries-included” philosophy and comes with many built-in features
that make web development faster and easier. This documentation will
guide you through the process of setting up a Django web application.
Django is a high-level Python web framework that makes it easy to build
web applications quickly.

Prerequisites
~~~~~~~~~~~~~

Before you begin, make sure you have the following prerequisites
installed on your system: - Python 3.8 or later - pip (Python package
manager)

Installation
------------

Step 1: Create a Virtual Environment
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A virtual environment is an isolated Python environment that allows you
to manage dependencies for your project. Run the following command to
create a virtual environment:

.. code:: bash

   python3.8 -m venv venv

Step 2: Activate the Virtual Environment
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Activate the virtual environment using the appropriate command for your
operating system:

For macOS and Linux:

.. code:: bash

   source venv/bin/activate

For Windows (using Command Prompt):

.. code:: bash

   venv\Scripts\activate

Step 3: Install Django
~~~~~~~~~~~~~~~~~~~~~~

Now, you can use pip to install Django within your virtual environment:

.. code:: bash

   pip install django

Creating a Django Project
-------------------------

Step 4: Create a Django Project
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To start a new Django project, run the following command, replacing
[project-name] with your desired project name:

.. code:: bash

   django-admin startproject [project-name]

Creating a Django App
---------------------

Step 5: Create a Django App
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Django applications are modular components of a project. You can create
a new app using the following command, replacing [app-name] with your
desired app name:

.. code:: bash

   python manage.py startapp [app-name]

Running the Development Server
------------------------------

Step 6: Run the Development Server
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Django provides a development server for testing your application. Start
the server using the following command:

.. code:: bash

   python manage.py runserver

Your Django project will now be accessible at ``http://127.0.0.1:8000/``
in your web browser (local development server).

Database Setup
--------------

Step 7: Create Database Tables
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Django uses migrations to manage database schema changes. Create initial
database tables with the following commands:

.. code:: bash

   python manage.py makemigrations
   python manage.py migrate

Creating an Admin User
----------------------

Step 8: Create a Superuser
~~~~~~~~~~~~~~~~~~~~~~~~~~

To access the Django admin interface and manage your application’s data,
create a superuser account:

.. code:: bash

   python manage.py createsuperuser

Follow the prompts to set a username, email, and password for the
superuser account.

Conclusion
~~~~~~~~~~

You have successfully set up a Django project, created an app, started
the development server, and prepared the database. You can now begin
building your web application using Django’s powerful features.

For more detailed information on Django, refer to the official Django
documentation at https://docs.djangoproject.com/.

Current Date Time
-----------------

::

   class MyModel(models.Model):
       created = models.DateTimeField(auto_now_add=True)

URL
~~~

- The ``urlpatterns`` list routes URLs to views. For more information
  please see:
  ``https://docs.djangoproject.com/en/4.0/topics/http/urls/`` Examples:

- Function views

- 

  - 

    1. Add an import: from my_app import views
    2. Add a URL to urlpatterns: path(’‘, views.home, name=’home’)
       Class-based views

    - 

      1. Add an import: from other_app.views import Home

    - 

      2. Add a URL to urlpatterns: path(’‘, Home.as_view(), name=’home’)
         Including another URLconf

    1. Import the include() function: from django.urls import include,
       path
    2. Add a URL to urlpatterns: path(‘blog/’, include(‘blog.urls’))

Template Tags
~~~~~~~~~~~~~

::

   default_if_none

::

   truncatechars

--------------

Here are some awesome features of Django:
-----------------------------------------

Admin Interface:
~~~~~~~~~~~~~~~~

Django automatically generates a powerful, customizable admin interface
for your models, making it easy to manage and interact with your
database content without writing extra code.

ORM (Object-Relational Mapping):
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Django’s ORM allows you to interact with your database using Python code
instead of SQL. This makes database queries and operations more
intuitive and less error-prone.

URL Routing:
~~~~~~~~~~~~

The URL dispatcher in Django uses a clean and elegant syntax to map URLs
to views, making it simple to create readable and maintainable URL
structures.

Template System:
~~~~~~~~~~~~~~~~

Django’s template engine allows you to separate design from business
logic, making it easier to manage and update the presentation layer of
your application.

Form Handling:
~~~~~~~~~~~~~~

Django provides a robust system for handling forms, including
validation, rendering, and error handling, which simplifies the process
of working with user input.

Authentication and Authorization:
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Django includes a built-in authentication system that handles user
login, logout, password management, and user permissions, making it easy
to implement user authentication and authorization.

Security Features:
~~~~~~~~~~~~~~~~~~

Django comes with built-in protection against common security threats
such as SQL injection, cross-site scripting (XSS), cross-site request
forgery (CSRF), and clickjacking.

Scalability:
~~~~~~~~~~~~

Django is designed to be scalable and can handle high traffic websites.
Its components are decoupled, which allows you to scale parts of your
application independently.

Internationalization:
~~~~~~~~~~~~~~~~~~~~~

Django includes a comprehensive system for translating and localizing
your application, making it easier to support multiple languages and
regions.

Third-Party Packages:
~~~~~~~~~~~~~~~~~~~~~

The Django ecosystem has a vast array of third-party packages available
through the Django Package Index (PyPI), which can extend the
functionality of your application.

REST Framework:
~~~~~~~~~~~~~~~

Django REST framework (DRF) is a powerful and flexible toolkit for
building Web APIs. It works seamlessly with Django and provides features
like serialization, authentication, and view sets.

Testing Framework:
~~~~~~~~~~~~~~~~~~

Django comes with a built-in testing framework, which makes it
straightforward to write and run tests for your application, ensuring
code quality and reliability. These features make Django a popular
choice for developers looking to build robust, scalable, and
maintainable web applications quickly.

::

          +------------+            +-----------+             +------------+
          |   Client   |  Request   |   URLs    |   Request   |   Views    |
          | (Browser)  |----------->| (url.py)  |-----------> | (views.py) |
          +------------+            +-----------+             +-----+------+
                                                                         |
                                                                         |
                                                                         V
          +------------+            +-----------+             +-----+------+
          | Templates  |<-----------|   Views   |  Response   |   Models   |
          | (.html)    |            | (views.py)|<------------| (models.py)|
          +-----+------+            +-----------+             +-----+------+
                |                                                    |
                |                                                    |
                V                                                    V
          +-----+------+                                      +------+-----+
          |            |                                      |            |
          |  Response  |                                      |  Database  |
          |   (HTML)   |                                      |            |
          |            |                                      |            |
          +------------+                                      +------------+

                                       +------+-----+
                                       |            |
                                       |    Admin   |
                                       | (admin.py) |
                                       |            |
                                       +------------+
