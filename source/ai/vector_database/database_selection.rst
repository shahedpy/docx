.. _vector-database-selection:

Choose a Vector Search System
=============================

A separate vector database is not always needed. Start with the simplest
search system that meets the retrieval, filtering, and operational needs.

.. _traditional-vs-vector-databases:

Vector search and relational databases
--------------------------------------

.. figure:: assets/traditional-vs-vector-databases.svg
   :alt: Relational databases organize records for structured queries; vector indexes rank candidate records by similarity. Some systems support both.
   :align: center
   :width: 100%
   :class: topic-infographic

   Choose based on the query and data needs; many applications combine structured and vector search.

A relational database is useful for transactions, joins, filters, and exact
queries. Vector search ranks items whose embeddings are close under a chosen
metric. Similarity is a retrieval signal, not proof that a result is relevant.

Common starting points
----------------------

* **Existing relational database:** Add vector search when it fits the current
  data model and operational setup.
* **Search service:** Consider this when text search, filters, and vector
  ranking need to work together.
* **Dedicated vector database:** Consider this when its indexing, filtering,
  scaling, or managed service model fits the workload.
* **Exact search:** For a small collection or modest query rate, scanning all
  vectors may be simpler than maintaining an approximate index.

These are broad categories, not product rankings. Check current documentation
for feature limits, deployment options, consistency, and pricing.

Evaluation checklist
--------------------

Compare candidates with the same representative corpus, queries, filters, and
concurrency. Measure:

* **Retrieval quality:** Recall at *k* against an exact-search baseline, plus
  relevance on queries that matter to users.
* **Latency:** Median and tail latency under expected concurrency.
* **Filtering:** Recall and isolation when metadata filters are selective.
* **Lifecycle:** Ingestion time, update visibility, deletion behavior, and
  recovery after failure.
* **Operations:** Storage, memory, backups, monitoring, upgrades, and staff
  effort.
* **Total cost:** Include embedding and reranking services, network traffic,
  capacity, replicas, support, and operational work.

Use realistic dimensions, update rates, access patterns, and result counts.
A benchmark that is fast but misses required evidence or access boundaries is
not a suitable choice. Recheck live product plans and prices before making a
purchase or deployment decision.

Related topics
--------------

* :doc:`fundamentals` explains vector representations and search methods.
* :doc:`operations` covers index updates and access boundaries.
* :doc:`../production_rag/index` explains retrieval evaluation in a RAG system.
