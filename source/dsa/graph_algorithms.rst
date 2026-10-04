Graph Algorithms
================

Traversal visits vertices through their edges. A ``visited`` set avoids
repeated work and infinite loops on cyclic graphs. With an adjacency list,
both breadth-first and depth-first traversal take O(V + E) time and O(V)
extra space. Starting from one vertex visits only its reachable component;
run the traversal from every unvisited vertex to cover a disconnected graph.

Breadth-First Search
--------------------

**BFS** uses a FIFO queue. It explores all vertices one edge away before
moving to the next depth. It can find a path with the fewest edges in an
unweighted graph. Mark vertices when enqueuing them so they enter the queue
only once. BFS is also useful for checking whether a graph is bipartite by
assigning alternating colors to neighboring vertices.

Depth-First Search
------------------

**DFS** follows a branch as far as possible before backtracking, using
recursion or an explicit stack. Applications include cycle detection,
topological sorting of a directed acyclic graph, and exploring a maze.
A topological order exists only when the directed graph has no cycle.
Recursive implementations also use call-stack space and may exceed a
language's recursion limit on a deep graph.

.. _graph-greedy-best-first-search:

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

Minimum Spanning Trees
----------------------

For a connected, undirected, weighted graph, a **minimum spanning tree**
(MST) connects every vertex without cycles and has the lowest possible sum
of edge weights. If the graph is disconnected, the algorithms produce a
minimum spanning forest instead. MSTs are useful when designing low-total-
cost networks; they do not necessarily provide the shortest route between
any particular pair of vertices.

**Kruskal's algorithm** sorts edges by weight and adds an edge when it joins
two different components. A disjoint-set (union-find) structure tracks the
components. Sorting dominates at O(E log E) time.

**Prim's algorithm** grows a tree from a starting vertex, repeatedly choosing
the lightest edge that crosses from the visited set to an unvisited vertex.
An adjacency list and binary heap give O(E log V) time for a connected graph.

See :doc:`Data Structures <data_structures>` for graph representations and
:ref:`Greedy best-first search <graph-greedy-best-first-search>` for
heuristic-guided traversal, which does not construct an MST.
