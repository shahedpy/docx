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
:doc:`Searching <searching>` for greedy best-first search, which uses a
heuristic to choose a frontier vertex rather than constructing an MST.
