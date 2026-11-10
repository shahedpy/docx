Vector Similarity Search
========================

A vector index scores query and record vectors using a selected metric, then
returns the top candidates. The score ranks candidates; it does not prove that
a result is relevant.

Metrics
-------

.. list-table:: Common vector metrics
   :header-rows: 1
   :widths: 22 36 42

   * - Metric
     - Measures
     - Notes
   * - Cosine similarity
     - Direction between nonzero vectors
     - Ignores magnitude.
   * - Dot product
     - Direction and magnitude
     - Equals cosine similarity when both vectors are unit-normalized.
   * - Euclidean (L2) distance
     - Straight-line distance
     - Lower distance is closer; score direction differs from similarities.

Check the product's score direction and normalization requirements. Do not
compare scores from different metrics as if they shared a scale.

Exact and approximate search
----------------------------

Exact search compares a query with every stored vector. Approximate nearest
neighbor (ANN) indexes, such as graph-based HNSW or cluster-based IVF, search a
smaller candidate space to trade recall against speed, memory, and build cost.
The right choice depends on the dataset and workload; compare ANN results with
an exact-search baseline.

.. _vector-similarity-and-retrieval:

.. figure:: assets/vector-similarity-retrieval.svg
   :alt: Hand-set 2D vectors illustrate dot-product scores and top-one ranking; the coordinates do not encode real semantic relationships.
   :align: center
   :width: 100%
   :class: topic-infographic

   The figure demonstrates score calculation only. Real relevance depends on the embedding model and evaluation data.

.. _hand-calculated-vector-walkthrough:

The figure uses made-up coordinates to make the dot-product calculation
visible. For unit vectors, dot product equals cosine similarity. A real
embedding model learns its vector space from training data; check its retrieval
quality on representative queries before relying on it.

Metadata and hybrid search
--------------------------

Metadata filters can narrow candidates by fields such as tenant, document type,
or date. Apply access checks in a trusted application or data layer; metadata
filtering alone is not an authorization system. Test tenant isolation and
revoked access.

Keyword search can help with exact identifiers, codes, and names. Hybrid search
combines keyword and vector candidates; measure whether it improves results for
your query mix. See :doc:`operations` and :doc:`../production_rag/index`.
