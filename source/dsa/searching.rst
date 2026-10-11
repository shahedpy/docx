Searching Algorithms
====================

Searching asks whether a target is present or where it occurs. The available
ordering and structure determine which algorithm applies.

Linear Search
-------------

Inspect elements in order until the target is found. This works on unsorted
data and costs O(n) time in the worst case and O(1) extra space. The first
matching index is returned when values repeat; ``-1`` means no match.

.. code-block:: cpp

   #include <cassert>
   #include <cstddef>
   #include <vector>

   int linear_search(const std::vector<int>& values, int target) {
       for (std::size_t index = 0; index < values.size(); ++index) {
           if (values[index] == target) {
               return static_cast<int>(index);
           }
       }
       return -1;
   }

   int main() {
       assert(linear_search({}, 3) == -1);
       assert(linear_search({4, 2, 4}, 4) == 0);
       assert(linear_search({4, 2, 4}, 5) == -1);
   }

Binary Search
-------------

On an ascending, random-access sequence, compare the target with the middle
element and discard half the remaining candidates. This takes O(log n) time
and O(1) extra space for an iterative implementation. Sorting an unsorted
input first adds its own cost. A linked list lacks efficient middle access,
so binary search is usually a poor fit for it.

Return the index of a target, or ``-1`` if absent:

.. code-block:: cpp

   #include <cassert>
   #include <cstddef>
   #include <vector>

   int binary_search(const std::vector<int>& values, int target) {
       std::size_t low = 0;
       std::size_t high = values.size();
       while (low < high) {
           const std::size_t middle = low + (high - low) / 2;
           if (values[middle] < target) {
               low = middle + 1;
           } else if (values[middle] > target) {
               high = middle;
           } else {
               return static_cast<int>(middle);
           }
       }
       return -1;
   }

   int main() {
       assert(binary_search({}, 3) == -1);
       assert(binary_search({1}, 1) == 0);
       assert(binary_search({1, 3, 5, 7}, 7) == 3);
       assert(binary_search({1, 3, 5, 7}, 4) == -1);
   }

The interval is half-open: ``low`` is included and ``high`` is excluded.
Each iteration removes at least one candidate. With duplicate values this
version returns any matching index, not necessarily the first one.

Greedy Best-First Search
------------------------

Greedy best-first search uses a graph, a priority queue, and a
heuristic. Study graph representation and traversal first, then see
:ref:`the worked graph search example <graph-greedy-best-first-search>`.

See :doc:`Graph Algorithms <graph_algorithms>` for breadth-first and
depth-first traversal.
