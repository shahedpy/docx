.. _dsa-hidden-data-structures-in-everyday-software:

===========================================
Hidden Data Structures in Everyday Software
===========================================

.. figure:: assets/hidden-data-structures-topic-map.svg
   :alt: Architectural topic map contrasting everyday software user interfaces—search bars, browser navigation, database queries, caching, task schedulers, map navigation, and build pipelines—with their underlying data structures: Trie, Dual Stacks, B-Tree, Hash Table, Binary Heap, Weighted Graph, and Directed Acyclic Graph (DAG).
   :align: center
   :width: 100%
   :class: topic-infographic

   Everyday user-facing features on the surface rest on foundational data structures engineered for predictable latency, bounded memory, and scalability underneath.

Overview
--------

Software features that feel instantaneous—typing three letters into a search bar,
clicking the browser back button, querying a database with 100 million records,
fetching a cached session, prioritizing background worker tasks, finding the
fastest driving route, or executing a continuous integration build pipeline—are
not monolithic black boxes.

Behind every responsive interface lies an optimal data structure selected for its
invariants, access patterns, time complexity, and memory layout.

.. note::

   **The Core Principle**: The interface is just the surface. Data structures shape
   what happens underneath. Choosing the wrong data structure degrades user-facing
   latency from constant or logarithmic time to expensive linear or quadratic scans.

Data Structures in Everyday Software Matrix
-------------------------------------------

The seven foundational pairings between everyday software features and their
underlying data structures:

.. list-table:: Foundational Feature-to-Structure Mappings
   :widths: 18 18 26 16 22
   :header-rows: 1
   :class: wrapped-table

   * - Everyday Feature
     - Hidden Structure
     - Key Invariant
     - Time Complexity
     - Production Systems
   * - **Search Autocomplete**
     - **Trie (Prefix Tree)**
     - Words stored as character paths; common prefixes share edges.
     - :math:`O(k)` lookup (:math:`k` = prefix length)
     - Search engines, IDE code completion, mobile keyboards.
   * - **Browser Navigation**
     - **Dual Stacks**
     - Two Last-In First-Out (LIFO) stacks (Back & Forward).
     - :math:`O(1)` push & pop
     - Web browsers (Chrome, Safari, Firefox), Undo/Redo buffers.
   * - **Database Row Lookup**
     - **B-Tree / B+Tree Index**
     - Balanced multi-way tree with wide fan-out matching disk blocks.
     - :math:`O(\log_B N)` disk I/O
     - PostgreSQL, MySQL InnoDB, SQLite, file systems.
   * - **Fast Cache Lookup**
     - **Hash Table**
     - Deterministic hash function maps keys to direct bucket indexes.
     - :math:`O(1)` average lookup
     - Redis, Memcached, language dicts/maps, token caches.
   * - **Task Scheduling**
     - **Binary Heap**
     - Complete binary tree with local parent-child order property.
     - :math:`O(1)` peek, :math:`O(\log N)` extract
     - OS process schedulers, Celery, Sidekiq, event loop timers.
   * - **Map Route Navigation**
     - **Weighted Graph**
     - Entities are vertices; weighted edges model transit costs.
     - :math:`O((V + E) \log V)`
     - Google Maps, Apple Maps, OSRM, LinkedIn connection graphs.
   * - **Build Pipelines**
     - **Directed Acyclic Graph (DAG)**
     - Directed prerequisite edges without circular loops.
     - :math:`O(V + E)` topological sort
     - GitHub Actions, Apache Airflow, Make, Turborepo, dbt.

.. _dsa-case-study-trie:

1. Search Bar Autocomplete (Trie)
---------------------------------

When a user types ``app|`` into a modern search bar, matching suggestions like
``apple``, ``application``, and ``apply`` appear in milliseconds. A naive approach
scanning a dictionary of :math:`N` entries takes :math:`O(N \cdot L)` string
comparisons, causing noticeable UI typing stutter when :math:`N` reaches hundreds
of thousands of records.

Instead, search engines and language servers store lexicons in a **Trie** (prefix tree).

.. figure:: assets/trie-autocomplete-prefix-tree.svg
   :alt: Diagram illustrating search bar autocomplete using a Trie. Typing prefix 'app' traverses from root through characters 'a', 'p', and 'p' in O(k) time, isolating the candidate subtree containing 'apple', 'application', and 'apply'.
   :align: center
   :width: 100%
   :class: topic-infographic

   A Trie stores words as character paths. Navigating the typed prefix isolates matching suggestions in the subtree below.

.. legacy-anchor:: how-it-works

Trie Prefix Traversal
~~~~~~~~~~~~~~~~~~~~~

1. Each node in the trie represents a single character. Edges represent sequential transitions.
2. The root node represents an empty prefix.
3. Typing ``a`` moves the traversal pointer from the root to node ``a``. Typing ``p`` moves to ``p``, and the second ``p`` reaches node ``app``.
4. This prefix navigation takes :math:`O(k)` time, where :math:`k` is the length of the typed prefix (here, :math:`k = 3`), regardless of whether the dictionary has 1,000 or 10,000,000 words.
5. All completions starting with ``app`` reside strictly in the subtree rooted at node ``app``. The system performs a bounded traversal (or inspects precomputed top-frequency suggestions stored on the node) to display suggestions.

.. legacy-anchor:: implementation-pattern

Trie Implementation Pattern
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   class TrieNode:
       def __init__(self):
           self.children: dict[str, "TrieNode"] = {}
           self.is_end_of_word: bool = False
           self.word: str | None = None

   class AutocompleteTrie:
       def __init__(self):
           self.root = TrieNode()

       def insert(self, word: str) -> None:
           node = self.root
           for char in word:
               if char not in node.children:
                   node.children[char] = TrieNode()
               node = node.children[char]
           node.is_end_of_word = True
           node.word = word

       def search_prefix(self, prefix: str) -> list[str]:
           node = self.root
           for char in prefix:
               if char not in node.children:
                   return []  # No completions exist
               node = node.children[char]

           # Collect matches from the subtree rooted at prefix
           results: list[str] = []
           self._collect(node, results)
           return results

       def _collect(self, node: TrieNode, results: list[str]) -> None:
           if node.is_end_of_word and node.word:
               results.append(node.word)
           for child in node.children.values():
               self._collect(child, results)

.. legacy-anchor:: why-it-matters-in-production

Trie Production Benefits
~~~~~~~~~~~~~~~~~~~~~~~~

* **Scale Independence**: Lookup latency depends strictly on prefix length :math:`k`, not total dictionary size :math:`N`.
* **Shared Storage**: Common prefixes (such as ``app`` in ``apple``, ``application``, and ``apply``) share nodes, reducing redundant character allocations.
* **Production Variants**: :ref:`Radix trees <dsa-radix-tree>` and finite state
  transducers (FSTs) offer more compact prefix indexes.

.. _dsa-radix-tree:

Radix Tree Path Compression
~~~~~~~~~~~~~~~~~~~~~~~~~~~

A radix tree (compressed trie) collapses unbranched paths into edges labeled
with multiple characters. Keep a terminal marker wherever a complete key
ends, even if that node has children. For example, an edge labeled ``app`` can
lead to a terminal node for ``app``, with an outgoing edge labeled ``le`` for
``apple``.

.. figure:: assets/radix-tree-path-compression.svg
   :alt: A radix tree stores app and apple by compressing the path from root to app into one edge. App is terminal and has a child on edge le. Searching for prefix ap ends inside the compressed app edge and matches both keys.
   :align: center
   :width: 100%
   :class: topic-infographic

   Path compression removes intermediate nodes while retaining the terminal node for app.

For exact lookup, compare each edge label with the next part of the key and
check the terminal marker at the end. For prefix lookup, a match may end inside
an edge. The prefix ``ap`` ends inside ``app``, so the subtree includes both
``app`` and ``apple``. Inserting ``ape`` splits the ``app`` edge at the shared
``ap`` prefix. Deletion can merge unbranched paths again if the intermediate node
no longer marks a stored key.

With constant-time child selection, reaching a prefix of length :math:`k`
takes :math:`O(k)` character comparisons. Enumerating the matches costs
additional traversal and output work. For autocomplete, cap the result count
and test exact keys that also serve as prefixes, mid-edge matches, and failures
inside a compressed edge.

See Leis, Kemper, and Neumann's `Adaptive Radix Tree paper <https://db.in.tum.de/~leis/papers/ART.pdf>`_
for an index that combines path compression with adaptive node layouts.

.. _dsa-case-study-stacks:

2. Browser Back and Forward Navigation (Stacks)
-----------------------------------------------

Web browsers allow users to step backward into browsing history and step forward
into pages they backed out of. If history were managed as a flat array with shifts,
insertions and deletions would require :math:`O(M)` element reindexing on every navigation.

Browsers model session history using **dual LIFO stacks**: the **Back Stack** and
the **Forward Stack**.

.. figure:: assets/browser-history-dual-stacks.svg
   :alt: Diagram of browser back and forward navigation modeled with dual stacks. Visited URLs are pushed onto the Back Stack. Pressing Back pops the top URL into the Current Page while pushing the previous view onto the Forward Stack.
   :align: center
   :width: 100%
   :class: topic-infographic

   Dual LIFO stacks provide strict O(1) push and pop operations for back and forward browser history traversal.

.. legacy-anchor:: id1

Browser History Stack Operations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Initial Browsing**: When the user visits ``Home → Docs → API → Settings``:
   * ``Settings`` is the active page.
   * The **Back Stack** contains ``[Home, Docs, API]``, with ``API`` at the top.
   * The **Forward Stack** is empty ``[]``.
2. **Pressing Back**:
   * The current page (``Settings``) is pushed onto the **Forward Stack**: ``[Settings]``.
   * The top element of the **Back Stack** (``API``) is popped to become the active page.
3. **Pressing Forward**:
   * The current page (``API``) is pushed onto the **Back Stack**.
   * The top of the **Forward Stack** (``Settings``) is popped to become the active page.
4. **Visiting a Brand-New Link**:
   * If the user is on ``API`` and types a new URL (e.g., ``Pricing``), ``API`` is pushed to the Back Stack, and the Forward Stack is **cleared completely**. Any previously backed-out timeline is discarded.

.. legacy-anchor:: id2

Browser History Implementation Pattern
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   class BrowserHistory:
       def __init__(self, homepage: str):
           self.back_stack: list[str] = []
           self.forward_stack: list[str] = []
           self.current_page: str = homepage

       def visit(self, url: str) -> None:
           # Pushing current page to back stack and clearing forward history
           self.back_stack.append(self.current_page)
           self.forward_stack.clear()
           self.current_page = url

       def back(self) -> str:
           if not self.back_stack:
               return self.current_page
           self.forward_stack.append(self.current_page)
           self.current_page = self.back_stack.pop()
           return self.current_page

       def forward(self) -> str:
           if not self.forward_stack:
               return self.current_page
           self.back_stack.append(self.current_page)
           self.current_page = self.forward_stack.pop()
           return self.current_page

.. legacy-anchor:: id3

Browser History Production Benefits
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Instantaneous Transitions**: Pushing and popping from the top of an array-backed stack takes strict :math:`O(1)` time.
* **Undo/Redo Frameworks**: Text editors (VS Code, Vim), document processors, and design tools (Figma, Photoshop) use the identical dual-stack pattern for command history (Command Pattern).
* **Browser Realities**: Production engines (Chromium Blink, WebKit) layer **Back/Forward Cache (BFcache)** over the stack, storing serialized DOM trees and JavaScript heap snapshots in memory to restore pages without network re-fetching.

.. _dsa-case-study-btree:

3. Finding a Row in a Huge Database (B-Tree Index)
--------------------------------------------------

In a database table containing 50 million rows, executing:

.. code-block:: sql

   SELECT * FROM users WHERE id = 342;

takes seconds if the engine must perform a sequential full-table scan. Because data
lives on non-volatile block storage (NVMe SSD or disk), reading millions of records
incurs massive I/O penalties.

Relational databases solve this by organizing indexed columns in a self-balancing
**B-Tree / B+Tree**.

.. figure:: assets/database-btree-index-traversal.svg
   :alt: Diagram of a B-Tree database index lookup for WHERE id = 342. The root node compares boundaries (100 and 500), discards skipped ranges (10-99 and 500+), navigates the active range (100-499), and pinpoints row 342 in a leaf block in minimal disk reads.
   :align: center
   :width: 100%
   :class: topic-infographic

   A B-Tree organizes keys into wide, block-aligned nodes, pruning non-matching subtrees and locating target rows in O(log_B N) disk reads.

.. legacy-anchor:: id4

B-Tree Index Traversal
~~~~~~~~~~~~~~~~~~~~~~

1. **High Branching Factor (:math:`B`)**: Unlike binary trees where each node has at most two children, a B-Tree node typically holds hundreds of keys (e.g., :math:`B \ge 100`), perfectly matching the database page size (typically 4KB or 8KB).
2. **Root Evaluation**: The query engine starts at the Index Root node containing keys ``[100, 500]``.
3. **Range Pruning**:
   * If :math:`\text{id} < 100`: traverse the left child.
   * If :math:`100 \le \text{id} < 500`: traverse the center child.
   * If :math:`\text{id} \ge 500`: traverse the right child.
4. For ``id = 342``, the engine immediately discards subtrees ``< 100`` (skipped) and ``500+`` (skipped).
5. The engine loads the internal page ``100–499``, which directly points to the leaf disk page containing ``[341, 342, 343]``. The target row is found in only 3 page reads.

Verification via Database Execution Plan
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   EXPLAIN ANALYZE SELECT * FROM users WHERE id = 342;

   -- Output with B-Tree Index:
   Index Scan using users_pkey on users  (cost=0.42..8.44 rows=1 width=128) (actual time=0.038..0.040 rows=1 loops=1)
     Index Cond: (id = 342)
     Buffers: shared hit=3

Without the index, the same query requires ``Seq Scan on users (cost=0.00..892451.00 rows=1)`` reading tens of thousands of buffer pages from disk.

.. legacy-anchor:: id5

B-Tree Production Benefits
~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Logarithmic Disk I/O**: Searching 1 billion rows (:math:`10^9`) with a branching factor of :math:`B = 100` requires at most :math:`\lceil \log_{100}(10^9) \rceil = 5` disk page reads.
* **Range Scans**: In a **B+Tree** (used by PostgreSQL, MySQL InnoDB, and SQLite), all values reside in the leaf nodes, which are linked together in a doubly linked list. Queries like ``WHERE id BETWEEN 100 AND 500`` locate key 100 in :math:`O(\log N)` and then traverse the leaf chain sequentially without jumping back up the tree.
* **Trade-Off**: Maintaining balanced B-Trees requires node splitting and merging, adding a small write amplification cost to ``INSERT``, ``UPDATE``, and ``DELETE`` operations.

.. _dsa-case-study-hash-table:

4. Fast Lookups by Key (Hash Table)
-----------------------------------

When an API service receives millions of requests per minute, querying the database
for every user session or profile token creates severe bottlenecks. High-speed caching
layers (Redis, Memcached) and in-memory structures rely on **Hash Tables**.

.. figure:: assets/hash-table-key-lookup.svg
   :alt: Diagram of a hash table key-value lookup. Key 'user:42' passes through a deterministic hash function that computes bucket index 5, directly retrieving the User Data in O(1) average time without scanning other buckets.
   :align: center
   :width: 100%
   :class: topic-infographic

   A hash function maps a key deterministically to a memory bucket, enabling instant O(1) average key-value lookups.

.. legacy-anchor:: id6

Hash Table Lookup
~~~~~~~~~~~~~~~~~

1. **Deterministic Hashing**: The caller queries key ``"user:42"``. A hash function (e.g., SipHash, MurmurHash, or CityHash) computes a 64-bit integer hash from the string bytes.
2. **Bucket Mapping**: The integer is mapped modulo the backing array length: ``bucket = hash(key) % capacity``. Here, ``hash("user:42") % 8 = 5``.
3. **Direct Memory Access**: The engine jumps directly to array index 5 via pointer arithmetic (:math:`\text{address} = \text{base} + 5 \times \text{element\_size}`).
4. **Collision Resolution**: If two different keys map to the same bucket, the engine uses **separate chaining** (linked lists / small unrolled buffers per bucket) or **open addressing** (linear probing, Robin Hood hashing) to resolve the collision.
5. In the absence of extreme collision clustering, the lookup executes in constant :math:`O(1)` average time.

.. legacy-anchor:: id7

Hash Table Implementation Pattern
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   class SimpleHashMap:
       def __init__(self, capacity: int = 8):
           self.capacity = capacity
           self.buckets: list[list[tuple[str, any]]] = [[] for _ in range(capacity)]

       def _hash(self, key: str) -> int:
           # Deterministic polynomial rolling hash
           hash_val = 0
           for char in key:
               hash_val = (hash_val * 31 + ord(char)) % self.capacity
           return hash_val

       def set(self, key: str, value: any) -> None:
           bucket_idx = self._hash(key)
           bucket = self.buckets[bucket_idx]
           for idx, (k, v) in enumerate(bucket):
               if k == key:
                   bucket[idx] = (key, value)
                   return
           bucket.append((key, value))

       def get(self, key: str) -> any | None:
           bucket_idx = self._hash(key)
           for k, v in self.buckets[bucket_idx]:
               if k == key:
                   return v
           return None

.. legacy-anchor:: id8

Hash Table Production Benefits
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Instantaneous Key-Value Caching**: Powers Redis, Memcached, language dictionaries (Python ``dict``, Go ``map``, JavaScript ``Map``), routing tables, and authorization token verification.
* **Load Factor Management**: When the ratio of stored items to bucket capacity (the load factor :math:`\alpha = N / \text{capacity}`) exceeds a threshold (typically 0.75), the table allocates a larger array (doubling size) and rehashes keys to maintain :math:`O(1)` performance.

.. _dsa-case-study-heap:

5. Task Scheduling and Event Loops (Binary Heap)
------------------------------------------------

Operating system kernels, worker task runners (Celery, Sidekiq), animation frame
schedulers, and timer event loops (Node.js/libuv) manage thousands of scheduled jobs.
Each task carries an execution timestamp or priority score.

If pending tasks were stored in an unsorted list, finding the next task to run would
cost :math:`O(N)`. If stored in a sorted array, inserting a newly scheduled task
would cost :math:`O(N)` due to element shifts.

Schedulers solve this trade-off using a **Binary Min-Heap** (Priority Queue).

.. figure:: assets/task-scheduling-min-heap.svg
   :alt: Diagram of task scheduling using a binary min-heap. Lower numbers represent higher priority. Priority 1 sits at the root as the next task to execute, while the tree maps directly to a compact array using index arithmetic.
   :align: center
   :width: 100%
   :class: topic-infographic

   A binary heap keeps the highest-priority item accessible at the root in O(1) peek time, while inserts and extractions take O(log N).

.. legacy-anchor:: id9

Heap Task Selection
~~~~~~~~~~~~~~~~~~~

1. **Local Order Property**: In a min-heap, every parent node has a priority value less than or equal to its children. The lowest numerical value (Priority 1 = highest urgency) is guaranteed to sit at the root.
2. **Compact Array Representation**: A binary heap is a complete tree, meaning it can be stored in a contiguous array without pointers:
   * Left child index: :math:`2i + 1`
   * Right child index: :math:`2i + 2`
   * Parent index: :math:`\lfloor (i - 1) / 2 \rfloor`
3. **Peek Next Task**: The scheduler reads array index 0 in strict :math:`O(1)` time.
4. **Extract Next Task**: When Priority 1 executes, it is removed. The last element in the array moves to the root and sifted down (:math:`O(\log N)` bubble-down) until the heap property is restored.
5. **Insert New Task**: When a new task arrives, it appends to the array end and sifts up (:math:`O(\log N)` bubble-up).

.. legacy-anchor:: id10

Binary Heap Implementation Pattern
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   import heapq
   import time
   from dataclasses import dataclass, field

   @dataclass(order=True)
   class ScheduledTask:
       priority: int
       execute_at: float
       task_name: str = field(compare=False)

   class TaskScheduler:
       def __init__(self):
           self.heap: list[ScheduledTask] = []

       def schedule_task(self, name: str, priority: int, delay_seconds: float = 0.0) -> None:
           execute_at = time.time() + delay_seconds
           task = ScheduledTask(priority=priority, execute_at=execute_at, task_name=name)
           heapq.heappush(self.heap, task)

       def pop_next_task(self) -> ScheduledTask | None:
           if not self.heap:
               return None
           return heapq.heappop(self.heap)

.. legacy-anchor:: id11

Binary Heap Production Benefits
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Optimal Scheduler Efficiency**: Insertions and removals cost :math:`O(\log N)` while inspection is :math:`O(1)`, preventing scheduler starvation under heavy task loads.
* **Production Engines**: Powers Python's ``heapq`` and ``asyncio`` event loops, Java's ``PriorityQueue``, Linux CPU Completely Fair Scheduler (CFS) timer trees, and Dijkstra's shortest-path algorithm.

.. _dsa-case-study-graph:

6. Maps and Shortest-Path Navigation (Weighted Graph)
-----------------------------------------------------

Mapping services (Google Maps, Apple Maps, OSRM) must calculate the fastest route
between two geographic coordinates through thousands of road segments with varying
speed limits and real-time traffic delays. Similarly, social platforms model relationships
and compute friend recommendations.

These systems represent the world as a **Weighted Graph**.

.. figure:: assets/graph-shortest-path-routing.svg
   :alt: Diagram of a weighted graph showing route options between Home and Office. The upper path via Cafe and Park takes 17 minutes, while the active shortest path via Station and Gym takes only 12 minutes.
   :align: center
   :width: 100%
   :class: topic-infographic

   A weighted graph models places as vertices and roads as weighted edges, allowing shortest-path algorithms to find optimal routes.

.. legacy-anchor:: id12

Weighted Graph Pathfinding
~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Vertices and Edges**:
   * Locations (Home, Station, Cafe, Gym, Park, Office) are **nodes** (vertices :math:`V`).
   * Roads connecting them are **edges** (:math:`E`).
   * Traffic times in minutes are **weights** (:math:`W`).
2. **Comparing Routes**:
   * Upper route: ``Home → Cafe (4) → Park (6) → Office (7)`` = :math:`4 + 6 + 7 = 17\text{ min}`.
   * Lower route: ``Home → Station (3) → Gym (5) → Office (4)`` = :math:`3 + 5 + 4 = 12\text{ min}`.
3. **Dijkstra's Algorithm / A\***:
   * Starting at ``Home``, the algorithm explores outward using a priority queue (min-heap) of cumulative distances.
   * At each step, it visits the unvisited node with the lowest recorded travel time, relaxing adjacent edges until reaching the destination (``Office``).
   * It determines that the 12-minute lower route is strictly optimal without evaluating irrelevant distant roads.

.. legacy-anchor:: id13

Weighted Graph Implementation Pattern
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   import heapq

   def dijkstra_shortest_path(graph: dict[str, list[tuple[str, int]]], start: str, target: str) -> tuple[int, list[str]]:
       # Distances map: node -> lowest cost from start
       distances: dict[str, int] = {node: float("inf") for node in graph}
       predecessors: dict[str, str | None] = {node: None for node in graph}
       distances[start] = 0

       # Min-heap queue: (cumulative_cost, current_node)
       pq: list[tuple[int, str]] = [(0, start)]

       while pq:
           current_cost, current_node = heapq.heappop(pq)

           if current_node == target:
               break

           if current_cost > distances[current_node]:
               continue

           for neighbor, weight in graph[current_node]:
               new_cost = current_cost + weight
               if new_cost < distances[neighbor]:
                   distances[neighbor] = new_cost
                   predecessors[neighbor] = current_node
                   heapq.heappush(pq, (new_cost, neighbor))

       # Reconstruct path
       path: list[str] = []
       curr = target
       while curr is not None:
           path.append(curr)
           curr = predecessors[curr]
       path.reverse()

       return distances[target], path

.. legacy-anchor:: id14

Weighted Graph Production Benefits
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Universal Relationship Modeling**: Unlike flat tables or hierarchical trees, graphs support arbitrary cyclical connections and multi-dimensional relationship attributes.
* **High-Speed Routing Engines**: Engines like Open Source Routing Machine (OSRM) and GraphHopper precompute **Contraction Hierarchies** on road graphs to answer cross-continent shortest-path queries in single-digit milliseconds.
* **Social and Knowledge Graphs**: Powers Neo4j, AWS Neptune, and social network connection degrees ("2nd degree connection on LinkedIn").

.. _dsa-case-study-dag:

7. Build Pipelines and Dependencies (DAG)
-----------------------------------------

Modern software deployment relies on CI/CD pipelines (GitHub Actions, GitLab CI),
build systems (Make, Vite, Turborepo, Gradle), and data workflow orchestrators
(Apache Airflow, Dagster, dbt). These systems execute tasks with strict prerequisite
rules: you cannot run integration tests before compiling code, and you cannot deploy
to production before tests pass.

Pipelines model tasks and prerequisites as a **Directed Acyclic Graph (DAG)**.

.. figure:: assets/build-pipeline-dag-topological-sort.svg
   :alt: Diagram of a build pipeline modeled as a Directed Acyclic Graph (DAG). Stages 01 Install dependencies, 02 Compile code, 03 Run tests, and 04 Deploy run in topological order. Backward cycle links are prohibited.
   :align: center
   :width: 100%
   :class: topic-infographic

   A DAG models task prerequisites without cycles, allowing build engines to topologically sort tasks and execute independent branches in parallel.

.. legacy-anchor:: id15

DAG Dependency Ordering
~~~~~~~~~~~~~~~~~~~~~~~

1. **Directed Edges as Prerequisites**: An arrow from ``01 Install dependencies`` to ``02 Compile code`` means "Task 01 must finish successfully before Task 02 begins".
2. **Cycle Prevention**: The graph must be **acyclic** (no cycles allowed). If Task 04 (Deploy) depended on Task 01 (Install) while Task 01 depended on Task 04, a circular dependency deadlock would occur, freezing the pipeline indefinitely.
3. **Topological Sorting**: Using **Kahn's algorithm** (in-degree tracking) or depth-first search, the orchestrator produces a linear ordering where every prerequisite appears before its dependent tasks:
   ``01 Install dependencies → 02 Compile code → 03 Run tests → 04 Deploy``.
4. **Parallel Execution**: If two tasks have zero uncompleted prerequisites (for example, linting code and running unit tests in separate branches), worker nodes can execute them concurrently, minimizing pipeline duration.

Implementation Pattern (Kahn's Algorithm)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from collections import deque

   def topological_sort(tasks: list[str], dependencies: list[tuple[str, str]]) -> list[str]:
       # dependencies is a list of (prerequisite, dependent_task)
       in_degree: dict[str, int] = {task: 0 for task in tasks}
       adjacency: dict[str, list[str]] = {task: [] for task in tasks}

       for prereq, dependent in dependencies:
           adjacency[prereq].append(dependent)
           in_degree[dependent] += 1

       # Start with tasks that have no prerequisites (in-degree == 0)
       queue: deque[str] = deque([task for task in tasks if in_degree[task] == 0])
       execution_order: list[str] = []

       while queue:
           task = queue.popleft()
           execution_order.append(task)

           for dependent in adjacency[task]:
               in_degree[dependent] -= 1
               if in_degree[dependent] == 0:
                   queue.append(dependent)

       # If not all tasks are scheduled, a circular dependency cycle exists!
       if len(execution_order) != len(tasks):
           raise ValueError("Circular dependency cycle detected! Cannot schedule pipeline.")

       return execution_order

.. legacy-anchor:: id16

DAG Production Benefits
~~~~~~~~~~~~~~~~~~~~~~~

* **Deadlock Prevention**: Cycle detection guarantees that pipelines will not hang waiting on mutually dependent steps.
* **Maximum Concurrency**: Build tools (Bazel, Turborepo) and data orchestrators (Airflow, dbt) inspect the DAG to dispatch independent task subtrees across worker clusters in parallel.
* **Package Management**: Resolves package dependency trees in npm, pip, and cargo while preventing circular import errors.

Decision Framework: Choosing the Right Data Structure
------------------------------------------------------

When designing a new service or feature, choose the underlying data structure
by matching the primary access pattern and latency constraint:

.. list-table:: Decision Framework by Primary Access Pattern and Constraint
   :widths: 22 16 26 36
   :header-rows: 1
   :class: wrapped-table

   * - Primary Requirement
     - Chosen Data Structure
     - Invariant / Property
     - Alternative Considered & Rejected
   * - **Prefix matching & word completion**
     - **Trie**
     - Common prefix sharing, :math:`O(k)` traversal
     - *Hash Map*: Cannot perform prefix lookups without scanning every key.
   * - **LIFO history & undo/redo navigation**
     - **Dual Stacks**
     - Instant :math:`O(1)` state push and pop
     - *Dynamic Array*: Shifting elements on backward jumps costs :math:`O(N)`.
   * - **On-disk sorted range queries & point lookups**
     - **B-Tree / B+Tree**
     - Wide fan-out matching block I/O pages
     - *Binary Search Tree*: Too deep; causes dozens of individual disk seeks.
   * - **High-throughput exact key retrieval**
     - **Hash Table**
     - Direct bucket indexing in :math:`O(1)` average time
     - *Binary Heap*: Requires :math:`O(N)` scan to find an arbitrary key.
   * - **Dynamic priority scheduling & next-task retrieval**
     - **Binary Heap**
     - Root is always min/max; :math:`O(\log N)` updates
     - *Sorted Array*: Inserting new tasks requires shifting elements in :math:`O(N)`.
   * - **Interconnected network & route optimization**
     - **Weighted Graph**
     - Models arbitrary nodes and weighted edges
     - *Relational Table*: Recursive joins become computationally prohibitive.
   * - **Prerequisite scheduling & cycle validation**
     - **Directed Acyclic Graph (DAG)**
     - Acyclic forward dependencies; topological sorting
     - *Linear Queue*: Cannot handle multi-branch dependencies or detect deadlocks.

Related Topics
--------------

- :doc:`Data Structures Reference <data_structures>`: Core linear, associative, tree, and graph fundamentals.
- :doc:`Recursion and the Call Stack <recursion>`: Call stack allocation, base cases, and reduction mechanics.
- :doc:`Searching Algorithms <searching>`: Linear and binary search mechanics and edge cases.
- :doc:`Sorting Algorithms <sorting>`: Comparison and distribution sorts, stability, and space trade-offs.
- :doc:`Graph Algorithms <graph_algorithms>`: Traversals, minimum spanning trees, and heuristic search.
- :doc:`System Design <../system_analysis_and_design/system_design>`: High-throughput caching, data boundaries, and scaling.

