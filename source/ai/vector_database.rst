Vector Database
===============

.. figure:: assets/vector-database-topic-map.svg
   :alt: Document chunks are embedded and stored with source metadata. A separate query embedding
         searches the same vector space. A schematic two-dimensional projection highlights nearby
         chunks, which are returned with their sources.
   :align: center
   :width: 100%
   :class: topic-infographic

   Index documents once; embed each query with a compatible model.

.. _ai-vector-database:

.. _what-is-a-vector-database:

Vector Databases
----------------

A vector database stores and manages vector embeddings.

Instead of searching only by exact keywords, it compares vectors, finds
similar meaning, and returns the closest matches.

.. _what-are-vectors:

Vector Embeddings
-----------------

Vectors are lists of numbers that represent meaning.

In AI, text, images, and other content are converted into vectors so that a
model can understand semantic similarity instead of only matching words.

Examples of data that can be converted into vectors:

- Text
- Images
- Documents
- Video

How It Works
------------

When you search in a vector database:

1. Your query is converted into a vector.
2. The database compares it with stored vectors.
3. It finds the nearest neighbors, which are the most similar vectors.
4. It returns the most relevant results.

This process is often called semantic search.

Why Vector Databases Matter
---------------------------

Vector databases are useful when you want search results based on meaning,
not just exact keywords.

They are commonly used in:

- Retrieval-augmented generation
- Semantic search
- Recommendation systems
- Image and document similarity search

RAG over Structured Data
------------------------

Use a vector database for semantic retrieval from unstructured or lightly
structured content. When the knowledge source is already structured, such as a
spreadsheet, SQL table, analytics warehouse, or operational database, combine
retrieval with schema-aware querying instead of embedding every row blindly.

Practical patterns:

- Retrieve table, column, metric, and business-rule descriptions with vector
  search, then query the structured source through SQL or an API.
- Keep source permissions in front of the query layer so the model cannot
  access rows the user is not allowed to see.
- Validate generated SQL against an allowlist of tables, columns, and read-only
  operations before execution.
- Prefer parameterized queries and structured filters over string-built query
  fragments.
- Return row identifiers, query summaries, or citations so the answer can be
  audited.
- Use aggregation in the database for counts, sums, averages, and grouping
  rather than asking the model to calculate from many raw rows.

Structured-data RAG is strongest when the model explains or composes the query
plan while the database remains responsible for filtering, joining, and
calculating exact values.

Core Concepts
-------------

- **Embedding** - A numeric representation of content.
- **Similarity search** - Finding vectors that are close to a query vector.
- **Indexing** - Organizing vectors so searches run efficiently.
- **Nearest neighbors** - The vectors most similar to the query.
- **Post-processing** - Refining results after the initial similarity search.

Simple Workflow
---------------

1. Content is converted into embeddings.
2. The embeddings are stored in the vector database.
3. A query is turned into another embedding.
4. The database compares the query with stored embeddings.
5. The most similar matches are returned.

In practice, this gives applications a way to search by intent and meaning.
