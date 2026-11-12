Production RAG
==============

.. _production-rag:

.. _ai-rag:

Retrieval-augmented generation (RAG) searches source material and provides
selected passages to a language model with the user's question. It can make
answers easier to update and trace, but retrieval alone does not guarantee a
correct or supported answer.

.. figure:: assets/rag-architecture-pipeline.svg
   :alt: Document sources are parsed and indexed; runtime questions retrieve passages for a model response that can be checked.
   :align: center
   :width: 100%
   :class: topic-infographic

   RAG has an offline indexing path and an online retrieval and generation path.

Choose a guide
--------------

* :doc:`ingestion` covers parsing, chunking, embeddings, and index updates.
* :doc:`retrieval_and_generation` covers search, access filters, context, and answer handling.
* :doc:`faiss_example` demonstrates a small local retrieval example.
* :doc:`operations` covers evaluation, monitoring, and release checks.

An implementation usually combines a retriever, an index or search service,
and a language model. The application owns the surrounding work: source
provenance, authorization, answer validation, and operational monitoring.

Start with :doc:`../vector_database/index` for vector search fundamentals. For
agent-led retrieval workflows, see :doc:`../agentic_rag`. For a structured 30-day
curriculum from API clients to deployed RAG applications, see the
:doc:`AI Engineer Roadmap <../roadmap>`.

.. toctree::
   :maxdepth: 1

   ingestion
   retrieval_and_generation
   faiss_example
   operations
