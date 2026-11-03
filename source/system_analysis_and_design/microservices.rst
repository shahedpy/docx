.. _microservices-architecture:

Microservices Architecture
==========================

.. figure:: assets/microservices-topic-map.svg
   :alt: Architecture map illustrating client ingress via API gateway to loosely coupled microservices with dedicated databases, coordinated through service discovery, centralized configuration, an asynchronous event broker, and an observability plane.
   :align: center
   :width: 100%
   :class: topic-infographic

   Autonomous domain services communicate over lightweight network protocols and own their persistence boundaries.

Overview
--------

Microservices architecture is an architectural style that structures an
application as a collection of small, autonomous, loosely coupled services.
Each service models a distinct business capability within a bounded context, runs
in its own isolated process, manages its own persistence store, and communicates
with other services through lightweight network mechanisms such as REST APIs,
gRPC, or asynchronous message streams.

In traditional monolithic architectures, all functional domains (such as user
management, product catalog, checkout, payment processing, and notification)
are compiled and executed as a single operating process against a shared database.
While monoliths offer simplicity during early development, they can create
organizational friction, scaling bottlenecks, and high blast radiuses as teams
and codebases grow. Microservices address these constraints by establishing
strict operational and architectural boundaries around individual capabilities.

.. list-table:: Core characteristics of microservices
   :header-rows: 1
   :widths: 25 75

   * - Characteristic
     - Technical manifestation
   * - Bounded Context
     - Aligned strictly with Domain-Driven Design (DDD) business capabilities.
   * - Autonomous Deployability
     - Deployed independently to production without coordinating releases across teams.
   * - Decentralized Data
     - Each service strictly owns its database schema; direct cross-database queries are forbidden.
   * - Polyglot Persistence & Tech
     - Teams select programming languages, frameworks, and database engines tailored to their domain.
   * - Isolated Blast Radius
     - Runtime faults, memory leaks, or crashes in one service do not cascade to the entire application.
   * - Network-Centric Contracts
     - Inter-service integration occurs exclusively over documented, versioned network protocols.


Monolithic vs. Microservices Architecture
-----------------------------------------

Choosing between a monolithic architecture and a microservices architecture is an
engineering trade-off between deployment simplicity and operational autonomy.

.. figure:: assets/monolith-vs-microservices.svg
   :alt: Diagram comparing a monolithic application containing tightly coupled layers on a single shared database versus microservices with an API gateway and dedicated databases per service.
   :align: center
   :width: 100%
   :class: topic-infographic

   A monolith bundles all modules in a single runtime unit; microservices isolate services and data stores across network boundaries.

Architectural Comparison
~~~~~~~~~~~~~~~~~~~~~~~~

The following matrix compares how system attributes differ between monolithic
and microservices architectures:

.. list-table:: Architectural comparison: Monolith vs. Microservices
   :header-rows: 1
   :widths: 18 41 41

   * - Dimension
     - Monolithic Architecture
     - Microservices Architecture
   * - Structure
     - Single unified codebase and single deployable artifact (JAR, WAR, binary).
     - Multiple independent repositories/modules deployed as isolated container workloads.
   * - Coupling
     - High internal code coupling; modules invoke in-memory methods directly.
     - Loose coupling over network protocols (HTTP/REST, gRPC, AMQP, Kafka).
   * - Deployment
     - All-or-nothing release; changes to one module require redeploying the entire system.
     - Independent release lifecycles; individual services deploy continuously.
   * - Scalability
     - Vertical scaling or horizontal cloning of the entire application bundle.
     - Fine-grained horizontal scaling targeted strictly at resource-constrained services.
   * - Technology Stack
     - Uniform technology stack across all functional modules.
     - Polyglot capability (e.g., Java for orders, Go for payments, Node.js for catalog).
   * - Data Ownership
     - Single shared relational or document database across all modules.
     - Database-per-Service pattern; each service encapsulates its own schema and data store.
   * - Development Velocity
     - High initial speed; declines as team size and codebase complexity grow.
     - High sustained speed for autonomous, cross-functional teams ("two-pizza teams").
   * - Blast Radius
     - High; a critical bug, unhandled exception, or memory leak can crash the whole process.
     - Low; failure is isolated to the affected service while upstreams degrade gracefully.
   * - Operational Overhead
     - Low; simple build pipelines, single runtime to monitor and log.
     - High; requires container orchestration, service discovery, distributed tracing, and CI/CD.

Trade-offs and Decision Matrix
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Neither architecture is universally superior. Adopt the pattern that matches your
organizational scale, product maturity, and operational capability:

**When to choose a Monolithic Architecture:**

- Early-stage startups, minimum viable products (MVPs), and proof-of-concept projects.
- Small engineering teams (fewer than 10 to 15 engineers) where team coordination costs are low.
- Simple or nascent business domains where bounded contexts are not yet stable.
- Applications with limited traffic that easily run on single-node or basic load-balanced servers.
- Teams lacking dedicated platform engineering or container orchestration infrastructure.

**When to choose a Microservices Architecture:**

- Large, multi-team engineering organizations requiring autonomous release cycles.
- Applications with high transaction volume and distinct scaling bottlenecks (e.g., streaming vs. billing).
- Systems with strict zero-downtime release requirements and frequent daily deployments.
- Organizations seeking to enforce fault isolation and avoid single points of failure.
- Systems requiring diverse execution environments (e.g., GPU machine learning alongside high-throughput I/O).

.. tip::

   Before jumping directly to microservices, consider a :ref:`Modular Monolith <architecture-modular-monolith>`.
   A modular monolith enforces strict domain boundaries and module interfaces within a single
   deployable artifact, enabling rapid feature delivery while keeping the option open to extract
   individual services when operational scale justifies the network cost.


Core Architectural Principles
-----------------------------

Successful microservice implementations adhere to seven foundational principles:

1. **Single Responsibility Principle (SRP):** Each microservice models a single
   business capability within the domain. It has a single reason to change.
   For example, an ``Order Service`` handles order placement and status transitions,
   while a ``Payment Service`` strictly manages transactions and payment provider integrations.

2. **Loose Coupling and High Cohesion:** High cohesion ensures related domain logic
   and state remain together within the same service boundary. Loose coupling ensures
   internal implementation changes (such as database migrations or library upgrades)
   do not break dependent services.

3. **Autonomous Deployability:** Every service must be capable of being built,
   tested, and deployed to production independently. Coordinated lock-step deployments
   across multiple microservices represent a distributed monolith antipattern.

4. **Decentralized Data Management:** Data belongs exclusively to the service that
   owns the domain capability. No service directly queries or writes to another service's
   tables. Cross-service data exchanges must occur via published API contracts or asynchronous events.

5. **Fault Isolation and Resilience:** Services must anticipate downstream outages.
   Architectures employ protective patterns including circuit breakers, client-side
   timeouts, bulkhead pools, and graceful fallbacks to prevent cascading failures.

6. **Technology Diversity (Polyglot Engineering):** Teams have the flexibility to
   select optimal frameworks, storage engines, and programming languages suited to
   their workload, rather than forcing a one-size-fits-all compromise.

7. **Design for Observability:** In distributed environments, every service must
   emit structured logs, health indicators, time-series metrics, and distributed
   trace context to make multi-hop transactions transparent and debuggable.


Ecosystem Architecture and Core Components
------------------------------------------

A production microservices ecosystem consists of domain services supported by
standardized platform infrastructure components:

.. list-table:: Core architectural components in a microservices platform
   :header-rows: 1
   :widths: 22 28 50

   * - Component
     - Representative Technologies
     - Role and Responsibilities
   * - **Client Ingress**
     - Web SPAs, Mobile Apps, Third Parties
     - External users initiating requests across public networks.
   * - **API Gateway**
     - Spring Cloud Gateway, Kong, Envoy
     - Single entry point; handles routing, SSL termination, JWT validation, and rate limiting.
   * - **Domain Microservices**
     - Spring Boot, Go, FastAPI, Node.js
     - Encapsulate business logic, domain models, and private data stores.
   * - **Service Registry**
     - Netflix Eureka, HashiCorp Consul, CoreDNS
     - Dynamic catalog of active service instances, network IPs, and health heartbeats.
   * - **Configuration Server**
     - Spring Cloud Config, HashiCorp Vault
     - Centralized, versioned configuration management and dynamic runtime property refreshes.
   * - **Load Balancer**
     - Nginx, AWS ALB, Spring Cloud LoadBalancer
     - Distributes traffic evenly across horizontal service instances (client-side or edge).
   * - **Message Broker**
     - Apache Kafka, RabbitMQ, AWS SQS
     - Buffers asynchronous domain events, enables publish-subscribe, and absorbs traffic spikes.
   * - **Telemetry Plane**
     - Prometheus, Grafana, OpenTelemetry, Jaeger
     - Ingests metrics, distributed traces, and aggregated logs for unified observability.


Inter-Service Communication Patterns
------------------------------------

Microservices coordinate their actions through two fundamental communication styles:
synchronous request-response and asynchronous event-driven messaging.

.. figure:: assets/microservices-communication-flows.svg
   :alt: Comparison of synchronous REST/gRPC communication versus asynchronous event publishing and pub/sub message consumption.
   :align: center
   :width: 100%
   :class: topic-infographic

   Synchronous calls block awaiting immediate responses; asynchronous event publishing decouples services in time and availability.

Synchronous Communication: REST and gRPC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In synchronous communication, the client service sends a request over the network
and pauses execution until it receives a response or encounters a timeout:

- **REST APIs over HTTP/1.1 or HTTP/2:** The industry standard for external client-to-service
  traffic and general inter-service communication. Uses standard HTTP verbs (``GET``, ``POST``,
  ``PUT``, ``DELETE``) and JSON payloads. Highly human-readable, universally supported,
  and easy to inspect.

- **gRPC over HTTP/2:** Developed by Google, gRPC uses binary serialization via
  Protocol Buffers (Protobuf) over HTTP/2 multiplexed streams. It provides strongly typed
  contract definitions (``.proto`` files), compact payload sizes, bi-directional streaming,
  and significantly lower latency. Ideal for high-throughput, low-latency internal
  service-to-service calls.

.. note::

   Synchronous calls couple services in availability and latency. If Service A synchronously
   calls Service B, which calls Service C, the response time is additive:

   .. math::

      T_{\text{total}} = T_A + T_B + T_C + 2 \times T_{\text{network}}

   Furthermore, if Service C experiences an outage or network partition, Service A
   fails unless protected by circuit breakers and fallbacks.

Asynchronous Communication: Message Queues and Event Streaming
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In asynchronous communication, the caller emits a message or event and immediately
resumes its own processing without waiting for the recipient:

- **Message Queues (Point-to-Point):** A producer publishes a message to a named
  queue. A single consumer from a worker pool receives and processes each message.
  Guarantees load leveling and decoupled execution (e.g., RabbitMQ, Amazon SQS).

- **Event-Driven Publish-Subscribe (Pub/Sub):** A service publishes an event (such as
  ``OrderCreated``) to a central event topic. Multiple independent subscriber services
  (e.g., Inventory, Payment, and Notification) each consume their own copy of the event
  independently (e.g., Apache Kafka, Google Cloud Pub/Sub).

.. list-table:: Synchronous vs. Asynchronous communication comparison
   :header-rows: 1
   :widths: 20 40 40

   * - Aspect
     - Synchronous (REST / gRPC)
     - Asynchronous (Kafka / RabbitMQ)
   * - Execution Model
     - Blocking request-reply; caller waits for result.
     - Non-blocking fire-and-forget; caller resumes immediately.
   * - Temporal Coupling
     - Both services must be online simultaneously.
     - Producer and consumer operate completely independently in time.
   * - Failure Blast Radius
     - Downstream latency or failure directly affects caller.
     - Messages buffer durably in broker if consumer is down.
   * - Data Consistency
     - Immediate consistency within the call chain.
     - Eventual consistency across downstream services.
   * - Primary Use Cases
     - Real-time queries, search lookups, user authentication.
     - State transitions, order processing, email notifications, audit trails.


Data Management in Microservices
--------------------------------

Managing data is the most challenging architectural aspect of microservices.
Traditional relational monoliths rely on ACID database transactions to maintain
integrity across modules. In a microservices architecture, data is decentralized.

The Database-per-Service Pattern
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Each microservice must strictly own and encapsulate its persistence store:

- Other services cannot connect directly to another service's database.
- Database tables, schemas, and stored procedures are internal private implementation details.
- Foreign keys cannot cross service boundaries; reference records using domain IDs (UUIDs).
- Database migrations can run at any time without coordinating downtime with other teams.

.. list-table:: Shared Database vs. Database-per-Service
   :header-rows: 1
   :widths: 22 39 39

   * - Criterion
     - Shared Database (Monolithic Style)
     - Database-per-Service (Microservices Style)
   * - Data Ownership
     - Shared by all application modules.
     - Strictly encapsulated within the owning service.
   * - Schema Coupling
     - High; schema changes risk breaking unrelated features.
     - Zero; internal schema changes remain invisible to consumers.
   * - Scalability
     - Limited by the hardware ceiling of the central database.
     - Individual databases scale horizontally according to load.
   * - Technology Freedom
     - Single database engine for all data types.
     - Polyglot persistence tailored to specific data structures.
   * - Transaction Model
     - Local ACID transactions spanning multiple entities.
     - Distributed transactions managed via the Saga pattern.

Polyglot Persistence
~~~~~~~~~~~~~~~~~~~~

Because services own their data stores, teams select the database paradigm best
suited to their operational requirements:

- **Relational Databases (PostgreSQL, MySQL):** Structured relational schemas, strong
  ACID guarantees, and relational integrity. Ideal for ``User Service`` and ``Billing Service``.
- **Document Stores (MongoDB):** Flexible JSON hierarchical schemas and rapid querying.
  Ideal for ``Product Catalog Service``.
- **In-Memory Caches (Redis):** Sub-millisecond latency for session states, rate limiter
  counters, and transient caching.
- **Search Engines (Elasticsearch, OpenSearch):** Full-text search, fuzzy matching, and
  faceted filtering. Ideal for ``Search & Discovery Service``.
- **Wide-Column Stores (Apache Cassandra):** Massive write throughput and linear scaling
  for time-series metrics and IoT sensor streams.

Distributed Transactions and the Saga Pattern
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When a single business operation spans multiple microservices (such as placing an
order, charging a credit card, and updating inventory), traditional Two-Phase Commit
(2PC) distributed transactions fail at cloud scale. 2PC holds locks across network
calls, suffers from coordinator single points of failure, and degrades system availability.

Microservices solve this problem using the **Saga Pattern**. A saga is a sequence
of local transactions. Each transaction updates data within a single service and
publishes an event or message. Subsequent services react to the event and execute
their own local transactions:

.. figure:: assets/saga-compensation.svg
   :alt: Sequence diagram showing forward transactions committing locally and compensating transactions running in reverse order to reconcile state upon payment failure.
   :align: center
   :width: 70%
   :class: topic-infographic

   A saga coordinates local commits; if a downstream step fails, compensating transactions undo previously committed operations.

Sagas are coordinated through two approaches:

1. **Choreography-Based Saga (Decentralized):** Services listen to domain events and
   execute local transactions autonomously without a central coordinator.
   Best for simple workflows with 2 to 4 services.

2. **Orchestration-Based Saga (Centralized):** A dedicated orchestrator service (e.g.,
   an Order Saga Manager or a durable execution engine like Temporal) issues explicit
   commands to participant services, tracks the workflow state, and triggers compensating
   transactions if any step fails. Best for complex, mission-critical workflows.

.. important::

   Compensating transactions do not perform a database "rollback". They execute a new,
   forward business transaction that logically reverses the completed action (for example,
   issuing a refund rather than erasing a credit card charge record).
   Compensating actions must be designed to be completely :ref:`idempotent <architecture-idempotency>`.


Service Discovery and API Gateway
---------------------------------

In cloud and containerized environments, microservice instances scale dynamically,
restart, and obtain ephemeral IP addresses. Static routing is impossible.

Service Discovery
~~~~~~~~~~~~~~~~~

Service discovery automates instance location tracking:

1. **Registration:** When a service instance boots up, it registers its network
   location (IP address and port) with the Service Registry (e.g., Netflix Eureka, HashiCorp Consul).
2. **Heartbeats:** The instance sends periodic health heartbeats. If heartbeats stop,
   the registry evicts the unhealthy instance.
3. **Lookup:** Callers query the registry to obtain healthy endpoints.

Discovery operates in two modes:

- **Client-Side Discovery:** The calling client queries the registry directly, retrieves
  the active instance list, and applies a client-side load balancing algorithm (e.g.,
  Spring Cloud LoadBalancer).
- **Server-Side Discovery:** The client sends requests to an edge router or load balancer.
  The router queries the registry and forwards traffic (e.g., Kubernetes CoreDNS and ``kube-proxy``).

API Gateway Responsibilities
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The API Gateway acts as the secure front door for all external clients, isolating
internal microservice topologies:

- **Reverse Proxy Routing:** Maps public URL paths to internal services (e.g., ``/api/v1/users/**`` → ``http://user-service:8081``).
- **Security Offloading:** Validates incoming JSON Web Tokens (JWT) and OAuth2 scopes
  at the perimeter so internal services receive pre-authenticated requests.
- **Traffic Throttling & Rate Limiting:** Enforces token bucket or leaky bucket rate
  limits by client IP, API key, or user ID to mitigate denial-of-service attempts.
- **SSL/TLS Termination:** Terminates HTTPS certificates at the edge, reducing computational
  load on downstream services.
- **CORS Handling:** Enforces Cross-Origin Resource Sharing headers uniformly.
- **Request & Response Transformation:** Modifies headers, injects correlation trace IDs,
  and strips internal infrastructure details before returning responses.

.. code-block:: yaml
   :caption: Example Spring Cloud Gateway routing configuration (application.yml)

   spring:
     cloud:
       gateway:
         routes:
           - id: user-service-route
             uri: lb://USER-SERVICE
             predicates:
               - Path=/api/v1/users/**
             filters:
               - StripPrefix=2
               - name: RequestRateLimiter
                 args:
                   redis-rate-limiter.replenishRate: 10
                   redis-rate-limiter.burstCapacity: 20
           - id: order-service-route
             uri: lb://ORDER-SERVICE
             predicates:
               - Path=/api/v1/orders/**
             filters:
               - StripPrefix=2


Microservices Security Architecture
-----------------------------------

Distributed architectures increase the potential attack surface. Security must shift
from perimeter-only firewalls to a **Zero Trust** architecture where every network
request is authenticated and authorized.

Authentication and Authorization with OAuth2 and JWT
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Authentication is centralized using an Identity Provider (IdP) such as Keycloak,
Okta, or Auth0:

1. The client sends user credentials to the Identity Provider.
2. The IdP authenticates the user and returns an asymmetric cryptographically signed
   JSON Web Token (JWT).
3. The client attaches this token to the ``Authorization`` header of every request:

   .. code-block:: http

      GET /api/v1/orders/1042 HTTP/1.1
      Host: api.example.com
      Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTYiLCJuYW1lIjoiQWxpY2UiLCJyb2xlcyI6WyJVU0VSIiwiQURNSU4iXSwiZXhwIjoxNzg0ODIwMDAwfQ...

4. The API Gateway validates the JWT signature against the IdP's public key (JWKS)
   and extracts claims (user ID, roles, scopes).
5. Downstream services accept the validated claims passed in trusted internal headers
   (e.g., ``X-User-Id``) or re-verify the token statelessly.

Inter-Service Security
~~~~~~~~~~~~~~~~~~~~~~

- **Mutual TLS (mTLS):** Enforces bidirectional cryptographic verification and encryption
  for all internal service-to-service TCP traffic. Usually managed transparently by a
  Service Mesh (such as Istio or Linkerd).
- **Service-to-Service Scopes:** Services authenticate each other using client credentials
  grant tokens or cryptographic service accounts (SPIFFE/SPIRE).
- **Secrets Management:** Passwords, API keys, and certificates must never be stored in
  source code or Docker images. Use specialized secrets managers like HashiCorp Vault,
  Kubernetes Secrets, or AWS Secrets Manager with automated rotation.


Practical Implementation: Spring Boot Microservice
--------------------------------------------------

Spring Boot is an industry-standard framework for building Java microservices due to
its opinionated auto-configuration, embedded runtime (Tomcat/Jetty), and native integration
with Spring Cloud.

Project Structure
~~~~~~~~~~~~~~~~~

A production Spring Boot microservice follows Clean Architecture layering:

.. code-block:: text

   user-service/
   ├── pom.xml
   └── src/
       └── main/
           ├── java/com/example/userservice/
           │   ├── UserServiceApplication.java
           │   ├── controller/
           │   │   └── UserController.java
           │   ├── service/
           │   │   ├── UserService.java
           │   │   └── impl/UserServiceImpl.java
           │   ├── repository/
           │   │   └── UserRepository.java
           │   ├── model/
           │   │   └── User.java
           │   └── dto/
           │       ├── UserRequestDto.java
           │       └── UserResponseDto.java
           └── resources/
               └── application.yml

Maven Dependencies (pom.xml)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: xml
   :caption: Essential Spring Boot microservice dependencies

   <dependencies>
       <!-- Spring MVC REST Web Framework -->
       <dependency>
           <groupId>org.springframework.boot</groupId>
           <artifactId>spring-boot-starter-web</artifactId>
       </dependency>

       <!-- Spring Data JPA & Hibernate ORM -->
       <dependency>
           <groupId>org.springframework.boot</groupId>
           <artifactId>spring-boot-starter-data-jpa</artifactId>
       </dependency>

       <!-- Database Driver -->
       <dependency>
           <groupId>org.postgresql</groupId>
           <artifactId>postgresql</artifactId>
           <scope>runtime</scope>
       </dependency>

       <!-- Production Readiness: Health Checks & Metrics -->
       <dependency>
           <groupId>org.springframework.boot</groupId>
           <artifactId>spring-boot-starter-actuator</artifactId>
       </dependency>

       <!-- Prometheus Metrics Scrape Endpoint -->
       <dependency>
           <groupId>io.micrometer</groupId>
           <artifactId>micrometer-registry-prometheus</artifactId>
       </dependency>
   </dependencies>

Service Configuration (application.yml)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: yaml
   :caption: Externalized microservice configuration

   server:
     port: 8081

   spring:
     application:
       name: user-service
     datasource:
       url: jdbc:postgresql://localhost:5432/user_db
       username: app_user
       password: ${DB_PASSWORD:secret_local_dev}
     jpa:
       hibernate:
         ddl-auto: validate
       properties:
         hibernate:
           dialect: org.hibernate.dialect.PostgreSQLDialect

   management:
     endpoints:
       web:
         exposure:
           include: health,info,metrics,prometheus
     endpoint:
       health:
         show-details: when_authorized

Layered Code Implementation
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: java
   :caption: JPA Domain Entity (User.java)

   package com.example.userservice.model;

   import jakarta.persistence.*;
   import java.time.Instant;

   @Entity
   @Table(name = "users")
   public class User {
       @Id
       @GeneratedValue(strategy = GenerationType.IDENTITY)
       private Long id;

       @Column(nullable = false, unique = true)
       private String email;

       @Column(nullable = false)
       private String fullName;

       @Column(nullable = false)
       private Instant createdAt = Instant.now();

       // Getters, Setters, and Constructors omitted for brevity
   }

.. code-block:: java
   :caption: Data Access Repository (UserRepository.java)

   package com.example.userservice.repository;

   import com.example.userservice.model.User;
   import org.springframework.data.jpa.repository.JpaRepository;
   import org.springframework.stereotype.Repository;
   import java.util.Optional;

   @Repository
   public interface UserRepository extends JpaRepository<User, Long> {
       Optional<User> findByEmail(String email);
   }

.. code-block:: java
   :caption: REST API Controller (UserController.java)

   package com.example.userservice.controller;

   import com.example.userservice.model.User;
   import com.example.userservice.service.UserService;
   import org.springframework.http.HttpStatus;
   import org.springframework.http.ResponseEntity;
   import org.springframework.web.bind.annotation.*;

   import java.util.List;

   @RestController
   @RequestMapping("/users")
   public class UserController {
       private final UserService userService;

       public UserController(UserService userService) {
           this.userService = userService;
       }

       @GetMapping("/{id}")
       public ResponseEntity<User> getUserById(@PathVariable Long id) {
           return userService.findById(id)
                   .map(ResponseEntity::ok)
                   .orElseGet(() -> ResponseEntity.status(HttpStatus.NOT_FOUND).build());
       }

       @PostMapping
       public ResponseEntity<User> createUser(@RequestBody User user) {
           User created = userService.save(user);
           return ResponseEntity.status(HttpStatus.CREATED).body(created);
       }
   }


Containerization, Orchestration, and CI/CD
------------------------------------------

Deploying dozens of heterogeneous services requires standardized packaging,
automated testing, and resilient orchestration.

Virtual Machines vs. Containers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Traditional Virtual Machines (VMs) virtualize physical hardware; each VM requires a
full guest operating system, kernel, and hypervisor. Containers virtualize the
operating system; they share the host kernel while maintaining strict process, filesystem,
and network isolation through Linux namespaces and cgroups. Containers start in
seconds and consume a fraction of the memory.

.. list-table:: Virtual Machines vs. Containers
   :header-rows: 1
   :widths: 25 35 40

   * - Feature
     - Virtual Machine
     - Docker Container
   * - Architecture
     - Guest OS + Hypervisor + Hardware emulation
     - Host OS Kernel + Container Engine (containerd/Docker)
   * - Startup Time
     - Minutes
     - Milliseconds to seconds
   * - Resource Overhead
     - High (gigabytes of RAM per guest OS)
     - Minimal (shares host kernel memory)
   * - Portability
     - Hypervisor-dependent disk images
     - OCI image standard; runs anywhere Docker runs

Multi-Stage Dockerfile for Spring Boot
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A multi-stage build compiles the application in a build stage and copies only the
compiled JAR into a minimal, secure runtime image:

.. code-block:: dockerfile
   :caption: Production multi-stage Dockerfile

   # Stage 1: Build & Package
   FROM eclipse-temurin:21-jdk-alpine AS builder
   WORKDIR /app
   COPY .mvn/ .mvn
   COPY mvnw pom.xml ./
   RUN ./mvnw dependency:go-offline
   COPY src ./src
   RUN ./mvnw clean package -DskipTests

   # Stage 2: Minimal Distroless Runtime
   FROM eclipse-temurin:21-jre-alpine
   WORKDIR /app
   RUN addgroup -S appgroup && adduser -S appuser -G appgroup
   COPY --from=builder /app/target/*.jar app.jar
   USER appuser
   EXPOSE 8081
   ENTRYPOINT ["java", "-jar", "app.jar"]

Multi-Service Orchestration with Docker Compose
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For local development and testing, Docker Compose boots the microservices and their
isolated databases with a single command:

.. code-block:: yaml
   :caption: docker-compose.yml for local multi-service development

   version: '3.8'
   services:
     user-db:
       image: postgres:16-alpine
       environment:
         POSTGRES_DB: user_db
         POSTGRES_USER: app_user
         POSTGRES_PASSWORD: secret_local_dev
       ports:
         - "5432:5432"

     user-service:
       build: ./user-service
       ports:
         - "8081:8081"
       environment:
         SPRING_DATASOURCE_URL: jdbc:postgresql://user-db:5432/user_db
       depends_on:
         - user-db

     rabbitmq:
       image: rabbitmq:3-management-alpine
       ports:
         - "5672:5672"
         - "15672:15672"

Zero-Downtime Deployment Strategies
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In production Kubernetes clusters, microservices leverage progressive delivery
strategies to eliminate service interruptions during upgrades:

- **Rolling Update:** Kubernetes incrementally replaces old pods with new pods.
  Zero downtime is achieved, but the database and API contracts must remain backwards-compatible
  as version 1 and version 2 run concurrently for several minutes.
- **Blue-Green Deployment:** Two identical environments ("Blue" and "Green") are maintained.
  The new release deploys to the inactive environment. After passing validation checks,
  the load balancer or ingress router switches 100% of traffic instantly. Rollback is immediate
  if issues emerge.
- **Canary Deployment:** Routes a small percentage (e.g., 5%) of live production traffic
  to the new version. Automated telemetry evaluates error rates, p99 latency, and logs.
  If healthy, the canary expands to 100%; if errors spike, traffic immediately shifts back.


Distributed Observability and Testing
-------------------------------------

Debugging a production bug across a network of 30 microservices requires comprehensive
observability and automated testing pyramids.

The Three Pillars of Observability
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Metrics (Prometheus & Grafana):** Aggregated numerical measurements tracked over time.
   Tracks RED metrics (Rate, Errors, Duration) and USE metrics (Utilization, Saturation, Errors).
   Spring Boot Actuator exports JVM, HTTP request duration, and connection pool metrics
   at ``/actuator/prometheus``.

2. **Centralized Logging (ELK / OpenSearch / Loki):** Services emit structured JSON logs
   containing a standardized ``trace_id``, ``timestamp``, ``service_name``, and ``log_level``.
   Log shippers (Fluentbit, Vector) stream logs to a centralized cluster for querying.

3. **Distributed Tracing (OpenTelemetry & Jaeger):** When a request enters the API Gateway,
   it is assigned a globally unique ``TraceId``. As calls propagate across services and message
   queues, the W3C ``traceparent`` header is forwarded. Tracing visualizes the complete call
   tree, highlighting the exact microservice causing latency spikes.

The Microservices Testing Pyramid
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Unit Testing (JUnit 5, Mockito):** Fast tests targeting individual classes and business
  rules in complete isolation with mock dependencies.
- **Integration Testing (Testcontainers):** Verifies that the service interacts correctly
  with real backing services (such as PostgreSQL or RabbitMQ) spinning up transient Docker
  containers during the build.
- **Consumer-Driven Contract Testing (Pact):** Prevents breaking API changes between
  services without running the full distributed ecosystem. Consumers define expected
  requests and responses in a contract file; the provider validates its endpoints against
  that contract during its CI pipeline.
- **End-to-End (E2E) & Smoke Testing:** Verifies critical business journeys (such as
  checkout and payment) in staging environments before release.
- **Chaos Engineering (Chaos Mesh, Gremlin):** Deliberately introduces network latency,
  packet drops, and killed pods into pre-production to verify circuit breaker failover.


End-to-End Production Request Lifecycle
---------------------------------------

To understand how all microservice components harmonize, trace an e-commerce order
placement workflow:

.. code-block:: text

   [Client Device]
         │ (1. POST /api/v1/orders with JWT)
         ▼
   [API Gateway] ──(Validates JWT & Checks Rate Limits)
         │ (2. Routes request)
         ▼
   [Order Service] ──(Persists order status: PENDING in Order DB)
         │ (3. Emits 'order.created' event)
         ▼
   [Message Broker (Kafka)]
         ├──► [Payment Service] ──(Processes credit card charge against Payment DB)
         │          │ (Emits 'payment.completed' or 'payment.failed')
         │          ▼
         ├──► [Inventory Service] ──(Deducts stock allocation in Inventory DB)
         │
         └──► [Notification Service] ──(Consumes event & sends order confirmation email)

If the ``Payment Service`` encounters a declined card, it publishes a ``payment.failed``
event. The ``Order Service`` consumes this event and executes a compensating transaction,
updating the order state to ``CANCELLED``, while the ``Inventory Service`` releases the
reserved items.


Production Challenges and Solutions Checklist
---------------------------------------------

.. list-table:: Common microservices pitfalls and architectural solutions
   :header-rows: 1
   :widths: 25 35 40

   * - Challenge
     - Failure Mode
     - Production Solution
   * - **Data Consistency**
     - Lack of distributed ACID transactions causes partial data updates.
     - Implement the Saga pattern (Choreography/Orchestration) with idempotent compensation.
   * - **Cascading Failures**
     - A slow downstream service blocks threads in upstream callers until crashes occur.
     - Enforce short client timeouts, bulkhead thread pools, and Resilience4j circuit breakers.
   * - **Distributed Debugging**
     - Hard to determine which microservice failed during a multi-hop workflow.
     - Propagate W3C Trace IDs across all HTTP headers and Kafka records using OpenTelemetry.
   * - **API Breaking Changes**
     - Deploying a new service version breaks uncoordinated consumer clients.
     - Enforce backward compatibility, semantic versioning, and Pact contract testing in CI.
   * - **Operational Complexity**
     - Managing multiple services manually creates configuration drift.
     - Use container orchestration (Kubernetes), GitOps (ArgoCD), and declarative IaC (Terraform).


Related Topics
--------------

- See :ref:`architecture-microservices` in the :doc:`Architecture Patterns guide <architecture_patterns>` for high-level pattern comparisons.
- See :doc:`event_driven_systems` for detailed asynchronous messaging, publish-subscribe, and transactional outbox patterns.
- See :doc:`caching` for Redis cache-aside strategies across microservice layers.
- See :doc:`database` for database selection, indexing, and sharding trade-offs.
- See :doc:`../devops/docker` for container packaging and image optimization.
- See :doc:`../devops/kubernetes/index` for cluster orchestration and pod scheduling.
- See :doc:`../devops/delivery/cicd` for automated deployment pipelines and progressive delivery.
- See :doc:`../devops/observability` for metrics, logging, and tracing telemetry infrastructure.
- See :doc:`../authentication/index` for OAuth2, OIDC, and JWT token authentication.
- See :doc:`../backend/rest_api_design_patterns` for REST API design standards.

