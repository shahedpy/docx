Searching Algorithms
====================

Searching asks whether a target is present or where it occurs. The available
ordering and structure determine which algorithm applies.

Linear Search
-------------

Inspect elements in order until the target is found. This works on unsorted
data and costs O(n) time in the worst case and O(1) extra space. The first
match is returned when values repeat.

.. code-block:: python

   def linear_search(values, target):
       for index, value in enumerate(values):
           if value == target:
               return index
       return None

   assert linear_search([], 3) is None
   assert linear_search([4, 2, 4], 4) == 0
   assert linear_search([4, 2, 4], 5) is None

Binary Search
-------------

On an ascending, random-access sequence, compare the target with the middle
element and discard half the remaining candidates. This takes O(log n) time
and O(1) extra space for an iterative implementation. Sorting an unsorted
input first adds its own cost. A linked list lacks efficient middle access,
so binary search is usually a poor fit for it.

Return the index of a target, or ``None`` if absent:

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
version returns any matching index, not necessarily the first one.

Greedy Best-First Search
------------------------

Greedy best-first search uses a graph, a priority queue, and a
heuristic. Study graph representation and traversal first, then see
:ref:`the worked graph search example <graph-greedy-best-first-search>`.

See :doc:`Graph Algorithms <graph_algorithms>` for breadth-first and
depth-first traversal.
