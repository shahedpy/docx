.. _ai-vector-database:

.. _what-is-a-vector-database:

Vector Database Fundamentals
============================

A vector database stores records containing embeddings and supports search by
vector similarity. A record can also contain an ID, metadata, text, or a link
to its source.

.. _what-are-vectors:

Vector embeddings
-----------------

An embedding is a numeric representation produced by a model. The model and
its configuration determine which inputs are close in its vector space. A
vector has no meaning by itself, and vectors from incompatible models cannot
be compared reliably.

For document retrieval, applications commonly split sources into chunks, embed
each chunk, then store its vector with a stable ID and useful metadata. See
:doc:`embedding_pipeline` for the indexing workflow.

.. _vector-pipeline-mechanics:

How vector retrieval works
--------------------------

1. Prepare source content and store compatible embeddings.
2. Encode the query using a compatible model and configuration.
3. Search the index with a selected metric, optionally applying metadata
   filters.
4. Return ranked IDs or records and fetch their source content.
5. Check relevance and access before using retrieved text in an application or
   RAG prompt.

Search usually returns the top ``k`` candidates. A larger result set can
improve coverage but may add noise; test it on representative queries.

The database handles storage, indexing, and search. The application remains
responsible for parsing, authorization, checking results, and using retrieved
content. See :doc:`similarity_search`, :doc:`operations`, and
:doc:`../production_rag/index`.
