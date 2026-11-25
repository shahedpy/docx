Vector Similarity Search
========================

Similarity search is the operational engine of a vector database (Stage 04).
When a user submits a query, the application encodes the input into a query
vector :math:`Q`, projects it into the high-dimensional embedding space, and
evaluates mathematical distance metrics across the index to return the top-:math:`k`
most relevant records.

Unlike lexical full-text search, which counts token matches and frequencies,
vector similarity search operates on continuous geometric relationships—locating
nearest neighbors based on conceptual intent, semantics, and context.

.. figure:: assets/vector-similarity-search-mechanics.svg
   :alt: Technical diagram illustrating nearest neighbor vector space scatter, single-stage iterative filtering, and mathematical distance formulas.
   :align: center
   :width: 100%
   :class: topic-infographic

   Query vector projection, nearest neighbor candidate identification, and distance metric evaluation.

The query vector lifecycle
--------------------------

1. **Query encoding:**
   The incoming user query (e.g., ``"What are the quarterly churn metrics for enterprise clients?"``)
   passes through the identical embedding model used during index ingestion.
   If the model requires asymmetric task prefixes (e.g., ``"query: "`` for
   queries versus ``"passage: "`` for documents), the application prepends the
   appropriate prefix.
2. **Normalization:**
   The query vector is L2-normalized (:math:`\|Q\|_2 = 1.0`) so that future
   vector dot products evaluate exact cosine similarity without runtime square
   roots.
3. **Index traversal:**
   The database navigates its ANN index (such as an HNSW graph or IVF cluster
   list), collecting candidates within the semantic radius of :math:`Q`.
4. **Metadata filter evaluation:**
   Predicates (e.g., ``tenant_id == 'finance' AND region == 'us-east'``) are
   evaluated to ensure tenant isolation and authorization.
5. **Candidate scoring and ranking:**
   The top-:math:`k` records are sorted by similarity score and returned to the
   application alongside source text and metadata.

Mathematical similarity and distance metrics
--------------------------------------------

The choice of distance metric depends on the embedding model's pretraining
objective and normalization requirements.

.. list-table:: Mathematical Vector Distance Metrics
   :header-rows: 1
   :widths: 20 28 22 30

   * - Metric
     - Formula
     - Range
     - Best Use Case
   * - **Cosine Similarity**
     - :math:`\cos(\theta) = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\|_2 \|\mathbf{v}\|_2}`
     - :math:`[-1.0, +1.0]`
     - Natural language text retrieval, semantic document search, cross-lingual queries.
   * - **Dot Product (IP)**
     - :math:`\mathbf{u} \cdot \mathbf{v} = \sum_{i=1}^d u_i v_i`
     - :math:`(-\infty, +\infty)`
     - Unit-normalized text/image vectors (:math:`\|v\| = 1.0`), recommendation scoring.
   * - **Euclidean (L2)**
     - :math:`d(\mathbf{u}, \mathbf{v}) = \sqrt{\sum_{i=1}^d (u_i - v_i)^2}`
     - :math:`[0, +\infty)` (Lower = Closer)
     - Computer vision, facial recognition, audio features where magnitude represents signal energy.
   * - **Manhattan (L1)**
     - :math:`d(\mathbf{u}, \mathbf{v}) = \sum_{i=1}^d |u_i - v_i|`
     - :math:`[0, +\infty)` (Lower = Closer)
     - High-dimensional sparse feature spaces and grid-constrained coordinates.

.. tip::
   **The Hardware Acceleration Rule:** Always unit-normalize embeddings at
   ingestion time. When :math:`\|\mathbf{u}\| = 1.0` and :math:`\|\mathbf{v}\| = 1.0`,
   the Dot Product mathematically equals the Cosine Similarity:

   .. math::

      \mathbf{u} \cdot \mathbf{v} = \cos(\theta)

   Hardware CPUs (via AVX-512 and ARM Neon) and GPUs compute dot products using
   fused multiply-accumulate (FMA) instructions, executing up to **10× faster**
   than calculating runtime vector norms and square roots.

Choosing Between Cosine, Dot Product, and Euclidean Distance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Understanding when these three metrics diverge prevents subtle retrieval ranking bugs:

* **Cosine Similarity** measures only the **angle** between two vectors and ignores
  vector magnitude. Two documents discussing the same subject—one 50 words long and
  one 400 words long—retain high angular similarity even if raw unnormalized vector
  norms differ.
* **Dot Product (Inner Product)** multiplies directional alignment by both vector
  magnitudes (:math:`\|\mathbf{u}\|\|\mathbf{v}\|\cos\theta`). On **unnormalized**
  vectors, high-norm documents dominate rankings regardless of precision; use dot
  product on unnormalized vectors only when magnitude intentionally encodes signal
  strength (such as popularity or interaction weight in recommender towers).
* **Euclidean Distance (L2)** measures straight-line spatial separation, reacting to
  both angle and length differences. On **unit-normalized** vectors
  (:math:`\|\mathbf{u}\|_2 = \|\mathbf{v}\|_2 = 1`), squared L2 satisfies
  :math:`\|\mathbf{u} - \mathbf{v}\|_2^2 = 2 - 2(\mathbf{u} \cdot \mathbf{v}) = 2 - 2\cos(\theta)`,
  so Cosine, Dot Product, and Euclidean L2 produce the exact same nearest-neighbor
  ordering. Match the database's configured metric to the objective the embedding
  model was trained with.

Exact vs. approximate search
----------------------------

* **Exact k-NN (Flat Scan):**
  Compares the query vector against every single record in the collection.
  Guarantees 100% recall but scales linearly with :math:`\mathcal{O}(N)`.
  Recommended for small datasets (< 100k items) or as a baseline to evaluate
  retrieval recall.
* **Approximate Nearest Neighbors (ANN):**
  Uses index structures like HNSW or IVF to search sub-linear spaces
  (:math:`\mathcal{O}(\log N)`). Returns high-confidence candidates in 1–5 ms,
  trading a marginal fraction of recall for extreme throughput.

.. _vector-similarity-and-retrieval:

.. figure:: assets/vector-similarity-retrieval.svg
   :alt: Hand-set 2D vectors illustrate dot-product scores and top-one ranking; the coordinates do not encode real semantic relationships.
   :align: center
   :width: 100%
   :class: topic-infographic

   Toy 2D geometric visualization of dot-product scores and nearest neighbor ranking.

.. _hand-calculated-vector-walkthrough:

Metadata filtering strategies
-----------------------------

In production enterprise applications, vector similarity is rarely executed in
isolation. Queries frequently include business constraints such as:

.. code-block:: sql

   WHERE tenant_id = 'acme_corp' AND department = 'finance' AND created_year >= 2024

Vector engines employ three filtering strategies, with dramatically different
performance characteristics:

1. **Pre-Filtering:**
   The database first filters metadata using a scalar index (e.g., B-tree or
   bitmap), producing a list of matching document IDs. It then searches for
   nearest neighbors among that subset.

   - *Drawback:* If the metadata filter is highly selective (e.g., only 50
     matching documents out of 10 million), the ANN graph structure cannot be
     used effectively, forcing a slow brute-force scan across the remaining
     subset.

2. **Post-Filtering:**
   The database executes standard ANN search across the entire index to find the
   top-:math:`k` candidates, then discards vectors that fail the metadata
   predicates.

   - *Critical flaw:* If the top 50 nearest semantic neighbors happen to belong
     to other tenants or older dates, post-filtering discards all of them—returning
     an empty result set even when relevant matching records exist.

3. **Single-Stage Iterative Filtered HNSW (Native Filtering):**
   Modern vector databases (e.g., Qdrant, pgvector, Milvus) evaluate metadata
   filters *during* graph exploration. When stepping between nodes in the HNSW
   graph, the engine checks whether the candidate passes the filter predicate.
   If not, it routes *through* that node to explore its neighbors without adding
   it to the final result pool.

   - *Advantage:* Guarantees that exactly :math:`k` valid candidates are returned
     without getting trapped in disconnected subgraphs or losing recall.

Hybrid search: dense vectors and sparse keywords
------------------------------------------------

While dense vector embeddings excel at understanding semantic concepts,
synonyms, and intent, they occasionally struggle with exact alphanumeric codes,
product serial numbers (e.g., ``"ERR-502-AX9"``), or unique personal names.

**Hybrid search** combines dense semantic embeddings with sparse lexical search
(such as BM25 or SPLADE) in a unified query pipeline:

.. math::

   \text{Score}_{final} = \alpha \cdot \text{Score}_{dense} + (1 - \alpha) \cdot \text{Score}_{sparse}

Alternatively, **Reciprocal Rank Fusion (RRF)** merges candidate lists based
purely on their relative rank positions, eliminating the need to calibrate score
scales across disparate retrieval algorithms:

.. math::

   \text{RRF}(d) = \sum_{m \in \{\text{dense}, \text{sparse}\}} \frac{1}{60 + \text{rank}_m(d)}

Practical example: executing similarity search with filters
-----------------------------------------------------------

The following snippet demonstrates executing a vector similarity query with
strict metadata filtering using ``qdrant-client``:

.. code-block:: python

   import numpy as np
   from qdrant_client import QdrantClient
   from qdrant_client.http import models

   client = QdrantClient(":memory:")
   collection_name = "enterprise_docs"

   # Initialize collection
   client.create_collection(
       collection_name=collection_name,
       vectors_config=models.VectorParams(size=4, distance=models.Distance.COSINE)
   )

   # Insert sample documents with metadata
   client.upsert(
       collection_name=collection_name,
       points=[
           models.PointStruct(
               id=1,
               vector=[0.1, 0.9, 0.2, 0.0],
               payload={"tenant": "finance", "year": 2024, "title": "Q3 Revenue Report"}
           ),
           models.PointStruct(
               id=2,
               vector=[0.15, 0.88, 0.22, 0.05],
               payload={"tenant": "engineering", "year": 2024, "title": "Database Migration Plan"}
           ),
           models.PointStruct(
               id=3,
               vector=[0.08, 0.92, 0.18, 0.02],
               payload={"tenant": "finance", "year": 2023, "title": "Q3 2023 Retrospective"}
           ),
       ]
   )

   # Query vector representing "financial earnings"
   query_vector = [0.12, 0.91, 0.19, 0.01]

   # Execute single-stage filtered similarity search
   results = client.search(
       collection_name=collection_name,
       query_vector=query_vector,
       query_filter=models.Filter(
           must=[
               models.FieldCondition(key="tenant", match=models.MatchValue(value="finance")),
               models.FieldCondition(key="year", range=models.Range(gte=2024))
           ]
       ),
       limit=2,
       with_payload=True
   )

   for hit in results:
       print(f"ID: {hit.id} | Score: {hit.score:.4f} | Title: {hit.payload['title']}")
       # Correctly returns Point 1, filtering out Point 2 (wrong tenant) and Point 3 (wrong year)

Related topics
--------------

* :doc:`fundamentals`: Overview of the 5-stage vector retrieval architecture.
* :doc:`embedding_pipeline`: Creating and normalizing high-dimensional embeddings.
* :doc:`indexing_algorithms`: How HNSW and IVF algorithms organize candidate spaces.
* :doc:`applications`: Real-world RAG, recommendation, and anomaly detection use cases.
* :doc:`operations`: Ingestion throughput, index updates, and tenant isolation.
