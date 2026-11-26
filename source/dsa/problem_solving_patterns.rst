Common Data Structure and Algorithm Patterns
=============================================

Patterns are reusable ways to organize a solution around an input's structure.
They help reduce repeated work, but each depends on specific assumptions about
the data. Check those assumptions before applying a pattern.

.. _dsa-two-pointers:

Two Pointers
------------

Two pointers track positions in the same sequence. They can move toward each
other, move in the same direction at different speeds, or mark the ends of a
window. The movement rule must preserve a useful invariant.

For a sorted list, this pattern can find whether two values sum to a target in
one pass:

.. code-block:: cpp

   #include <vector>

   bool has_pair_with_sum(const std::vector<int>& values, int target) {
       int left = 0;
       int right = static_cast<int>(values.size()) - 1;

       while (left < right) {
           const int total = values[left] + values[right];
           if (total == target) {
               return true;
           }
           if (total < target) {
               ++left;
           } else {
               --right;
           }
       }

       return false;
   }

The sorted order makes each move safe: when the sum is too small, advancing
the left pointer is the only way to increase it. The scan takes O(n) time and
O(1) extra space. Sorting an unsorted input first changes the total cost and
may change the original positions.

Common applications include finding a pair in a sorted array and checking
whether a sequence is a palindrome. Three-way partitioning, such as the Dutch
National Flag problem, uses an additional boundary pointer and a different
invariant.

Symmetric Verification (Palindromes)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Another common use of converging pointers is verifying symmetry, such as testing
whether a sequence or string is a palindrome. Starting pointers at opposite ends
and stepping inward avoids allocating additional memory for a reversed copy and
terminates immediately on the first mismatched character:

.. code-block:: cpp

   #include <cstddef>
   #include <string>

   bool is_palindrome(const std::string& text) {
       std::size_t left = 0;
       std::size_t right = text.empty() ? 0 : text.size() - 1;

       while (left < right) {
           if (text[left] != text[right]) {
               return false;
           }
           ++left;
           --right;
       }

       return true;
   }

This approach requires :math:`O(n)` time in the worst case and uses strictly
:math:`O(1)` auxiliary space. In Python, sequence reversal can also be written
concisely as ``text == text[::-1]``; see :ref:`python-palindrome-check` for
the slicing idiom and phrase normalization.

Sliding Window
--------------

A sliding window keeps a contiguous range while its left and right boundaries
move through a sequence. For a fixed-size window, add the new value and remove
the value that leaves the range instead of recomputing the whole sum. For a
variable-size window, expand the right edge and shrink the left edge while the
window violates the required condition.

The variable-size approach is not valid for every condition. For example,
shrinking while a sum is too large relies on nonnegative values; negative
values can make the sum increase or decrease unpredictably as the left edge
moves.

.. code-block:: cpp

   #include <algorithm>
   #include <vector>

   int max_sum_subarray_k(const std::vector<int>& values, int k) {
       int window_sum = 0;
       for (int i = 0; i < k; ++i) {
           window_sum += values[i];
       }
       int best = window_sum;
       for (int i = k; i < static_cast<int>(values.size()); ++i) {
           window_sum += values[i] - values[i - k];
           best = std::max(best, window_sum);
       }
       return best;
   }

Fast and Slow Pointers
----------------------

Also called Floyd's cycle-finding algorithm, this technique moves one pointer
by one link and another by two links. If a linked list contains a cycle, the
faster pointer eventually catches the slower one. The method takes O(n) time
and O(1) extra space. It can also locate a midpoint, with the returned
position depending on the chosen loop condition. The same speed difference
can detect repetition in other deterministic sequences, such as the values
visited while checking whether a number is happy.

.. code-block:: cpp

   struct Node {
       int value;
       Node* next;
   };

   bool has_cycle(Node* head) {
       Node* slow = head;
       Node* fast = head;

       while (fast != nullptr && fast->next != nullptr) {
           slow = slow->next;
           fast = fast->next->next;
           if (slow == fast) {
               return true;
           }
       }

       return false;
   }

.. figure:: assets/pointer-movement-patterns.svg
   :alt: A sorted array uses left and right pointers moving inward, while a cyclic linked list uses slow and fast pointers advancing one and two links.
   :align: center
   :width: 100%
   :class: topic-infographic

   Converging pointers and fast-slow pointers share one sequence but follow
   different movement rules.

Matrix Traversal
-----------------

For a rectangular matrix, nested loops visit every cell in row-major order.
The scan takes O(rows × columns) time and uses O(1) extra space when the
visitor does not collect results:

.. code-block:: cpp

   #include <cstddef>
   #include <iostream>
   #include <vector>

   void print_cells(const std::vector<std::vector<int>>& matrix) {
       for (std::size_t row_index = 0; row_index < matrix.size(); ++row_index) {
           for (std::size_t column_index = 0;
                column_index < matrix[row_index].size();
                ++column_index) {
               std::cout << row_index << ' ' << column_index << ' '
                         << matrix[row_index][column_index] << '\n';
           }
       }
   }

Iterating each row directly also works when rows have different lengths. If
an algorithm computes neighbors, validate the candidate row and column before
accessing the cell; an index that is valid in one row may not exist in another.

.. figure:: assets/matrix-row-major-traversal.svg
   :alt: A four by four matrix is visited left to right across each row, then the next row, for sixteen total cell visits.
   :align: center
   :width: 100%
   :class: topic-infographic

   Nested row and column loops visit each matrix cell once.

Grid and Graph Traversal
------------------------

Treat each grid cell as a vertex connected to its valid neighbors. Use a
queue for breadth-first search (BFS) when the number of steps to a cell
matters, or a stack/recursion for depth-first search (DFS) when exploring a
component is enough. Mark cells as visited when adding them to the worklist so
they are not queued repeatedly. For graph traversal details and weighted
paths, see :doc:`graph_algorithms`.

Common applications include flood fill, connected regions, and shortest paths
in an unweighted grid. To count regions, start a new search at each unvisited
land cell; BFS or DFS marks that whole component before the next start is
considered. A rectangular grid helper should check row and column bounds
before reading a neighbor.

.. figure:: assets/grid-component-traversal.svg
   :alt: A binary grid shows four orthogonally connected land components, with one component visited and the other land cells still unvisited.
   :align: center
   :width: 100%
   :class: topic-infographic

   Mark each cell when discovered so it is not added to the worklist again.

Typical problems include Number of Islands, Flood Fill, cycle detection in a
matrix, and shortest paths in an unweighted grid.

The same FIFO rule works on trees and general graphs. In a tree, it visits all
nodes at one depth before moving to the next:

.. figure:: assets/breadth-first-search-level-order.svg
   :alt: A seven-node tree labels its breadth-first visit order as A, B, C, D, E, F, G, one level at a time.
   :align: center
   :width: 100%
   :class: topic-infographic

   BFS is useful for level-order traversal and shortest paths in unweighted
   graphs.

Typical tree problems include finding minimum depth and connecting nodes at
the same level. For general graph traversal, see :doc:`graph_algorithms`.

Merging Intervals
-----------------

Sort intervals by start value, then keep one output interval for the current
overlapping group. This example treats interval endpoints as inclusive, so
``[2, 5]`` and ``[5, 8]`` overlap:

.. figure:: assets/merge-overlapping-intervals.svg
   :alt: Intervals [1, 4] and [3, 6] overlap and merge into [1, 6], while [8, 10] remains separate on the same time axis.
   :align: center
   :width: 100%
   :class: topic-infographic

   Sorting makes it possible to compare each interval with the current merged
   range.

.. code-block:: cpp

   #include <algorithm>
   #include <utility>
   #include <vector>

   std::vector<std::pair<int, int>> merge_intervals(
       std::vector<std::pair<int, int>> intervals
   ) {
       std::sort(intervals.begin(), intervals.end());
       std::vector<std::pair<int, int>> merged;

       for (const auto& interval : intervals) {
           if (merged.empty() || interval.first > merged.back().second) {
               merged.push_back(interval);
           } else {
               merged.back().second = std::max(merged.back().second, interval.second);
           }
       }

       return merged;
   }

Sorting dominates at O(n log n) time; the output uses O(n) space. If the
application uses half-open intervals, define whether adjacent boundaries count
as overlap and adjust the comparison accordingly.

This pattern is useful for conflicting appointments and for finding how many
meeting rooms are needed. Room counting requires tracking active intervals
after sorting, often with a min-heap or sweep line.

.. _cyclic-placement:

Cyclic Sort (Cyclic Placement)
---------------------------------

When an array contains values in a known index-related range such as
``1..n``, place each value at its matching index and inspect the positions
that remain incorrect. This can solve missing-number or duplicate-number
problems in O(n) time and O(1) extra space. The technique is unsuitable for
arbitrary values, and duplicate or out-of-range values need an explicit guard
to avoid an infinite swap loop.

For an array of length ``n`` containing distinct values from ``1..n+1`` with
one missing, each value ``v`` belongs at index ``v - 1`` when that index is
present. The following implementation assumes that input contract,
rearranges the input, and returns the missing value:

.. figure:: assets/cyclic-placement-missing-value.svg
   :alt: Values 1 through 5 are placed at index value minus one where a slot exists; index 1 holds 5 instead of 2, revealing that 2 is missing.
   :align: center
   :width: 100%
   :class: topic-infographic

   After placement, the first mismatch reveals the missing value.

.. code-block:: cpp

   #include <cstddef>
   #include <utility>
   #include <vector>

   int find_missing_value(std::vector<int>& values) {
       const std::size_t size = values.size();
       std::size_t index = 0;

       while (index < size) {
           const int value = values[index];
           if (value >= 1 && static_cast<std::size_t>(value) <= size) {
               const std::size_t target = static_cast<std::size_t>(value - 1);
               if (values[index] != values[target]) {
                   std::swap(values[index], values[target]);
                   continue;
               }
           }
           ++index;
       }

       for (std::size_t i = 0; i < size; ++i) {
           if (values[i] != static_cast<int>(i + 1)) {
               return static_cast<int>(i + 1);
           }
       }

       return static_cast<int>(size + 1);
   }

The swaps take O(n) time and O(1) auxiliary space. This modifies the input
array.

The same idea can find duplicate values or the first ``k`` missing positive
values when the input range and duplicate behavior are defined.

Reversing a Linked List
-----------------------

Reverse links in one pass by saving the next node before changing the current
link. Return the new head after the original head points to ``nullptr``:

.. figure:: assets/in-place-linked-list-reversal.svg
   :alt: A linked list changes from 1 to 2 to 3 to 4 into 4 to 3 to 2 to 1 by reversing each next link in place.
   :align: center
   :width: 100%
   :class: topic-infographic

   Save the next node before redirecting a link, then advance to that saved
   node.

.. code-block:: cpp

   struct Node {
       int value;
       Node* next;
   };

   Node* reverse_list(Node* head) {
       Node* previous = nullptr;
       Node* current = head;

       while (current != nullptr) {
           Node* next_node = current->next;
           current->next = previous;
           previous = current;
           current = next_node;
       }

       return previous;
   }

The method uses O(n) time and O(1) extra space. Save ``next_node`` before
rewiring, or the rest of the list becomes unreachable.

The same pointer-rewiring idea appears in reversing a sublist or rotating a
linked list, though those operations also need careful boundary handling.

.. _dsa-prime-sieve:

Prime Sieve (Sieve of Eratosthenes)
-----------------------------------

When an algorithm requires generating all primes or performing repeated primality
queries across a bounded range :math:`[2, n]`, evaluating each number with individual
trial division takes :math:`O(n \sqrt{n})` time.

The **Sieve of Eratosthenes** replaces repeated factor checks with an elimination
pattern: starting from the first prime :math:`2`, mark all its multiples as composite.
Advance to the next unmarked number, mark its multiples starting from :math:`p^2`,
and repeat up to :math:`\sqrt{n}`:

.. code-block:: cpp

   #include <vector>

   std::vector<int> sieve_of_eratosthenes(int limit) {
       if (limit < 2) {
           return {};
       }

       std::vector<bool> is_prime(limit + 1, true);
       is_prime[0] = false;
       is_prime[1] = false;

       for (int p = 2; p * p <= limit; ++p) {
           if (is_prime[p]) {
               for (int multiple = p * p; multiple <= limit; multiple += p) {
                   is_prime[multiple] = false;
               }
           }
       }

       std::vector<int> primes;
       for (int i = 2; i <= limit; ++i) {
           if (is_prime[i]) {
               primes.push_back(i);
           }
       }
       return primes;
   }

Starting elimination at :math:`p^2` is an essential optimization: any composite
smaller than :math:`p^2` that has :math:`p` as a factor must also have a prime
factor strictly smaller than :math:`p`, meaning it was already marked by a
previous iteration.

The sieve requires :math:`O(n \log \log n)` time and :math:`O(n)` auxiliary
space. For Python implementations, streaming generators with ``yield``, and
individual trial-division patterns, see :ref:`python-prime-numbers`.

Choosing a Pattern
------------------

1. Identify an input property such as sorted order, contiguity, a bounded
   value range, or graph connectivity.
2. State the invariant that makes each pointer move or queue operation safe.
3. Check edge cases such as empty input, repeated values, invalid ranges, and
   cycles.
4. Compare the time and extra-space costs with a simpler alternative.

Related Topics
--------------

- :doc:`Core Algorithmic Topics <core_algorithmic_topics>`
- :doc:`Data Structures <data_structures>`
- :doc:`Searching Algorithms <searching>`
- :doc:`Graph Algorithms <graph_algorithms>`
