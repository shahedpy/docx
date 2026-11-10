.. _vector-database-operations:

Vector Index Operations
=======================

A vector index stores embeddings with record IDs and, often, metadata or a
reference to the source text. The database's record format and write behavior
vary by product, so test the operations your application needs.

Records and updates
-------------------

Store enough information to identify and refresh each indexed item:

* A stable record or source ID.
* The embedding model and configuration, dimensions, and preprocessing version.
* A source reference, content version, or fingerprint.
* Metadata needed for filtering, such as tenant, type, date, or access scope.

Regenerate vectors when represented content or embedding settings change. Do
not mix incompatible embedding spaces in one search. For model or dimension
changes, build and evaluate a compatible index version before switching
traffic.

Check how the chosen store handles retries, updates, deletes, visibility, and
index maintenance. A successful write does not always mean that a query can
immediately find the new record. Apply retention and deletion rules to stored
text, embeddings, caches, and derived copies.

Filtering and access
--------------------

Metadata filters can narrow search results, but they are not an authorization
system by themselves. Enforce access rules in a trusted application or data
layer before exposing retrieved text to a model. Test tenant boundaries,
permission changes, and document revocation.

For the full RAG security and citation workflow, see
:doc:`../production_rag/retrieval_and_generation`.

Using vector search with structured data
----------------------------------------

For SQL tables, spreadsheets, or warehouses, retrieve schema descriptions and
business rules rather than embedding every row by default. Let the structured
data system perform filtering, joins, and calculations:

* Restrict the query to approved tables, columns, and operations.
* Use parameterized queries and apply the user's access rules.
* Validate generated queries before execution.
* Return source IDs or a query summary so results can be checked.
* Let the database compute exact aggregates instead of asking a model to
  calculate from many raw rows.

Use vector retrieval when it helps find relevant schema, documentation, or
records by meaning. See :doc:`../production_rag/index` for end-to-end RAG
design.

Troubleshooting
---------------

* **Expected records are missing:** Inspect extraction, chunking, model
  compatibility, filters, and index freshness.
* **Irrelevant records rank highly:** Review the query and document embeddings,
  metric, candidate count, and evaluation examples.
* **Updates or deletes appear stale:** Check write visibility, background index
  work, caches, and source-version handling.
* **A user's results include restricted records:** Fix authorization at the
  trusted data boundary and add an isolation regression case.

Related topics
--------------

* :doc:`fundamentals` explains indexes and similarity metrics.
* :doc:`database_selection` covers evaluation and product choice.
* :doc:`../production_rag/operations` covers RAG monitoring and evaluation.
