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

For a graph with a goal, greedy best-first search explores the frontier
vertex with the smallest heuristic estimate ``h(vertex)`` of remaining cost.
A min-heap orders the frontier. The heuristic guides the search but does not
guarantee a shortest path, even when edge weights are available. Use
breadth-first search for shortest paths in an unweighted graph, or a suitable
cost-aware algorithm for weighted shortest paths.

This example returns a path if it reaches the goal. It marks vertices when
they are removed from the heap, so a vertex is expanded at most once:

.. code-block:: python

   from heapq import heappop, heappush

   def greedy_best_first(graph, start, goal, heuristic):
       frontier = [(heuristic[start], start, [start])]
       visited = set()
       while frontier:
           _, vertex, path = heappop(frontier)
           if vertex in visited:
               continue
           if vertex == goal:
               return path
           visited.add(vertex)
           for neighbor in graph.get(vertex, ()):
               if neighbor not in visited:
                   heappush(frontier, (heuristic[neighbor], neighbor,
                                       path + [neighbor]))
       return None

   graph = {"A": ["B", "C"], "B": ["E"], "C": ["D"], "D": ["E"]}
   estimate = {"A": 3, "B": 1, "C": 2, "D": 1, "E": 0}
   assert greedy_best_first(graph, "A", "E", estimate) == ["A", "B", "E"]

Every reachable vertex needs a heuristic value. On finite graphs the visited
set prevents cycles; duplicate frontier entries may still consume memory.
Without graph-specific assumptions, exploration can reach O(V + E) vertices
and the heap can cost O(log E) per push or pop. Path copying in this teaching
example also adds work and memory; store parent pointers for larger graphs.

See :doc:`Graph Algorithms <graph_algorithms>` for breadth-first and
depth-first traversal.
