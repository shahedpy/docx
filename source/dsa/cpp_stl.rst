.. _dsa-cpp-stl:

C++ Standard Template Library (STL)
===================================

.. figure:: assets/cpp-stl-containers-and-iterators.svg
   :alt: Architectural overview of the C++ STL showing the four container families (Sequence, Ordered Associative, Unordered Hash, and Adapters), the half-open [begin, end) and [rbegin, rend) iterator boundary model, and how iterators bridge containers with STL algorithms and functors.
   :align: center
   :width: 100%
   :class: topic-infographic

   The C++ STL separates data storage (containers) from generic operations (algorithms) using iterators and function objects.

Overview
--------

The **Standard Template Library (STL)** provides generic, type-safe, and
complexity-guaranteed implementations of fundamental data structures and
algorithms in C++. Using STL components avoids manual memory management bugs
and keeps algorithmic code concise and portable.

Core Components of the STL
--------------------------

.. list-table:: Four pillars of the C++ STL
   :header-rows: 1
   :widths: 20 80
   :class: wrapped-table

   * - Component
     - Responsibility
   * - **Containers**
     - Manage memory and storage layout for collections (``vector``, ``list``, ``deque``, ``set``, ``map``, ``unordered_map``).
   * - **Iterators**
     - Provide pointer-like traversal over half-open ranges ``[begin(), end())`` without exposing internal container layout.
   * - **Algorithms**
     - Implement reusable operations (``std::sort``, ``std::reverse``, ``std::find``, ``std::binary_search``) over iterator ranges.
   * - **Functors**
     - Function objects (e.g., ``std::greater<int>()``) and lambdas that customize comparison or transformation behavior.

Container Categories
--------------------

.. list-table:: STL container families and operational trade-offs
   :header-rows: 1
   :widths: 18 26 32 24
   :class: wrapped-table

   * - Category
     - Containers
     - Underlying Structure &amp; Ordering
     - Typical Lookup / Update
   * - **Sequence**
     - ``vector``, ``deque``, ``list``
     - Linear order; ``vector`` is contiguous, ``list`` is doubly linked
     - ``vector`` index :math:`O(1)`
   * - **Ordered Associative**
     - ``set``, ``multiset``, ``map``, ``multimap``
     - Balanced binary search tree (Red-Black Tree); sorted by key
     - :math:`O(\log n)`
   * - **Unordered (Hash)**
     - ``unordered_set``, ``unordered_map``
     - Hash table with bucket chaining; arbitrary order
     - :math:`O(1)` average, :math:`O(n)` worst
   * - **Adapters**
     - ``stack``, ``queue``, ``priority_queue``
     - Restricted interface over a sequence container or binary heap
     - :math:`O(1)` (``stack``/``queue``), :math:`O(\log n)` (heap)

Iterators
---------

Iterators abstract element positions across containers:

- ``begin()``: Points to the first element.
- ``end()``: Points **one past** the last element (sentinel; never dereference).
- ``rbegin()``: Points to the last element for reverse traversal.
- ``rend()``: Points **one before** the first element.

Common STL Operations and Functions
-----------------------------------

.. list-table:: Frequently used container methods and ``<algorithm>`` utilities
   :header-rows: 1
   :widths: 28 72
   :class: wrapped-table

   * - Function / Method
     - Purpose
   * - ``size()``, ``empty()``
     - Return element count or check whether the container has zero elements (:math:`O(1)`).
   * - ``push_back()``, ``pop_back()``
     - Append or remove the final element (``vector``, ``deque``, ``list``, ``string``).
   * - ``insert()``, ``erase()``
     - Insert or remove elements by position or key.
   * - ``std::find(b, e, val)``
     - Linearly search ``[b, e)`` and return an iterator to the first match (or ``e`` if absent).
   * - ``std::sort(b, e)``
     - Sort random-access range ``[b, e)`` in :math:`O(n \log n)` average/worst time.
   * - ``std::reverse(b, e)``
     - Reverse elements in ``[b, e)`` in place in :math:`O(n)` time.

Worked Example (C++)
--------------------

.. code-block:: cpp

   #include <algorithm>
   #include <functional>
   #include <iostream>
   #include <map>
   #include <set>
   #include <string>
   #include <unordered_map>
   #include <vector>

   int main() {
       std::vector<int> values = {5, 2, 8, 1, 4};
       std::sort(values.begin(), values.end());                  // 1 2 4 5 8
       std::sort(values.begin(), values.end(), std::greater<int>()); // 8 5 4 2 1

       std::set<int> unique_sorted = {3, 1, 4, 1};               // {1, 3, 4}
       std::unordered_map<std::string, int> counts;
       counts["apple"] = 3;
       counts["apple"]++;

       std::cout << "vector size: " << values.size() << '\n';
       std::cout << "set contains 3: " << unique_sorted.count(3) << '\n';
       std::cout << "apple count: " << counts["apple"] << '\n';
       return 0;
   }

Related Topics
--------------

- :doc:`data_structures`: Conceptual memory models behind arrays, lists, stacks, queues, hash tables, and heaps.
- :doc:`complexity_analysis`: Big O bounds for container operations.
- :doc:`searching` and :doc:`sorting`: Implementations of the algorithms wrapped by ``<algorithm>``.
