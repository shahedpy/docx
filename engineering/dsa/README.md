# Data Structure & Algorithm

## Ackermann Function
The Ackermann function is a well-known example of a function that is not primitive recursive. It grows extremely fast and is defined as:
**Applications:**
- Demonstrating properties of recursion.
- Benchmarking and stress testing recursive algorithms.

## Tree
### Binary Search Tree (BST)

**Characteristics:**
- Left child nodes contain values less than the parent.
- Right child nodes contain values greater than the parent.

**Operations:**
- Insert: Add a new node while maintaining BST properties.
- Search: Find a node by value.
- Delete: Remove a node and restructure the tree if necessary.

**Applications:**
- Searching and sorting.
- Hierarchical data storage.
- Range queries.

### Heap
**Characteristics:**
- A complete binary tree.
- Two types: Max-Heap (root is the largest) and Min-Heap (root is the smallest).

**Applications:**
- Priority queues.
- Heap sort algorithm.

### Huffman Coding Tree
**Purpose:** Compression of data using variable-length encoding.
**Algorithm:**
- Create a priority queue of nodes sorted by frequency.
- Build a tree by merging the two least frequent nodes iteratively.
- Assign binary codes to characters based on tree traversal.

**Applications:**
- Data compression (e.g., ZIP files).
- Encoding for efficient transmission.

## Graph
### Minimum Spanning Tree (MST)
**Definition:** A subset of edges that connects all vertices with the minimum total edge weight.  
**Algorithms:**
- Kruskal’s Algorithm.
- Prim’s Algorithm.  
**Applications:**
- Network design (e.g., electrical grids, water supply systems).

### Breadth-First Search (BFS)
**Description:** Explores all vertices at the current depth level before moving to the next level.  
**Applications:**
- Finding the shortest path in unweighted graphs.
- Checking bipartiteness of a graph.

### Depth-First Search (DFS)
**Description:** Explores as far as possible along each branch before backtracking.  
**Applications:**
- Topological sorting.
- Detecting cycles in graphs.
- Solving maze puzzles.

- [Data Structure Visualization](https://www.cs.usfca.edu/~galles/visualization/Algorithms.html)
