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

Fast and Slow Pointers
----------------------

Move one pointer by one link and another by two links to detect a cycle in a
linked list. If the list contains a cycle, the faster pointer eventually
catches the slower one. The method takes O(n) time and O(1) extra space. It is
also useful for locating a midpoint, with the returned position depending on
the chosen loop condition.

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

Grid and Graph Traversal
------------------------

Treat each grid cell as a vertex connected to its valid neighbors. Use a
queue for breadth-first search (BFS) when the number of steps to a cell
matters, or a stack/recursion for depth-first search (DFS) when exploring a
component is enough. Mark cells as visited when adding them to the worklist so
they are not queued repeatedly. For graph traversal details and weighted
paths, see :doc:`graph_algorithms`.

Common applications include flood fill, connected regions, and shortest paths
in an unweighted grid. A rectangular grid helper should check row and column
bounds before reading a neighbor.

Merging Intervals
-----------------

Sort intervals by start value, then keep one output interval for the current
overlapping group. This example treats interval endpoints as inclusive, so
``[2, 5]`` and ``[5, 8]`` overlap:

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

Cyclic Placement
----------------

When an array contains values in a known index-related range such as
``1..n``, place each value at its matching index and inspect the positions
that remain incorrect. This can solve missing-number or duplicate-number
problems in O(n) time and O(1) extra space. The technique is unsuitable for
arbitrary values, and duplicate or out-of-range values need an explicit guard
to avoid an infinite swap loop.

Reversing a Linked List
-----------------------

Reverse links in one pass by saving the next node before changing the current
link. Return the new head after the original head points to ``nullptr``:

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

- :doc:`Data Structures <data_structures>`
- :doc:`Searching Algorithms <searching>`
- :doc:`Graph Algorithms <graph_algorithms>`
