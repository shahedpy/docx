.. _dsa-complexity-analysis:

Time and Space Complexity Analysis
==================================

.. figure:: assets/asymptotic-complexity-growth-and-bounds.svg
   :alt: Coordinate graph comparing Big O growth curves from O(1) constant time through O(log n), O(n), O(n log n), O(n squared), and O(2 to the n) exponential time, alongside definitions of Big O, Big Omega, and Big Theta bounds and complexity calculation rules.
   :align: center
   :width: 100%
   :class: topic-infographic

   Asymptotic analysis compares how operation counts and auxiliary memory scale as input size grows.

Overview
--------

**Time complexity** measures how the number of basic operations executed by an
algorithm grows as the input size :math:`n` increases. **Space complexity**
measures the total extra (auxiliary) memory an algorithm allocates—including
temporary buffers, data structures, and recursion call stack frames—relative
to :math:`n`.

Analyzing complexity before writing or deploying code lets engineers:

- Compare competing algorithms independently of hardware speed or compiler flags.
- Predict latency and memory bottlenecks before data scales to production volumes.
- Select data structures whose operation guarantees match real workload patterns.

Asymptotic Notations
--------------------

Asymptotic notation characterizes function growth as :math:`n \to \infty`,
ignoring machine-specific constants:

.. list-table:: Asymptotic bounds
   :header-rows: 1
   :widths: 18 28 54
   :class: wrapped-table

   * - Notation
     - Bound Type
     - Engineering Meaning
   * - :math:`O(f(n))`
     - **Big O** (Upper bound)
     - Worst-case ceiling: runtime grows no faster than a constant multiple of :math:`f(n)` for large :math:`n`.
   * - :math:`\Omega(f(n))`
     - **Big Omega** (Lower bound)
     - Best-case floor: runtime grows at least as fast as a constant multiple of :math:`f(n)`.
   * - :math:`\Theta(f(n))`
     - **Big Theta** (Tight bound)
     - Exact growth rate: runtime is bounded both above and below by constant multiples of :math:`f(n)`.

Deriving Time Complexity
------------------------

To determine the Big O time complexity of a function:

1. **Count basic operations** (comparisons, arithmetic, assignments, array reads) as a function of :math:`n`.
2. **Keep only the highest-order term**, because it dominates growth for large inputs (e.g., :math:`n^2 + 4n + 12 \rightarrow n^2`).
3. **Drop constant multipliers** (e.g., :math:`3n \rightarrow O(n)`).
4. **Distinguish independent input dimensions** when multiple inputs exist (e.g., :math:`O(n \times m)` for an :math:`n \times m` matrix).

Worked Loop Patterns (C++)
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: cpp

   #include <iostream>

   // 1. Single loop: O(n) time, O(1) space
   long long sum_to_n(int n) {
       long long total = 0;
       for (int i = 1; i <= n; ++i) {
           total += i;
       }
       return total;
   }

   // 2. Nested dependent/square loops: O(n^2) time, O(1) space
   void print_pairs(int n) {
       for (int i = 0; i < n; ++i) {
           for (int j = 0; j < n; ++j) {
               std::cout << i << ',' << j << '\n';
           }
       }
   }

   // 3. Halving loop: O(log n) time, O(1) space
   int count_halvings(int n) {
       int steps = 0;
       while (n > 1) {
           n /= 2;
           ++steps;
       }
       return steps;
   }

   // 4. Independent dimensions: O(n * m) time, O(1) space
   void scan_grid(int rows, int cols) {
       for (int r = 0; r < rows; ++r) {
           for (int c = 0; c < cols; ++c) {
               // O(1) work per cell
           }
       }
   }

Common Complexity Classes
-------------------------

.. list-table:: Standard time complexity classes ordered from fastest to slowest growth
   :header-rows: 1
   :widths: 16 18 36 30
   :class: wrapped-table

   * - Complexity
     - Class Name
     - Representative Operations
     - Scale at :math:`n = 10^5`
   * - :math:`O(1)`
     - Constant
     - Array index lookup, stack ``push``/``pop``, hash table average lookup
     - 1 operation
   * - :math:`O(\log n)`
     - Logarithmic
     - Binary search, balanced BST lookup, heap ``push``/``pop``
     - ~17 operations
   * - :math:`O(n)`
     - Linear
     - Single array traversal, linear search, two-pointer scan
     - :math:`10^5` operations
   * - :math:`O(n \log n)`
     - Linearithmic
     - Merge sort, heap sort, ``std::sort`` average/worst case
     - ~:math:`1.7 \times 10^6` operations
   * - :math:`O(n^2)`
     - Quadratic
     - Nested loops, bubble/selection/insertion sort
     - :math:`10^{10}` operations (too slow)
   * - :math:`O(2^n)`
     - Exponential
     - Subset enumeration, naive recursive Fibonacci
     - Infeasible beyond :math:`n \approx 30`
   * - :math:`O(n!)`
     - Factorial
     - All permutations, brute-force Traveling Salesperson
     - Infeasible beyond :math:`n \approx 12`

Space Complexity and Call Stack Overhead
----------------------------------------

**Auxiliary space** excludes the memory occupied by the input itself and counts
only extra allocations made during execution:

- **Constant space** :math:`O(1)`: Fixed scalar variables and in-place pointer swaps.
- **Linear space** :math:`O(n)`: Allocating a frequency map, prefix-sum array, or copy buffer of size :math:`n`.
- **Call stack space** :math:`O(d)`: A recursive function with maximum call depth :math:`d` consumes :math:`O(d)` stack frames even if no heap arrays are allocated (see :doc:`recursion`).

Related Topics
--------------

- :doc:`data_structures`: Memory layouts and operation complexities per structure.
- :doc:`recursion`: Call stack frame depth and tail-call space trade-offs.
- :doc:`searching`: Comparing :math:`O(n)` linear search with :math:`O(\log n)` binary search.
- :doc:`sorting`: Time, space, and stability trade-offs across sorting algorithms.
