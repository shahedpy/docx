Sorting Algorithms
==================

Sorting puts values in a chosen order. A **stable** sort keeps equal keys in
their original relative order. An **in-place** sort uses little auxiliary
storage; recursion stack usage may still matter. Bounds below are for ``n``
items, and describe typical implementations.

Comparison Sorts
----------------

.. list-table:: Comparison sorting choices
   :header-rows: 1

   * - Algorithm
     - Method
     - Time: best / average / worst
     - Extra space; stable?
   * - Bubble sort
     - Swap adjacent out-of-order items over repeated passes
     - O(n) / O(n²) / O(n²) with early exit
     - O(1); yes
   * - Selection sort
     - Select the smallest remaining item for each position
     - O(n²) / O(n²) / O(n²)
     - O(1); usually no
   * - Insertion sort
     - Insert each item into the already sorted prefix
     - O(n) / O(n²) / O(n²)
     - O(1); yes
   * - Merge sort
     - Split, sort each half, then merge
     - O(n log n) / O(n log n) / O(n log n)
     - O(n) for arrays; yes
   * - Quick sort
     - Partition around a pivot, then sort the partitions
     - O(n log n) / O(n log n) / O(n²)
     - O(log n) average stack; usually no
   * - Heap sort
     - Build a heap, then repeatedly move its root to the end
     - O(n log n) / O(n log n) / O(n log n)
     - O(1) auxiliary; no

Bubble sort is useful mainly for learning. An early-exit flag stops after a
pass makes no swaps. Selection sort uses few swaps but always scans the
remaining suffix. Insertion sort is practical for small or nearly sorted
inputs. Merge sort gives a reliable worst-case bound and stable ordering,
at the cost of an auxiliary array. Quick sort is often fast in practice;
unbalanced partitions cause its O(n²) worst case. Pivot selection and
partitioning strategy affect that risk. Heap sort has a worst-case
O(n log n) bound and uses little extra space, but does not preserve equal-key
order.

Insertion sort shifts larger values right before placing the current item:

.. code-block:: text

   for i from 1 to n - 1:
       key = A[i]
       j = i - 1
       while j >= 0 and A[j] > key:
           A[j + 1] = A[j]
           j = j - 1
       A[j + 1] = key

With a last-element pivot, Lomuto partitioning for quick sort is:

.. code-block:: text

   quick_sort(A, low, high):
       if low >= high: return
       pivot_index = partition(A, low, high)
       quick_sort(A, low, pivot_index - 1)
       quick_sort(A, pivot_index + 1, high)

   partition(A, low, high):
       pivot = A[high]
       boundary = low
       for j from low to high - 1:
           if A[j] <= pivot:
               swap A[boundary], A[j]
               boundary = boundary + 1
       swap A[boundary], A[high]
       return boundary

Distribution Sorts
------------------

These algorithms use properties of the keys instead of comparing arbitrary
pairs of values.

.. list-table:: Distribution sorting choices
   :header-rows: 1

   * - Algorithm
     - Suitable input and method
     - Typical time and extra space
   * - Counting sort
     - Integers in a known range of ``k`` values; count occurrences and place items by prefix sums
     - O(n + k) time, O(n + k) space for a stable version
   * - Radix sort
     - Fixed-format keys with ``d`` digits or positions; apply a stable digit sort at each position
     - O(d(n + k)) time, O(n + k) space with counting sort per digit
   * - Bucket sort
     - Values with a distribution that spreads them over ``k`` buckets; sort each bucket and concatenate
     - O(n + k) expected with suitable distribution and bucket sorter; O(n²) worst case is possible

Counting sort is impractical when the key range dwarfs the input. Least
significant digit radix sort must use a stable sort on every pass so earlier
digit order is retained. Bucket sort depends on the distribution and the sort
used within each bucket; skewed input can erase its expected advantage.

Choose a comparison sort for general keys. Consider a distribution sort only
when key format and range justify its extra storage and assumptions.
