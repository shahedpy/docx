.. _spring-boot-jpa-hibernate:

Spring Data JPA, Hibernate, and ORM
===================================

Overview
--------

**Object-Relational Mapping (ORM)** maps object-oriented Java domain models
onto relational database tables, columns, and foreign keys so application code
interacts with domain objects instead of hand-writing repetitive JDBC
boilerplate and ``ResultSet`` mapping logic. For underlying relational schema
design, keys, joins, and ACID guarantees, see :doc:`SQL and Relational
Databases <../../sql/index>`.

JPA vs Hibernate
----------------

Teams commonly use **JPA** and **Hibernate** together: JPA defines the standard
contract while Hibernate supplies the execution engine.

.. list-table:: Comparing the JPA Specification and Hibernate ORM
   :header-rows: 1
   :widths: 22 39 39

   * - Dimension
     - JPA (Jakarta Persistence)
     - Hibernate ORM
   * - Nature
     - Standard Java/Jakarta EE specification (interfaces and annotations in ``jakarta.persistence``).
     - Concrete open-source ORM framework implementing the JPA specification.
   * - Provider portability
     - High: application code relies on portable annotations and ``EntityManager`` contracts.
     - Lower when calling Hibernate-specific APIs or annotations directly.
   * - Caching
     - Specification defines shared L2 cache hooks (``Cacheable``) minimally.
     - Full first-level session cache (default) plus optional second-level and query caches.
   * - Query language
     - JPQL (Jakarta Persistence Query Language) operating on entities.
     - HQL (Hibernate Query Language, a superset of JPQL) and Criteria extensions.
   * - Ecosystem role
     - Programming model exposed by ``spring-boot-starter-data-jpa``.
     - Default persistence provider bundled by Spring Boot.

Essential JPA Entity Annotations
--------------------------------

.. list-table:: Core Persistence Mapping Annotations
   :header-rows: 1
   :widths: 28 72

   * - Annotation
     - Purpose
   * - ``@Entity``
     - Registers the Java class as a persistent entity backed by a database table.
   * - ``@Table(name = "...")``
     - Overrides the default table name and lets you declare indexes or unique constraints.
   * - ``@Id``
     - Designates the entity's primary key field.
   * - ``@GeneratedValue``
     - Configures automatic primary key generation (such as ``GenerationType.IDENTITY`` or ``SEQUENCE``).
   * - ``@Column``
     - Customizes column name, nullability (``nullable = false``), length, or uniqueness.
   * - ``@OneToOne``
     - Declares a 1:1 association between two entities.
   * - ``@OneToMany`` / ``@ManyToOne``
     - Declares parent-child 1:N and N:1 foreign-key associations.
   * - ``@ManyToMany``
     - Declares N:M associations mediated through an intermediate join table.
   * - ``@JoinColumn``
     - Names the foreign key column on the owning side of an association.
   * - ``@Transient``
     - Excludes a computed field from database persistence.

Entity and ``JpaRepository`` Example
------------------------------------

``JpaRepository<T, ID>`` generates CRUD methods, pagination, sorting, and
derived SQL queries from method names at startup without boilerplate DAO
classes:

.. code-block:: java

   import jakarta.persistence.*;
   import org.springframework.data.jpa.repository.JpaRepository;
   import java.util.List;
   import java.util.Optional;

   @Entity
   @Table(name = "students")
   public class Student {
       @Id
       @GeneratedValue(strategy = GenerationType.IDENTITY)
       private Long id;

       @Column(name = "full_name", nullable = false, length = 120)
       private String name;

       @Column(nullable = false, unique = true)
       private String email;

       protected Student() {} // Required by JPA

       public Long getId() { return id; }
       public String getName() { return name; }
       public String getEmail() { return email; }
   }

   public interface StudentRepository extends JpaRepository<Student, Long> {
       List<Student> findByName(String name);
       Optional<Student> findByEmail(String email);
   }

Entity Relationships and Fetch Strategies
-----------------------------------------

JPA models relational cardinalities across object references:

- ``@OneToOne`` places a unique foreign key on one side (for example ``User``
  referencing ``Address``).
- ``@ManyToOne`` / ``@OneToMany`` links many child records (such as
  ``Employee`` holding ``dept_id``) to one parent ``Department``. Always mark
  the child side as the owning side with ``@JoinColumn`` and set
  ``mappedBy`` on the parent ``@OneToMany`` collection.
- ``@ManyToMany`` pairs collections through an associative join table (for
  example ``student_course`` with ``student_id`` and ``course_id``), modeled
  with ``@JoinTable``.

.. figure:: assets/jpa-hibernate-relationships-and-n-plus-one.svg
   :alt: JPA entity relationship mappings (1:1, 1:N/N:1, and N:M join table) and comparison between N+1 LAZY query round trips and single-query JOIN FETCH or @EntityGraph loading.
   :align: center
   :class: topic-infographic

   Entity relationship mappings and fixing the N+1 query problem with JOIN FETCH.

Fetch types control when related rows are queried from the database:

- ``FetchType.LAZY`` loads associated rows only when application code first
  accesses the proxy or collection (default for ``@OneToMany`` and ``@ManyToMany``).
- ``FetchType.EAGER`` immediately fetches associated entities in the initial load.
  Because JPA defaults ``@ManyToOne`` and ``@OneToOne`` to ``EAGER``, configure
  them explicitly to ``FetchType.LAZY`` on large domain graphs to avoid pulling
  unexpected tables on every read.

The N+1 Query Problem and Solutions
-----------------------------------

When code runs ``1`` query to load *N* parent entities and then iterates over a
``LAZY`` child relationship (such as ``department.getEmployees()``), Hibernate
fires *N* additional ``SELECT`` statements — **1 + N queries total**. At scale,
network round-trip latency severely degrades response time.

Prevent N+1 queries using targeted fetch optimizations:

1. **``JOIN FETCH`` in JPQL:** Fetches parents and needed children in a single
   SQL ``JOIN`` query.
2. **``@EntityGraph``:** Declaratively overrides fetch paths on specific
   repository methods while keeping entity mappings ``LAZY`` everywhere else.

.. code-block:: java

   public interface DepartmentRepository extends JpaRepository<Department, Long> {

       @Query("SELECT DISTINCT d FROM Department d LEFT JOIN FETCH d.employees")
       List<Department> findAllWithEmployees();

       @EntityGraph(attributePaths = {"employees"})
       List<Department> findByActiveTrue();
   }

Hibernate Caching Levels
------------------------

- **First-Level Cache (Session / Persistence Context):** Enabled automatically
  for every transaction or ``EntityManager`` scope. Repeated lookups of the
  same primary key inside one session return the cached instance without extra
  SQL queries.
- **Second-Level Cache (SessionFactory / Application):** Optional shared cache
  across requests (backed by Ehcache, Caffeine, or Redis) suited for
  read-heavy, slowly changing reference tables.
- **Query Cache:** Optional cache storing entity IDs returned by parameterized
  queries; pair with the second-level cache so cached IDs resolve without
  extra database hits.

Related Topics
--------------

- :doc:`Spring Boot Fundamentals <index>`
- :doc:`Building REST APIs with Spring Boot <rest_apis>`
- :doc:`SQL and Relational Databases <../../sql/index>`
- :doc:`Caching Architecture and Redis <../../system_analysis_and_design/caching>`

