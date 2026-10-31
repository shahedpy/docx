Data Structures
===============

Choose a structure by the operations that must be fast, the ordering you need,
and the amount of memory available. The costs below assume a conventional
in-memory implementation; a specific language or library may make different
tradeoffs.

Linear Structures
-----------------

**Arrays and dynamic arrays** store elements in index order. Indexing is O(1).
Finding an arbitrary value is O(n). Inserting or deleting near the beginning
usually shifts elements and costs O(n); appending to a dynamic array is O(1)
amortized. A dynamic array may occasionally resize and copy its elements.

**Strings** are sequences of characters. Indexing and slicing behavior depends
on the language and its text representation. Immutable strings require a new
value when changed; repeated concatenation in a loop can therefore copy much
more data than building a collection of parts and joining once.

**Linked lists** contain nodes with a value and one or more links. A singly
linked node points to its successor; a doubly linked node also points to its
predecessor. In a circular list, the final node links back to the first.
Traversal and lookup take O(n), with no direct indexed access. Insertion or
deletion is O(1) *when the relevant node and links are already known*; finding
that position still takes O(n). Links use extra memory. A head and tail pointer
can make insertion at either end of a doubly linked list O(1).

**Stacks** use last-in, first-out order. ``push``, ``pop``, and ``top`` operate
at one end and normally take O(1). Use a stack for :doc:`function calls and recursion
<recursion>`, undo history, :ref:`browser back/forward navigation <dsa-case-study-stacks>`,
expression parsing, or depth-first traversal. Handle an empty stack before reading or
removing its top element.

**Queues** use first-in, first-out order. ``enqueue`` adds at the rear;
``dequeue`` and ``front`` use the front. A deque allows insertion and removal
at both ends. A circular queue reuses positions in a fixed-size buffer. A
priority queue instead removes the highest-priority item and commonly uses a
heap, giving O(log n) insertion and removal. A standard queue supports O(1)
enqueue and dequeue when implemented with a deque, linked list, or circular
buffer; removing the first element of a plain dynamic array can cost O(n).

Associative Structures
----------------------

**Hash tables** map keys to values. A **set** keeps unique keys without
associated values and is commonly implemented with a hash table. Lookup,
insertion, and deletion are O(1) average and O(n) worst case when collisions
are severe. Hashing does not generally preserve sorted order. Use a map for
fast lookup by key and a set for membership tests or deduplication. See
:ref:`fast lookups by key in caches <dsa-case-study-hash-table>`.

Trees and Heaps
---------------

A **tree** connects a root to descendants without cycles. In a **binary
search tree** (BST), values to the left of a node are smaller and values to
the right are larger under a consistent comparison rule. Search, insertion,
and deletion take O(h), where ``h`` is tree height: O(log n) for a balanced
tree and O(n) for a badly skewed one. In-order traversal visits BST values in
sorted order.

A **trie** (prefix tree) organizes words as character paths descending from a
root. Common prefixes share nodes, enabling O(k) prefix lookups where ``k`` is
prefix length. Tries power search autocompletion, spell checkers, and routing
tables; see :ref:`search bar autocomplete <dsa-case-study-trie>`.

A **B-tree** (and its variant, the B+tree) is a self-balancing search tree with
wide multi-key fan-out designed to match disk block boundaries (4KB or 8KB pages).
By reducing tree height to 3 or 4 levels across millions of rows, B-trees minimize
disk I/O seeks; see :ref:`finding a row in a huge database <dsa-case-study-btree>`.

A **binary heap** is a complete binary tree with a local order property: each
parent is no greater than its children in a min-heap, or no smaller in a
max-heap. Finding the root is O(1); adding or removing the root is O(log n).
A heap supports priority queues and heap sort, but it does not provide fast
lookup for an arbitrary value. See :ref:`task scheduling and event loops <dsa-case-study-heap>`.

A **Huffman coding tree** is built by repeatedly combining the two lowest
frequency nodes in a priority queue. The resulting prefix-free codes use
shorter bit sequences for more frequent symbols. It is used in lossless
compression; both encoder and decoder need the same code tree or code table.

Graphs
------

A **graph** has vertices connected by edges. Edges can be directed or
undirected and can carry weights. An adjacency list uses O(V + E) space and
is usually a good choice for sparse graphs. An adjacency matrix uses O(V²)
space but checks whether an edge exists in O(1). See :doc:`Graph Algorithms
<graph_algorithms>` for traversals and minimum spanning trees, and :ref:`greedy best-first search
<graph-greedy-best-first-search>` for heuristic-guided traversal.

A **Directed Acyclic Graph (DAG)** represents directed dependencies without
cycles. Topological sorting arranges vertices in a valid linear prerequisite
order, powering build pipelines, task orchestrators, and compiler execution;
see :ref:`build pipelines and dependencies <dsa-case-study-dag>`. Weighted graphs
model road networks and routing; see :ref:`maps and shortest-path navigation <dsa-case-study-graph>`.

``V`` is the number of vertices and ``E`` the number of edges.

Related Topics
--------------

- :doc:`Hidden Data Structures in Everyday Software <hidden_data_structures_in_everyday_software>`
- :doc:`Recursion and the Call Stack <recursion>`
- :doc:`Searching Algorithms <searching>`
- :doc:`Sorting Algorithms <sorting>`
- :doc:`Graph Algorithms <graph_algorithms>`
- :doc:`Common Problem Solving Patterns <problem_solving_patterns>`
