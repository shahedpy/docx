.. _dsa-core-algorithmic-topics:

===================================================
Core Algorithmic Topics and Problem-Solving Catalog
===================================================

.. figure:: assets/core-algorithmic-topics-taxonomy.svg
   :alt: Four core algorithmic families organizing essential data structure and algorithm challenges across nine computational domains: Contiguous Sequences, Pointer-Linked Buffers, Hierarchical Networks, and State-Space Optimization.
   :align: center
   :width: 100%
   :class: topic-infographic

   Taxonomy of nine computational domains organized by memory layout, traversal invariants, and state-space complexity.

Overview
--------

Algorithmic problem solving transforms computational requirements into deterministic,
resource-bounded execution paths. While data structures organize data inside physical
RAM (as detailed in :doc:`data_structures`), algorithms govern the sequence of comparisons,
pointer updates, memory mutations, and state transitions applied to those structures.

This guide provides a structured reference taxonomy spanning **nine essential computational
domains**. Each domain is broken down into progressive difficulty tiers—Foundational,
Intermediate, and Advanced—paired with structural invariants, algorithmic patterns,
asymptotic complexities, and concrete production systems engineering analogues.

.. contents:: Topic Index
   :local:
   :depth: 2

---

.. _dsa-topic-arrays:

1. Arrays and Contiguous Sequence Mechanics
-------------------------------------------

Arrays organize elements contiguously in physical RAM, giving CPU hardware prefetchers
predictable memory strides and granting :math:`O(1)` random access by direct pointer arithmetic
(:math:`\text{Address} = \text{Base} + i \times \text{Size}`).

Core Challenges and Invariants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Foundational Operations & Boundary Scans (Easy)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
1. **Largest Element Search**: Single-pass linear scan tracking the running maximum (:math:`O(n)` time, :math:`O(1)` space).
2. **Second Largest Element**: Single-pass scan tracking two scalar registers without sorting.
3. **Array Inversion / Reversal**: Converging two-pointer swap until left index meets right index.
4. **Sorted Sequence Verification**: Monotonic non-decreasing check across adjacent indices :math:`\text{arr}[i] \le \text{arr}[i+1]`.
5. **Deduplication in Sorted Arrays**: Two-pointer compaction; slow pointer marks the write head, fast pointer explores new unique values.
6. **Zero Compaction**: Partitioning non-zero elements forward while maintaining relative order (two-pointer write head).
7. **Missing Number in Interval [1, n]**: Arithmetic sum formula :math:`\frac{n(n+1)}{2} - \sum \text{arr}` or XOR accumulation to avoid integer overflow.
8. **Intersection of Sorted Arrays**: Two-pointer parallel march advancing the smaller pointer on mismatch.
9. **Union of Sorted Arrays**: Two-pointer merge with deduplication, taking :math:`O(n + m)` time.
10. **Duplicate Detection in [1, n] Array**: Floyd's Tortoise and Hare cycle finding treating values as array indices.

Contiguous Window & Partition Mechanics (Medium)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
11. **Kadane's Algorithm (Maximum Subarray Sum)**: Dynamic local accumulator :math:`\text{current} = \max(\text{num}, \text{current} + \text{num})`.
12. **Subarray with Target Sum**: Prefix sum hash map tracking :math:`\text{sum} - \text{target}` or sliding window for non-negative values.
13. **Dutch National Flag (Three-Way Partitioning)**: Three pointers (low, mid, high) separating 0s, 1s, and 2s in a single pass.
14. **In-Place Sorted Array Merging**: Gap method (Shell sort concept) or backwards insertion to achieve :math:`O(1)` auxiliary space.
15. **Next Lexicographical Permutation**: Pivot identification from right, successor swap, and suffix reversal.
16. **Inversion Counting**: Modified merge sort counting cross-inversions during the conquer phase in :math:`O(n \log n)`.
17. **Best Time to Buy and Sell Stock**: Single-pass minimum valley tracking paired with maximum profit delta calculation.
18. **Boyer-Moore Majority Vote Algorithm**: Register cancellation tracking candidate and count in :math:`O(n)` time and :math:`O(1)` space.
19. **Alternating Positive-Negative Rearrangement**: Two-pointer out-of-place pivot rotation or index interleaving.
20. **Trapping Rainwater**: Two-pointer inward sweep tracking ``left_max`` and ``right_max`` boundaries.
21. **Cyclic Array Rotation by k Places**: Three-step array reversal: reverse prefix, reverse suffix, reverse entire array.
22. **Maximum Product Subarray**: Tracking both running minimum and maximum products to handle sign inversions on negative values.
23. **Two-Sum Pair Discovery**: Hash table lookup in :math:`O(n)` or sorted two-pointer sweep in :math:`O(n \log n)`.
24. **Three-Sum Triplet Zero Sum**: Sorting combined with fixed outer loop and converging inner two-pointer search.
25. **Longest Consecutive Subsequence**: Hash set membership checking for streak starters (:math:`\text{val} - 1 \notin \text{Set}`).

Advanced Reductions & Order Statistics (Hard)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
26. **Median of Two Sorted Arrays**: Binary search across partition cuts in :math:`O(\log(\min(m, n)))`.
27. **Maximum Sum Circular Subarray**: Kadane's on standard array contrasted with total sum minus minimum subarray sum.
28. **Subarray with Target XOR**: Prefix XOR map tracking previous cumulative bit states.
29. **Missing and Repeating Elements**: Mathematical equations (:math:`\sum x - y` and :math:`\sum x^2 - y^2`) or bucket bit partitioning via rightmost set bit.
30. **Largest Subarray with Zero Sum**: Prefix sum hash map recording first occurrence index of every cumulative sum.
31. **Subarray Count with Target Sum**: Prefix sum frequency map accumulating matching prefixes in one pass.
32. **Four-Sum Target Quadruplets**: Nested dual loops with two-pointer inner scan and duplicated value skipping.
33. **Sliding Window Maximum**: Monotonic decreasing deque maintaining indices within the active window in :math:`O(n)`.
34. **Smallest Window Containing Elements**: Two-pointer sliding window expanding right to satisfy character frequency, shrinking left to minimize width.
35. **Maximum Gap in Unsorted Sequence**: Pigeonhole / bucket sorting in :math:`O(n)` linear time.
36. **Contiguous Subarray with Equal 0s and 1s**: Transforming 0 to -1 and finding the longest subarray summing to zero.
37. **Product of Array Except Self**: Prefix products multiplied by suffix products without utilizing division in :math:`O(n)`.
38. **Maximum Sum Increasing Subsequence**: Dynamic programming state :math:`\text{dp}[i] = \max(\text{dp}[j]) + \text{arr}[i]`.
39. **k-th Order Statistic (Quickselect)**: Randomized Lomuto/Hoare partition achieving :math:`O(n)` average time.
40. **Minimum Swaps to Sort**: Graph cycle decomposition of index permutation mappings.
41. **Pair Difference Search**: Two-pointer directional march on sorted array or hash set lookup.
42. **Equal Sum Partitioning**: Subset sum reduction using boolean 0/1 knapsack dynamic programming.
43. **Longest Mountain in Array**: Peak identification expanding downhill in both directions.
44. **Maximum Sum Path Across Two Sorted Arrays**: Two-pointer march accumulating sums between common intersection nodes.
45. **Smallest Subarray Containing Most Frequent Element**: Frequency map combined with first and last index tracking.
46. **Equilibrium Index (Left Sum == Right Sum)**: Total sum prefix difference in single scan.
47. **Majority Element II (Appearances > n/3)**: Extended Boyer-Moore algorithm with two candidate registers.
48. **Largest Subarray Sum with at most k Swaps**: Sliding window combined with greedy priority replacement.
49. **Maximum Absolute Difference (|A[i]-A[j]| + |i-j|)**: Algebraic expansion into four extreme index projections.
50. **Zero-Sum Subarray Enumeration**: Cumulative prefix frequency map combinations :math:`\sum \frac{c(c-1)}{2}`.

Production Systems Analogue
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Contiguous array algorithms power column-oriented database scan engines (Apache Arrow,
ClickHouse), time-series metrics buffers (Prometheus chunk segments), and network packet ring
buffers (DPDK, Linux ``AF_XDP``). Hardware spatial locality ensures lines read from L1/L2 caches
sustain throughput exceeding 50 GB/s.

---

.. _dsa-topic-strings:

2. Strings and Pattern-Matching Automata
----------------------------------------

Strings are contiguous character arrays terminated by a null byte or managed with an explicit
length header. Algorithmic challenges revolve around character encoding, sliding window frequency
distributions, and deterministic finite automata (DFA).

Core Challenges and Invariants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Foundational Transformations & Substring Verification (Easy)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
51. **In-Place String Reversal**: Converging two-pointer swap over character bytes.
52. **Anagram Verification**: Character frequency histogram array of size 26 or 256.
53. **Palindrome Verification**: Two-pointer symmetric inward scan skipping non-alphanumeric characters.
54. **First Non-Repeating Character**: Two-pass frequency array mapping characters to counts.
55. **Substring Search (strstr)**: Brute-force window comparison or optimized sliding window.
56. **Title Case Transformation**: Word-boundary state tracking capitalizing post-whitespace characters.
57. **Character Frequency Counting**: Direct-mapped array index hashing.
58. **Whitespace Stripping**: Two-pointer in-place write-head compaction.
59. **Unique Character Verification**: Bitmask integer tracking visited characters for ASCII subsets.
60. **Adjacent Duplicate Elimination**: Explicit stack or in-place pointer collapsing consecutive matching pairs.

Sliding Windows & Pattern Matching (Medium)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
61. **Longest Substring Without Repeating Characters**: Sliding window with hash map recording last seen character index.
62. **Longest Palindromic Substring**: Expanding around 2n-1 centers or Manacher's Algorithm in :math:`O(n)`.
63. **String Rotation Check**: Searching whether :math:`S_2` is a substring of concatenated :math:`S_1 + S_1`.
64. **String Permutations**: Recursive backtracking with character frequency counts or swap permutations.
65. **Knuth-Morris-Pratt (KMP) Algorithm**: Preprocessing Longest Proper Prefix which is also Suffix (LPS array) to avoid backtracking.
66. **Rabin-Karp Rolling Hash**: Polynomial hashing with modulo arithmetic for :math:`O(n)` average substring search.
67. **Longest Repeating Character Replacement**: Sliding window tracking maximum character frequency within window size :math:`k`.
68. **Longest Dictionary Word via Deletion**: Two-pointer subsequence verification across dictionary entries.
69. **Sentence Word Reversal**: Reversing individual words followed by full string inversion.
70. **Minimum Insertions for Palindrome**: Substring length minus Longest Palindromic Subsequence (LPS).
71. **Anagram Grouping**: Hash map keyed by sorted character tuple or 26-element frequency signature.
72. **Valid Parentheses String with Wildcards**: Dual-counter greedy range tracking (min open, max open).
73. **Run-Length String Compression**: In-place write head tracking consecutive character run counts.
74. **Zigzag String Transposition**: Direction-reversing row bucket string accumulation.
75. **Roman Numeral to Integer**: Right-to-left scan subtracting when smaller symbol precedes larger.
76. **Integer to Roman Conversion**: Greedy subtraction using sorted value-symbol lookup pairs.
77. **Isomorphic String Mapping**: Dual hash maps verifying bidirectional 1:1 character projections.
78. **Distinct Substrings Count**: Suffix automaton or trie prefix tree node summation.
79. **Longest Repeating Subsequence**: Longest Common Subsequence of string with itself where indices :math:`i \ne j`.
80. **Minimum Window Substring**: Sliding window contracting left boundary while match condition remains satisfied.

Advanced Substring Automata & Suffix Structures (Hard)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
81. **Shortest Palindrome Prefix Extension**: KMP table on concatenated string :math:`S + \# + \text{reverse}(S)`.
82. **Aho-Corasick Multi-Pattern Search**: Trie augmented with failure and dictionary link transitions for :math:`O(n + m + z)` search.
83. **Smallest Window Covering All Query Characters**: Multi-set frequency matching with dynamic boundary contraction.
84. **Palindromic Substring Count**: Expanding around center or Manacher's radius vector summation.
85. **All-Anagram Substring Search**: Fixed-size sliding window with sliding character frequency delta.
86. **Longest Repeating Non-Overlapping Substring**: Dynamic programming table or suffix array with LCP (Longest Common Prefix).
87. **IP Address String Restoration**: Recursive backtracking with 3-dot placement and octet validity bounds [0, 255].
88. **Wildcard Pattern Matching**: 2D dynamic programming grid with ``*`` matching empty or sequence, or greedy pointer backtracking.
89. **Minimum Swaps for Anagram Equivalence**: Cyclic decomposition of character position permutations.
90. **Suffix Array & Suffix Tree Construction**: Prefix doubling (Manber-Myers) in :math:`O(n \log^2 n)` or Ukkonen's linear time construction.

Production Systems Analogue
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Pattern-matching algorithms form the backbone of network intrusion detection systems (Snort,
Suricata using Aho-Corasick), text search indexing (ripgrep using Horspool/Boyer-Moore variants),
URL routing engines in web frameworks, and bioinformatic genomic sequence alignment (BLAST).

---

.. _dsa-topic-linked-lists:

3. Linked Lists and Pointer-Relinking Architecture
--------------------------------------------------

Linked lists disperse nodes across heap memory connected via explicit memory addresses
(pointers). They excel at :math:`O(1)` splicing, insertion, and deletion once a reference is held,
sacrificing hardware cache locality and random access.

Core Challenges and Invariants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sequential Traversal & In-Place Relinking (Easy)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
91. **Singly Linked List Reversal**: Iterative three-pointer march (``prev``, ``curr``, ``next``) reversing pointer arrows.
92. **Middle Node Discovery**: Floyd's Two-Pointer technique; slow pointer advances 1 step, fast advances 2 steps.
93. **Cycle Detection (Floyd's Algorithm)**: Verifying pointer identity ``slow == fast``.
94. **Cycle Entry Node Identification**: Resetting slow pointer to head after collision and marching both 1 step at a time.
95. **Cycle Removal**: Breaking the link from the cycle tail node pointing back to the cycle entry.
96. **Node Deletion Given Direct Pointer**: Overwriting current node data with next node data and bypassing next node.
97. **n-th Node from End**: Two pointers offset by :math:`n` steps; when leader reaches null, follower is at target.
98. **Sorted List Merging**: Dummy pre-head node with pointer advancing along smaller head.
99. **Palindrome Linked List Verification**: Finding middle, reversing second half in-place, and comparing prefixes.
100. **Duplicate Removal from Sorted List**: Advancing next pointer whenever ``curr.val == curr.next.val``.

Multi-Node Rearrangements & Composite Operations (Medium)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
101. **Duplicate Removal from Unsorted List**: Hash set tracking seen values or :math:`O(n^2)` pointer scan.
102. **Reverse Linked List in k-Groups**: Staging sub-chains of length :math:`k` and splicing boundary pointers.
103. **Cycle Detection and Node Detachment**: Invariant preservation across cyclic node lists.
104. **Clone List with Random Pointers**: Three-pass interweaving: duplicate nodes in-place, copy random links, unweave.
105. **Add Two Numbers as Linked Lists**: Carry accumulation across reversed digit nodes.
106. **List Intersection Point**: Length difference alignment or dual pointers switching heads upon reaching null.
107. **Multilevel Linked List Flattening**: Depth-first recursion or queue traversal splicing child sub-lists into next pointers.
108. **Merge k Sorted Lists**: Min-heap priority queue tracking heads of size :math:`k` in :math:`O(N \log k)`.
109. **Linked List Rotation**: Closing list into circular ring, finding new tail at :math:`\text{len} - (k \pmod{\text{len}})`, and severing link.
110. **Linked List Merge Sort**: Dividing list using fast/slow pointers and recursively merging halves.
111. **Pairwise Node Swap**: Re-linking pairs using pointer swaps with dummy head anchoring.
112. **Y-Shaped List Convergence**: Absolute length difference offset scan.
113. **Even and Odd Node Segregation**: Two pointer heads collecting even and odd nodes, then linking even tail to odd head.
114. **List Reordering (L0 -> Ln -> L1 -> Ln-1)**: Find middle, reverse second half, and interleave nodes.
115. **Alternate k-Node Reversal**: Reversing :math:`k` nodes, skipping :math:`k` nodes, recursively.
116. **Middle Node Deletion**: Fast and slow pointers with trailing previous pointer.
117. **Value-Based List Partitioning**: Three separate dummy sub-lists (< val, == val, > val) chained sequentially.
118. **Add One to Linked List**: Reversing list, adding carry, and reversing back (or recursive carry propagation).
119. **Multiply Two Linked Lists**: Big-integer multiplication algorithm accumulating partial digit products.
120. **Binary to Integer Conversion**: Left-shift accumulator :math:`\text{acc} = (\text{acc} \ll 1) | \text{curr.val}`.

Advanced Topological & Structural Linked Systems (Hard)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
121. **Strict k-Group Reversal with Tail Preservation**: Checking if at least :math:`k` nodes remain before executing reversal.
122. **Convert Sorted Linked List to Balanced BST**: Finding middle node via fast/slow pointers as tree root recursively.
123. **Arbitrary Pointer Deep Copy with Cycles**: Hash map mapping original node addresses to cloned node addresses.
124. **Alternate Position List Merge**: Splicing nodes from list B into alternating gaps of list A.
125. **Quick Sort on Singly Linked List**: Partitioning nodes around pivot by unlinking and relinking into smaller/larger chains.
126. **In-Place Linked List Transposition**: Complex coordinate re-linking without auxiliary allocations.
127. **Subtract Linked List Integers**: Borrow propagation across linked numerical digits.
128. **Flatten BST to Sorted Doubly Linked List**: Inorder traversal relinking left (prev) and right (next) pointers.
129. **Insertion Sort on Doubly Linked List**: Backward scan on predecessor pointers for misplaced nodes.
130. **Skip List Architecture**: Probabilistic multi-level forward pointers delivering :math:`O(\log n)` search and insertion.

Production Systems Analogue
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Pointer-linked structures power operating system kernel memory allocators (free-list tracking
in ``dlmalloc`` and slab allocators), database transaction undo logs, lock-free queue implementations
(Michael & Scott queues), and least-recently-used (LRU) memory cache tracking.

---

.. _dsa-topic-stacks-queues:

4. Stacks, Queues, and Monotonic Buffers
----------------------------------------

Stacks (LIFO) and Queues (FIFO) restrict access to specific collection boundaries. Augmenting
these structures with monotonic ordering invariants transforms linear brute-force scans into
amortized :math:`O(1)` operational reductions.

Core Challenges and Invariants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Fundamental LIFO / FIFO Buffers (Easy)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
131. **Stack Implementation via Static Array**: Top index pointer with bounds overflow/underflow checks.
132. **Queue Implementation via Static Array**: Front and rear indices with modulo arithmetic ring buffer.
133. **Stack Implementation via Singly Linked List**: Push and pop operations at head pointer in :math:`O(1)`.
134. **Queue Implementation via Linked List**: Head and tail pointers enabling :math:`O(1)` enqueue at tail, dequeue at head.
135. **Two Stacks in a Single Array**: Stack 1 growing from index 0 upward, Stack 2 growing from index :math:`n-1` downward.
136. **Min Stack with O(1) Minimum Query**: Auxiliary stack or paired tuples storing running minimum along with elements.
137. **Balanced Delimiters Verification**: Pushing opening brackets, popping on matching closing bracket, verifying empty stack.
138. **LRU Cache Implementation**: Hash map coupled with doubly linked list for :math:`O(1)` access and eviction.
139. **Stack Reversal via Pure Recursion**: Popping top element, reversing remaining stack, inserting popped item at bottom.
140. **Stack Sorting via Recursion**: Recursive insert function placing elements into sorted position within stack.

Monotonic Sequences & Infix Parsing (Medium)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
141. **Next Greater Element**: Monotonic decreasing stack holding elements whose next greater value has not yet been encountered.
142. **Next Smaller Element**: Monotonic increasing stack popping elements when a smaller value appears.
143. **Largest Rectangle in Histogram**: Monotonic increasing stack tracking bar indices; popping calculates area using width bounds.
144. **Sliding Window Maximum**: Monotonic decreasing deque storing indices; elements smaller than incoming are pruned from rear.
145. **Queue Implementation Using Two Stacks**: Stack 1 buffers enqueue; Stack 2 buffers dequeue, reversing order on demand.
146. **Stack Implementation Using Two Queues**: Transferring :math:`n-1` elements to secondary queue during push or pop.
147. **Postfix Expression Evaluation**: Pushing operands, popping two operands on operator, evaluating and pushing result.
148. **Infix to Postfix (Shunting-Yard Algorithm)**: Operator precedence stack routing tokens to output string.
149. **Circular Queue Design**: Modulo pointer arithmetic: :math:`\text{rear} = (\text{rear} + 1) \pmod{\text{capacity}}`.
150. **Circular Deque Design**: Dual-ended circular buffer with front decrement and rear increment wrap-around.
151. **Celebrity Identification Problem**: Elimination stack; comparing two candidates eliminates one non-celebrity per step.
152. **Monotonic Stack Implementation**: Generalized container preserving strict order on push operations.
153. **Monotonic Queue Implementation**: Double-ended queue maintaining minimum or maximum element over sliding ranges.
154. **Minimum Bracket Reversals for Validity**: Cancelling valid pairs using stack, then calculating :math:`\lceil \frac{m}{2} \rceil + \lceil \frac{n}{2} \rceil`.
155. **Nested Pattern String Decoding**: Number stack paired with string buffer stack for expressions like ``3[a2[c]]``.
156. **Max Stack with O(1) Maximum Query**: Dual stack storing running maximums.
157. **Priority Queue Implementation**: Binary heap array supporting :math:`O(\log n)` push and pop.
158. **Maximal Rectangle of 1s in Binary Matrix**: Converting each matrix row into histogram heights and running histogram algorithm.
159. **LFU Cache (Least Frequently Used)**: Key-value map paired with frequency map of doubly linked lists and min-frequency counter.
160. **Custom O(1) Push/Pop/Min Stack**: Arithmetic encoding value trick: storing :math:`2 \times \text{val} - \text{min}` when new minimum occurs.

Advanced Constrained Window & Frequency Aggregation (Hard)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
161. **Trapping Rainwater via Stack**: Monotonic decreasing stack calculating trapped water bounded between current bar and stack predecessor.
162. **Maximum of Minimums for Every Window Size**: Next smaller and previous smaller element arrays used to compute span lengths.
163. **Celebrity Problem via O(1) Two Pointers**: Converging pointers checking elimination conditions without stack space.
164. **Remove k Digits for Smallest Number**: Monotonic increasing stack removing predecessors when incoming digit is smaller.
165. **Asteroid Collision Simulation**: Stack evaluating right-moving asteroids colliding with left-moving asteroids.
166. **Online Stock Span**: Monotonic stack storing price-span pairs to accumulate continuous smaller days in :math:`O(1)` amortized.
167. **Sliding Window Hit Counter**: Deque recording request timestamps and evicting timestamps older than window threshold.
168. **Shortest Subarray with Sum at Least k**: Monotonic increasing deque over prefix sums in :math:`O(n)`.
169. **Deque with Strict O(1) Operations**: Fixed-capacity ring buffer with atomic head/tail pointers.
170. **Maximum Frequency Stack (FreqStack)**: Hash map mapping frequency to element stack, along with max-frequency tracker.

Production Systems Analogue
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Stacks and queues govern programming language execution engines (call stack frames, AST
expression parsing), asynchronous event loops (Node.js libuv queues, Go runtime schedulers),
web server connection backlogs (TCP SYN listen queues), and cache management systems (Redis LRU/LFU
eviction policies).

---

.. _dsa-topic-trees:

5. Trees, Hierarchies, and Binary Search Trees
----------------------------------------------

Trees are hierarchical, acyclic connected graphs where every non-root node has exactly one
parent. Binary Search Trees (BST) maintain the spatial ordering invariant:
:math:`\text{Left Subtree} < \text{Root} < \text{Right Subtree}`.

Core Challenges and Invariants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Tree Traversals & Depth Invariants (Easy)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
171. **Tree Traversals (Inorder, Preorder, Postorder)**: Recursive depth-first visit orders (L-Root-R, Root-L-R, L-R-Root).
172. **Level-Order Traversal (Breadth-First Search)**: Queue-based FIFO traversal processing nodes level by level.
173. **Binary Tree Height / Maximum Depth**: Recursive calculation: :math:`1 + \max(\text{depth}(\text{left}), \text{depth}(\text{right}))`.
174. **Binary Tree Diameter**: Global maximum tracking sum of left and right subtree depths.
175. **Identical Trees Verification**: Structural and value equality verification: :math:`p.\text{val} == q.\text{val}` and recursive children match.
176. **Balanced Binary Tree Verification**: Verifying that left and right subtree heights differ by at most 1 at every node.
177. **Lowest Common Ancestor (LCA) in Binary Tree**: Post-order recursion returning node when targets are split across subtrees.
178. **Maximum Depth of N-ary Tree**: Depth-first recursion over list of child pointers.
179. **Binary Tree to Flattened Linked List**: Preorder traversal rewiring right pointers with left child nullification.
180. **Leaf Node Count**: Recursive summation of nodes whose left and right pointers are both null.

Multi-Perspective Views & BST Invariants (Medium)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
181. **Root-to-Leaf Path Collection**: Backtracking accumulator collecting nodes until leaf is reached.
182. **Left View of Binary Tree**: BFS recording first node at each level, or DFS tracking visited depth.
183. **Right View of Binary Tree**: BFS recording last node at each level, or reverse preorder DFS.
184. **Zigzag / Spiral Level-Order Traversal**: Deque or alternating direction level list reversal.
185. **Tree Reconstruction from Preorder & Inorder**: Root from preorder; dividing inorder array into left and right subtrees.
186. **Tree Reconstruction from Postorder & Inorder**: Root from postorder tail; dividing inorder array recursively.
187. **Sum of Nodes at k-th Level**: Level-order BFS terminating summation at queue depth :math:`k`.
188. **Maximum Path Sum in Binary Tree**: Kadane's on tree: post-order recursion returning :math:`\text{node.val} + \max(0, \text{left}, \text{right})`.
189. **BST to Balanced BST Conversion**: Inorder traversal extraction to sorted array followed by recursive midpoint root construction.
190. **k-th Smallest Element in BST**: Inorder traversal counter terminating when rank reaches :math:`k`.
191. **Subtree Verification**: Tree serialization comparison or recursive tree match on matching root values.
192. **Vertical Order Traversal**: Horizontal coordinate indexing (:math:`x, y`) sorted by column then depth.
193. **Bottom View of Binary Tree**: Horizontal coordinate map overwriting values level by level.
194. **Top View of Binary Tree**: Horizontal coordinate map recording only the first encountered node per coordinate.
195. **Serialize and Deserialize Binary Tree**: Preorder traversal with null marker strings, reconstructed using string iterator.
196. **Symmetric Mirror Verification**: Dual recursion verifying :math:`\text{left.left} == \text{right.right}` and :math:`\text{left.right} == \text{right.left}`.
197. **Tree Construction from Level-Order**: Queue tracking parent nodes as array values supply left and right children.
198. **Diameter of BST**: Tree depth reduction across sorted node keys.
199. **Node Ancestor Printing**: DFS path backtracking returning boolean success flag.
200. **Boundary Traversal of Binary Tree**: Left boundary, leaf nodes, and reversed right boundary collection.
201. **Diagonal Traversal of Binary Tree**: Sloped coordinate queue moving rightward while buffering left children.
202. **Binary Tree to Doubly Linked List Conversion**: Inorder recursion re-linking predecessor and successor pointers in-place.
203. **Maximum Width of Binary Tree**: Level BFS with index tagging :math:`2i` and :math:`2i+1`, calculating :math:`\text{end} - \text{start} + 1`.
204. **Shortest Path Between Two Nodes in BST**: Finding LCA, then calculating depth delta from LCA to each node.

Advanced Width Bounds & Structural Subtrees (Hard)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
205. **Maximum Width via Unsigned Index Tagging**: Preventing integer overflow on deep skewed trees using relative index offsets.
206. **Maximum Product of Split Binary Tree**: Total tree sum calculation followed by post-order product maximization: :math:`\text{sub} \times (\text{total} - \text{sub})`.
207. **Next Right Pointer Population**: Level traversal or using established parent next pointers to link children in :math:`O(1)` space.
208. **Complete Tree Node Count in < O(n)**: Comparing leftmost and rightmost subtree heights to skip half-tree traversals in :math:`O(\log^2 n)`.
209. **BST Validity Verification (Validate BST)**: Recursive range bounding :math:`(\text{low} < \text{node.val} < \text{high})` or inorder monotonic check.
210. **Largest BST Subtree in Binary Tree**: Post-order traversal returning quadruplet tuple: ``(is_bst, size, min_val, max_val)``.

Production Systems Analogue
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Hierarchical trees power filesystem directory structures (B-trees in ext4, APFS), relational
database indexes (B+ trees in PostgreSQL, MySQL InnoDB), Document Object Model (DOM) rendering
engines, lexical abstract syntax trees (ASTs in compilers), and IP routing prefix lookup (radix tries).

---

.. _dsa-topic-graphs:

6. Graph Algorithms, Connectivity, and Network Flows
----------------------------------------------------

Graphs model relational topologies composed of vertices :math:`V` and edges :math:`E`. Algorithms
resolve reachability, shortest paths, acyclic dependencies, and network cut bottlenecks.

Core Challenges and Invariants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Representation & Traversal Foundations (Easy)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
211. **Graph Representation (Adjacency Matrix vs. List)**: Space-time trade-off: :math:`O(V^2)` matrix vs :math:`O(V + E)` sparse adjacency list.
212. **Breadth-First Search (BFS)**: FIFO queue exploring concentric distance rings in unweighted graphs.
213. **Depth-First Search (DFS)**: LIFO stack or recursive path exploration discovering graph connected components.
214. **Cycle Detection in Undirected Graph**: BFS/DFS tracking visited nodes and verifying parent pointer identity.
215. **Cycle Detection in Directed Graph**: Three-color DFS state tracking: Unvisited (White), Processing/In-Stack (Gray), Visited (Black).
216. **Connected Components Count**: BFS/DFS loop over unvisited vertices in undirected graph.
217. **Mother Vertex Discovery**: DFS completion order tracking; last finished vertex verified as candidate mother vertex.
218. **Unweighted Shortest Path**: BFS tracking predecessor pointers; first path reaching destination is optimal.
219. **Topological Sorting via DFS**: Post-order DFS pushing vertices onto stack upon completion.
220. **Topological Sorting via Kahn's Algorithm (BFS)**: In-degree array; pushing zero in-degree vertices into queue and reducing neighbors.

Connectivity, Cut Vertices, & Directed Cycles (Medium)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
221. **Dijkstra's Shortest Path Algorithm**: Min-heap priority queue relaxing edge weights in non-negative weighted graphs (:math:`O((V + E) \log V)`).
222. **Bellman-Ford Algorithm**: Dynamic programming relaxing all edges :math:`V-1` times; detects negative weight cycles in :math:`O(V \cdot E)`.
223. **Floyd-Warshall All-Pairs Shortest Path**: Matrix DP: :math:`\text{dist}[i][j] = \min(\text{dist}[i][j], \text{dist}[i][k] + \text{dist}[k][j])` in :math:`O(V^3)`.
224. **Prim's Minimum Spanning Tree**: Priority queue greedily expanding cut boundary edges from initial vertex.
225. **Kruskal's Minimum Spanning Tree**: Sorting edges by weight and unioning disjoint sets (Union-Find with path compression).
226. **Bipartite Graph Verification**: Two-color BFS/DFS verifying that no two adjacent vertices share identical color.
227. **Bridge Identification (Tarjan's Algorithm)**: Discovery time and low-link values; edge :math:`(u, v)` is bridge if :math:`\text{low}[v] > \text{disc}[u]`.
228. **Articulation Point Discovery**: Vertex :math:`u` is articulation point if :math:`\text{low}[v] \ge \text{disc}[u]` (and root has :math:`\ge 2` children).
229. **Strongly Connected Components (Kosaraju's)**: Dual-pass DFS: order by finish time on graph, traverse reversed graph.
230. **Strongly Connected Components (Tarjan's)**: Single-pass DFS tracking discovery times, low-links, and active recursion stack.
231. **Course Schedule Prerequisite Resolution**: Topological sorting cycle check on prerequisite dependency DAG.
232. **Word Ladder Transformation**: Bidirectional BFS exploring shortest dictionary distance transitions.
233. **Deep Graph Cloning**: Hash map mapping original vertex addresses to cloned vertices during BFS/DFS.
234. **Number of Islands in 2D Matrix**: Grid DFS/BFS sinking connected '1's into '0's (or Disjoint Set Union).
235. **Knight's Shortest Path on Chessboard**: BFS over 8 coordinate offset moves bounded within grid dimensions.
236. **Shortest Path in Weighted DAG**: Topological sort followed by single-pass linear edge relaxation in :math:`O(V + E)`.
237. **Path Existence Query**: Disjoint Set Union (Union-Find) or reachability BFS.
238. **Longest Path in a DAG**: Topological sort followed by negative weight relaxation or dynamic programming.
239. **Count Paths Between Two Vertices**: DFS with memoization on DAG or recursive path summation.
240. **Eulerian Path and Circuit Verification**: Verifying connected components and counting vertices with odd degrees.

Advanced Network Flows & Combinatorial Topologies (Hard)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
241. **Minimum Edge Reversals for Path**: 0-1 BFS over directed edges (weight 0 for forward, weight 1 for reversed).
242. **Critical Network Connections**: Tarjan's bridge finding identifying single points of network failure.
243. **Minimum Cost to Connect All Points**: Manhattan distance complete graph solved via Prim's algorithm in :math:`O(V^2)`.
244. **Minimum Height Trees**: Topological BFS leaf-trimming (peeling outer degree-1 vertices until 1 or 2 centers remain).
245. **Shortest Cycle in Undirected Graph**: BFS from every vertex searching for cross-edge collisions in :math:`O(V(V + E))`.
246. **Travelling Salesman Problem (TSP)**: Bitmask dynamic programming state :math:`\text{dp}[\text{mask}][u]` in :math:`O(V^2 2^V)`.
247. **Minimum Steps to Reach Target in Constrained Grid**: Multi-source BFS or A* heuristic search.
248. **Maximum Network Flow (Ford-Fulkerson / Edmonds-Karp)**: Augmenting paths along residual graph using BFS in :math:`O(V \cdot E^2)`.
249. **Hopcroft-Karp Bipartite Matching**: Alternating augmenting paths in :math:`O(E \sqrt{V})`.
250. **Directed Graph Bridges & Cut Invariants**: Low-link tracking adapted for directed reachability networks.

Production Systems Analogue
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Graph algorithms drive internet packet routing (BGP, OSPF using Dijkstra), package dependency
resolution (npm, apt, Cargo using Kahn's topological sort), garbage collection root-reachability
tracers (Java G1 GC, V8 heap snapshots), and fraud detection networks (strongly connected components).

---

.. _dsa-topic-dynamic-programming:

7. Dynamic Programming and State Space Transitions
---------------------------------------------------

Dynamic Programming resolves optimization problems exhibiting **optimal substructure**
(an optimal solution contains optimal solutions to subproblems) and **overlapping subproblems**
(recursive calls repeatedly evaluate identical parameters).

Core Challenges and Invariants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Linear State Transitions & Memoization (Easy)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
251. **Fibonacci State Recurrence**: :math:`F(n) = F(n-1) + F(n-2)` with two scalar state registers in :math:`O(n)` time, :math:`O(1)` space.
252. **Climbing Stairs**: Path summation equivalent to Fibonacci recurrence.
253. **House Robber**: Non-adjacent optimization: :math:`\text{dp}[i] = \max(\text{dp}[i-1], \text{dp}[i-2] + \text{val}[i])`.
254. **Minimum Cost Climbing Stairs**: Step choice: :math:`\text{cost}[i] + \min(\text{dp}[i-1], \text{dp}[i-2])`.
255. **Maximum Sum Increasing Subsequence**: Accumulating sum state across ordered predecessors.
256. **Count Ways to Reach n-th Stair with Variable Steps**: Window accumulator of previous step choices.
257. **Longest Common Subsequence (LCS)**: 2D table tracking matching characters :math:`1 + \text{dp}[i-1][j-1]` vs :math:`\max(\text{dp}[i-1][j], \text{dp}[i][j-1])`.
258. **Longest Palindromic Subsequence**: LCS of string :math:`S` and its reverse :math:`\text{rev}(S)`.
259. **0/1 Knapsack Problem**: Capacity table: choosing between excluding item or including item: :math:`\text{dp}[w] = \max(\text{dp}[w], \text{dp}[w - \text{wt}] + \text{val})`.
260. **Target Sum**: Transformation into subset sum problem: :math:`P = \frac{\text{target} + \sum \text{arr}}{2}`.

2D Subproblems, String Alignments, & Partitioning (Medium)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
261. **Coin Change (Minimum Coins)**: Unbounded knapsack: :math:`\text{dp}[a] = \min(\text{dp}[a], 1 + \text{dp}[a - c])`.
262. **Coin Change (Total Ways)**: Unbounded combination counter: outer loop over coins, inner loop over amounts.
263. **Rod Cutting Problem**: Maximizing revenue by partitioning rod lengths into integer sub-lengths.
264. **Word Break Problem**: Boolean array marking valid prefix segmentations against dictionary set.
265. **Longest Increasing Subsequence (LIS)**: Patience sorting with binary search (``std::lower_bound``) in :math:`O(n \log n)`.
266. **Maximum Sum Rectangle in 2D Matrix**: Fixing column pairs, reducing row sums to 1D array, and executing Kadane's algorithm.
267. **Palindrome Partitioning**: Precomputing palindrome boolean table, followed by minimum cut DP.
268. **Edit Distance (Levenshtein Distance)**: 2D matrix evaluating Insert, Delete, and Replace operations.
269. **Wildcard Pattern Matching**: 2D DP handling ``?`` (single character) and ``*`` (empty or multiple characters).
270. **Distinct Subsequences Count**: Counting subsequences of string :math:`S` matching target :math:`T`.
271. **Longest Alternating Subsequence**: Tracking alternating peak and valley states.
272. **Number of Ways to Make Change**: Combinatorial coin change tabulation.
273. **Matrix Chain Multiplication**: Interval DP: :math:`\text{dp}[i][j] = \min_{k}(\text{dp}[i][k] + \text{dp}[k+1][j] + d_{i-1}d_k d_j)`.
274. **Shortest Common Supersequence**: Reconstructing string from LCS matrix coordinates.
275. **Subset Sum Decision Problem**: Boolean 1D rolling array marking achievable subset sums.
276. **Minimum Cost to Cut a Stick**: Interval DP over sorted cut coordinates bounded between stick endpoints.
277. **Burst Balloons Problem**: Reverse interval DP: selecting the *last* balloon to burst within range :math:`(i, j)`.
278. **Painting the Fence Problem**: Combinatorial states: same color as previous vs different color.
279. **Boolean Parenthesization Problem**: Counting true/false evaluations across logical AND, OR, XOR operator trees.
280. **Maximum Profit in Job Scheduling**: Sorting by end time; binary search on non-overlapping predecessor plus dynamic programming.

High-Dimensional Optimization & Grid Geometries (Hard)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
281. **Egg Dropping Problem**: Minimax search: :math:`\min_{k} \max(\text{dp}[e-1][k-1], \text{dp}[e][f-k])` optimized via binary search to :math:`O(e \log f)`.
282. **Optimal Binary Search Tree (OBST)**: Interval DP minimizing expected search cost given key access frequencies.
283. **Maximum Number of A's with Four Keys**: DP tracking typing vs Select-All, Copy, Paste cycles.
284. **Count Ways to Assign Unique Tasks**: Bitmask DP tracking assigned tasks across worker bit states.
285. **Maximum Sum of Non-Adjacent Numbers in Grid**: 2D DP evaluating row transitions under non-adjacency constraints.
286. **Slot-Filling Minimum Time Optimization**: Multi-resource scheduling optimization.
287. **Lexicographically Smallest Path**: Grid DP tracking path directions with deterministic tie-breaking.
288. **Count Square Submatrices with All 1s**: :math:`\text{dp}[i][j] = 1 + \min(\text{top}, \text{left}, \text{diag})`.
289. **Longest Increasing Path in Matrix**: DFS with memoization over 4-directional DAG transitions.
290. **Largest Area of Square Submatrix with All 1s**: Square side length DP maximizing area :math:`\text{side}^2`.

Production Systems Analogue
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Dynamic programming underpins text difference algorithms (``diff``, git conflict resolution
via LCS/Myers algorithm), financial portfolio arbitrage modeling, network routing QoS policy
planning, speech-to-text sequence alignment (Hidden Markov Models, Viterbi algorithm), and relational
database query cost optimizers (System R join order planning).

---

.. _dsa-topic-greedy:

8. Greedy Algorithms and Optimal Substructure Invariants
--------------------------------------------------------

Greedy algorithms construct solutions through a sequence of choices, selecting the locally
optimal candidate at each decision point without backtracking. Correctness requires proving the
**Greedy-Choice Property** (a global optimum can be reached via local choices) and **Optimal
Substructure**.

Core Challenges and Invariants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Local Choice & Ordering Heuristics (Easy)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
291. **Activity Selection Problem**: Sorting intervals by finish time, greedily picking the earliest finishing compatible task.
292. **Fractional Knapsack Problem**: Sorting items by value-to-weight ratio :math:`\frac{v}{w}`, greedily taking full or partial items.
293. **Job Sequencing with Deadlines**: Sorting by profit descending; scheduling jobs into the latest available open slot before deadline.
294. **Huffman Encoding**: Priority queue merging the two lowest-frequency trees to produce optimal prefix codes.
295. **Minimum Coins for Change (Canonical Systems)**: Greedy selection for canonical currency denominations.
296. **Assign Cookies Problem**: Sorting child greed and cookie sizes; greedily satisfying the least greedy child first.
297. **Lemonade Change Verification**: Greedily dispatching \$10 bills before \$5 bills when making change for \$20.
298. **Gas Station Circular Tour**: Tracking cumulative fuel deficit; reset start station when tank drops below zero.
299. **Maximum Units on a Truck**: Sorting boxes by units per box descending, greedily filling truck capacity.
300. **Jump Game Reachability**: Tracking furthest reachable index; if current index exceeds maximum reach, target is unreachable.

Greedy Invariants & Resource Scheduling (Medium)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
301. **Minimum Railway Platforms Needed**: Sorting arrivals and departures independently; two-pointer scan tracking concurrent trains.
302. **Maximize Array Sum After k Negations**: Priority queue repeatedly negating smallest element (or single pass handling negative values).
303. **Water Connection Problem**: Finding connected components of pipes, tracking minimum diameter along each pipeline.
304. **Transaction Network Cash Flow Minimization**: Computing net balances across entities; greedily matching maximum debtor with maximum creditor.
305. **Minimum Sum of Two Numbers from Digits**: Sorting digits and distributing alternating digits into two numbers.
306. **Minimum Swaps for Array Sorting**: Permutation cycle decomposition: :math:`\sum (\text{cycle\_length} - 1)`.
307. **Rearrange Characters with No Adjacent Duplicates**: Max-heap tracking character frequencies; staging previous character to prevent back-to-back placement.
308. **Maximize Array Sum via Adjacent Multiplications**: Sorting elements and pairing large positives together and large negatives together.
309. **Maximum Sum of k Consecutive Elements**: Sliding window adding incoming element and subtracting outgoing element.
310. **Largest Lexicographical Subsequence**: Greedy stack maintaining decreasing character order while remaining characters suffice.

Advanced Structural Optimization & Matroids (Hard)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
311. **Minimum Spanning Tree Variations**: Directed MST (Edmonds' / Chu-Liu-Edmonds algorithm) or Bottleneck Spanning Trees.
312. **Minimum Cost to Make String Palindrome**: Two-pointer greedy character matching with swap budget.
313. **Minimum Deletions for String Equality**: LCS deduction or frequency table greedy reductions.
314. **Optimal Merge Pattern**: Min-heap repeatedly combining the two smallest files to minimize cumulative merge cost.
315. **Shortest Common Superstring**: Greedy pairwise string overlap maximization heuristic.
316. **Meeting Rooms Allocation (Room Count)**: Min-heap storing active meeting end times; reuse room when earliest meeting finishes.
317. **Smallest Number by Removing k Digits**: Monotonic increasing stack popping larger predecessors while deletion budget :math:`k > 0`.
318. **Array Penalty Minimization**: Coordinate sorting and greedy median placement.
319. **Maximum Length Chain of Pairs**: Sorting pairs by second element (equivalent to interval scheduling).
320. **Largest Lexicographical Permutation with Swaps**: Disjoint Set Union finding connected component indices and sorting values within components.

Production Systems Analogue
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Greedy algorithms govern operating system CPU process schedulers (Earliest Deadline First,
Shortest Job Next), file compression codecs (Huffman coding in DEFLATE/gzip), cloud infrastructure
virtual machine bin-packing (Kubernetes scheduler resource placement), and network bandwidth
allocation.

---

.. _dsa-topic-recursion-backtracking:

9. Recursion, Backtracking, and Combinatorial Pruning
-----------------------------------------------------

Backtracking is a systematic state-space search that builds candidate solutions incrementally and
abandons (**prunes**) a candidate branch as soon as it determines the branch cannot lead to a valid
solution.

Core Challenges and Invariants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

State-Space Tree Exploration (Easy)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
321. **Power Set (All Subsets)**: Binary decision tree: at each index, recursively branch on excluding vs including the element.
322. **String Permutations**: Recursive swap tracking: swapping candidate character into pivot position, recursing, and swapping back.
323. **Combination Sum**: Recursion accumulating running sum; branching on current candidate or advancing index when limit exceeded.
324. **Unique Subsets Generation**: Sorting input array and skipping adjacent duplicates (:math:`\text{arr}[i] == \text{arr}[i-1]`) at current recursion depth.
325. **Tower of Hanoi**: Recursive tripartite reduction: move :math:`n-1` disks to spare peg, move disk :math:`n` to target, move :math:`n-1` to target.

Combinatorial Search & Constraint Satisfaction (Medium & Hard)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
326. **N-Queens Placement Problem**: Backtracking with bitmasks or boolean sets tracking occupied columns, diagonal 1 (:math:`r + c`), and diagonal 2 (:math:`r - c`).
327. **Sudoku Solver**: Recursive 9x9 grid search with bitmasks for row, column, and 3x3 block validation.
328. **Word Search in 2D Grid**: DFS exploring 4-directional paths, temporarily mutating visited characters into ``#`` and restoring upon return.
329. **Palindrome Partitioning**: Exploring substring slices; only recursing into remaining suffix when prefix is a verified palindrome.
330. **Rat in a Maze Pathfinding**: DFS path exploration bounded by obstacle matrices, recording direction paths (D, L, R, U).
331. **M-Coloring Problem on Graphs**: Vertex assignment testing whether color conflicts with adjacent neighbors.
332. **Hamiltonian Cycle Discovery**: Backtracking path search visiting every graph vertex exactly once and returning to origin.
333. **Knight's Tour Problem**: Exhaustive board traversal optimized using Warnsdorff's heuristic (visit vertex with smallest degree first).
334. **Subset Sum Backtracking**: Pruning branches whose cumulative sum exceeds target value.
335. **Letter Combinations of a Phone Number**: Decision tree mapping numeric keypad digits to character sets.
336. **Generate Valid Parentheses Combinations**: Bounding conditions: add ``(`` if ``open < n``; add ``)`` if ``close < open``.
337. **Combination Sum with Bounded Repetitions**: Index tracking combined with frequency deduction.
338. **Permutations with Duplicates**: Boolean array tracking visited indices; skip duplicate values if identical predecessor was not visited.
339. **Partition String into Minimum Palindromic Substrings**: DFS exploration paired with memoization.
340. **Word Break Path Reconstruction**: Backtracking collecting dictionary word sequences using memoized reachability flags.
341. **Expression Add Operators**: Recursive evaluation tracking current value and previous multiplied operand for operator precedence.
342. **Remove Invalid Parentheses**: BFS or DFS identifying minimum removals to restore balanced parenthesis validity.
343. **Word Ladder Transformation Paths**: BFS building parent graph followed by DFS backtracking to enumerate all shortest paths.
344. **Maximum Score Words Formed by Letters**: Decision tree tracking remaining letter inventory counts.
345. **Matchsticks to Square**: Partitioning array into 4 equal sum subsets using DFS with descending sort optimization.
346. **Beautiful Arrangement**: Backtracking counting permutations where :math:`i \pmod{\text{val}} == 0` or :math:`\text{val} \pmod i == 0`.
347. **Tug of War (Equal Partitioning)**: Backtracking finding two subsets of equal size with minimum sum difference.
348. **Cryptarithmetic Puzzle Solver**: Mapping unique alphabetic characters to digits [0-9] under arithmetic carry constraints.
349. **Shortest Safe Route with Sensors**: Matrix DFS avoiding sensor-adjacent hazard cells.
350. **Combinatorial Branch Bounding (Knapsack / TSP)**: Priority queue branch and bound using linear relaxations as upper/lower bounding functions.

Production Systems Analogue
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Backtracking and constraint satisfaction algorithms power automated hardware circuit layout
routers, formal theorem provers (SAT/SMT solvers like Z3), compiler instruction schedulers,
database query execution plan generators, and game engine decision trees (Minimax with Alpha-Beta
pruning in chess engines).

---

Algorithmic Selection Matrix
----------------------------

Choosing the appropriate paradigm depends on problem constraints, state overlap, and ordering
invariants:

.. list-table:: Cross-Domain Algorithmic Profile
   :header-rows: 1
   :widths: 20 22 20 20 18

   * - Domain
     - Primary Invariant
     - Access / Traversal
     - Typical Complexity
     - Hardware Profile
   * - **Arrays**
     - Contiguous index arithmetic
     - Direct pointer lookup
     - :math:`O(1)` index, :math:`O(n)` scan
     - Exceptional L1/L2 cache prefetching
   * - **Strings**
     - Linear byte sequence & DFA
     - Sliding window, rolling hash
     - :math:`O(n)` KMP/Rabin-Karp
     - High cache locality, immutability costs
   * - **Linked Lists**
     - Dispersed pointer links
     - Sequential traversal
     - :math:`O(1)` splice, :math:`O(n)` search
     - Poor cache locality (pointer chasing)
   * - **Stacks & Queues**
     - Restricted boundary (LIFO/FIFO)
     - Top / Front / Rear only
     - :math:`O(1)` push / pop
     - Contiguous ring buffer or linked nodes
   * - **Trees**
     - Hierarchical acyclic branching
     - DFS / BFS traversals
     - :math:`O(\log n)` balanced, :math:`O(n)` scan
     - Branch prediction dependent, recursive
   * - **Graphs**
     - Relational edge network
     - BFS / DFS / Priority relaxation
     - :math:`O(V + E)` traversal
     - Sparse pointer lists or dense matrices
   * - **Dynamic Programming**
     - Optimal substructure & memoization
     - Table lookup across subproblems
     - :math:`O(n)`, :math:`O(n^2)`, :math:`O(nW)`
     - High cache efficiency for 1D/2D arrays
   * - **Greedy**
     - Locally optimal choice property
     - Sorted scan, priority queue
     - :math:`O(n \log n)` sort, :math:`O(n)` scan
     - Extremely lightweight, zero backtracking
   * - **Backtracking**
     - State-space tree pruning
     - Depth-first search with rollback
     - :math:`O(k^n)` worst, pruned in practice
     - Call stack frame overhead

---

Systematic Verification and Edge-Case Checklist
------------------------------------------------

When implementing or reviewing solutions for any algorithmic challenge, systematically
validate against these critical boundaries:

1. **Empty and Minimal Inputs**:
   - Arrays/Strings: :math:`n = 0`, :math:`n = 1`, and :math:`n = 2`.
   - Linked Lists: ``head == nullptr`` and single-node self-terminating chains.
   - Trees: Empty tree (null root), single-node root, and completely skewed line trees (linked list degenerate case).
   - Graphs: Disconnected vertices, self-loops, multi-edges, and empty edge sets.

2. **Boundary Values and Numerical Overflow**:
   - Check arithmetic sums: :math:`\text{left} + \text{right}` can exceed 32-bit signed integer (:math:`2^{31} - 1`). Use :math:`\text{left} + \frac{\text{right} - \text{left}}{2}`.
   - Product calculations: Intermediate multiplications in Maximum Product Subarray can overflow 64-bit registers.
   - Negative numbers: Modulo arithmetic on negative integers in C/C++/Java retains negative signs; use :math:`(a \pmod m + m) \pmod m`.

3. **In-Place Mutation Safety**:
   - When modifying arrays during traversal (e.g., compaction, deduplication), ensure the read pointer never lags behind or overwrites uninspected elements.
   - When reversing or relinking pointers in linked lists, cache the ``next`` pointer before altering the ``current.next`` reference.

4. **Termination Invariants and Loop Convergence**:
   - Binary search: Ensure ``low <= high`` or ``low < high`` strictly contracts the interval (:math:`\text{high} - \text{low}` decreases every iteration) to prevent infinite loops.
   - Fast and slow pointers: Confirm ``fast != nullptr`` and ``fast->next != nullptr`` before dereferencing ``fast->next->next``.
   - Backtracking: Verify base cases execute an explicit ``return`` after collecting answers, and ensure state undo operations mirror state application identically.

---

Related Topics
--------------

- :doc:`data_structures`: Detailed memory layouts, physical models, and operational invariants for 15 foundational data structures.
- :doc:`hidden_data_structures_in_everyday_software`: How tries, B-trees, heaps, and circular buffers power databases, compilers, and production kernels.
- :doc:`problem_solving_patterns`: Reusable algorithmic design patterns (two pointers, sliding window, cyclic sort, interval merging).
- :doc:`recursion`: Call stack frame mechanics, base case formulation, accumulator variables, and tail recursion.
- :doc:`searching`: Detailed analysis of linear search, binary search variations, and heuristic search.
- :doc:`sorting`: Comparison-based sorts, distribution sorts, and stability-space trade-offs.
- :doc:`graph_algorithms`: Core graph traversals, Dijkstra, Bellman-Ford, and Minimum Spanning Trees.
