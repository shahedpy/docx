.. _object-oriented-programming-language:

Object-Oriented Programming Language
=====================================

Overview
--------

Object-oriented programming (OOP) organizes software around objects that
combine data with the operations that act on that data. A class-based object
usually contains state in attributes and behavior in methods. Objects can
collaborate through clearly defined interfaces instead of directly changing
one another's internal state.

OOP is a programming paradigm, not one single language. Many languages are
multi-paradigm and support object-oriented design together with structured,
procedural, or functional techniques.

Core Concepts
-------------

Object
    A runtime entity with identity, state, and behavior. For example, a
    ``BankAccount`` object can hold an account balance and expose deposit and
    withdrawal operations.

Class
    A definition used to create objects with a common structure and behavior.
    An object created from a class is an instance of that class.

Attribute
    Data associated with an object, such as an account owner or balance.

Method
    A function associated with an object or class. Methods usually read or
    change the object's state or perform an operation related to it.

Interface
    The operations a caller is allowed to use without depending on internal
    implementation details.

The Four Common Principles
--------------------------

Encapsulation
    Keep related state and behavior together, and control how internal state
    can be changed. Encapsulation reduces accidental coupling between callers
    and implementation details.

Abstraction
    Expose the details needed to use a capability while hiding details that
    are irrelevant to the caller. A caller can use ``account.deposit(100)``
    without knowing how the balance is stored.

Inheritance
    Define a new type from an existing type so it can reuse or specialize
    behavior. Inheritance can be useful for a genuine subtype relationship,
    but deep hierarchies often make behavior difficult to predict.

Polymorphism
    Allow code to work with different concrete types through a common
    interface. Each type can provide its own implementation of the same
    operation.

Composition is often a safer alternative to inheritance. Instead of making
one class extend another, a class can contain or delegate to smaller objects.
This keeps responsibilities explicit and makes individual parts easier to
replace or test.

Example
-------

This C++ class encapsulates balance changes behind public methods. The
``private`` access specifier prevents callers from changing ``balance_``
directly, while the ``const`` accessor lets them read the balance:

.. code-block:: cpp

   #include <stdexcept>

   class BankAccount {
   private:
       double balance_ = 0.0;

   public:
       void deposit(double amount) {
           if (amount <= 0.0) {
               throw std::invalid_argument("amount must be positive");
           }
           balance_ += amount;
       }

       void withdraw(double amount) {
           if (amount <= 0.0) {
               throw std::invalid_argument("amount must be positive");
           }
           if (amount > balance_) {
               throw std::runtime_error("insufficient funds");
           }
           balance_ -= amount;
       }

       double balance() const {
           return balance_;
       }
   };

.. figure:: assets/object-state-and-methods.svg
   :alt: A caller uses the public deposit, withdraw, and balance methods on a BankAccount object.
         The methods validate amounts before changing the private balance; callers cannot change
         that state directly.
   :align: center
   :width: 100%
   :class: topic-infographic

   A BankAccount owns the rules that preserve its balance.

The caller uses ``deposit`` and ``withdraw`` rather than changing the balance
directly. The class owns the rules for valid balance changes, which keeps the
invariant in one place. In C++, ``private`` enforces this boundary, and the
``const`` accessor communicates that reading the balance does not modify the
object.

Class-Based and Prototype-Based Languages
------------------------------------------

Object-oriented languages do not all model objects in the same way:

- **Class-based languages** create instances from class definitions. Examples
  include Java, C++, C#, Kotlin, and Python.
- **Prototype-based languages** create objects from other objects or delegate
  behavior through a prototype chain. JavaScript is the most widely known
  example, although it also provides ``class`` syntax.

The syntax differs, but both styles can encapsulate state, expose behavior,
and support polymorphic collaboration between objects.

Java: Constructor Chaining and Class Members
---------------------------------------------

Java distinguishes the current object from its superclass and distinguishes
per-object fields from class-level members.

Constructor chaining
~~~~~~~~~~~~~~~~~~~~

In an instance context, ``this`` names the current object, while ``super``
qualifies access to its direct superclass. In a constructor, ``this(...)``
delegates to another constructor in the same class, while ``super(...)`` calls
a constructor in the direct superclass.

A constructor can contain at most one explicit constructor invocation: either
``this(...)`` or ``super(...)``, not both. A constructor that delegates with
``this(...)`` can reach another constructor that calls ``super(...)``, so both
forms can occur along the same constructor chain. If a constructor contains
neither invocation, Java supplies ``super()`` when the superclass has an
accessible no-argument constructor.

The familiar rule that ``this(...)`` or ``super(...)`` must be the first
statement applies to older Java language levels. Since Java 25, flexible
constructor bodies allow a restricted prologue before the invocation; the
prologue cannot freely use the object being constructed. Keeping the invocation
first remains compatible with older language levels.

.. code-block:: java

   class BaseUser {
       private final int id;

       BaseUser(int id) {
           this.id = id;
       }
   }

   class User extends BaseUser {
       private final String name;                 // instance field
       private static int userCount;              // shared class field
       static final int MAX_NAME_LENGTH = 80;     // compile-time constant

       User(String name) {
           this(name, 1);                         // delegates within User
       }

       User(String name, int id) {
           super(id);                             // calls BaseUser constructor
           this.name = name;                      // sets this object's field
           userCount++;
       }

       static int userCount() {
           int count = userCount;                 // local variable
           return count;
       }

       static String nameOf(User user) {
           return user.name;                      // instance access via reference
       }
   }

Fields and methods
~~~~~~~~~~~~~~~~~~

Instance variable
    A non-``static`` field declared in a class. Each object has its own value;
    fields receive default values if they are not explicitly initialized.

Local variable
    A variable declared in a method, constructor, or block. Its scope is
    limited to that region, and it must be assigned before it is read.

Static variable (class variable)
    A field declared with ``static``. It belongs to the declaring class and is
    shared by that class's instances rather than stored separately in each
    object.

Static method (class method)
    A method declared with ``static`` and called in relation to the class,
    commonly as ``User.userCount()``. It has no current ``this`` object, so it
    cannot use ``this`` or directly access instance fields or methods. It can
    access an instance member through an explicit object reference when that
    member is accessible, as ``nameOf`` demonstrates.

Constant
    ``final`` prevents reassignment. Java's *constant variable* has a narrower
    definition: it is a ``final`` primitive or ``String`` variable initialized
    with a compile-time constant expression. ``static final`` is the common
    pattern for a class constant; a ``final`` reference to a mutable object
    does not make that object immutable.

For the formal rules, see the Java Language Specification sections on
`constructor bodies <https://docs.oracle.com/javase/specs/jls/se27/html/jls-8.html#jls-8.8.7>`__,
`constructor invocations <https://docs.oracle.com/javase/specs/jls/se27/html/jls-8.html#jls-8.8.7.1>`__,
`variable kinds and constants <https://docs.oracle.com/javase/specs/jls/se27/html/jls-4.html#jls-4.12.3>`__,
and `static methods <https://docs.oracle.com/javase/specs/jls/se27/html/jls-8.html#jls-8.4.3.2>`__.

Languages and Examples
----------------------

Commonly used object-oriented or object-capable languages include:

- Java, C++, C#, Kotlin, and Swift;
- Python and Ruby;
- TypeScript and JavaScript; and
- Objective-C and PHP.

Most of these languages are not object-oriented only. Python, JavaScript,
TypeScript, Ruby, and Swift can also express functional or procedural code.
Check the language's conventions and standard library before choosing an
object-oriented design for a particular problem.

Benefits and Trade-offs
-----------------------

OOP can be a good fit when a system has long-lived entities, clear ownership
of state, and behavior that changes by type.

Benefits include:

- encapsulated state and validation rules;
- reusable abstractions and interfaces;
- easier substitution of implementations through polymorphism; and
- boundaries that match domain concepts such as users, orders, or payments.

Costs and risks include:

- unnecessary classes for simple data transformations;
- indirection that makes a small operation harder to trace;
- inheritance hierarchies with surprising shared behavior; and
- mutable shared state that is difficult to test or use concurrently.

Use the smallest object model that makes ownership and behavior clearer. Do
not create a class only to wrap one function, and do not use inheritance when
composition or a plain function communicates the design more directly.

OOP and Structured Programming
------------------------------

These paradigms operate at different levels:

- structured programming organizes the control flow inside a function or
  method; and
- object-oriented programming organizes state, behavior, and collaboration
  between larger units.

An OOP method should still use clear sequence, selection, and iteration. OOP
does not remove the need for readable control flow, focused functions, tests,
or explicit error handling.

.. legacy-anchor:: when-to-use-it

Use Cases
---------

Consider an object-oriented design when:

- a concept has state and rules that should be kept together;
- multiple implementations need to satisfy the same interface;
- the domain has stable entities with meaningful behavior; or
- a team benefits from explicit ownership and replaceable components.

Prefer functions, modules, or simple data structures when the problem is a
small transformation with no meaningful lifecycle or behavior boundary.

Related Topics
--------------

- :doc:`Fundamentals of Programming <fundamentals>`
- :doc:`Structured Programming Language <structured_programming>`
- :doc:`Python <python>`
- :doc:`Code Quality Warning Signs <code_quality_warning_signs>`
