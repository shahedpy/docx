Vector Embedding and Indexing
=============================

An embedding pipeline turns source content into records that can be retrieved
by similarity. The model architecture varies, so treat the model as a component
and evaluate its output on your data.

Indexing workflow
-----------------

1. Extract text or other supported content. Check parser output and retain
   source IDs, locations, versions, and access metadata.
2. Split long sources into passages that keep useful context. There is no
   universal chunk size; compare alternatives on representative queries.
3. Encode each passage with the chosen embedding model. Store the model,
   configuration, dimensions, and preprocessing version with the index.
4. Store vectors with stable IDs and metadata. Keep source text or a reference
   so results can be inspected and refreshed.
5. Encode queries with a compatible model and configuration. Some models use
   different query and document instructions; follow the model's guidance.

Pooling and projection
----------------------

Some embedding pipelines combine token vectors into one passage vector. Mean
pooling is one option; the model may use another learned or configured method.
The diagram shows a small hand-calculated example, not a production embedding
model.

.. _sequence-pooling-and-projection:

.. figure:: assets/vector-pooling-and-projection.svg
   :alt: A toy example averages token vectors, projects the result to fewer dimensions, and stores it with a record ID and metadata.
   :align: center
   :width: 100%
   :class: topic-infographic

   The numbers illustrate pooling and projection; dimensionality reduction can affect retrieval quality.

A projection can reduce vector storage, but it can also change similarity
scores. Use a model designed for shortened embeddings or evaluate a projection
on the target task. Total index memory also includes metadata and index
structures.

Index lifecycle
---------------

If source text changes, refresh the vector when the change affects its meaning.
If the model, configuration, or dimensions change, treat the resulting vectors
as a separate representation. Build and evaluate a compatible index before
switching traffic; do not mix unrelated embedding spaces.

For retries, update visibility, deletion, and access rules, see
:doc:`operations`.
