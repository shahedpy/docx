AI Engineering Concepts
=======================

AI engineering combines model behavior, retrieval, tool access, and production
software practices.

Embedding
---------

An embedding is a numerical representation of data. Text, images, audio, or
other content can be transformed into vectors so similar meanings sit near each
other in vector space.

Embeddings are commonly used for semantic search, recommendations, clustering,
deduplication, and retrieval-augmented generation.

Vector Database
---------------

A vector database stores and searches embeddings efficiently.

Instead of exact keyword matching, vector search compares numerical distance or
similarity between embeddings. See :doc:`vector_database` for the dedicated
guide.

RAG
---

RAG means retrieval-augmented generation. It retrieves relevant context from a
knowledge source and gives that context to a language model before generating
an answer.

RAG helps when a model needs current, private, or domain-specific information
that was not reliably available during training.

Context Window
--------------

The context window is the amount of information a model can process at once.

It includes the user's request, system instructions, prior conversation,
retrieved documents, tool results, and the model's generated output. Larger
context windows can carry more information, but irrelevant context can still
hurt answer quality.

MCP
---

MCP stands for Model Context Protocol. It is a standard way for AI applications
to connect models with external tools, data sources, and workflows.

MCP separates the model-facing interface from the system that provides data or
actions, which makes integrations easier to reuse across compatible clients.
