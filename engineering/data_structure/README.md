# Data Structure & Algorithm

## Stack
**Basic Operations on Stack:**  
In order to make manipulations in a stack, there are certain operations provided to us.
- **push():** to insert an element into the stack
- **pop():** to remove an element from the stack
- **top():** Returns the top element of the stack.
- **isEmpty():** returns `true` if stack is empty else `false`.
- **isFull():** returns `true` if the stack is full else `false`.
  
[Simple Stack Visualization](https://www.cs.usfca.edu/~galles/visualization/SimpleStack.html)

### Use Cases of Stack
1. Function call management (call stack).
2. Undo operations in text editors.
3. Balancing of parentheses in expressions.
4. Depth-first search (DFS) in graphs.
5. Evaluating and converting expressions (e.g., infix to postfix).

## Queue
**Basic Operations on Queue:**  
- **push():** Adds an element to the rear of the queue.
- **pop():** Removes an element from the front of the queue.
- **front():** Returns the front element of the queue without removing it.
- **isEmpty():** Returns true if the queue is empty, otherwise false.
- **isFull():** Returns true if the queue is full, otherwise false.

### Types of Queues
#### **Simple Queue**
**Characteristics:** Elements are inserted from the rear and removed from the front.  
**Applications:**
- Print queue management.
- Process scheduling in operating systems.
#### **Double-Ended Queue (Deque)**
**Characteristics:** Elements can be inserted or removed from both ends.
**Applications:**
- Storing history in web browsers.
- Managing tasks with varying priorities.
#### Priority Queue
**Characteristics:** Elements are inserted with a priority. Higher priority elements are dequeued before lower priority ones.
**Applications:**
- Dijkstra's shortest path algorithm.
- Event-driven simulation systems.
#### Circular Queue
**Characteristics:** The last position connects back to the first position, forming a circle.
**Applications:**
- Buffer management in data streams.
- Traffic management in operating systems.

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
