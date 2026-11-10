Vector Databases
================

A vector database stores high-dimensional embeddings and executes similarity
searches to retrieve records by conceptual meaning rather than exact keyword
matches. Modern AI applications rely on vector databases to bridge unstructured
multimodal data (text, images, audio, video) with deep neural networks, large
language models, and predictive systems.

Start with the core architecture and fundamentals, explore multimodal embedding
and advanced indexing algorithms (HNSW, IVF-PQ), understand similarity metrics,
and implement production AI applications.

.. figure:: assets/vector-database-topic-map.svg
   :alt: Documents and queries are embedded with compatible models; a vector index returns nearby candidates with source metadata.
   :align: center
   :width: 100%
   :class: topic-infographic

   Index source content into high-dimensional space, then encode queries to retrieve nearest semantic neighbors.

.. toctree::
   :maxdepth: 1

   fundamentals
   embedding_pipeline
   indexing_algorithms
   similarity_search
   applications
   operations
   database_selection
