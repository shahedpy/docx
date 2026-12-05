Data Structures and Algorithms
==============================

.. figure:: assets/data-structures-and-algorithms-topic-map.svg
   :alt: Concrete array cells, a FIFO queue, and a tree illustrate access patterns. A problem
         specification selects the relevant structure and algorithm. Complexity and edge-case
         testing determine whether the choice fits; these alternatives are not stages in one
         algorithm.
   :align: center
   :width: 100%
   :class: topic-infographic

   Choose a structure for the operations your problem actually needs.

.. toctree::
   :maxdepth: 1
   :caption: Core topics

   complexity_analysis
   data_structures
   cpp_stl
   hidden_data_structures_in_everyday_software
   advanced_data_structures
   core_algorithmic_topics
   recursion
   backtracking
   searching
   sorting
   graph_algorithms
   problem_solving_patterns

Overview
--------

Data structures organize information in memory. Algorithms define the steps
used to search, transform, and reason about that information.

Study Order
-----------

1. Master asymptotic bounds (:math:`O`, :math:`\Omega`, :math:`\Theta`) and
   time/space complexity derivation in :doc:`complexity_analysis`, and keep the
   :ref:`complexity reference <dsa-complexity-reference>` handy.
2. Learn contiguous arrays, strings, 2D matrices, linked lists, stacks, queues, deques,
   circular ring buffers, hash maps, sets, LRU caches, trees, heaps, and graphs
   in :doc:`data_structures`, pair them with :doc:`C++ STL containers and iterators <cpp_stl>`,
   and explore how they power real software in
   :doc:`hidden_data_structures_in_everyday_software`.
3. Master call stack frames, base cases, and reduction mechanics in :doc:`recursion`,
   then apply depth-first constraint pruning in :doc:`backtracking`.
4. Practice :doc:`linear and binary search <searching>`, then
   :doc:`sorting <sorting>` and its stability and space trade-offs.
5. Study :doc:`graph_algorithms` for traversal before heuristic search and
   minimum spanning trees.
6. Apply reusable techniques from :doc:`problem_solving_patterns` to arrays,
   linked lists, intervals, and grids.
7. Explore the comprehensive taxonomy of challenges across all nine computational
   domains in :doc:`core_algorithmic_topics` to test your understanding from
   foundational operations to complex dynamic programming and backtracking constraints.
8. Study :doc:`advanced_data_structures` for approximate membership and counting,
   ordered indexes, integrity proofs, and write-heavy storage.

Practice Workflow
-----------------

For each topic:

1. Explain the structure or algorithm in plain language.
2. Implement it without relying on a library shortcut.
3. Record its time and space complexity.
4. Test empty, minimal, typical, and large inputs.
5. Compare it with at least one alternative approach.

Related Topics
--------------

- :doc:`Core Algorithmic Topics <core_algorithmic_topics>`
- :doc:`Programming Fundamentals <../programming/fundamentals>`
- :doc:`System Design <../system_analysis_and_design/system_design>`

.. _dsa-complexity-reference:

Complexity Reference
--------------------

Big O describes growth as input size increases, not an exact execution time.
Record whether a bound is average, amortized, or worst case.

.. list-table:: Typical operations
   :header-rows: 1

   * - Operation
     - Time
     - Condition
   * - Array indexing
     - O(1)
     - Direct access by index
   * - Linear search
     - O(n)
     - May inspect every element
   * - Binary search
     - O(log n)
     - Sorted random-access sequence
   * - Hash-table lookup
     - O(1) average; O(n) worst case
     - Depends on hashing and collisions
   * - Efficient comparison sorting
     - O(n log n)
     - Algorithm-specific space and stability

Binary Search Practice
----------------------

The worked example and its edge cases are in :doc:`Searching <searching>`.
