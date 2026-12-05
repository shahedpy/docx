.. _dsa-data-structures:

===============
Data Structures
===============

.. figure:: assets/data-structures-in-motion-overview.svg
   :alt: Architectural taxonomy organizing fifteen essential data structures into four foundational families—Contiguous and Indexed, Pointer-Linked Chains, Restricted Buffers, and Associative, Hierarchical and Relational networks—mapping their memory layouts, operational complexities, and real-life physical intuitions.
   :align: center
   :width: 100%
   :class: topic-infographic

   Data structures in motion: four architectural families organized by memory layout, operational invariants, and real-world physical models.

Overview
--------

A data structure organizes information in memory to support specific access patterns,
mutations, and algorithmic operations efficiently. Choosing the right structure
requires balancing operational time complexity, spatial overhead, cache locality,
and ordering guarantees.

When holding and moving data, each fundamental structure reflects an intuitive
real-world physical model:

- **Numbered Bays (1D Array)**: Jump straight to any slot with direct pointer arithmetic in O(1).
- **Cinema Seats (2D Array / Matrix)**: Pick the row first, then the seat inside the row, matching hardware cache strides.
- **Flexible Bays (Dynamic Array)**: Geometric capacity doubling providing amortized O(1) appends.
- **Coupled Carriages (Linked List)**: Carriages coupled in a chain; insert or splice nodes by re-linking pointer references in O(1) without shifting memory.
- **Pile of Plates (Stack)**: Last-in, first-out (LIFO) access; push and pop strictly from the top plate.
- **Ticket Counter Line (Queue)**: First-in, first-out (FIFO) access; enter at the rear, served at the front.
- **Two-Door Passenger Bus (Deque)**: Enter or exit from either front or rear doors in O(1).
- **Rotating Carousel Belt (Circular Queue / Ring Buffer)**: Continuous wrap-around using modulo arithmetic, reusing fixed memory with zero element shifting.
- **Labeled Cubbyholes (Hash Map)**: The address label computes the exact bucket box directly, with zero linear scanning.
- **Door Bouncer (Set)**: Strict uniqueness enforcement; incoming duplicate items are turned away at the gate.
- **Three-Slot Sliding Showcase (LRU Cache)**: Accessed items promote to the front slot; overflow evicts the oldest untouched item at the tail.
- **Branching Hierarchy (General Tree)**: One root leader at the top, branching downward through sub-branches to leaf nodes.
- **Dual Sorting Chutes (Binary Search Tree)**: Drop items from above; smaller values steer left, larger values steer right.
- **King of the Hill (Binary Heap)**: The maximum value bubbles up to the summit; powers priority triage.
- **Emergency Triage Desk (Priority Queue)**: Critical high-priority cases bypass standard waiting lines and cut to the front.
- **Road Networks (Graph)**: Locations connected by highway edges; find shortest paths and reachable nodes.

Contiguous and Indexed Sequences
--------------------------------

Contiguous data structures allocate memory in unbroken linear address spaces,
delivering high hardware prefetching efficiency and direct index arithmetic.

.. figure:: assets/array-and-matrix-memory-layouts.svg
   :alt: Comparative architectural diagram contrasting 1D Array direct memory indexing via numbered parking bays with 2D Matrix coordinate addressing via theater rows and seats, illustrating physical row-major linear flattening and hardware cache line spatial locality.
   :align: center
   :width: 100%
   :class: topic-infographic

   1D array direct memory indexing and 2D matrix row-major strides leveraging hardware cache line spatial locality.

1D Array
~~~~~~~~

An **array** stores elements of a uniform type in consecutive memory addresses.
Because every element consumes identical byte width (:math:`\text{Size}`), the hardware
calculates any target address instantly:

.. math::

   \text{Address}(i) = \text{Base\_Address} + (i \times \text{Element\_Size})

- **Lookup / Mutation**: :math:`O(1)` random access via index arithmetic.
- **Search**: :math:`O(n)` linear scan on unsorted arrays; :math:`O(\log n)` binary search when sorted.
- **Insertion / Deletion**: Inserting or removing an element at index :math:`k` forces all subsequent
  elements :math:`k+1 \dots n-1` to shift right or left in RAM, consuming :math:`O(n)` time.
- **Hardware Profile**: Exceptional spatial cache locality. When reading ``arr[0]``, modern CPU cache
  controllers prefetch the next 64 bytes into L1/L2 cache lines automatically.

2D Array (Matrix / Grid)
~~~~~~~~~~~~~~~~~~~~~~~~

A **2D array** (or matrix) represents a grid of elements organized into rows and columns,
analogous to cinema seating where an attendee selects a row, then their assigned seat.

While conceptualized as a grid ``grid[row][col]``, physical computer memory is strictly a
flat 1D byte sequence. Most modern programming environments (C, C++, Python, Java) store 2D
arrays in **Row-Major Order**, where consecutive elements of a row sit side by side in memory:

.. math::

   \text{Linear\_Offset}(r, c) = (r \times \text{Num\_Cols}) + c

.. tip::

   **Cache Line Alignment**: Always traverse 2D arrays in row-major order:

   .. code-block:: python

      # Fast: Sequential row iteration utilizes 64-byte L1 cache prefetching
      for r in range(rows):
          for c in range(cols):
              process(grid[r][c])

      # Slow: Column-major iteration jumps across memory strides, thrashing CPU cache
      for c in range(cols):
          for r in range(rows):
              process(grid[r][c])

Dynamic Array
~~~~~~~~~~~~~

Languages provide resizable arrays (Python ``list``, C++ ``std::vector``, Java ``ArrayList``)
that encapsulate a fixed-size contiguous buffer on the heap. When appending beyond current capacity:

1. The runtime allocates a new buffer, typically scaled by a geometric growth factor (such as :math:`1.5\times` or :math:`2\times`).
2. Existing elements are copied to the new memory block.
3. The old buffer is deallocated.

Because geometric doubling occurs with exponentially decreasing frequency, appending costs
:math:`O(1)` **amortized** time. However, prepending or inserting at index 0 remains :math:`O(n)`.

Strings
~~~~~~~

A **string** is a sequence of characters stored contiguously. In languages where strings
are immutable (Python, Java, JavaScript), modifying a character or concatenating strings in
a loop allocates a new string object and copies existing bytes, resulting in :math:`O(n^2)`
time complexity. In high-throughput systems, construct strings using mutable builders
(such as Python ``str.join()`` or Java ``StringBuilder``).

In C++, ``std::string`` is mutable and owns a contiguous buffer with :math:`O(1)`
character access (``s[i]``), :math:`O(1)` length lookup (``s.size()``), amortized
:math:`O(1)` trailing append (``s.push_back(ch)``), and :math:`O(m)` substring
extraction (``s.substr(pos, len)``). Use ``std::string_view`` for zero-copy
read-only slices, and ``std::stoi`` / ``std::to_string`` for numeric conversions.

Chained and Pointer-Linked Sequences
------------------------------------

Linked structures abandon contiguous memory allocation in favor of discrete nodes connected
by heap pointers, trading cache locality for constant-time splicing.

.. figure:: assets/linked-list-and-pointer-relinking.svg
   :alt: Visual architectural diagram demonstrating linked list pointer rewiring using the coupled train carriage metaphor, showing how an intermediate node is spliced between two existing nodes in O(1) time by reassigning next and previous pointers without moving surrounding memory cells.
   :align: center
   :width: 100%
   :class: topic-infographic

   Linked list pointer rewiring: inserting intermediate nodes in O(1) by updating pointer couplers without memory shifting.

Singly Linked List
~~~~~~~~~~~~~~~~~~

A **singly linked list** consists of nodes where each node contains a value payload and a single
forward pointer (``next``) to its successor. The sequence begins at ``head`` and terminates at a
``null`` reference.

- **Insertion / Deletion**: :math:`O(1)` constant time once the target node is located, achieved
  by rewiring pointer couplers:
  
  .. code-block:: python

     # Splicing node X between node A and node B
     node_x.next = node_a.next
     node_a.next = node_x

- **Traversal / Lookup**: :math:`O(n)`. Because nodes reside non-contiguously in heap memory, random
  indexed jumping is impossible; the CPU must follow pointer chains sequentially.
- **Space Overhead**: Requires 8 additional bytes per node on 64-bit systems to store the pointer address.

Doubly Linked List
~~~~~~~~~~~~~~~~~~

A **doubly linked list** equips each node with both a forward link (``next``) and a backward link (``prev``).
Maintaining both pointers enables bidirectional traversal and allows an arbitrary node to be deleted
in :math:`O(1)` without knowing or scanning for its predecessor:

.. code-block:: python

   # Removing node X in O(1) given its direct reference
   node_x.prev.next = node_x.next
   node_x.next.prev = node_x.prev

Doubly linked lists form the structural backbone for composite data structures such as LRU caches,
double-ended queues, and OS process schedulers.

Circular Linked List
~~~~~~~~~~~~~~~~~~~~

In a **circular linked list**, the final node's ``next`` pointer connects directly back to the ``head``
node rather than terminating at ``null``. This circular topology naturally models round-robin CPU
scheduling, continuous media playlist loops, and turn-based board games without null-pointer edge cases.

Restricted Access Buffers and Queues
------------------------------------

Restricted buffers enforce deliberate operational disciplines on where data enters and exits,
providing strict ordering invariants in exchange for restricted random access.

.. figure:: assets/stacks-queues-and-circular-buffers.svg
   :alt: Architectural comparison of four sequential data structures illustrating their access restrictions and real-life metaphors: Stack as a pile of plates (LIFO), Queue as a ticket counter line (FIFO), Deque as a two-door passenger bus, and Circular Queue as a continuous rotating conveyor belt using modulo arithmetic wrap-around.
   :align: center
   :width: 100%
   :class: topic-infographic

   Restricted access buffers: comparative mechanics of Stacks, FIFO Queues, Deques, and Circular Ring Buffers.

Stack (LIFO)
~~~~~~~~~~~~

A **stack** operates under the Last-In, First-Out (:math:`\text{LIFO}`) invariant, modeled by a
spring-loaded cafeteria plate dispenser where the last tray placed on top is the first one lifted off.

- **Core Operations**: ``push(val)`` adds to the top; ``pop()`` removes the top; ``peek()`` inspects the top. All execute in :math:`O(1)`.
- **System Applications**:
  - CPU function call frames and recursion management (see :doc:`recursion`).
  - Undo/redo operation buffers in desktop and web applications.
  - Parentheses and syntax expression parsing in compiler ASTs.
  - Backtracking algorithms and Depth-First Search (:math:`\text{DFS}`).

FIFO Queue
~~~~~~~~~~

A **standard queue** operates under the First-In, First-Out (:math:`\text{FIFO}`) discipline,
analogous to a service ticket line: arrivals join at the rear, while customers are served
at the front counter.

- **Core Operations**: ``enqueue(val)`` appends at the rear in :math:`O(1)`; ``dequeue()`` removes from the front in :math:`O(1)`.
- **Implementation Warning**: Removing from index 0 of a standard dynamic array shifts all subsequent
  elements left, incurring an :math:`O(n)` penalty. Use a linked list, a deque, or a circular buffer for true :math:`O(1)` dequeue operations.
- **System Applications**:
  - Asynchronous background worker task queues (such as Celery, RabbitMQ, Redis queues).
  - Operating system I/O request buffers and printer spoolers.
  - Breadth-First Search (:math:`\text{BFS}`) frontier traversal.

Deque (Double-Ended Queue)
~~~~~~~~~~~~~~~~~~~~~~~~~~

A **deque** (double-ended queue) acts like a passenger bus with doors at both ends: elements can be
added or removed from both the front and rear in constant :math:`O(1)` time.

- **Core Operations**: ``push_front()``, ``push_back()``, ``pop_front()``, ``pop_back()``.
- **System Applications**: Maintaining monotonic sequences in sliding window
  maximum problems, and work-stealing schedulers (such as Go runtime and Java
  ForkJoinPool) where thread workers push and pop tasks from the front of their
  own deque, while idle threads steal tasks from the rear without lock contention.

Circular Queue (Ring Buffer)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **circular queue** (or ring buffer) uses a fixed-size contiguous array that conceptually wraps
its tail back to its head like an airport baggage carousel, eliminating memory shifting:

.. math::

   \text{head} = (\text{head} + 1) \pmod{\text{Capacity}} \qquad
   \text{tail} = (\text{tail} + 1) \pmod{\text{Capacity}}

- **Invariants**:
  - Buffer is empty when :math:`\text{head} == \text{tail}` (under standard count tracking).
  - Buffer is full when :math:`\text{count} == \text{Capacity}`.
- **Production Benefits**: Constant :math:`O(1)` enqueue and dequeue without heap allocation or GC overhead.
- **System Applications**:
  - Streaming real-time audio and video hardware buffers.
  - Linux kernel ring buffers (``dmesg``, ``perf``, ``io_uring``).
  - Network interface card (NIC) DMA packet rings.

Associative, Unique-Key, and Cache Systems
------------------------------------------

Associative structures decouple physical storage order from data identity, using hashing functions
and composite topologies to achieve constant-time lookups and bounded cache evictions.

.. figure:: assets/hash-maps-sets-and-lru-cache.svg
   :alt: Visual architectural breakdown of associative data structures and caching policies: Hash Map key routing via deterministic cubbyhole hashing, Set membership enforcement via the duplicate-rejecting bouncer metaphor, and LRU Cache three-slot promotion and eviction combining a hash table with a doubly linked list.
   :align: center
   :width: 100%
   :class: topic-infographic

   Associative structures: Hash Map deterministic bucket routing, Set uniqueness bouncers, and LRU Cache composite eviction.

Hash Map / Hash Table
~~~~~~~~~~~~~~~~~~~~~

A **hash map** associates unique keys with values. A deterministic hash function :math:`h(k)` transforms
an arbitrary key into an integer index modulo table size :math:`M`:

.. math::

   \text{Bucket\_Index} = h(k) \pmod M

- **Direct Routing**: Like post office sorting cubbies labeled by address, the hash function routes directly
  to the exact bucket in :math:`O(1)` average time without scanning other slots.
- **Collision Resolution**:
  - *Chaining*: Each bucket holds a linked list of entries that collided on the same index.
  - *Open Addressing*: Linear probing, quadratic probing, or Robin Hood hashing searches for the next available vacant slot.
- **Complexity**: Average time for lookup, insert, and delete is :math:`O(1)`. If collisions become pathological
  (all keys hash to one bucket), performance degrades to :math:`O(n)`.
- **Load Factor**: :math:`\alpha = n / M`. Systems rehash and double bucket capacity when :math:`\alpha \ge 0.75`.

Set
~~~

A **set** enforces a strict collection of unique items. Functioning like a venue door bouncer checking a guest list,
a set checks membership before admitting an incoming item:

- **Uniqueness Invariant**: If item :math:`x` is already present inside the set, subsequent insertions of :math:`x`
  are rejected without modifying the collection.
- **Operations**: Membership testing (``x in S``), insertion, and deletion run in :math:`O(1)` average time.
- **Mathematical Operations**: Union (:math:`A \cup B`), intersection (:math:`A \cap B`), and difference (:math:`A \setminus B`)
  execute in :math:`O(n + m)`.

LRU Cache (Least Recently Used)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An **LRU cache** combines a **Hash Map** and a **Doubly Linked List** into a composite structure
providing bounded capacity with instant cache promotion and eviction:

.. code-block:: text

   Hash Map:   Key -> Node Pointer (O(1) Key Lookup)
                     |
   Doubly List: Head (MRU) <=> [A] <=> [B] <=> [C] <=> Tail (LRU)

- **Access (get)**: The hash map retrieves the node in :math:`O(1)`; the node uncouples from its current
  list position and splices directly to the ``head`` (Most Recently Used).
- **Insertion (put)**: If the key exists, update value and promote to head. If new
  and cache is at capacity, uncouple the tail node (Least Recently Used), delete
  its key from the hash map, allocate the new node at the head, and record its
  pointer in the map.
- **Production Systems**: Found in Redis maxmemory eviction policies, database buffer pools (PostgreSQL shared buffers),
  CDN edge nodes, and operating system page replacement.

Hierarchical Trees, Heaps, and Priority Queues
----------------------------------------------

Hierarchical structures establish parent-child relationships, organizing data into levels
and order invariants that scale logarithmically.

.. figure:: assets/hierarchical-trees-heaps-and-priority-queues.svg
   :alt: Visual architectural comparison of hierarchical and priority structures: General multi-way trees with root and leaf levels, Binary Search Trees with left-smaller and right-larger routing chutes, and Binary Heaps where the maximum element climbs to the summit to power urgent priority triage queues.
   :align: center
   :width: 100%
   :class: topic-infographic

   Hierarchical and priority structures: General Tree branching, Binary Search Tree routing chutes, and Binary Heap triage ascent.

General Tree
~~~~~~~~~~~~

A **tree** connects a single root node to descendant nodes through directed edges without cycles.
Like an organizational chart:

- **Root**: The topmost node with zero incoming edges.
- **Internal Nodes**: Nodes possessing at least one child.
- **Leaves**: Terminal nodes with degree 0 (no children).
- **Depth**: Distance from the root to a node.
- **Height**: Longest downward path from a node to a leaf.
- **Applications**: Document Object Model (:math:`\text{DOM}`) trees in web browsers, Abstract Syntax Trees (:math:`\text{AST}`)
  in compilers, and hierarchical directory structures in file systems.

Binary Search Tree (BST)
~~~~~~~~~~~~~~~~~~~~~~~~

In a **Binary Search Tree**, each node has at most two children under a strict ordering invariant:
for every node :math:`x`:

.. math::

   \text{Keys in Left Subtree}(x) < \text{Key}(x) < \text{Keys in Right Subtree}(x)

.. figure:: assets/binary-search-tree-lookup.svg
   :alt: A binary search tree containing 8, 4, 12, 2, 6, 10, and 14 shows the lookup for 6: compare at 8 and move left, compare at 4 and move right, then find 6. The opposite subtrees are skipped at each comparison.
   :align: center
   :width: 100%
   :class: topic-infographic

   Each comparison chooses one child and rules out the opposite subtree.

Search follows one path from the root. At each node, compare the target with the
current key: move left when it is smaller, move right when it is larger, and stop
when the keys match. If the path reaches an empty child, the key is absent. For
example, looking up :math:`6` visits :math:`8 \to 4 \to 6`.

Insertion follows the same comparisons and attaches a new node at the first empty
child. Because the invariant uses strict inequalities, an implementation must
define duplicate handling explicitly—for example, reject duplicates, replace the
existing value, or store a count in the node.

Deletion has three structural cases:

- **Leaf**: Remove the node from its parent.
- **One child**: Link the parent directly to the node's child.
- **Two children**: Replace the node's key with its in-order successor (the
  smallest key in its right subtree) or predecessor, then remove that replacement
  node from its original position. The replacement has at most one child.

Search, insertion, and deletion each take :math:`O(h)` time, where :math:`h` is
the tree height. A plain BST can become skewed and reach :math:`O(n)` height.
Self-balancing variants such as AVL and Red-Black trees keep the height at
:math:`O(\log n)`. In-order traversal—Left, Root, Right—returns keys in ascending
order; this also makes BSTs useful for ordered iteration and range queries.

Binary Heap & Priority Queue
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **binary heap** is a complete binary tree with a local ordering invariant:
- In a **max-heap**, every parent is greater than or equal to its children (:math:`\text{Parent} \ge \text{Children}`).
- In a **min-heap**, every parent is less than or equal to its children (:math:`\text{Parent} \le \text{Children}`).

Because complete binary trees have no missing intermediate nodes, heaps are represented sequentially
in a flat 1D array without pointer overhead:

.. math::

   \text{Parent}(i) = \lfloor (i - 1) / 2 \rfloor \qquad
   \text{Left}(i) = 2i + 1 \qquad
   \text{Right}(i) = 2i + 2

- **King of the Hill (Sift-Up)**: When a new element is appended, it repeatedly swaps with its parent
  (bubbling up) until the heap invariant is restored, requiring :math:`O(\log n)` time.
- **Peak Access**: Reading the root (maximum or minimum) takes :math:`O(1)`.
- **Root Extraction (Sift-Down)**: Swapping the root with the last leaf, removing it, and sifting the new root
  downward requires :math:`O(\log n)`.
- **Priority Queue Triage**: In a priority queue backed by a heap, urgent tasks jump past lower-priority
  work regardless of arrival time. Powers Dijkstra's shortest path, A* pathfinding, and operating system
  event loop schedulers (see :ref:`task scheduling and event loops <dsa-case-study-heap>`).

Specialized Tree Architectures
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Trie (Prefix Tree)**: Routes words as character edges descending from a root. Enables :math:`O(k)` prefix
  queries where :math:`k` is prefix length. Powers search autocompletion and routing tables (see :ref:`search bar autocomplete <dsa-case-study-trie>`).
- **B-Tree & B+Tree**: Wide multi-key self-balancing search trees designed to match 4KB/8KB disk block boundaries.
  Reduces tree height to 3-4 levels across millions of rows to minimize disk I/O seeks (see :ref:`finding a row in a huge database <dsa-case-study-btree>`).
- **Huffman Coding Tree**: Prefix-free variable-length binary encoding built by repeatedly combining the two lowest-frequency
  symbols in a priority queue for lossless data compression.

Relational Networks and Graphs
------------------------------

A **graph** models relationships between arbitrary entities. Vertices (nodes) are joined by edges (roads),
which can be directed or undirected, and weighted or unweighted.

- **Adjacency List**: Stores a list of neighboring edges for each vertex. Uses :math:`O(V + E)` space.
  Optimal for sparse graphs and neighborhood iterations.
- **Adjacency Matrix**: A :math:`V \times V` boolean or weight matrix. Uses :math:`O(V^2)` space but tests
  whether an edge exists between :math:`(u, v)` in instant :math:`O(1)`.
- **Directed Acyclic Graph (DAG)**: Directed graphs without cycles. Topological sorting orders vertices linearly
  such that every prerequisite precedes its dependent, powering build pipelines and CI/CD task runners
  (see :ref:`build pipelines and dependencies <dsa-case-study-dag>`).
- **Pathfinding**: Models road navigation and routing (see :ref:`maps and shortest-path navigation <dsa-case-study-graph>`).

Data Structure Selection Matrix
-------------------------------

.. list-table:: Operational Complexity and Real-World Metaphor Matrix
   :header-rows: 1
   :widths: 14 18 10 10 10 10 28

   * - Data Structure
     - Real-Life Metaphor
     - Access
     - Search
     - Insert
     - Delete
     - Primary Production Use Case
   * - **Array (1D)**
     - Numbered Bays
     - O(1)
     - O(n)
     - O(n)
     - O(n)
     - Fixed lookup buffers, hardware vectorization, audio samples
   * - **2D Matrix**
     - Cinema Seats
     - O(1)
     - O(n*m)
     - O(n*m)
     - O(n*m)
     - Spatial grids, image processing, board games, coordinate mapping
   * - **Dynamic Array**
     - Resizable Bays
     - O(1)
     - O(n)
     - O(1)*
     - O(n)
     - General-purpose list collections, sequential appends
   * - **Singly Linked List**
     - Train Carriages
     - O(n)
     - O(n)
     - O(1)**
     - O(1)**
     - Memory-bounded sequential chains, memory pools
   * - **Doubly Linked List**
     - Two-Way Couplers
     - O(n)
     - O(n)
     - O(1)**
     - O(1)**
     - LRU cache backbones, browser navigation, deques
   * - **Circular List**
     - Continuous Loop Track
     - O(n)
     - O(n)
     - O(1)**
     - O(1)**
     - Round-robin CPU time-slice scheduling, media carousels
   * - **Stack**
     - Cafeteria Plate Pile
     - O(1)
     - O(n)
     - O(1)
     - O(1)
     - Call stack recursion, undo buffers, expression syntax trees
   * - **FIFO Queue**
     - Ticket Counter Line
     - O(1)
     - O(n)
     - O(1)
     - O(1)
     - Async message brokers, print queues, BFS exploration frontier
   * - **Deque**
     - Two-Door Bus
     - O(1)
     - O(n)
     - O(1)
     - O(1)
     - Sliding window maximums, work-stealing job pools
   * - **Circular Queue**
     - Rotating Carousel Belt
     - O(1)
     - O(n)
     - O(1)
     - O(1)
     - Network DMA ring buffers, real-time audio streams, IPC rings
   * - **Hash Map**
     - Labeled Cubbyholes
     - N/A
     - O(1) avg
     - O(1) avg
     - O(1) avg
     - Key-value databases, session storage, index caching
   * - **Set**
     - Door Bouncer Gate
     - N/A
     - O(1) avg
     - O(1) avg
     - O(1) avg
     - Deduplication filters, uniqueness checks, tag collections
   * - **LRU Cache**
     - 3-Slot Showcase
     - O(1)
     - O(1)
     - O(1)
     - O(1)
     - Database query caching, CDN edge caches, virtual memory paging
   * - **Binary Search Tree**
     - Dual Sorting Chutes
     - O(h)
     - O(h)
     - O(h)
     - O(h)
     - Ordered key lookups, range queries, and symbol tables; balanced variants are O(log n), worst case O(n)
   * - **Binary Heap**
     - King of the Hill Summit
     - O(1) max
     - O(n)
     - O(log n)
     - O(log n)
     - Priority queues, task schedulers, Dijkstra's algorithm

\* Amortized complexity.

\** Requires direct reference to the target node or predecessor.

Related Topics
--------------

- :doc:`Core Algorithmic Topics <core_algorithmic_topics>`
- :doc:`Hidden Data Structures in Everyday Software <hidden_data_structures_in_everyday_software>`
- :doc:`Advanced Data Structures <advanced_data_structures>`
- :doc:`Recursion and the Call Stack <recursion>`
- :doc:`Searching Algorithms <searching>`
- :doc:`Sorting Algorithms <sorting>`
- :doc:`Graph Algorithms <graph_algorithms>`
- :doc:`Common Problem Solving Patterns <problem_solving_patterns>`
