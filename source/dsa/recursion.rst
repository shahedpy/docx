.. _dsa-recursion:

Recursion
=========

.. figure:: assets/recursion-call-stack-and-reduction.svg
   :alt: Animated diagram tracing the recursive execution of factorial(4). The left column details the universal recursion formula, the base case stopping condition, and call stack memory allocation. The right column illustrates the dual-phase lifecycle: descending calls push activation records with smaller inputs (n - 1), the base case halts recursion at n = 1, and ascending returns pop stack frames while multiplying partial results (1 to 2 to 6 to 24).
   :align: center
   :width: 100%
   :class: topic-infographic

   Recursion decomposes problems by calling the same function on smaller inputs until hitting a base case, then resolves values as stack frames pop.

Overview
--------

**Recursion** is a problem-solving and programming technique where a function solves
a computational task by calling a smaller instance of itself.

A helpful mental model is thinking of recursion as **a problem asking a smaller
version of itself for help**. Instead of solving an entire collection, calculation,
or tree traversal all at once using iterative loops, a recursive function solves
one minimal unit of work and delegates the remainder to a self-similar subproblem.

The Recursion Formula
---------------------

Every valid recursive algorithm satisfies three core components:

.. code-block:: text

   Recursion = Smaller Subproblem + Same Function + Stopping Condition

Without all three elements, a recursive function either fails to make progress or
runs forever:

1. **Smaller Subproblem**: The arguments passed into the next call must strictly
   decrease in size, length, or distance toward a known stopping threshold.
2. **Same Function**: The function invokes its own signature to leverage identical
   decomposition logic.
3. **Stopping Condition (Base Case)**: A terminating guard condition that produces
   a direct, non-recursive answer.

The Two Mandatory Components
----------------------------

Every recursive function consists of two distinct operational parts:

🛑 1. Base Case (Stopping Condition)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **base case** tells the function when to stop. It represents the smallest,
simplest instance of the problem that can be resolved immediately without
making any further recursive invocations.

- **Purpose**: Terminates execution and provides an initial concrete value to bubble back up.
- **Consequence of omission**: Without an explicit base case, the function calls
  itself indefinitely until all available call stack memory is exhausted,
  triggering a ``StackOverflowError`` or Python ``RecursionError``.

🔁 2. Recursive Step (Reduction Step)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **recursive step** breaks down the current problem into one or more smaller
subproblems and calls the function itself with those reduced inputs.

- **Purpose**: Decomposes complex state into self-similar subtasks.
- **Requirement**: Each invocation must make measurable progress toward the base case.
  For integers, this typically means decrementing (``n - 1``) or halving (``n // 2``).
  For collections or trees, it means advancing a pointer or traversing child nodes.

Worked Example: Factorial
-------------------------

The mathematical factorial of a non-negative integer :math:`n` (written :math:`n!`)
is defined as the product of all positive integers less than or equal to :math:`n`,
with :math:`0! = 1` and :math:`1! = 1`:

.. math::

   n! = n \times (n - 1)! \quad \text{for } n > 1

Implementation
~~~~~~~~~~~~~~

.. code-block:: python

   def factorial(n: int) -> int:
       # Base case: stopping condition
       if n <= 1:
           return 1

       # Recursive step: self-call on a smaller problem
       return n * factorial(n - 1)

In Python, factorials can also be computed iteratively in :math:`O(1)` memory or
using the standard library's C-optimized ``math.factorial()``; see
:ref:`python-factorial`.

In C or Java:

.. code-block:: c

   int factorial(int n) {
       if (n <= 1) {
           return 1;
       }
       return n * factorial(n - 1);
   }

Step-by-Step Execution Trace
----------------------------

Tracing ``factorial(4)`` demonstrates the two distinct phases of recursion: the
**Call Phase (Descent)** and the **Return Phase (Ascent)**.

Phase 1: Descent (Call Phase & Stack Frame Allocation)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The initial caller invokes ``factorial(4)``. Because :math:`4 > 1`, the function
must evaluate ``4 * factorial(3)``:

1. ``factorial(4)`` allocates a stack frame and pauses, waiting for ``factorial(3)``.
2. ``factorial(3)`` evaluates ``3 * factorial(2)`` and pauses, waiting for ``factorial(2)``.
3. ``factorial(2)`` evaluates ``2 * factorial(1)`` and pauses, waiting for ``factorial(1)``.
4. ``factorial(1)`` executes. Because :math:`n = 1`, the guard condition ``if (n <= 1)``
   evaluates to ``True``. Recursion stops immediately without making another call.

Phase 2: Ascent (Return Phase & Value Resolution)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Once the base case returns :math:`1`, the paused stack frames resolve in reverse
(LIFO) order:

.. code-block:: text

   factorial(1) returns 1
   factorial(2) evaluates 2 * 1  = 2   (returns 2)
   factorial(3) evaluates 3 * 2  = 6   (returns 6)
   factorial(4) evaluates 4 * 6  = 24  (returns 24)

The returned answers chain together:

.. code-block:: text

   1 → 2 → 6 → 24

Final result: :math:`4! = 24`.

The Call Stack and Memory Model
-------------------------------

Understanding recursion requires understanding how computers manage function
execution in memory.

Activation Records (Stack Frames)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When a program invokes any function, the runtime environment allocates an
**activation record** (or **stack frame**) on the call stack. This frame stores:

- The function's incoming parameter values (e.g., ``n = 4``).
- Local variables.
- The return instruction address (where in the caller to resume once this call finishes).
- Temporary evaluation states (e.g., waiting on the multiplication operator).

Stack Growth and Memory Overhead
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Because each recursive call occurs before previous calls finish, stack frames
accumulate on top of one another:

- For ``factorial(4)``, peak stack depth is 4 frames simultaneously resident in memory.
- For a recursive call of depth :math:`n`, the algorithm incurs **O(n) auxiliary space**
  solely to maintain call frames on the stack, even if the algorithm uses no arrays
  or heap allocations.

Stack Overflow Protection
~~~~~~~~~~~~~~~~~~~~~~~~~

Call stack memory is finite. If a recursive function omits a base case or fails
to decrement its inputs, it creates an infinite cascade of frames until the thread's
allocated stack overflows:

- In C/C++ and Java, this terminates the process with a ``StackOverflowError`` or segmentation fault.
- In Python, the interpreter guards against crashes by enforcing a maximum recursion depth
  (typically 1,000 calls), raising a ``RecursionError: maximum recursion depth exceeded``.

Common Recursive Patterns
-------------------------

Recursion is the natural structure for algorithms that divide inputs or navigate
non-linear hierarchies.

Divide and Conquer
~~~~~~~~~~~~~~~~~~

Divide-and-conquer splits a problem into independent subproblems of equal or
fractional size, solves each recursively, and combines the results:

- **Binary Search**: Halves the search space on each recursive call (:math:`O(\log n)` time).
- **Merge Sort**: Recursively splits an array into halves, sorts each half, and merges them (:math:`O(n \log n)` time).
- **Quick Sort**: Partitions elements around a pivot and recursively sorts left and right sub-arrays.

Tree and Graph Traversal
~~~~~~~~~~~~~~~~~~~~~~~~

Hierarchical structures (such as DOM nodes, filesystem directories, and binary search trees)
are inherently recursive because each child node is itself the root of a smaller subtree:

.. code-block:: python

   def tree_sum(node):
       if node is None:
           return 0
       return node.val + tree_sum(node.left) + tree_sum(node.right)

Depth-first search (DFS) on graphs uses recursion (or an explicit stack) to traverse
edges until reaching a dead end before backtracking.

Backtracking
~~~~~~~~~~~~

Backtracking incrementally builds candidates for solutions and abandons (backtracks)
a candidate as soon as it determines the candidate cannot lead to a valid solution:

- Generating permutations and subsets.
- Solving mazes, Sudoku puzzles, and the N-Queens problem.

For the Choose–Explore–Undo template, decision trees, and constraint-pruning
complexity bounds, see :doc:`backtracking`.

Recursion vs. Iteration
-----------------------

Any recursive algorithm can theoretically be rewritten using an iterative loop and
an explicit stack data structure. Selecting between them involves evaluating trade-offs:

.. list-table:: Architectural comparison
   :header-rows: 1
   :widths: 24 38 38
   :class: wrapped-table

   * - Dimension
     - Recursive Approach
     - Iterative Approach
   * - **Mental Model**
     - Decomposes problem into subproblems of identical shape.
     - Advances state step-by-step through explicit loops (``for``, ``while``).
   * - **Memory Overhead**
     - :math:`O(d)` stack memory for maximum call depth :math:`d`.
     - :math:`O(1)` memory when using local state counters without an auxiliary stack.
   * - **Code Readability**
     - Concise, mathematically expressive for trees, graphs, and divide-and-conquer.
     - Can become verbose or complex when simulating tree branching.
   * - **Stack Overflow Risk**
     - High if call depth is unbounded or poorly constrained.
     - None from call stack (subject only to available heap memory).
   * - **Performance**
     - Frame creation and function call overhead can be slower in non-optimizing runtimes.
     - Typically faster due to direct register reuse and branch prediction.

Tail Recursion and Tail-Call Optimization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A recursive call is a **tail call** if the function returns the result of the
recursive call directly without performing any further computation (such as multiplication):

.. code-block:: python

   def factorial_tail(n: int, accumulator: int = 1) -> int:
       if n <= 1:
           return accumulator
       return factorial_tail(n - 1, n * accumulator)

Languages supporting **Tail-Call Optimization (TCO)** (such as Scheme, Elixir, and
some C compilers with optimization flags enabled) reuse the caller's stack frame
for the tail call, reducing auxiliary space from :math:`O(n)` to :math:`O(1)`.
Note that standard Python and Java runtimes do not perform TCO.

Verification and Testing
------------------------

When writing or reviewing recursive functions, verify the following properties:

1. **Test the base cases explicitly**: Verify boundary conditions such as :math:`n = 0`,
   :math:`n = 1`, empty lists (``[]``), or ``None`` tree nodes.
2. **Verify input convergence**: Confirm that every recursive call passes arguments
   strictly closer to the base case than the current inputs.
3. **Trace call depth**: Draw a small recursion tree (e.g., for :math:`n = 3` or :math:`4`)
   to trace stack frame creation and unwind order.
4. **Inspect space constraints**: Ensure the maximum anticipated input depth does not
   exceed runtime call stack limits.

Troubleshooting Common Mistakes
-------------------------------

.. list-table:: Recursive anti-patterns and solutions
   :header-rows: 1
   :widths: 20 40 40
   :class: wrapped-table

   * - Issue
     - Symptom
     - Remedy
   * - **Missing Base Case**
     - Infinite recursion; ``RecursionError`` or ``StackOverflowError``.
     - Add explicit guard conditions at the very top of the function.
   * - **Non-Decreasing Step**
     - Calling ``func(n)`` instead of ``func(n - 1)``; input never shrinks.
     - Verify arguments passed to recursive invocations strictly approach the base condition.
   * - **Redundant Subproblems**
     - Exponential :math:`O(2^n)` execution time (e.g., naive recursive Fibonacci).
     - Cache intermediate results using memoization or dynamic programming.
   * - **Excessive Stack Depth**
     - Stack overflow on deep linear structures (e.g., long linked lists).
     - Refactor to an iterative loop or use an explicit heap-allocated stack.

Related Topics
--------------

- :doc:`data_structures`: Learn how stacks support LIFO execution and call frame mechanics.
- :doc:`searching`: Practice binary search implemented recursively and iteratively.
- :doc:`sorting`: Explore divide-and-conquer recursion in merge sort and quick sort.
- :doc:`graph_algorithms`: Trace depth-first search (DFS) traversals across graph edges.
- :doc:`problem_solving_patterns`: Apply recursive backtracking and divide-and-conquer patterns.
- :ref:`python-factorial`: Compare recursive factorial with iterative accumulator loops and ``math.factorial``.
