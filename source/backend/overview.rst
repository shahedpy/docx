⚡ Backend Development
======================

.. figure:: assets/backend-development-topic-map.svg
   :alt: Backend Application Stack showing Framework, API services, Data, Runtime
   :align: center
   :width: 100%
   :class: topic-infographic

   The layers cooperate to turn an incoming request into a durable, observable result.

   Server-side programming, databases, APIs, and infrastructure for web
   applications

📋 Table of Contents
--------------------

- `Web Frameworks <#-web-frameworks>`__
- `Databases <#️-databases>`__
- `APIs & Services <#-apis--services>`__
- `Server Technologies <#️-server-technologies>`__
- `Development Topics <#-development-topics>`__
- `Best Practices <#-best-practices>`__
- `Framework Choice <#framework-choice>`__

🚀 Web Frameworks
-----------------

Python Frameworks
~~~~~~~~~~~~~~~~~

- :doc:`Django <django/index>` - Full-featured web framework with ORM, admin,
  and templating

  - Models, views, templates, REST APIs
  - User authentication and authorization
  - Admin interface and content management

- `Django REST Framework <drf/>`__ - Powerful toolkit for building Web
  APIs

  - Serialization and validation
  - Authentication and permissions
  - Browsable API interface

Other Frameworks
~~~~~~~~~~~~~~~~

- `FastAPI <fastapi/>`__ - Modern Python web framework for building APIs

  - High performance and type hints
  - Automatic API documentation
  - Async support

🗄️ Databases
------------

`PostgreSQL <postgres/>`__
~~~~~~~~~~~~~~~~~~~~~~~~~~

- Advanced relational database system
- Complex queries and optimization
- JSON support and advanced features
- Performance tuning and administration

`SQL <sql/>`__
~~~~~~~~~~~~~~

- Structured Query Language fundamentals
- Database design and normalization
- Query optimization and indexing
- Advanced SQL techniques

Database Types and Use Cases
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Relational Databases (SQL)
^^^^^^^^^^^^^^^^^^^^^^^^^^

- **PostgreSQL** - Advanced features, JSON support
- **MySQL** - Popular, widely supported
- **SQLite** - Lightweight, embedded database
- **SQL Server** - Enterprise Microsoft solution

NoSQL Databases
^^^^^^^^^^^^^^^

- **MongoDB** - Document-based, flexible schema
- **Redis** - In-memory key-value store
- **Cassandra** - Distributed, high-availability
- **Elasticsearch** - Search and analytics engine

CRUD Operations
~~~~~~~~~~~~~~~

Create, Read, Update, Delete - fundamental database interactions for
data management.

🔌 APIs & Services
------------------

`API Development <api/>`__
~~~~~~~~~~~~~~~~~~~~~~~~~~

- RESTful API design principles
- JSON data interchange
- Authentication and security
- API documentation and testing

API Types and Patterns
~~~~~~~~~~~~~~~~~~~~~~

REST (REpresentational State Transfer)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- HTTP methods: GET, POST, PUT, PATCH, DELETE
- Resource-based URLs and stateless design
- JSON/XML data exchange
- Status codes and error handling

GraphQL
^^^^^^^

- Query language for APIs
- Client-specified data fetching
- Single endpoint for multiple operations
- Strong typing and introspection

SOAP (Simple Object Access Protocol)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Protocol for structured information exchange
- XML-based messaging
- Enterprise integration patterns
- WS-\* standards compliance

🖥️ Server Technologies
----------------------

Web Servers
~~~~~~~~~~~

**Apache HTTP Server**
^^^^^^^^^^^^^^^^^^^^^^

- Open-source, widely used
- Excellent PHP support
- Module-based architecture
- Virtual hosting capabilities

**Nginx**
^^^^^^^^^

- High-performance reverse proxy
- Load balancing and caching
- Static file serving
- SSL/TLS termination

**Node.js**
^^^^^^^^^^^

- JavaScript runtime environment
- Built-in HTTP server capabilities
- Non-blocking I/O operations
- npm ecosystem integration

Server-Side Languages
~~~~~~~~~~~~~~~~~~~~~

**Python**
^^^^^^^^^^

- Versatile and readable syntax
- Django and Flask frameworks
- Data science and AI integration
- Large ecosystem of libraries

**PHP**
^^^^^^^

- Web-focused scripting language
- Easy deployment and hosting
- WordPress and CMS integration

PHP Frameworks
~~~~~~~~~~~~~~

- Laravel - Elegant PHP framework with expressive syntax

  - MVC architecture
  - Eloquent ORM
  - Blade templating engine
  - Authentication and authorization

**Node.js/JavaScript**
^^^^^^^^^^^^^^^^^^^^^^

- Full-stack JavaScript development
- Express.js framework
- Real-time applications
- Microservices architecture

**Java**
^^^^^^^^

- Enterprise-level applications
- Spring framework ecosystem
- Strong typing and performance
- Cross-platform compatibility

🔧 Development Topics
---------------------

Authentication & Authorization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Authentication Methods
^^^^^^^^^^^^^^^^^^^^^^

- **Sessions/Cookies** - Server-side session management
- **JWT (JSON Web Tokens)** - Stateless token-based auth
- **OAuth 2.0** - Third-party authorization protocol
- **Multi-factor Authentication** - Enhanced security layers

Authorization Patterns
^^^^^^^^^^^^^^^^^^^^^^

- Role-based access control (RBAC)
- Permission-based systems
- Resource-level authorization
- API key management

Middleware & Processing
~~~~~~~~~~~~~~~~~~~~~~~

Express.js Middleware
^^^^^^^^^^^^^^^^^^^^^

- Request/response processing pipeline
- Logging, authentication, error handling
- Custom middleware development
- Third-party middleware integration

Django Middleware
^^^^^^^^^^^^^^^^^

- Request/response processing layers
- Security and session management
- Custom middleware creation
- Performance optimization

Version Control & Collaboration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Git Fundamentals
^^^^^^^^^^^^^^^^

- Repository initialization and management
- Branching strategies and workflows
- Merge conflicts and resolution
- Collaborative development practices

Development Workflow
^^^^^^^^^^^^^^^^^^^^

- Feature branch development
- Code review processes
- Continuous integration setup
- Release management

Deployment & Infrastructure
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Containerization
^^^^^^^^^^^^^^^^

- **Docker** - Application packaging and deployment
- Container orchestration
- Multi-environment consistency
- Microservices deployment

Cloud Services
^^^^^^^^^^^^^^

- **AWS** - Amazon Web Services platform
- **Azure** - Microsoft cloud platform
- **Google Cloud** - Google’s cloud infrastructure
- Serverless and Function-as-a-Service

CI/CD Pipelines
^^^^^^^^^^^^^^^

- Automated testing and integration
- **GitHub Actions** - Workflow automation
- **Jenkins** - Build and deployment automation
- Quality gates and deployments

📏 Best Practices
-----------------

Code Quality
~~~~~~~~~~~~

- Clean code principles and patterns
- Error handling and logging
- Security best practices
- Performance optimization techniques

Database Design
~~~~~~~~~~~~~~~

- Normalization and schema design
- Index optimization and query performance
- Data integrity and constraints
- Backup and recovery strategies

API Design
~~~~~~~~~~

- RESTful design principles
- Proper HTTP status codes
- Comprehensive documentation
- Versioning and backward compatibility

Security Considerations
~~~~~~~~~~~~~~~~~~~~~~~

- Input validation and sanitization
- SQL injection prevention
- Cross-site scripting (XSS) protection
- Authentication and authorization

Framework Choice
----------------

.. figure:: assets/backend-framework-comparison.svg
   :alt: Comparison of Express.js, FastAPI, NestJS, ASP.NET Core, Laravel, Django, and Spring Boot by language, structure, and selection signal
   :align: center
   :width: 100%
   :class: topic-infographic

   Choose a framework by matching its conventions and ecosystem to the project.

Every framework solves a different problem. Compare the programming language,
amount of built-in structure, team experience, deployment environment, and
required ecosystem before comparing benchmark results.

.. list-table:: Backend Framework Comparison
   :header-rows: 1
   :widths: 16 14 28 42

   * - Framework
     - Language
     - Development style
     - Strong selection signal
   * - **Express.js**
     - JavaScript or TypeScript
     - Minimal routing and middleware with few imposed conventions
     - Choose it when a Node.js service needs flexibility and the team is
       prepared to select its own libraries and project structure.
   * - **FastAPI**
     - Python
     - API-first development with type-driven validation and generated OpenAPI
       documentation
     - Choose it for Python APIs, including data and machine-learning services,
       that benefit from typed request models and asynchronous I/O.
   * - **NestJS**
     - TypeScript
     - Opinionated modules, controllers, providers, and dependency injection
     - Choose it when a Node.js team wants consistent architecture across a
       larger application or codebase.
   * - **ASP.NET Core**
     - C#
     - Cross-platform middleware pipeline with built-in dependency injection
       and the wider .NET ecosystem
     - Choose it for .NET services that need strong tooling, cloud integration,
       and support for large application teams.
   * - **Laravel**
     - PHP
     - Full-stack MVC framework with Eloquent ORM and an integrated application
       ecosystem
     - Choose it for PHP applications that benefit from productive conventions,
       server-rendered features, queues, and common business workflows.
   * - **Django**
     - Python
     - Batteries-included web framework with ORM, authentication, forms,
       templates, and an administration site
     - Choose it for data-backed Python web applications that can reuse its
       built-in application and content-management features.
   * - **Spring Boot**
     - Java or Kotlin
     - Convention-based setup for the Spring ecosystem with dependency
       injection, data access, security, and operational integrations
     - Choose it for JVM services that need the Spring ecosystem and established
       enterprise integration patterns.

Use the matrix to shortlist candidates, then validate the choice with a small
prototype that includes one representative endpoint, authentication, database
access, error handling, tests, and the intended deployment target.

There is no universal "best" framework.

The right choice depends on your language, project requirements, and team.


🔗 Related Sections
-------------------

- `Frontend Development <../frontend/>`__ - Client-side development
- `DevOps <../devops/>`__ - Infrastructure and deployment
- `Computer Science <../computer-science/>`__ - Fundamental algorithms
  and concepts
- `Cybersecurity <../cybersecurity/>`__ - Security practices and
  protocols

--------------

*Build robust, scalable, and secure server-side applications.*
