Advanced Data Structures
========================

These structures serve workloads where an exact set, a single linked list, or a
conventional search tree can be too costly. Start with :doc:`data_structures`
for hash tables, linked lists, and trees, and with :doc:`complexity_analysis`
for expected and worst-case costs.

Structure Selection
-------------------

.. list-table::
   :header-rows: 1
   :class: wrapped-table

   * - Workload
     - Structure
     - Guarantee or cost
   * - Avoid reads for absent keys.
     - :ref:`Bloom filter <dsa-bloom-filter>`
     - Possible false positives. A negative is definitive for the set represented by the filter.
   * - Count distinct IDs across a stream or shards.
     - :ref:`HyperLogLog <dsa-hyperloglog>`
     - Approximate distinct count with mergeable registers.
   * - Estimate a specific key's frequency.
     - :ref:`Count-Min Sketch <dsa-count-min-sketch>`
     - Collisions can inflate estimates for nonnegative updates.
   * - Find keys in order or scan a range.
     - :ref:`Skip list <dsa-skip-list>`
     - Exact ordering with expected logarithmic seek time.
   * - Look up a shared prefix.
     - :ref:`Radix tree <dsa-radix-tree>`
     - Exact prefix matching with compressed paths.
   * - Verify a record against a trusted digest.
     - :ref:`Merkle tree <dsa-merkle-tree>`
     - Logarithmic proof size in a balanced binary tree.
   * - Persist a sustained stream of writes.
     - :ref:`LSM tree <database-lsm-tree>`
     - Batched flushes and background compaction trade write throughput against read, write, and space amplification.

.. _dsa-bloom-filter:

Bloom Filter
------------

A Bloom filter answers a membership query with **definitely absent** or
**possibly present**. It stores a single bit array of :math:`m` bits, initially
zero. On insert, hash the key to :math:`k` positions and set their bits. On
lookup, examine those same positions. One zero rules the key out. If every bit
is set, verify the key in the source of truth when an exact answer matters.
An ordinary Bloom filter has no false negatives for keys inserted into it
as long as their bits remain intact.

.. figure:: assets/bloom-filter-bit-probes.svg
   :alt: One shared array has bits set at positions 1, 4, and 6. A lookup at 1, 4, and 6 returns possibly present. A lookup at 1, 3, and 6 returns definitely absent because bit 3 is zero.
   :align: center
   :width: 100%
   :class: topic-infographic

   Each lookup probes the same shared array. A single zero is enough to skip an exact lookup.

Insertion and lookup use :math:`O(k)` probes, with :math:`O(m)` bits of
storage. Under the usual uniform hashing assumptions, the false-positive rate
after :math:`n` distinct insertions is approximately
:math:`(1 - e^{-kn/m})^k`. For one million keys and a 1% target, plan for
about 9.6 million bits (1.2 MB) and seven probes. As the filter fills beyond its
design capacity, more absent keys pass through.

For an immutable sorted file, build the filter from that file's keys and skip
the file on a negative result. For a mutable backing store, update the filter
as part of the write path and account for lag, failures, and rebuilds before
using negatives to suppress reads. Clearing a shared bit on deletion could hide
another key, so rebuild the ordinary filter or use a structure that supports
deletions. Measure false positives using known-absent keys and monitor the
backing reads the filter saves.

See the `Redis Bloom filter guide <https://redis.io/docs/latest/develop/data-types/probabilistic/bloom-filter/>`_
for a practical sizing reference.

.. _dsa-hyperloglog:

HyperLogLog
-----------

HyperLogLog estimates the number of **distinct** values. It hashes each input
and uses the first :math:`p` bits to select one of :math:`m = 2^p` registers.
The remaining bits give a rank of one plus the number of leading zeros. Each
register keeps the largest rank it has seen. Long zero runs are rare, so the
distribution of register ranks provides evidence about how many different
values were observed. The estimator combines all registers using a
harmonic-mean-based calculation, with corrections that depend on the implementation.

.. figure:: assets/hyperloglog-register-update.svg
   :alt: Hash 10 00101 uses prefix 10 to select register 2. Its suffix starts with two zeros, giving rank 3. Register 2 changes from 1 to 3 while the other registers stay the same.
   :align: center
   :width: 100%
   :class: topic-infographic

   The hash selects one register. The register keeps the maximum of its old rank and the new rank.

A repeated ID produces the same hash and register update, so repetition alone
does not increase the sketch. To count distinct users across shards or days,
merge compatible sketches by taking the maximum in each register, then estimate
the union. Match hash, seed, precision, and sketch format before merging. Adding
the individual estimates double-counts users who appear in several inputs.

The original estimator's relative standard error is about
:math:`1.04 / \sqrt{m}`. Redis reports 0.81% standard error with up to about
12 KB of storage per sketch, plus key overhead. Standard error describes the
estimator's statistical variability. For a rolling window, keep sketches per
time bucket and merge the active buckets. Use exact storage when the application
needs individual IDs, exact billing counts, or arbitrary deletions.

See the `HyperLogLog paper <https://algo.inria.fr/flajolet/Publications/FlFuGaMe07.pdf>`_
and the `Redis PFCOUNT reference <https://redis.io/docs/latest/commands/pfcount/>`_.

.. _dsa-count-min-sketch:

Count-Min Sketch
----------------

A Count-Min Sketch estimates **how often a given key occurred**. It stores
:math:`d` rows of :math:`w` counters. Each row uses a different hash function
to map the key to one column. For every occurrence, increment the selected
counter in each row. To query that key, read those counters and return the
smallest. Every selected counter includes all increments for the key and may
also include increments for other keys that collided in that row.

.. figure:: assets/count-min-sketch-counter-grid.svg
   :alt: Three rows select counters 3, 5, and 4 for the key login. The estimate is the minimum, 3. Each row sums to eight stream events.
   :align: center
   :width: 100%
   :class: topic-infographic

   Taking the minimum limits the effect of collisions in individual rows.

Updates and point queries use :math:`O(d)` counter accesses with
:math:`O(dw)` counters in memory. For nonnegative updates, a standard choice
is :math:`w = \lceil e/\varepsilon \rceil` and
:math:`d = \lceil \ln(1/\delta) \rceil` with independently chosen row hash
functions from a pairwise-independent family. A fixed key's estimate is at least
its true count and, with probability at least :math:`1 - \delta`, exceeds
it by at most :math:`\varepsilon N`, where :math:`N` is total update weight.

For event telemetry, use the sketch to estimate the frequency of a known event
name. For top-k reporting, track candidate keys separately because the grid
cannot enumerate them. Compatible sketches using standard additive updates can
be merged by adding corresponding counters. Choose the width from the absolute
error the workload can tolerate, check counter capacity, and compare estimates
with exact counts on a sample. Rare keys can have a large relative error even
when the additive bound is small.

See Cormode's `Count-Min Sketch reference <https://dimacs.rutgers.edu/~graham/pubs/papers/encalgs-cm.pdf>`_.

.. _dsa-skip-list:

Skip List
---------

A skip list is an ordered linked structure with shortcuts. The base level holds
every key in sorted order. Each higher level contains a randomized subset of the
level below. A search begins at the head of the highest level. Move right while
the next key is less than the target, then drop a level when the next step
would overshoot. At the base level, check the successor for equality or use it
as the lower bound for a range scan.

.. figure:: assets/skip-list-search-path.svg
   :alt: Search for 9 starts at the head on level 2, advances through 1 to 7, drops to level 1 and then to level 0 at 7, and advances to 9. The next keys above level 0 would overshoot.
   :align: center
   :width: 100%
   :class: topic-infographic

   Upper levels skip ranges of keys. At each level, the search drops before passing the target.

An insertion first records the predecessor at each level, then chooses a tower
height by repeated random promotion and splices the node into those levels.
Deletion reconnects the corresponding predecessors. With independent random
promotion and a fixed promotion probability, search, insert, and delete take
expected :math:`O(\log n)` time and can take :math:`O(n)` in the worst case.
Storage is expected :math:`O(n)`. After the initial seek, scanning :math:`r`
results takes :math:`O(r)` at the base level.

Skip lists support exact ordered indexes such as :ref:`Redis sorted sets
<redis-sorted-sets>` in their skip-list encoding. When implementing one, decide
how equal keys are ordered and verify searches before the first key, between
two keys, and beyond the last one.

See William Pugh's `A Skip List Cookbook <https://drum.lib.umd.edu/items/56c44671-3973-46b6-9e52-f71dc95af178/full>`_.

.. _dsa-merkle-tree:

Merkle Tree
-----------

A Merkle tree commits to a collection of records with a root digest. In a
binary tree, leaf digests hash the encoded records and each parent digest
hashes its two ordered child digests. An inclusion proof supplies the sibling
digest at each level and enough position information to reconstruct the same
order when hashing upward.

.. figure:: assets/merkle-tree-inclusion-proof.svg
   :alt: An inclusion proof for B contains sibling H(A) and the digest H(C,D) of the other subtree. The verifier combines H(A) with H(B), then combines that parent with H(C,D) to reconstruct the root.
   :align: center
   :width: 100%
   :class: topic-infographic

   A verifier can reconstruct the root for record B with two sibling digests and compare it with the trusted root.

In a balanced binary tree with :math:`n` leaves, an inclusion proof needs
:math:`O(\log n)` digests and takes :math:`O(\log n)` hash operations to
verify after hashing the record. Replicas with the same layout can compare roots
and descend into unequal subtrees to narrow down differences. Certificate
Transparency uses inclusion proofs to show that a certificate was recorded in a
specific log tree.

Use a cryptographic hash, a canonical record encoding, consistent tree-shape
rules, and separate leaf and internal-node hash domains. Authenticate the root
through a trusted channel, such as a verified signed tree head. A valid proof
authenticates inclusion relative to that root. Verify the implementation with a
known proof, then change the record, tree position, or a sibling digest and
check that verification fails.

See `RFC 9162, Merkle Tree Hashes and Inclusion Proofs <https://www.rfc-editor.org/rfc/rfc9162.html#section-2.1>`_.
