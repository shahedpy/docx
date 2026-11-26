.. _dsa-backtracking:

Backtracking
============

.. figure:: assets/backtracking-decision-tree-and-pruning.svg
   :alt: Binary decision tree generating all subsets of [1, 2] by branching on Include and Exclude choices, paired with the Choose-Explore-Undo backtracking loop and a valid 4-Queens constraint-pruning board.
   :align: center
   :width: 100%
   :class: topic-infographic

   Backtracking explores candidate solutions via depth-first recursion, pruning invalid states and undoing each choice on return.

Overview
--------

**Backtracking** is a systematic, depth-first algorithmic technique that builds
a solution incrementally and abandons (**backtracks** from) a partial candidate
as soon as it violates a problem constraint or cannot lead to an optimal result.

Unlike brute-force enumeration that generates every possible configuration
before checking validity, backtracking prunes dead branches early, saving
substantial computation on constraint-satisfaction and combinatorial search
problems.

The Choose–Explore–Undo Pattern
-------------------------------

Every backtracking algorithm follows a three-step state transition inside a
recursive function:

1. **Base Case**: If the current state satisfies the target condition (or
   reaches decision depth :math:`n`), record the solution and ``return``.
2. **Choose**: Select an available option and apply its state change.
3. **Explore**: Recurse with the updated state to solve the remaining subproblem.
4. **Undo (Backtrack)**: Reverse the state change symmetrically so the next
   loop iteration starts from an uncontaminated state.

General C++ Template
~~~~~~~~~~~~~~~~~~~~

.. code-block:: cpp

   void backtrack(State& current, const Input& input, Result& results) {
       if (is_complete(current, input)) {
           results.push_back(current);
           return;
       }

       for (const auto& choice : valid_choices(current, input)) {
           make_choice(current, choice);       // 1. Choose
           backtrack(current, input, results); // 2. Explore
           undo_choice(current, choice);       // 3. Undo (backtrack)
       }
   }

Worked Example: Generating All Subsets
--------------------------------------

Given a set of distinct integers (e.g., ``[1, 2]``), each element has two
independent decisions: **include** it in the current subset or **exclude** it.
This forms a binary decision tree of height :math:`n` with :math:`2^n` leaves.

.. code-block:: cpp

   #include <vector>

   void build_subsets(const std::vector<int>& nums, int index,
                      std::vector<int>& current,
                      std::vector<std::vector<int>>& results) {
       if (index == static_cast<int>(nums.size())) {
           results.push_back(current);
           return;
       }

       // Branch 1: Include nums[index]
       current.push_back(nums[index]);
       build_subsets(nums, index + 1, current, results);
       current.pop_back(); // Undo inclusion before exploring exclusion

       // Branch 2: Exclude nums[index]
       build_subsets(nums, index + 1, current, results);
   }

   std::vector<std::vector<int>> subsets(const std::vector<int>& nums) {
       std::vector<std::vector<int>> results;
       std::vector<int> current;
       build_subsets(nums, 0, current, results);
       return results;
   }

Constraint Satisfaction: N-Queens
---------------------------------

In the **N-Queens** problem, :math:`N` queens must be placed on an
:math:`N \times N` chessboard so that no two queens share the same row, column,
or diagonal. Placing one queen per row reduces the search space, and checking
column and diagonal occupancy before recursing prunes invalid placements
immediately.

Common Backtracking Problems and Complexity
-------------------------------------------

.. list-table:: Representative backtracking problems and asymptotic bounds
   :header-rows: 1
   :widths: 22 44 18 16
   :class: wrapped-table

   * - Problem
     - Core Decision Strategy
     - Time Complexity
     - Space Complexity
   * - **Subsets**
     - Include or exclude each element at index ``i``
     - :math:`O(n \cdot 2^n)`
     - :math:`O(n)`
   * - **Permutations**
     - Swap or mark unused elements for each position
     - :math:`O(n \cdot n!)`
     - :math:`O(n)`
   * - **Combination Sum**
     - Pick candidates summing to target; prune when sum exceeds target
     - Exponential (pruned)
     - :math:`O(\text{target})`
   * - **N-Queens**
     - Place one queen per row while tracking attacked columns and diagonals
     - :math:`O(n!)`
     - :math:`O(n)`
   * - **Sudoku Solver**
     - Fill empty cells ``1..9``; backtrack on row, column, or 3×3 box conflict
     - :math:`O(9^{m})` (:math:`m` empty cells)
     - :math:`O(m)`
   * - **Grid Pathfinding**
     - Explore 4-directional neighbors, mark visited, unmark on return
     - :math:`O(4^{R \times C})` worst case
     - :math:`O(R \times C)`

Common Pitfalls
---------------

- **Missing explicit return**: Always ``return`` immediately after recording a
  base-case solution so execution does not fall through into the choice loop.
- **Asymmetric state undo**: Every mutation (``push_back``, ``visited[r][c] = true``)
  must have an exact inverse (``pop_back``, ``visited[r][c] = false``) on all
  return paths.

Related Topics
--------------

- :doc:`recursion`: Call stack frames and base-case termination mechanics.
- :doc:`complexity_analysis`: Why exponential :math:`O(2^n)` and factorial :math:`O(n!)` bounds require pruning.
- :doc:`graph_algorithms`: Depth-first search (DFS) traversal patterns.
