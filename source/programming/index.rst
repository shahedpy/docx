Languages and Core Concepts
===========================

.. figure:: assets/programming-fundamentals-topic-map.svg
   :alt: An input list is processed by a named function using iteration. The function returns a
         transformed list. An expected-output check verifies behavior, linking inputs, data
         structures, functions, control flow, and tests in one concrete example.
   :align: center
   :width: 100%
   :class: topic-infographic

   Trace data through representation, control, output, and verification.

.. toctree::
   :maxdepth: 2
   :caption: Programming Topics

   computer_architecture
   fundamentals
   developer_vocabulary
   structured_programming
   object_oriented_programming
   python
   java
   go
   swift
   programming_language_domains
   build_real_projects
   code_quality_warning_signs

Programming Languages for DevOps
---------------------------------

Choose a language for the task, runtime, and team rather than trying to use
one language for every kind of automation.

.. list-table:: Common languages used in operational work
   :header-rows: 1
   :widths: 16 42 42

   * - Language
     - Useful for
     - Considerations
   * - Bash
     - Short shell workflows and commands already exposed by a Unix-like system.
     - Quote expansions, check exit codes, and avoid growing complex scripts into untested applications.
   * - Python
     - APIs, data transformation, network automation, and cross-platform scripts.
     - Use a project environment and declared dependencies for reusable tools.
   * - Go
     - Small compiled command-line tools, network services, and portable utilities.
     - Compile and distribute an executable; plan how it will receive configuration and updates.
   * - Swift
     - Fast compiled CLI tools, zero-GC backend microservices, and system monitoring.
     - Compile with SwiftPM; take advantage of ARC memory determinism and strict concurrency.
   * - PowerShell
     - Windows administration and cross-platform automation in PowerShell environments.
     - Use native cmdlets and explicit error handling instead of assuming Unix shell behavior.

Python has a broad language reference in :doc:`Python <python>`. The
Linux-specific shell workflow belongs in :doc:`Bash Scripting and Task
Automation <../devops/linux/bash_scripting>`, while this section covers
:doc:`Java <java>`, :doc:`Go <go>`, and :doc:`Swift <swift>` as compiled and
managed runtime options for backend services, operational tools, and
high-performance applications. For architectural trade-offs across AI, web,
mobile, embedded IoT, and automation, see :doc:`Programming Language Domains and
Ecosystems <programming_language_domains>`. For core system software, process
management, virtual memory, and CPU scheduling, see :doc:`Operating System
<../operating_system/index>`.
