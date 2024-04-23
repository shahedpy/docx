(../README.md) | Django
--------------------------------------------------------
## Introduction
This documentation will guide you through the process of setting up a Django web application. Django is a high-level Python web framework that makes it easy to build web applications quickly.

### Prerequisites
Before you begin, make sure you have the following prerequisites installed on your system:
- Python 3.8 or later
- pip (Python package manager)

## Installation

### Step 1: Create a Virtual Environment
A virtual environment is an isolated Python environment that allows you to manage dependencies for your project. Run the following command to create a virtual environment:
```bash
python3.8 -m venv venv
```

### Step 2: Activate the Virtual Environment
Activate the virtual environment using the appropriate command for your operating system:

For macOS and Linux:
```bash
source venv/bin/activate
```

For Windows (using Command Prompt):
```bash
venv\Scripts\activate
```

### Step 3: Install Django
Now, you can use pip to install Django within your virtual environment:
```bash
pip install django
```

## Creating a Django Project

### Step 4: Create a Django Project
To start a new Django project, run the following command, replacing [project-name] with your desired project name:

```bash
django-admin startproject [project-name]
```

## Creating a Django App

### Step 5: Create a Django App
Django applications are modular components of a project. You can create a new app using the following command, replacing [app-name] with your desired app name:

```bash
python manage.py startapp [app-name]
```

## Running the Development Server
### Step 6: Run the Development Server
Django provides a development server for testing your application. Start the server using the following command:
```bash
python manage.py runserver
```
Your Django project will now be accessible at http://127.0.0.1:8000/ in your web browser.

## Database Setup

### Step 7: Create Database Tables
Django uses migrations to manage database schema changes. Create initial database tables with the following commands:
```bash
python manage.py makemigrations
python manage.py migrate
```
## Creating an Admin User
### Step 8: Create a Superuser
To access the Django admin interface and manage your application's data, create a superuser account:

```bash
python manage.py createsuperuser
```
Follow the prompts to set a username, email, and password for the superuser account.

### Conclusion
You have successfully set up a Django project, created an app, started the development server, and prepared the database. You can now begin building your web application using Django's powerful features.

For more detailed information on Django, refer to the official Django documentation at https://docs.djangoproject.com/.


## Current Date Time
```
class MyModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
```
### URL
- The `urlpatterns` list routes URLs to views. For more information please see:
    `https://docs.djangoproject.com/en/4.0/topics/http/urls/`
Examples:
- Function views
- - 1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    - 1. Add an import:  from other_app.views import Home
    - 2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))

### Template Tags
```
default_if_none
```
```
truncatechars
```
