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

Overview
--------

Data structures organize information in memory. Algorithms define the steps
used to search, transform, and reason about that information.

Study Order
-----------

1. Analyze time and space complexity with Big O notation.
2. Learn arrays, strings, linked lists, stacks, and queues.
3. Practice hash tables, sets, trees, heaps, and graphs.
4. Implement searching, sorting, traversal, and recursion.
5. Study problem-solving patterns such as two pointers, sliding windows,
   divide and conquer, greedy algorithms, and dynamic programming.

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

- :doc:`Programming Fundamentals <../programming/fundamentals>`
- :doc:`Python <../programming/python>`
- :doc:`Engineering Concepts <../programming/engineering_concepts>`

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
-----------------------

Return the index of a target in an ascending sorted sequence, or ``None``:

.. code-block:: python

   def binary_search(values, target):
       low, high = 0, len(values)
       while low < high:
           middle = (low + high) // 2
           if values[middle] < target:
               low = middle + 1
           elif values[middle] > target:
               high = middle
           else:
               return middle
       return None

   assert binary_search([], 3) is None
   assert binary_search([1], 1) == 0
   assert binary_search([1, 3, 5, 7], 7) == 3
   assert binary_search([1, 3, 5, 7], 4) is None

The interval is half-open: ``low`` is included and ``high`` is excluded.
Each iteration removes at least one candidate. With duplicate values this
version returns any matching index. The search uses O(log n) time and O(1)
extra space; sorting the input first has a separate cost.
