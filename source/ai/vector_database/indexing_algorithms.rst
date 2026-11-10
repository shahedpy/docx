.. _vector-indexing-algorithms:

Vector Indexing Algorithms
==========================

In a vector database containing millions or billions of items, calculating the
distance between a query vector and every stored vector (brute-force exact
:math:`k`-NN search) requires :math:`\mathcal{O}(N \cdot d)` floating-point
operations. This linear scan quickly becomes prohibitive for latency-sensitive
applications.

To achieve sub-millisecond query latencies across massive datasets, vector
databases construct specialized **Approximate Nearest Neighbor (ANN)** indexes.
ANN indexes trade a negligible fraction of retrieval recall (typically
retaining 95% to 99%+ of exact results) in exchange for sub-linear
:math:`\mathcal{O}(\log N)` search times and dramatic memory savings.

.. figure:: assets/vector-indexing-hnsw-ivf.svg
   :alt: Detailed technical comparison of HNSW multi-layer graph skip-lists versus IVF-PQ centroid partitioning and sub-vector codebook compression.
   :align: center
   :width: 100%
   :class: topic-infographic

   Architectural comparison: HNSW multi-layer graph navigation versus IVF-PQ Voronoi clustering and Product Quantization compression.

Vector storage engine architecture (Stage 03)
---------------------------------------------

A production vector database is more than an in-memory graph; it is a full
database engine that guarantees durability, transactional updates, and hybrid
query filtering:

* **Write-Ahead Logging (WAL):**
  Incoming vector insertions, updates, and deletions append immediately to an
  on-disk WAL. This ensures crash recovery and ACID durability before index
  compaction occurs.
* **Immutable Segment Files:**
  Similar to LSM-tree storage engines (e.g., RocksDB), vectors and metadata are
  written into immutable segment batches. Background vacuum workers merge and
  compact segments while pruning tombstoned records.
* **Dual Indexing Cores:**
  The engine maintains two coordinated indexing pipelines:

  1. *Vector Index:* High-dimensional graph (HNSW) or inverted lists (IVF).
  2. *Scalar Metadata Index:* B-tree or inverted text index (e.g., Tantivy) for
     filtering by tenant, timestamp, tags, or access control lists (ACLs).

HNSW: Hierarchical Navigable Small World
----------------------------------------

HNSW is the industry standard graph-based ANN algorithm, powering engines like
Qdrant, pgvector, Milvus, and Pinecone.

Concept and multi-layer design
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

HNSW adapts the concept of probabilistic skip-lists into multi-dimensional
graphs:

1. **Layer Hierarchy:**
   The index consists of multiple hierarchical graph layers (:math:`\text{Layer } L, \dots, \text{Layer } 0`).
   Each inserted vector is assigned a maximum layer based on an exponential
   decay probability:

   .. math::

      \text{level} = \lfloor -\ln(\text{uniform}(0, 1)) \cdot m_L \rfloor

   where :math:`m_L = 1 / \ln(M)`. Consequently, the highest layer contains
   very few nodes connected by long-range "express highway" edges, while the
   base layer (:math:`\text{Layer } 0`) contains all :math:`N` vectors
   connected by dense local edges.

2. **Greedy Skip-List Navigation:**

   - Search begins at an entry point :math:`E_0` on the top layer.
   - The query vector :math:`Q` evaluates distance to neighbors greedily,
     hopping to the closest node until a local minimum is reached.
   - The search drops down to the corresponding node on the layer below and
     repeats the greedy walk.
   - At :math:`\text{Layer } 0`, the search explores a broader candidate pool
     of size :math:`efSearch` to collect the true top-:math:`k` nearest
     neighbors.

Key tuning hyperparameters
~~~~~~~~~~~~~~~~~~~~~~~~~~

* :math:`M` **(Max links per node):**
  The maximum number of bidirectional edges each node maintains (typically
  16 to 64). Higher :math:`M` increases recall and routing stability on
  clustered data, but proportionally increases RAM consumption and index build
  time.
* :math:`efConstruction` **(Build beam width):**
  The size of the dynamic candidate list evaluated when connecting new nodes
  during index construction (typically 64 to 256). Higher values create
  better-connected graphs at the expense of slower ingestion throughput.
* :math:`efSearch` **(Query beam width):**
  The number of candidates explored during runtime search. Unlike :math:`M` and
  :math:`efConstruction`, :math:`efSearch` is tuned per query. Setting
  :math:`efSearch = 64` yields 99%+ recall for typical workloads; setting it
  higher trades milliseconds of latency for edge-case accuracy.

Trade-offs of HNSW
~~~~~~~~~~~~~~~~~~

* **Strengths:** Ultra-low query latency (1–5 ms), industry-leading recall
  (98–99.9%), supports incremental real-time insertions without rebuilding.
* **Limitations:** High memory footprint. HNSW keeps all bidirectional graph
  edges in RAM alongside full FP32 vectors, consuming approximately 1.5× to
  2× the memory of raw vector data.

IVF-PQ: Inverted File with Product Quantization
-----------------------------------------------

When datasets scale to hundreds of millions or billions of vectors, storing raw
FP32 vectors in RAM becomes cost-prohibitive. IVF-PQ combines space
partitioning with lossy vector compression to fit billion-scale collections on
cost-effective hardware.

1. Inverted File Indexing (IVF)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

IVF uses :math:`k`-means clustering to partition the high-dimensional space
into :math:`nlist` Voronoi cells, each defined by a central vector (centroid
:math:`C_i`):

* **Ingestion:** Each vector is assigned to its closest centroid :math:`C_i` and
  appended to that centroid's inverted posting list.
* **Querying:** When a query vector :math:`Q` arrives, the engine compares
  :math:`Q` against all :math:`nlist` centroids, selecting the top :math:`nprobe`
  closest centroids. It only scans vectors stored in those :math:`nprobe`
  inverted lists, pruning 95% to 99% of the dataset from distance evaluation.
* **Hyperparameters:**

  - :math:`nlist`: Number of centroids (e.g., :math:`4096` to :math:`65536`).
  - :math:`nprobe`: Number of clusters scanned per query (e.g., :math:`16` to
    :math:`64`). Higher :math:`nprobe` increases recall toward exact search at
    the expense of linear search time across the probed cells.

2. Product Quantization (PQ) Compression
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Product Quantization compresses high-dimensional vectors by decomposing the
space into orthogonal sub-spaces:

1. **Sub-vector decomposition:**
   A :math:`d`-dimensional vector (e.g., :math:`d = 1024`, requiring 4,096 bytes
   in FP32) is sliced into :math:`m` sub-vectors of dimension :math:`d / m`
   (e.g., :math:`m = 8`, 128 dimensions per sub-vector).
2. **Codebook training:**
   For each sub-space, :math:`k`-means trains a codebook of :math:`k^* = 256`
   sub-centroids.
3. **Byte encoding:**
   Each 128-dimensional sub-vector is replaced by the 1-byte index (0–255) of its
   nearest sub-centroid. The entire 1024-dimensional vector is compressed into
   just **8 bytes**—achieving a **99.8% reduction in memory**.
4. **Asymmetric Distance Computation (ADC):**
   During search, the query vector :math:`Q` remains uncompressed. The engine
   precomputes the distance from :math:`Q` to all 256 sub-centroids across each
   sub-space, storing the values in an :math:`m \times 256` lookup table.
   Computing vector similarity is reduced to 8 memory lookups and additions per
   candidate vector, leveraging CPU SIMD registers with exceptional throughput.

DiskANN: Graph-based search on NVMe SSDs
----------------------------------------

For organizations that require HNSW-grade recall and sub-5 ms latency without
paying for hundreds of gigabytes of RAM, **DiskANN** (and related designs like
Qdrant's on-disk HNSW or SPANN) stores the vector graph directly on fast NVMe
SSDs:

* **Compressed vectors in RAM:** Product-quantized or scalar-quantized (SQ8)
  vectors reside in memory to quickly rank candidates during graph routing.
* **Full vectors on NVMe:** The exact high-dimensional vectors and graph edges
  are stored on disk. The engine issues asynchronous direct I/O reads (e.g.,
  via Linux ``io_uring``) to fetch raw vectors only for the final reranking step.
* **Cost benefit:** Reduces server DRAM requirements by 80–90% while serving
  queries with 2–5 ms tail latency.

Indexing algorithm comparison
-----------------------------

.. list-table:: Vector Index Architecture Comparison
   :header-rows: 1
   :widths: 20 18 18 20 24

   * - Index Algorithm
     - Latency (p99)
     - Recall Range
     - Memory Footprint
     - Best Use Case
   * - **Flat (Brute Force)**
     - High (Linear)
     - 100% (Exact)
     - 1.0× (Raw FP32)
     - Small corpora (< 100k vectors) or golden evaluation benchmarks.
   * - **HNSW**
     - Ultra-Low (1–5 ms)
     - 98%–99.9%
     - 1.5×–2.0× of raw
     - Latency-critical RAG and semantic search (100k to 50M vectors).
   * - **IVF-PQ**
     - Low (5–20 ms)
     - 85%–95%
     - 0.02×–0.05× of raw
     - Massive billion-scale datasets with strict budget constraints.
   * - **DiskANN / On-Disk**
     - Low (3–8 ms)
     - 95%–99%
     - 0.1×–0.2× RAM + NVMe
     - Large-scale production collections (10M to 1B+ vectors) on SSDs.

Practical example: configuring HNSW in Python
---------------------------------------------

The following script illustrates creating and configuring an HNSW index with
custom :math:`M` and :math:`efConstruction` parameters using ``qdrant-client``
(embedded in-memory mode):

.. code-block:: python

   from qdrant_client import QdrantClient
   from qdrant_client.http import models

   # Initialize in-memory embedded vector database
   client = QdrantClient(":memory:")

   collection_name = "knowledge_base"

   # Define collection with tuned HNSW parameters
   client.create_collection(
       collection_name=collection_name,
       vectors_config=models.VectorParams(
           size=768,
           distance=models.Distance.COSINE
       ),
       hnsw_config=models.HnswConfigDiff(
           m=32,                  # 32 connections per node (high connectivity)
           ef_construct=128,      # Search depth during index building
           full_scan_threshold=10000, # Use brute-force scan if collection < 10k items
           on_disk=False          # Keep index in RAM for sub-millisecond retrieval
       )
   )

   print(f"Collection '{collection_name}' successfully initialized with HNSW indexing.")

Related topics
--------------

* :doc:`fundamentals`: The 5 stages of the vector database pipeline.
* :doc:`embedding_pipeline`: Generating and normalizing dense feature vectors.
* :doc:`similarity_search`: Distance metrics and iterative metadata filtering.
* :doc:`operations`: Handling real-time writes, segment merges, and index vacuuming.
* :doc:`database_selection`: Deciding between dedicated vector stores and relational extensions.
