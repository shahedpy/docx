.. _spring-boot-fundamentals:

Spring Boot Fundamentals
========================

Overview
--------

Spring Framework is a modular Java application platform providing Dependency
Injection (IoC), Aspect-Oriented Programming (AOP), web MVC, data access, and
transaction management. **Spring Boot** builds on top of the Spring Framework
with opinionated defaults, auto-configuration, starter dependencies, and
embedded HTTP servers so backend services can be packaged as self-contained
runnable JARs without manual XML or boilerplate setup.

Prerequisites
-------------

- :doc:`Java Fundamentals <../../programming/java>` (interfaces, annotations,
  exceptions, collections, and threads)
- :doc:`Backend Architecture Overview <../overview>`

Spring Framework vs Spring Boot
-------------------------------

.. list-table:: Spring Framework Compared with Spring Boot
   :header-rows: 1
   :widths: 20 40 40

   * - Dimension
     - Spring Framework
     - Spring Boot
   * - Configuration
     - Manual XML or explicit Java ``@Configuration`` setup.
     - Auto-configuration (``@EnableAutoConfiguration``) infers beans from classpath dependencies.
   * - Project setup
     - Manual dependency alignment and version compatibility tuning.
     - Opinionated defaults and curated ``spring-boot-starter-*`` Bill of Materials (BOM).
   * - Server runtime
     - Typically packaged as a ``.war`` and deployed to an external servlet container (Tomcat, Jetty).
     - Embedded Tomcat, Jetty, or Undertow bundled directly inside an executable ``.jar``.
   * - Best fit
     - Legacy enterprise systems requiring fine-grained manual container wiring.
     - Modern REST APIs, microservices, and cloud-native backends prioritizing fast delivery.

Inversion of Control and Dependency Injection
---------------------------------------------

**Inversion of Control (IoC)** shifts responsibility for instantiating,
configuring, and assembling objects from application classes to the Spring
container (``ApplicationContext``). Objects instantiated and managed by this
container are called **Spring Beans**.

Spring implements IoC primarily through **Dependency Injection (DI)**, supplying
a class's required collaborators rather than letting the class call ``new``:

1. **Constructor Injection (Recommended):** Dependencies are passed through the
   class constructor and stored in ``private final`` fields. Objects are
   guaranteed valid at construction time and trivial to unit-test with mock
   dependencies without reflection.
2. **Setter Injection:** Uses public setter methods annotated with
   ``@Autowired`` for optional or reconfigurable dependencies.
3. **Field Injection:** Places ``@Autowired`` directly on private fields.
   Avoid in production code because it hides class dependencies, prevents
   ``final`` immutability, and couples tests to reflection or the container.

.. code-block:: java

   @Service
   public class OrderService {
       private final OrderRepository orderRepository;

       // Constructor injection (single constructor does not require @Autowired)
       public OrderService(OrderRepository orderRepository) {
           this.orderRepository = orderRepository;
       }
   }

Spring Stereotype and Bean Annotations
--------------------------------------

Spring detects managed classes automatically during component scanning using
stereotype annotations or explicit ``@Bean`` factory methods inside
configuration classes:

.. list-table:: Common Bean Definition Annotations
   :header-rows: 1
   :widths: 22 48 30

   * - Annotation
     - Purpose
     - Typical Layer
   * - ``@Component``
     - Generic Spring-managed component when no specialized layer fits.
     - Cross-cutting helpers
   * - ``@Service``
     - Marks business-logic and transaction-boundary components.
     - Service layer
   * - ``@Repository``
     - Marks Data Access Objects (DAOs) and translates low-level SQL exceptions into Spring ``DataAccessException``.
     - Persistence layer
   * - ``@Controller``
     - Handles web requests and resolves server-rendered HTML view names (such as Thymeleaf).
     - Web MVC layer
   * - ``@RestController``
     - Combines ``@Controller`` and ``@ResponseBody`` to serialize return values directly as JSON or XML.
     - REST API layer
   * - ``@Configuration``
     - Marks a Java configuration class declaring explicit bean definitions.
     - Configuration layer
   * - ``@Bean``
     - Method-level annotation inside ``@Configuration`` returning third-party or customized objects as beans.
     - Infrastructure wiring

.. legacy-anchor:: how-spring-boot-starts-up

Spring Boot Startup Lifecycle
-----------------------------

An entry class annotated with ``@SpringBootApplication`` combines
``@SpringBootConfiguration``, ``@EnableAutoConfiguration``, and
``@ComponentScan``.

.. figure:: assets/spring-boot-ioc-and-startup-lifecycle.svg
   :alt: Spring Boot startup sequence from main() through ApplicationContext creation, component scanning, auto-configuration, and embedded Tomcat startup, paired with the IoC bean graph and constructor injection comparison.
   :align: center
   :class: topic-infographic

   Spring Boot startup sequence and IoC constructor injection across application layers.

.. code-block:: java

   import org.springframework.boot.SpringApplication;
   import org.springframework.boot.autoconfigure.SpringBootApplication;

   @SpringBootApplication
   public class BillingApplication {
       public static void main(String[] args) {
           SpringApplication.run(BillingApplication.class, args);
       }
   }

Common Spring Boot Starters
---------------------------

Starters aggregate cohesive dependency sets with tested version combinations:

.. list-table:: Frequently Used Spring Boot Starters
   :header-rows: 1
   :widths: 34 66

   * - Starter Dependency
     - Provided Capabilities
   * - ``spring-boot-starter-web``
     - Spring MVC, Jackson JSON serialization, and embedded Tomcat for HTTP/REST services.
   * - ``spring-boot-starter-data-jpa``
     - Spring Data JPA repositories, Hibernate ORM, and transaction management.
   * - ``spring-boot-starter-validation``
     - Bean Validation (Jakarta Validation) backed by Hibernate Validator.
   * - ``spring-boot-starter-security``
     - Filter-chain authentication, CSRF protection, and method-level authorization.
   * - ``spring-boot-starter-actuator``
     - Production health checks (``/actuator/health``), metrics, and readiness/liveness probes.
   * - ``spring-boot-starter-test``
     - JUnit 5, Mockito, AssertJ, and ``MockMvc`` integration testing utilities.

Spring Boot Guides
------------------

.. toctree::
   :maxdepth: 1

   rest_apis
   jpa_and_hibernate

Related Topics
--------------

- :doc:`Microservices Architecture <../../system_analysis_and_design/microservices>`
- :doc:`Authentication and Authorization <../../authentication/index>`
- :doc:`Web Security Threats <../web_security_threats>`

