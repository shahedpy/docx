Vector Database
===============

Visual Summary
--------------

.. figure:: assets/vector-database-topic-map.svg
   :alt: Semantic Search with a Vector Database showing Source content, Embedding model, Vector database, Query vector, Nearest neighbors
   :align: center
   :width: 100%
   :class: topic-infographic

   Metadata keeps every similarity result connected to its original source.

What Is a Vector Database?
--------------------------

A vector database stores and manages vector embeddings.

Instead of searching only by exact keywords, it compares vectors, finds
similar meaning, and returns the closest matches.

What Are Vectors?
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
