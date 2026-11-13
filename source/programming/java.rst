.. _java-fundamentals:

Java Fundamentals for Backend Development
=========================================

Overview
--------

Java is a statically typed, compiled, object-oriented programming language
designed for portability across operating systems ("Write Once, Run
Anywhere"). It powers high-throughput backend APIs, distributed data pipelines,
and enterprise microservices through the Java Virtual Machine (JVM), a rich
standard library, and mature tooling such as Maven, Gradle, and Spring Boot.

Platform Architecture: JDK, JRE, and JVM
----------------------------------------

Java separates compilation from platform-specific machine execution by targeting
an intermediate binary format called bytecode (``.class`` files).

.. figure:: assets/java-jdk-jre-jvm-architecture.svg
   :alt: Java platform architecture showing .java compilation via javac to .class bytecode executed on the JVM, nested containment of JVM inside JRE inside JDK, and core JDK CLI utilities.
   :align: center
   :class: topic-infographic

   Java compilation pipeline, runtime containment layers, and essential JDK CLI tools.

- **JVM (Java Virtual Machine):** Loads, verifies, and executes ``.class``
  bytecode. Its execution engine combines an interpreter with a Just-In-Time
  (JIT) compiler that optimizes hot code paths into native CPU instructions,
  while managing heap allocation through automatic garbage collection.
- **JRE (Java Runtime Environment):** Bundles the JVM with the standard class
  libraries (``java.lang``, ``java.util``, ``java.io``, ``java.net``) required
  to execute compiled Java programs. Since Java 11, standalone public JRE
  installers were retired in favor of JDK installations or minimal custom
  runtime images built with ``jlink``.
- **JDK (Java Development Kit):** Superset containing the JRE libraries, the
  JVM, and developer CLI utilities needed to compile, package, document,
  debug, and profile Java applications:

.. list-table:: Core JDK Command-Line Utilities
   :header-rows: 1
   :widths: 20 80

   * - Tool
     - Responsibility
   * - ``javac``
     - Compiles ``.java`` source files into platform-independent ``.class`` bytecode.
   * - ``java``
     - Starts the JVM, loads compiled classes or ``.jar`` artifacts, and invokes ``main``.
   * - ``jar``
     - Bundles compiled class files and manifests into compressed ``.jar`` archives.
   * - ``jdb``
     - Command-line debugger built on the Java Debug Architecture (JDA / JDI).
   * - ``javadoc``
     - Extracts structured doc comments (``/** ... */``) into HTML API reference pages.
   * - ``jconsole``
     - Graphical JMX client for live inspection of heap memory, threads, and loaded MBeans.

Object-Oriented Modeling and Method Overriding
----------------------------------------------

Java models domain state and behavior through classes, interfaces, and
inheritance. For general object-oriented principles (encapsulation,
abstraction, inheritance, and polymorphism), see
:doc:`Object-Oriented Programming <object_oriented_programming>`.

In Java, **method overriding** enables runtime polymorphism: when a subclass
redefines an inherited method signature with ``@Override``, the JVM dispatches
the concrete implementation based on the runtime object rather than the
declared reference type:

.. code-block:: java

   class NotificationSender {
       public void send(String recipient, String message) {
           System.out.println("Sending generic message to " + recipient);
       }
   }

   class EmailSender extends NotificationSender {
       @Override
       public void send(String recipient, String message) {
           System.out.println("Dispatching SMTP email to " + recipient);
       }
   }

   public class Main {
       public static void main(String[] args) {
           NotificationSender sender = new EmailSender();
           sender.send("user@example.com", "Order confirmed");
       }
   }

Interfaces vs Abstract Classes
------------------------------

Choose an **interface** to define a behavioral capability across unrelated
types (including multiple interface implementation) and an **abstract class**
when closely related subclasses share common mutable state or initialization logic.

.. list-table:: Interface vs Abstract Class in Modern Java
   :header-rows: 1
   :widths: 22 39 39

   * - Characteristic
     - ``interface``
     - ``abstract class``
   * - Abstraction level
     - Pure behavioral contract (can include ``default``, ``static``, and Java 9+ ``private`` helper methods).
     - Partial abstraction combining ``abstract`` signatures with concrete methods and shared logic.
   * - Fields and state
     - Constants only (implicitly ``public static final``); cannot hold per-instance mutable state.
     - Supports instance fields, static fields, and any access modifier (``private``, ``protected``, ``public``).
   * - Constructors
     - Cannot declare constructors.
     - Can declare constructors invoked via ``super(...)`` by subclasses.
   * - Multiple inheritance
     - A class may implement multiple interfaces (``implements A, B``).
     - A class may extend at most one superclass (``extends BaseClass``).
   * - Primary use case
     - Service contracts, callbacks, repository interfaces, strategy capabilities.
     - Shared base templates with protected state and common helper implementations.

Exception Handling
------------------

Java separates normal execution paths from error recovery using exceptions
and five structured keywords: ``try``, ``catch``, ``finally``, ``throw``, and
``throws``.

- **Checked exceptions** (subclasses of ``Exception`` other than
  ``RuntimeException``) represent recoverable external conditions such as
  ``IOException`` and must be caught or declared with ``throws``.
- **Unchecked exceptions** (subclasses of ``RuntimeException``) indicate
  programming bugs or invalid inputs such as ``IllegalArgumentException`` and
  ``NullPointerException``.
- Use **try-with-resources** whenever handling ``AutoCloseable`` resources
  (database connections, streams, sockets) so cleanup executes deterministically.

.. code-block:: java

   public int divideSafely(int numerator, int denominator) {
       try {
           if (denominator == 0) {
               throw new IllegalArgumentException("Denominator must not be zero");
           }
           return numerator / denominator;
       } catch (IllegalArgumentException ex) {
           System.err.println("Invalid arithmetic input: " + ex.getMessage());
           return 0;
       } finally {
           // Always runs after try or catch unless JVM exits abruptly
           System.out.println("Calculation attempt completed");
       }
   }

Java Collections Framework
--------------------------

The Java Collections Framework provides reusable interfaces and optimized data
structures in ``java.util``. Rather than fixed-size raw arrays, collections
offer dynamic resizing, traversal contracts, and standard algorithms.

.. figure:: assets/java-collections-hierarchy-matrix.svg
   :alt: Java Collections Framework hierarchy separating Iterable and Collection (List, Set, Queue) from the standalone Map key-value hierarchy, along with common concrete implementations.
   :align: center
   :class: topic-infographic

   Java Collections Framework interface hierarchy and representative memory models.

.. list-table:: Choosing the Right Java Collection Implementation
   :header-rows: 1
   :widths: 15 30 55

   * - Interface
     - Common Implementations
     - Behavioral Guarantees & Backend Use Case
   * - ``List<E>``
     - ``ArrayList``, ``LinkedList``
     - Ordered sequence permitting duplicates. Use ``ArrayList`` by default for O(1) indexed access; ``LinkedList`` implements both ``List`` and ``Deque`` for frequent head/tail mutations.
   * - ``Set<E>``
     - ``HashSet``, ``LinkedHashSet``, ``TreeSet``
     - Enforces uniqueness (no duplicate elements via ``equals``/``hashCode`` or comparator). ``HashSet`` offers O(1) average lookup; ``TreeSet`` keeps elements sorted in O(log n).
   * - ``Queue<E>``
     - ``ArrayDeque``, ``PriorityQueue``
     - ``ArrayDeque`` provides fast double-ended FIFO queues and stacks without synchronization overhead; ``PriorityQueue`` schedules highest-priority items first using a binary heap.
   * - ``Map<K, V>``
     - ``HashMap``, ``LinkedHashMap``, ``TreeMap``, ``ConcurrentHashMap``
     - Standalone key-value interface (does **not** extend ``Collection``). Use ``HashMap`` for general lookups and ``ConcurrentHashMap`` for thread-safe in-memory caches and registries.

Multithreading and Concurrency Basics
-------------------------------------

Backend servers often handle many I/O-bound requests in parallel. Java supports
concurrent execution within a single process using threads:

1. Extending the ``Thread`` class directly (limits inheritance flexibility).
2. Implementing the ``Runnable`` (or ``Callable<V>``) interface and passing it
   to a ``Thread`` or, in production backends, to a managed ``ExecutorService``
   thread pool.

Always launch concurrent work with ``thread.start()``, which asks the JVM to
allocate a new thread stack and invoke ``run()`` asynchronously. Calling
``thread.run()`` directly executes the method synchronously inside the caller's
existing thread.

.. code-block:: java

   class RequestWorker implements Runnable {
       private final String jobId;

       RequestWorker(String jobId) {
           this.jobId = jobId;
       }

       @Override
       public void run() {
           System.out.println("Processing " + jobId + " on " + Thread.currentThread().getName());
       }
   }

   public class ThreadDemo {
       public static void main(String[] args) {
           Thread worker = new Thread(new RequestWorker("job-101"));
           worker.start(); // Schedules run() on a separate worker thread
       }
   }

.. note::

   For server-side backends running on Java 21+, prefer thread pools via
   ``Executors.newFixedThreadPool(...)`` or virtual threads via
   ``Executors.newVirtualThreadPerTaskExecutor()`` rather than manually spawning
   unbounded raw ``Thread`` instances per request.

Related Topics
--------------

- :doc:`Object-Oriented Programming <object_oriented_programming>`
- :doc:`Spring Boot Fundamentals <../backend/spring_boot/index>`
- :doc:`Operating System Processes and Threads <../operating_system/index>`

