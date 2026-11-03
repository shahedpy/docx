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
   :widths: 20 32 28 20
   :class: wrapped-table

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

.. code-block:: cpp

   void insertion_sort(int values[], int n) {
       for (int i = 1; i < n; ++i) {
           int key = values[i];
           int j = i - 1;
           while (j >= 0 && values[j] > key) {
               values[j + 1] = values[j];
               --j;
           }
           values[j + 1] = key;
       }
   }

With a last-element pivot, Lomuto partitioning for quick sort is:

.. code-block:: cpp

   int partition(int values[], int low, int high) {
       int pivot = values[high];
       int boundary = low;
       for (int j = low; j < high; ++j) {
           if (values[j] <= pivot) {
               int temporary = values[boundary];
               values[boundary] = values[j];
               values[j] = temporary;
               ++boundary;
           }
       }
       int temporary = values[boundary];
       values[boundary] = values[high];
       values[high] = temporary;
       return boundary;
   }

   void quick_sort(int values[], int low, int high) {
       if (low >= high) {
           return;
       }
       int pivot_index = partition(values, low, high);
       quick_sort(values, low, pivot_index - 1);
       quick_sort(values, pivot_index + 1, high);
   }

Distribution Sorts
------------------

These algorithms use properties of the keys instead of comparing arbitrary
pairs of values.

.. list-table:: Distribution sorting choices
   :header-rows: 1
   :widths: 22 40 38
   :class: wrapped-table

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
