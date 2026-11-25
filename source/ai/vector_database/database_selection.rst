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

Representative Vector Engines and Libraries
-------------------------------------------

Production architectures span lightweight embedded libraries, developer-first local
stores, relational extensions, dedicated vector databases, and managed cloud services:

.. list-table:: Representative Vector Search Engines and Architectural Trade-Offs
   :header-rows: 1
   :widths: 15 17 24 22 22

   * - Engine
     - Category
     - Strengths & Features
     - Operational Trade-Offs
     - Best Fit
   * - **FAISS**
     - Embedded C++ / Python Index Library
     - Extreme SIMD/GPU speed; rich index types (Flat, HNSW, IVF-PQ); zero network hop in-process.
     - Not a full database: no built-in persistence lifecycle, distributed sharding, or native metadata filtering.
     - Research prototypes, offline batch matching, and custom single-node search services.
   * - **Chroma**
     - Lightweight Embedded / Client-Server DB
     - Simple Python/JS developer ergonomics; stores embeddings alongside document text and metadata locally.
     - Single-node architecture; less suited to high-throughput multi-tenant distributed scale.
     - Local RAG applications, developer workflows, and small-to-medium internal collections.
   * - **pgvector**
     - PostgreSQL Extension
     - Transactional ACID joins with relational tables; single operational stack, backups, and RBAC.
     - Vertical scaling limits on very large collections (>50M vectors) vs. sharded vector engines.
     - Teams already running PostgreSQL who need ACID consistency between app records and vectors.
   * - **Qdrant**
     - Dedicated Rust Vector Database
     - High-throughput filtered HNSW, payload indexing, scalar/binary quantization, native sparse+dense hybrid search.
     - Separate stateful service to deploy, backup, and monitor (or managed cloud).
     - Low-latency production RAG requiring strict metadata pre-filtering and hybrid vectors.
   * - **Weaviate**
     - Dedicated Modular Vector Database
     - Built-in BM25 + dense hybrid search, multi-tenancy, and optional vectorizer modules.
     - JVM/Go operational memory tuning and schema management overhead.
     - Teams wanting integrated hybrid search and built-in ingestion vectorization modules.
   * - **Milvus**
     - Distributed Cloud-Native Vector DB
     - Separates storage and compute for billion-scale sharded collections, GPU acceleration, DiskANN.
     - Complex multi-component distributed deployment (etcd, MinIO, Kafka/Pulsar) unless using managed service.
     - Massive enterprise corpora (100M–1B+ vectors) requiring horizontal elastic scaling.
   * - **Pinecone**
     - Fully Managed Serverless Vector DB
     - Zero infrastructure provisioning, autoscaling, namespace isolation, integrated sparse/dense indexes.
     - Proprietary SaaS lock-in, network egress/latency to cloud region, ongoing usage cost.
     - Teams prioritizing zero-ops managed scaling over self-hosted control or data residency.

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
