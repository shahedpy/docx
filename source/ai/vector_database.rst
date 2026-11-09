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

A vector database stores records that contain vector embeddings and supports
similarity search over those vectors. A record may also include text, an ID,
and metadata, or a link to content stored elsewhere.

An embedding model converts an input such as text or an image into a list of
numbers. The model's training and the way it is used determine which inputs
will be close in its vector space. A vector does not contain meaning on its
own, and a database does not make unrelated embeddings semantically
comparable.

.. _what-are-vectors:

Vector Embeddings
-----------------

An embedding is a numeric representation produced by a model. Embedding
models can represent text, images, audio, and other supported inputs. A
multimodal search system can compare different input types when its models
place them in a compatible vector space; storing vectors from different
models does not automatically make them comparable.

For document retrieval, applications often split a source into chunks, embed
each chunk, and store each vector with metadata such as a document ID, title,
section, access scope, or source location. The chunk text can be stored in the
record or fetched from its original source after retrieval.

How It Works
------------

A semantic retrieval request typically follows these steps:

1. Split source content into useful records or chunks.
2. Generate an embedding for each record and store it with an ID and useful
   metadata.
3. Convert the user's query into a vector using a compatible embedding model.
4. Search for the nearest stored vectors using a chosen distance or similarity
   metric, optionally applying metadata filters.
5. Return the matching records or IDs, then fetch their source content for the
   application or a retrieval-augmented generation (RAG) prompt.

Searches often request the top ``k`` results: the ``k`` records with the best
rank under the chosen metric and filters. A larger result set may improve
coverage, but the application still needs to check whether the retrieved
content is relevant.

The database handles storage, indexing, and retrieval. The application or an
integrated model service handles tasks such as parsing, chunking, embedding,
authorization, and using the retrieved content.

.. _vector-pipeline-mechanics:

Vector Database Pipeline Mechanics: Ingestion to Retrieval
----------------------------------------------------------

.. figure:: assets/vector-database-pipeline-architecture.svg
   :alt: Vector database architecture showing offline ingestion through token embedding, neural encoding, mean pooling, and projection into vector storage alongside online query retrieval via symmetric encoding, metric scoring, and argmax top-k selection.
   :align: center
   :width: 100%
   :class: topic-infographic

   The dual-track lifecycle of a vector database: offline index ingestion paired with online query similarity search.

A vector database operates across two distinct operational tracks:

1. **Offline Ingestion (Indexing):** Source documents or knowledge base articles
   are chunked into passages, mapped into numerical token vectors, processed
   through a neural encoder, aggregated into fixed-size representations,
   projected into indexed vector space, and persisted in storage alongside
   document IDs and metadata.
2. **Online Retrieval (Search):** An incoming user query undergoes the exact
   same tokenization, neural transformation, pooling, and projection steps.
   The resulting query vector is compared against stored document vectors using
   a distance or similarity metric (such as dot product or cosine similarity),
   and an :math:`\arg\max` or Top-K selection extracts the closest semantic
   matches.

Understanding each mathematical stage in this pipeline reveals how raw text
transforms into geometric coordinates that enable instant conceptual retrieval.

.. _token-embeddings-and-neural-encoding:

Token Embeddings and Neural Contextual Encoding
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/vector-encoder-activation-mechanics.svg
   :alt: Neural encoder architecture illustrating vocabulary lookup, linear weight transformation with bias augmentation, and ReLU non-linear activation producing sparse token embeddings.
   :align: center
   :width: 100%
   :class: topic-infographic

   Neural encoding mechanics: linear affine projection :math:`z = Wx + b` followed by ReLU thresholding :math:`\max(0, z)`.

The pipeline begins by converting discrete text tokens into continuous
vector representations:

1. **Vocabulary Embedding Lookup:**
   Every unique word or subword token in the model's vocabulary is mapped to a
   dense vector in :math:`\mathbb{R}^d`. For a sequence of :math:`L` tokens,
   retrieving their vectors yields a token embedding matrix
   :math:`X = [x_1, x_2, \dots, x_L] \in \mathbb{R}^{d \times L}`.

2. **Linear Affine Transformation:**
   Each token vector :math:`x_i` passes through a linear layer parameterized
   by weight matrix :math:`W \in \mathbb{R}^{d \times d}` and bias vector
   :math:`b \in \mathbb{R}^d`:

   .. math::

      z_i = W x_i + b

   In computational implementations, the bias is frequently integrated
   directly into the weight matrix by augmenting the input vector with a
   constant homogeneous coordinate :math:`1`:

   .. math::

      \tilde{x}_i = \begin{bmatrix} x_i \\ 1 \end{bmatrix}, \quad
      \tilde{W} = \begin{bmatrix} W & b \end{bmatrix}, \quad
      z_i = \tilde{W} \tilde{x}_i

3. **Non-Linear ReLU Activation:**
   The raw affine projection :math:`z_i` passes through an activation function,
   commonly the Rectified Linear Unit (ReLU):

   .. math::

      h_i = \text{ReLU}(z_i) = \max(0, z_i)

   Why non-linear activation is essential:

   - **Prevents Layer Collapse:** Without non-linear activations, stacking
     multiple linear transformations :math:`W_2(W_1 x + b_1) + b_2` collapses
     into a single affine map :math:`W_{net} x + b_{net}`. Non-linearity enables
     the neural network to model complex, non-linear semantic boundaries.
   - **Feature Sparsity:** ReLU sets all negative values to zero. This zeroes out
     irrelevant features, producing sparse representations where only activated
     concepts contribute to downstream distance calculations.

.. _sequence-pooling-and-projection:

Sequence Pooling, Dimensionality Reduction, and Index Ingestion
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/vector-pooling-and-projection.svg
   :alt: Sequence aggregation diagram showing token vectors combined through mean pooling, projected down to storage coordinates via a projection matrix, and persisted as an index record with payload metadata.
   :align: center
   :width: 100%
   :class: topic-infographic

   Aggregating variable-length token embeddings via mean pooling and projecting to compressed storage dimensions.

Because documents vary in length, an embedding pipeline must collapse a
variable-length sequence of :math:`L` token vectors into a single fixed-size
document vector :math:`\bar{v}`:

1. **Sequence Pooling Strategies:**

   - **Mean Pooling:** Computes the element-wise average across all token
     representations in the sequence:

     .. math::

        \bar{v} = \frac{1}{L} \sum_{i=1}^L h_i

     Mean pooling evenly distributes semantic attention across the entire
     passage, making it the standard aggregation method for sentence transformers
     and dense retrieval models.
   - **Max Pooling:** Takes the maximum value across each dimension:
     :math:`\bar{v}_j = \max_{i=1 \dots L} (h_{i,j})`. This captures the most
     salient features but disregards frequency and context balance.
   - **[CLS] Token Pooling:** Uses the representation of a special classification
     token placed at the beginning of the sequence. Popularized by original BERT
     models, it relies on cross-attention layers to encode passage-level summary
     information into the first position.

2. **Dimensionality Reduction & Projection:**
   High-dimensional representations (such as 768 or 1536 floats) require
   substantial RAM, cache bandwidth, and compute per query. A linear projection
   matrix :math:`P \in \mathbb{R}^{k \times d}` (where :math:`k < d`) projects
   the pooled vector into a compact storage vector :math:`s`:

   .. math::

      s = P \bar{v}

   Benefits of dimensionality reduction in vector databases:

   - **Memory Efficiency:** Compressing vectors from 1536 to 384 dimensions
     reduces index memory requirements by 75%, allowing millions of vectors to
     reside entirely in fast RAM.
   - **Lower Query Latency:** Pairwise distance operations scale as
     :math:`O(k)`. Fewer dimensions translate directly into faster inner product
     computations and quicker HNSW graph traversals.
   - **Matryoshka Representation Learning (MRL):** Modern embedding models
     (such as `text-embedding-3` or `nomic-embed-text`) are trained so that
     earlier dimensions carry the majority of semantic variance. Users can
     truncate vectors to 256 or 512 dimensions with minimal degradation in
     retrieval recall.

3. **Vector Index Ingestion:**
   The projected vector :math:`s` is stored in the vector database index
   alongside a record containing:

   - **Vector ID:** Unique stable primary key (e.g. ``doc_001``).
   - **Coordinate Array:** Dense floating-point array (e.g. ``[1.67, 0.67]``).
   - **Payload Content:** Original passage text (or a pointer/URI).
   - **Metadata Index:** Structured fields (tenant ID, category, timestamps)
     used for pre-filtering or post-filtering during search.

.. _vector-similarity-and-retrieval:

Similarity Metrics, Geometric Dot Products, and Argmax Selection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/vector-similarity-retrieval.svg
   :alt: 2D vector space geometry showing stored document vectors d1, d2, d3 and query vector q, dot product calculations, and argmax top-1 winner selection returning Document 3.
   :align: center
   :width: 100%
   :class: topic-infographic

   Geometric vector retrieval: calculating dot products in continuous vector space and selecting the nearest neighbor via argmax.

When a user submits a search query:

1. **Symmetric Query Encoding:**
   The query string passes through the identical tokenizer, vocabulary lookup,
   affine weights :math:`W`, bias :math:`b`, ReLU activation, mean pooling,
   and projection matrix :math:`P`. This guarantees that the resulting query
   vector :math:`q \in \mathbb{R}^k` resides in the exact same geometric vector
   space as the stored document vectors.

2. **Inner Product (Dot Product) Similarity:**
   For a query vector :math:`q` and a stored document vector :math:`d_i`, the
   dot product measures both directional alignment and coordinate magnitude:

   .. math::

      S(q, d_i) = q \cdot d_i = \sum_{j=1}^k q_j d_{i,j} = \|q\| \|d_i\| \cos(\theta)

   When vectors are unit-normalized (:math:`\|q\| = \|d_i\| = 1`), the dot
   product simplifies to pure cosine similarity:

   .. math::

      \text{CosineSimilarity}(q, d_i) = \cos(\theta) = \frac{q \cdot d_i}{\|q\| \|d_i\|}

3. **Nearest Neighbor Candidate Selection (Argmax):**
   The vector database evaluates the similarity score across stored candidate
   vectors and identifies the highest-scoring match via the :math:`\arg\max`
   operator:

   .. math::

      \text{Winner} = \arg\max_{i \in \{1, \dots, M\}} S(q, d_i)

   For multi-result searches, the top :math:`K` candidates are sorted in
   descending score order and returned to the application.

.. _hand-calculated-vector-walkthrough:

Hand-Calculated Step-by-Step Derivation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To trace the complete linear algebra from raw text to database retrieval,
consider the following concrete numerical scenario:

- **Database Corpus (3 Documents):**

  - Document 1: ``"how are you"``
  - Document 2: ``"who are you"``
  - Document 3: ``"who am I"``

- **Incoming User Query:**

  - Query: ``"am I you"``

Vocabulary Embedding Table
^^^^^^^^^^^^^^^^^^^^^^^^^^

Each word is mapped to a 4-dimensional vector :math:`x \in \mathbb{R}^4` from
the vocabulary matrix:

.. list-table:: 4D Word Vectors for Vocabulary Tokens
   :header-rows: 1
   :widths: 20 16 16 16 16 16

   * - Word
     - :math:`x_1`
     - :math:`x_2`
     - :math:`x_3`
     - :math:`x_4`
     - Homogeneous :math:`x_5`
   * - ``"how"``
     - ``1``
     - ``0``
     - ``1``
     - ``0``
     - ``1``
   * - ``"who"``
     - ``1``
     - ``0``
     - ``0``
     - ``0``
     - ``1``
   * - ``"are"``
     - ``0``
     - ``1``
     - ``1``
     - ``0``
     - ``1``
   * - ``"you"``
     - ``0``
     - ``1``
     - ``0``
     - ``0``
     - ``1``
   * - ``"am"``
     - ``1``
     - ``0``
     - ``1``
     - ``0``
     - ``1``
   * - ``"I"``
     - ``1``
     - ``2``
     - ``0``
     - ``0``
     - ``1``

Encoder Weight Matrix and Bias
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The encoder applies an affine layer with weight matrix :math:`W` and bias
:math:`b` expressed in augmented form :math:`\tilde{W} = \begin{bmatrix} W & b \end{bmatrix}`:

.. math::

   \tilde{W} = \begin{bmatrix}
   1 & 1 & 0 & 0 & 0 \\
   0 & 1 & 0 & 1 & 0 \\
   1 & 0 & 1 & 0 & -1 \\
   1 & -1 & 0 & 0 & 0
   \end{bmatrix}

Followed by the ReLU activation function: :math:`h = \max(0, \tilde{W} \tilde{x})`.

Document 1 Ingestion: "how are you"
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Word Vector Inputs:**

   .. math::

      x_{\text{how}} = \begin{bmatrix} 1 \\ 0 \\ 1 \\ 0 \\ 1 \end{bmatrix}, \quad
      x_{\text{are}} = \begin{bmatrix} 0 \\ 1 \\ 1 \\ 0 \\ 1 \end{bmatrix}, \quad
      x_{\text{you}} = \begin{bmatrix} 0 \\ 1 \\ 0 \\ 0 \\ 1 \end{bmatrix}

2. **Affine Transformation & ReLU:**

   - For ``"how"``: :math:`z = [1(1)+1(0), 0+1(0), 1(1)+1(1)-1, 1(1)-1(0)]^T = [1, 0, 1, 1]^T \rightarrow \text{ReLU} = [1, 0, 1, 1]^T`.
   - For ``"are"``: :math:`z = [1(0)+1(1), 1(1)+1(0), 1(0)+1(1)-1, 1(0)-1(1)]^T = [1, 1, 0, -1]^T \rightarrow \text{ReLU} = [1, 1, 0, 0]^T` (row 4 clamped to 0).
   - For ``"you"``: :math:`z = [1(0)+1(1), 1(1)+1(0), 1(0)+1(0)-1, 1(0)-1(1)]^T = [1, 1, -1, -1]^T \rightarrow \text{ReLU} = [1, 1, 0, 0]^T` (rows 3 and 4 clamped to 0).

3. **Mean Pooling Across 3 Tokens:**

   .. math::

      \bar{v}_1 = \frac{1}{3} \left( \begin{bmatrix} 1 \\ 0 \\ 1 \\ 1 \end{bmatrix} + \begin{bmatrix} 1 \\ 1 \\ 0 \\ 0 \end{bmatrix} + \begin{bmatrix} 1 \\ 1 \\ 0 \\ 0 \end{bmatrix} \right) = \begin{bmatrix} 3/3 \\ 2/3 \\ 1/3 \\ 1/3 \end{bmatrix} = \begin{bmatrix} 1.000 \\ 0.667 \\ 0.333 \\ 0.333 \end{bmatrix}

4. **2D Projection into Vector Storage:**
   Using projection matrix :math:`P = \begin{bmatrix} 1 & 1 & 0 & 0 \\ 0 & 0 & 1 & 1 \end{bmatrix}`:

   .. math::

      s_1 = P \bar{v}_1 = \begin{bmatrix} 3/3 + 2/3 \\ 1/3 + 1/3 \end{bmatrix} = \begin{bmatrix} 5/3 \\ 2/3 \end{bmatrix} \approx \begin{bmatrix} 1.667 \\ 0.667 \end{bmatrix}

Document 2 Ingestion: "who are you"
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Word Vector Inputs:**
   Tokens are ``"who"`` (:math:`[1, 0, 0, 0, 1]^T`), ``"are"``, and ``"you"``.
2. **Affine & ReLU:**
   - ``"who"``: :math:`z = [1, 0, 0, 1]^T \rightarrow \text{ReLU} = [1, 0, 0, 1]^T`.
   - ``"are"``: :math:`\text{ReLU} = [1, 1, 0, 0]^T`.
   - ``"you"``: :math:`\text{ReLU} = [1, 1, 0, 0]^T`.
3. **Mean Pooling:**

   .. math::

      \bar{v}_2 = \frac{1}{3} \begin{bmatrix} 1+1+1 \\ 0+1+1 \\ 0+0+0 \\ 1+0+0 \end{bmatrix} = \begin{bmatrix} 3/3 \\ 2/3 \\ 0/3 \\ 1/3 \end{bmatrix} = \begin{bmatrix} 1.000 \\ 0.667 \\ 0.000 \\ 0.333 \end{bmatrix}

4. **2D Projection into Vector Storage:**

   .. math::

      s_2 = P \bar{v}_2 = \begin{bmatrix} 3/3 + 2/3 \\ 0/3 + 1/3 \end{bmatrix} = \begin{bmatrix} 5/3 \\ 1/3 \end{bmatrix} \approx \begin{bmatrix} 1.667 \\ 0.333 \end{bmatrix}

Document 3 Ingestion: "who am I"
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Word Vector Inputs:**
   Tokens are ``"who"`` (:math:`[1, 0, 0, 0, 1]^T`), ``"am"`` (:math:`[1, 0, 1, 0, 1]^T`), and ``"I"`` (:math:`[1, 2, 0, 0, 1]^T`).
2. **Affine & ReLU:**
   - ``"who"``: :math:`\text{ReLU} = [1, 0, 0, 1]^T`.
   - ``"am"``: :math:`z = [1, 0, 1, 1]^T \rightarrow \text{ReLU} = [1, 0, 1, 1]^T`.
   - ``"I"``: :math:`z = [1(1)+1(2), 1(2)+1(0), 1(1)+1(0)-1, 1(1)-1(2)]^T = [3, 2, 0, -1]^T \rightarrow \text{ReLU} = [3, 2, 0, 0]^T`.
3. **Mean Pooling:**

   .. math::

      \bar{v}_3 = \frac{1}{3} \begin{bmatrix} 1+1+3 \\ 0+0+2 \\ 0+1+0 \\ 1+1+0 \end{bmatrix} = \begin{bmatrix} 5/3 \\ 2/3 \\ 1/3 \\ 2/3 \end{bmatrix} \approx \begin{bmatrix} 1.667 \\ 0.667 \\ 0.333 \\ 0.667 \end{bmatrix}

4. **2D Projection into Vector Storage:**

   .. math::

      s_3 = P \bar{v}_3 = \begin{bmatrix} 5/3 + 2/3 \\ 1/3 + 2/3 \end{bmatrix} = \begin{bmatrix} 7/3 \\ 3/3 \end{bmatrix} = \begin{bmatrix} 7/3 \\ 1 \end{bmatrix} \approx \begin{bmatrix} 2.333 \\ 1.000 \end{bmatrix}

Query Encoding: "am I you"
^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Word Vector Inputs:**
   Tokens are ``"am"``, ``"I"``, and ``"you"``.
2. **Affine & ReLU:**
   - ``"am"``: :math:`\text{ReLU} = [1, 0, 1, 1]^T`.
   - ``"I"``: :math:`\text{ReLU} = [3, 2, 0, 0]^T`.
   - ``"you"``: :math:`\text{ReLU} = [1, 1, 0, 0]^T`.
3. **Mean Pooling:**

   .. math::

      \bar{v}_q = \frac{1}{3} \begin{bmatrix} 1+3+1 \\ 0+2+1 \\ 1+0+0 \\ 1+0+0 \end{bmatrix} = \begin{bmatrix} 5/3 \\ 3/3 \\ 1/3 \\ 1/3 \end{bmatrix} = \begin{bmatrix} 1.667 \\ 1.000 \\ 0.333 \\ 0.333 \end{bmatrix}

4. **2D Projection (Query Vector :math:`q`):**

   .. math::

      q = P \bar{v}_q = \begin{bmatrix} 5/3 + 3/3 \\ 1/3 + 1/3 \end{bmatrix} = \begin{bmatrix} 8/3 \\ 2/3 \end{bmatrix} \approx \begin{bmatrix} 2.667 \\ 0.667 \end{bmatrix}

Similarity Computation and Argmax Winner
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The query vector :math:`q = [8/3, 2/3]^T` is compared with each stored vector
via dot product:

1. **Query vs. Document 1 ("how are you"):**

   .. math::

      S(q, s_1) = \left(\frac{8}{3}\right)\left(\frac{5}{3}\right) + \left(\frac{2}{3}\right)\left(\frac{2}{3}\right) = \frac{40 + 4}{9} = \frac{44}{9} \approx 4.889

2. **Query vs. Document 2 ("who are you"):**

   .. math::

      S(q, s_2) = \left(\frac{8}{3}\right)\left(\frac{5}{3}\right) + \left(\frac{2}{3}\right)\left(\frac{1}{3}\right) = \frac{40 + 2}{9} = \frac{42}{9} \approx 4.667

3. **Query vs. Document 3 ("who am I"):**

   .. math::

      S(q, s_3) = \left(\frac{8}{3}\right)\left(\frac{7}{3}\right) + \left(\frac{2}{3}\right)\left(\frac{3}{3}\right) = \frac{56 + 6}{9} = \frac{62}{9} \approx 6.889

.. list-table:: Final Similarity Ranking and Selection
   :header-rows: 1
   :widths: 14 30 26 15 15

   * - Rank
     - Document Passage
     - Stored Vector :math:`s`
     - Exact Score
     - Decimal Score
   * - **1 (Winner)**
     - ``"who am I"``
     - :math:`[7/3, 1]^T`
     - :math:`62/9`
     - **6.889**
   * - 2
     - ``"how are you"``
     - :math:`[5/3, 2/3]^T`
     - :math:`44/9`
     - 4.889
   * - 3
     - ``"who are you"``
     - :math:`[5/3, 1/3]^T`
     - :math:`42/9`
     - 4.667

.. math::

   \text{Winner} = \arg\max \left(\left[\frac{44}{9}, \frac{42}{9}, \frac{62}{9}\right]\right) = \text{Index 3} \; (\text{"who am I"})

**Semantic Intuition:**
Why did Document 3 (``"who am I"``) win against the query ``"am I you"``?
Both the query and Document 3 share two high-weight semantic tokens: the copula
verb ``"am"`` and the first-person singular pronoun ``"I"``. Document 1 and
Document 2 only share the token ``"you"``. The neural encoder and mean-pooling
pipeline concentrated semantic identity coordinates along the primary axis,
resulting in Document 3 achieving the highest inner product and winning Top-1
retrieval.

.. _practical-vector-pipeline-code:

Practical Implementation Examples
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Example 1: Pure NumPy Implementation of the Linear Algebra Pipeline
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This standalone script executes the exact matrix operations derived above,
verifying each step from vocabulary lookup to :math:`\arg\max` retrieval:

.. code-block:: python

   import numpy as np

   # 1. Define Vocabulary Embeddings (4D vectors)
   vocab = {
       "how": np.array([1, 0, 1, 0]),
       "who": np.array([1, 0, 0, 0]),
       "are": np.array([0, 1, 1, 0]),
       "you": np.array([0, 1, 0, 0]),
       "am":  np.array([1, 0, 1, 0]),
       "I":   np.array([1, 2, 0, 0]),
   }

   # 2. Encoder: 4x4 Weights W and 4x1 Bias b
   W = np.array([
       [1,  1, 0, 0],
       [0,  1, 0, 1],
       [1,  0, 1, 0],
       [1, -1, 0, 0]
   ])
   b = np.array([0, 0, -1, 0])

   def encode_tokens(tokens: list[str]) -> np.ndarray:
       """Transform tokens through affine layer and ReLU activation."""
       token_vectors = [vocab[t] for t in tokens]
       # Column stack to matrix of shape (4, L)
       X = np.column_stack(token_vectors)
       # Affine transformation z = Wx + b
       Z = W @ X + b[:, np.newaxis]
       # Non-linear ReLU activation
       H = np.maximum(0, Z)
       return H

   # 3. 2x4 Projection Matrix
   P = np.array([
       [1, 1, 0, 0],
       [0, 0, 1, 1]
   ])

   def embed_passage(tokens: list[str]) -> np.ndarray:
       """Full embedding pipeline: Encode -> Mean Pool -> Linear Project."""
       H = encode_tokens(tokens)
       # Mean pooling across tokens (axis=1)
       v_bar = np.mean(H, axis=1)
       # Dimensionality projection
       s = P @ v_bar
       return s

   # 4. Ingest Corpus into Vector Store
   corpus = [
       ("doc_1", ["how", "are", "you"], "how are you"),
       ("doc_2", ["who", "are", "you"], "who are you"),
       ("doc_3", ["who", "am", "I"],    "who am I"),
   ]

   vector_database = []
   for doc_id, tokens, text in corpus:
       vec = embed_passage(tokens)
       vector_database.append({"id": doc_id, "text": text, "vector": vec})
       print(f"Stored {doc_id} ('{text}'): vector = {np.round(vec, 4)}")

   # 5. Query Processing & Nearest Neighbor Search
   query_tokens = ["am", "I", "you"]
   query_vec = embed_passage(query_tokens)
   print(f"\nQuery vector ('{' '.join(query_tokens)}'): {np.round(query_vec, 4)}")

   # Calculate dot products
   scores = []
   for item in vector_database:
       score = np.dot(query_vec, item["vector"])
       scores.append(score)
       print(f"Dot product with {item['id']} ('{item['text']}'): {score:.4f}")

   # 6. Argmax Selection
   winner_idx = int(np.argmax(scores))
   winner = vector_database[winner_idx]
   print(f"\n[WINNER] Top-1 Nearest Neighbor: {winner['id']} -> '{winner['text']}' (Score: {scores[winner_idx]:.4f})")

Example 2: Production Document Ingestion and Vector Search
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In real-world applications, neural transformers (e.g. `BGE`, `MiniLM`, or
`Nomic`) generate dense embeddings, which are stored and queried using a vector
database (such as Qdrant, Chroma, or PostgreSQL with pgvector):

.. code-block:: python

   import numpy as np
   from sentence_transformers import SentenceTransformer

   # 1. Load an embedding model (e.g. all-MiniLM-L6-v2, 384 dimensions)
   model = SentenceTransformer("all-MiniLM-L6-v2")

   # 2. Knowledge base passages
   documents = [
       {
           "id": "doc_1",
           "text": "Antigravity agents use the Model Context Protocol to communicate with external tools.",
           "category": "architecture",
       },
       {
           "id": "doc_2",
           "text": "PostgreSQL with pgvector provides HNSW indexes for high-throughput similarity search.",
           "category": "database",
       },
       {
           "id": "doc_3",
           "text": "Mean pooling collapses variable token sequences into a single dense embedding vector.",
           "category": "machine_learning",
       },
   ]

   # 3. Generate embeddings (Offline Ingestion)
   texts = [doc["text"] for doc in documents]
   doc_embeddings = model.encode(texts, normalize_embeddings=True)  # Unit-norm for cosine similarity

   # Attach vectors to storage records
   for doc, emb in zip(documents, doc_embeddings):
       doc["vector"] = emb

   # 4. User Query (Online Retrieval)
   query = "How does vector pooling turn tokens into an embedding?"
   query_embedding = model.encode(query, normalize_embeddings=True)

   # 5. Compute Cosine Similarity (Dot product on normalized vectors)
   scores = [np.dot(query_embedding, doc["vector"]) for doc in documents]

   # 6. Top-K Candidate Extraction
   top_k_indices = np.argsort(scores)[::-1][:2]

   print(f"Query: '{query}'\n")
   for rank, idx in enumerate(top_k_indices, start=1):
       print(f"Rank {rank}: Score {scores[idx]:.4f} | ID: {documents[idx]['id']}")
       print(f"  Content: {documents[idx]['text']}\n")

.. _traditional-vs-vector-databases:

Traditional vs. Vector Databases
--------------------------------

.. figure:: assets/traditional-vs-vector-databases.svg
   :alt: Comprehensive architectural comparison of Traditional Databases and Vector Databases across data types, structures, optimized workloads, and search methods.
   :align: center
   :width: 100%
   :class: topic-infographic

   Comparing relational scalar storage and exact SQL queries with high-dimensional vector spaces and similarity search.

Understanding the difference between traditional databases (such as relational
SQL systems) and vector databases is fundamental when designing modern data
and AI architectures. While traditional databases excel at storing structured,
scalar records and performing deterministic operations, vector databases are
engineered to index high-dimensional numeric representations of semantic
meaning for similarity retrieval.

The two paradigms diverge across four architectural pillars:

1. Data Type: Scalar Data vs. Vector Data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Scalar Data (Traditional Databases):** Relational databases store discrete,
  typed scalar values such as integers, strings, booleans, floating-point numbers,
  timestamps, and semi-structured payloads (such as JSONB in PostgreSQL). Each
  value is an atomic literal entity stored in a single cell and bound to a
  predefined column schema.
- **Vector Data (Vector Databases):** Vector databases store high-dimensional
  arrays of floating-point numbers (embeddings) produced by neural models
  (such as BERT, CLIP, or modern text-embedding models). A single vector typically
  contains 256 to 1536 or more floating-point coordinates that capture the
  semantic, conceptual, or perceptual characteristics of unstructured content
  (text, images, audio, or video).

2. Structure and Indexing: Rows and Columns vs. Multi-dimensional Space
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Rows and Columns (Traditional Databases):** Data is organized into
  two-dimensional tables with explicit column schemas, primary keys, and foreign
  key constraints. Indexing relies on balanced search trees (such as B-Trees
  and B+Trees) or hash indexes that organize scalar keys into sorted hierarchies
  for efficient :math:`O(\log n)` exact lookups and range scans.
- **Multi-dimensional Space (Vector Databases):** Data points exist as
  geometric coordinates in continuous high-dimensional vector space. Indexing
  structures do not sort values alphanumerically; instead, they map spatial
  proximity. Common vector index families include graph-based structures such
  as Hierarchical Navigable Small World (HNSW) and inverted file clustering
  (IVF), which partition vectors into geometric Voronoi neighborhoods for fast
  spatial traversal.

3. Optimized Workload: Transactional Data (OLTP) vs. AI & Machine Learning
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Transactional Data (Traditional Databases):** Traditional relational
  engines are optimized for Online Transaction Processing (OLTP). They enforce
  strict ACID guarantees (Atomicity, Consistency, Isolation, Durability),
  support high-concurrency row-level modifications, preserve financial ledger
  integrity, and execute multi-table joins.
- **AI and Machine Learning (Vector Databases):** Vector databases are
  engineered for AI applications: Retrieval-Augmented Generation (RAG),
  semantic document search, recommendation engines, multimodal matching, and
  long-term conversational memory. The workload is typically write-once/batch-append
  and read-heavy similarity search, rather than continuous high-frequency
  row-level transaction updates.

4. Search Method: SQL Queries vs. Similarity Search
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **SQL Queries (Traditional Databases):** Search relies on relational algebra
  and deterministic boolean predicate evaluation (such as
  ``SELECT * FROM accounts WHERE status = 'active' AND balance > 1000;``).
  The result is binary: a row either matches the criteria or it does not. Exact
  keyword matching and substring filters cannot capture meaning across synonyms
  or different languages.
- **Similarity Search (Vector Databases):** Search calculates geometric distance
  between a query embedding and stored vectors. Instead of asking for exact
  matches, the database computes proximity metrics:

  - **Cosine Similarity:** Measures the angular distance between vectors
    regardless of magnitude:
    :math:`\text{cosine}(A, B) = \frac{A \cdot B}{\|A\| \|B\|}`.
  - **Euclidean (L2) Distance:** Measures straight-line geometric distance:
    :math:`d(A, B) = \sqrt{\sum_{i=1}^n (A_i - B_i)^2}`.
  - **Dot Product:** Measures angle and magnitude for normalized or
    unnormalized embeddings: :math:`A \cdot B = \sum_{i=1}^n A_i B_i`.

  Results are returned as ranked **Top-K** nearest neighbors, retrieving
  conceptually relevant passages even when the query and the documents use
  different terminology.

Paradigm Comparison Matrix
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Core differences between Traditional and Vector Databases
   :header-rows: 1
   :widths: 18 36 36 20

   * - Dimension
     - Traditional Database (SQL/RDBMS)
     - Vector Database
     - Example Scenario
   * - **Data Type**
     - Scalar attributes (integers, strings, booleans, timestamps).
     - Dense numerical arrays (embeddings, 256–1536+ floats).
     - Customer record vs. article semantic embedding.
   * - **Internal Structure**
     - Two-dimensional tables with rows, columns, and foreign keys.
     - Continuous high-dimensional geometric vector space.
     - Relational tables vs. HNSW proximity graph.
   * - **Indexing**
     - B-Tree, B+Tree, Hash, and Bitmap indexes.
     - HNSW, IVF, ScaNN, and Product Quantization (PQ).
     - Clustered primary key scan vs. multi-layer skip graph.
   * - **Optimized Workload**
     - Transactional OLTP, ACID integrity, financial accounting.
     - AI inference, RAG context retrieval, recommendation engines.
     - Order checkout transaction vs. LLM context augmentation.
   * - **Search Method**
     - Deterministic boolean SQL queries (exact matches).
     - Approximate Nearest Neighbor (ANN) similarity search.
     - ``WHERE user_id = 1042`` vs. Top-5 nearest vectors.
   * - **Result Output**
     - Deterministic subset of matching rows (binary match).
     - Ranked Top-K nearest candidates by distance metric.
     - Exact record set vs. relevance-ranked candidate list.
   * - **Representative Tools**
     - PostgreSQL, MySQL, SQLite, Oracle, SQL Server.
     - Pinecone, Qdrant, Milvus, Weaviate, Chroma, pgvector.
     - Relational database vs. dedicated vector store or extension.

When to Choose Which Paradigm
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Use a Traditional Database when:**

  - Data is structured and conforms to defined relationships.
  - Operations require ACID transaction boundaries (such as payments or inventory).
  - Business logic depends on deterministic filtering, aggregations, and exact joins.
  - Auditing, row-level locks, and strict referential integrity are essential.

- **Use a Vector Database when:**

  - The application works with unstructured data (documents, audio, images, user prompts).
  - Queries require conceptual matching, synonym comprehension, or multilingual retrieval.
  - Feeding relevant context passages into generative LLMs via RAG pipelines.
  - Powering recommendation systems based on user behavior or content embeddings.

- **The Hybrid Convergence (Best of Both Worlds):**
  Modern data systems increasingly blend both paradigms:

  - **Vector extensions for relational databases:** Extensions such as
    `pgvector` add vector data types and HNSW/IVFFlat indexing directly into
    PostgreSQL, enabling developers to perform vector similarity queries alongside
    ACID transactions and SQL joins in the same database engine.
  - **Hybrid search pipelines:** Combining BM25 full-text keyword search
    with dense vector similarity search ensures exact product codes, error
    codes, and proper nouns match reliably while retaining semantic recall.

Why Vector Databases Matter
---------------------------

Relational and document databases are well suited to exact lookups and
structured filters. Exact string matching and ordinary term-based search do
not inherently find every document that expresses a similar idea with
different words. Full-text search can normalize word forms, rank matching
terms, and use configured synonyms, but its behavior depends on the analyzer
and search configuration. For example, a search for ``car`` may not find
``automobile`` unless synonym handling or another semantic method is configured.
PostgreSQL's `full-text search documentation
<https://www.postgresql.org/docs/current/textsearch.html>`_ describes its
term parsing, dictionaries, ranking, and indexes.

Vector search adds similarity-based retrieval for queries where meaning or
context matters. It can complement keyword search: hybrid systems combine
semantic and term-based signals, which helps retain exact identifiers and
phrases while also finding related wording.

Vector search is not limited to a dedicated vector database. Some relational
databases, search engines, and other data platforms provide vector types or
indexes. Choose a separate service when its retrieval, scaling, or operational
features justify the extra system; otherwise, an existing platform may be a
better fit.

When a Dedicated Vector Database Is Unnecessary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A separate vector service adds another system to operate. Start with a
simpler option when it meets the retrieval requirements:

- **The collection is small and an exact scan is fast enough.** An in-memory
  array or an existing database can compare every vector without an ANN index.
  There is no universal vector-count cutoff; dimensions, memory, query rate,
  filtering, and latency targets affect the result.
- **The task depends on exact relational operations.** Use the existing SQL
  database for joins, aggregations, transactions, and structured filters. Add
  vector search only if semantic ranking is also needed; pgvector is one way to
  keep both in PostgreSQL.
- **Users need keyword or identifier matching only.** A database full-text
  index or a search engine may be sufficient for product codes, error strings,
  names, and other terms that should match directly.
- **Similarity is not meaningful for the data or task.** Embeddings and a
  nearest-neighbor index add complexity without improving exact lookup or
  rule-based decisions.

Measure the simplest candidate with representative queries before choosing a
dedicated service. Exact search can be a good fit even when vector search is
useful; the important question is whether an ANN index or separate deployment
is needed.

Similarity Metrics
------------------

The database ranks vectors using a configured metric. Common choices include:

- **Cosine similarity or distance** - Compares vector direction and is often
  used for embeddings when magnitude is not meaningful.
- **Dot product (inner product)** - Depends on both direction and magnitude
  unless the vectors are normalized.
- **Euclidean (L2) distance** - Measures straight-line distance between
  vectors.

Cosine similarity is the cosine of the angle between two nonzero vectors:
``cosine(A, B) = dot(A, B) / (norm(A) * norm(B))``. If both vectors are
normalized to length one, cosine similarity equals their dot product. Some
databases expose a distance derived from similarity instead, so check whether
smaller or larger result scores rank as better.

Metric names and score direction differ across systems: a higher similarity
score may be better, while a lower distance may be better. Use the metric
expected by the embedding model and database, and do not compare raw scores
from different metrics or systems as if they shared a scale.

Approximate Nearest Neighbor Search
-----------------------------------

An exact search compares the query with every stored vector. It gives the
true nearest results for the selected metric, but its work grows with the
number of vectors. An approximate nearest neighbor (ANN) index examines a
smaller candidate set to reduce search time, with a possible loss in recall:
it can miss some of the exact nearest results.

Common ANN index families and search techniques include:

- **HNSW** - Navigates a layered graph of nearby vectors. It is widely used
  for low-latency ANN search and has memory and index-build costs that should
  be measured for the target workload.
- **IVF** - Groups vectors into clusters and searches selected clusters
  instead of scanning the full collection.
- **ScaNN** - Uses search-space pruning and quantization techniques for
  efficient nearest-neighbor search. The `ScaNN project documentation
  <https://github.com/google-research/google-research/blob/master/scann/README.md>`_
  describes the available search stages and their accuracy and speed trade-offs.
- **Product quantization (PQ)** - Compresses vectors to reduce memory use;
  some indexes combine PQ with IVF or graph-based search.

These approaches have different recall, latency, memory, and build-time
trade-offs. Names and supported options vary between products. Compare ANN
results with an exact-search baseline on representative queries before
choosing index settings. For a small collection, an exact scan may be simpler
and accurate enough.

Metadata Filtering and Hybrid Search
-------------------------------------

Metadata stores structured attributes alongside a vector, such as a
category, tenant ID, timestamp, language, or permission scope. A filtered
vector query can require conditions such as ``category = "legal"`` while
ranking eligible records by vector similarity. Filter syntax and whether the
system applies filters before, during, or after ANN traversal are
implementation-specific. Validate recall and access-control behavior with
the filters the application actually uses. Enforce permissions in the
application's authorization layer; do not rely on a metadata filter alone as
an access-control boundary unless the database's security guarantees have
been verified for the deployment.

Hybrid search combines vector similarity with keyword search. This can help
when meaning matters but exact terms such as product codes, names, error
messages, or legal citations must also match. Systems may combine result
lists, ranks, or scores differently, so tune the weighting and evaluate both
relevance and latency on representative queries.

Records and Updates
-------------------

Many systems store a vector with a stable ID and metadata or payload. They
may also store the associated text or keep only a reference to it. The exact
record model and update behavior vary by implementation.

When source content changes, regenerate its embedding if the change affects
the content represented by the vector. If the embedding model, dimensions,
preprocessing, or vector metric changes, treat the new vectors as a separate
representation and plan a compatible re-embedding and index migration.

Insert, update, delete, visibility, and index-maintenance guarantees differ
across databases. Do not assume every write is immediately searchable or
that updates never require index work; check the product's consistency and
ingestion documentation for the deployment in use.

Use Cases
---------

Vector search is commonly used for:

- Semantic search over documents or knowledge bases.
- Retrieval for RAG systems, with source IDs or citations returned alongside
  retrieved passages.
- Recommendation and similarity matching for products, media, or content.
- Image, audio, or multimodal search when compatible embedding models are
  available.
- Near-duplicate retrieval to help review repeated or suspicious activity;
  similarity results are candidates for investigation, not proof of fraud.
- Retrieval of relevant memories or prior interactions in an AI application,
  subject to explicit retention and access rules.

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
- Validate generated SQL against an allowlist of tables, columns, and
  read-only operations before execution.
- Prefer parameterized queries and structured filters over string-built query
  fragments.
- Return row identifiers, query summaries, or citations so the answer can be
  audited.
- Use aggregation in the database for counts, sums, averages, and grouping
  rather than asking the model to calculate from many raw rows.

Structured-data RAG is strongest when the model explains or composes the query
plan while the database remains responsible for filtering, joining, and
calculating exact values.

Comparing Vector Database Options
---------------------------------

There is no universal ranking of vector databases. The right choice depends
on the query mix, data size, filtering and isolation requirements, deployment
constraints, and the team's ability to operate the system. The table is a
starting point for evaluation, not a performance ranking; features, plans,
and limits change, so confirm details in the current product documentation.

.. list-table:: Selected vector retrieval options
   :header-rows: 1
   :widths: 14 25 31 30

   * - Product
     - Deployment model
     - Capabilities to evaluate
     - Main operational trade-off
   * - Pinecone
     - Managed service, with serverless and dedicated-capacity options; BYOC is available on some plans.
     - Dense, sparse, and full-text retrieval with metadata filtering.
     - Low database-operations burden, with service-specific APIs and usage-based costs.
   * - Weaviate
     - Open-source self-managed or Weaviate Cloud.
     - Vector, BM25 keyword, and hybrid search; multiple vector index types and multi-tenancy.
     - Flexible deployment, but memory use, indexing, and cluster operations need planning.
   * - Qdrant
     - Open-source self-managed or Qdrant Cloud.
     - Dense, sparse, and multi-vector search, payload filtering, and quantization.
     - Fine-grained retrieval and storage controls require workload-specific tuning and operations.
   * - Milvus
     - Open-source standalone or distributed cluster; Zilliz Cloud is the managed service.
     - Several index families, hybrid retrieval, and independent scaling of cluster components.
     - Distributed deployments add components and infrastructure to provision and maintain.
   * - Chroma
     - Open-source local or self-hosted deployment, or Chroma Cloud.
     - Dense, sparse, and hybrid search, full-text and regex search, and metadata filters.
     - Convenient for local development; evaluate the SDK, deployment model, and service limits for production.
   * - pgvector
     - PostgreSQL extension, self-managed or through a PostgreSQL service.
     - Exact and approximate vector search with SQL joins, filters, and transactions.
     - Shares PostgreSQL capacity and maintenance; index behavior and filtered recall need testing.

Product Profiles
----------------

Pinecone
~~~~~~~~

Pinecone is a managed vector database service. Its current documentation
describes managed serverless indexes, dedicated read capacity, and a bring
your own cloud option; pod-based indexes remain documented for existing
deployments. Serverless indexes can combine dense and sparse vectors, searchable
text fields, and filterable metadata. This is a candidate when minimizing
database operations is a priority. Check the selected plan's regions, limits,
capacity model, and pricing, and account for the service-specific API and
vendor dependency. See the `Pinecone serverless index guide
<https://sdk.pinecone.io/python/how-to/indexes/serverless.html>`_,
`deployment concepts <https://sdk.pinecone.io/python/guides/concepts.html>`_,
and `current pricing <https://www.pinecone.io/pricing/>`_.

Weaviate
~~~~~~~~

Weaviate can be self-managed or run as a managed cloud service. It combines
vector search with BM25 keyword search and hybrid ranking, and offers HNSW,
flat, dynamic, and HFresh vector indexes. Collections can use multiple vector
spaces and multi-tenancy. Evaluate it when those retrieval and deployment
options match the application; measure index memory, filtering behavior, and
ingestion needs on the intended collection layout. See the `deployment
options <https://docs.weaviate.io/deploy>`_, `Weaviate hybrid search guide
<https://docs.weaviate.io/weaviate/concepts/search/hybrid-search>`_, and
`vector indexing guide <https://docs.weaviate.io/weaviate/concepts/vector-index>`_.

Qdrant
~~~~~~

Qdrant stores points with vectors and JSON payloads. It supports dense, sparse,
and multi-vector retrieval, payload filters, and vector quantization. It can
run as open-source software or as a managed cloud service. Evaluate it when
filtered retrieval, named vectors, or control over vector memory and
quantization are important. Create payload indexes for fields used in filters
and measure how quantization affects recall for the real data. See the
`Qdrant documentation <https://qdrant.tech/documentation/>`_,
`Qdrant hybrid search guide <https://qdrant.tech/documentation/search-tuning/hybrid-search/>`_,
`quantization guide <https://qdrant.tech/documentation/manage-data/quantization/>`_,
and `distributed deployment guide <https://qdrant.tech/documentation/distributed_deployment/>`_.

Milvus
~~~~~~

Milvus offers a standalone deployment and a distributed cluster architecture.
In cluster mode, compute and storage are disaggregated and components can be
scaled separately. Index options include HNSW, IVF, DiskANN, and SCANN; hybrid
search can combine dense and sparse vectors or multiple vector fields. This
makes it worth evaluating when a deployment needs distributed ingestion and
query capacity. A cluster also introduces components and dependencies to
deploy, observe, back up, upgrade, and recover, so include those operating
requirements in the design. See `Milvus architecture
<https://milvus.io/docs/architecture_overview.md>`_ and
`deployment components <https://milvus.io/docs/main_components.md>`_. For its
search options, see the `Milvus vector index guide
<https://milvus.io/docs/index-explained.md>`_ and `Milvus hybrid search guide
<https://milvus.io/docs/multi-vector-search.md>`_. `Zilliz Cloud pricing <https://zilliz.com/pricing>`_
covers the managed Milvus service.

Chroma
~~~~~~

Chroma is open-source retrieval infrastructure that can run locally, be
self-hosted, or use Chroma Cloud. Its current documentation describes dense,
sparse, hybrid, full-text, and regex search with metadata filtering. It can be
a straightforward way to prototype retrieval locally; evaluate its SDK,
deployment model, storage, and service limits against production needs. See the
`Chroma documentation <https://docs.trychroma.com/>`_.

pgvector
~~~~~~~~

pgvector adds a vector type and similarity-search operators to PostgreSQL.
It supports exact search and approximate HNSW and IVFFlat indexes, so vector
retrieval can use the same relational data, SQL filters, joins, and transaction
model as the rest of an application. Evaluate it when PostgreSQL is already a
good operational fit and keeping relational and vector data together is
valuable. Test filtered recall and query plans: approximate indexes may need
iterative scans or other index strategies when filters are selective. Plan for
PostgreSQL capacity, backups, replication, and upgrades as part of the same
database. See the `pgvector project documentation
<https://github.com/pgvector/pgvector>`_.

Benchmarking Performance
------------------------

Latency figures from different benchmark posts are not directly comparable
unless hardware, software versions, data, query mix, index settings, and
network placement match. Run a representative benchmark before selecting a
database or publishing a performance claim.

Use the same corpus, embedding model and dimensions, distance metric, metadata,
filters, result count, and concurrent query and update load for each candidate.
Compare:

- Recall at the required result count against an exact-search baseline.
- Median, p95, and p99 latency at the expected concurrency and throughput.
- Ingestion and index-build time, update visibility, and delete behavior.
- Resource use, storage growth, and recovery time after a node or service
  interruption.
- Relevance for dense-only and hybrid queries, including exact identifiers
  and terms important to users.

Record index settings, product version, deployment size, region, and workload
with the results. Measure warm and cold behavior separately when both occur in
production. A benchmark that does not meet the required recall or filtering
behavior is not a useful latency comparison.

Cost and Operations
-------------------

Compare total operating cost rather than a single advertised price. For a
managed service, review compute or read capacity, stored data and indexes,
write and query units, network transfer, backups, replicas, support, and plan
limits. For self-managed software, include the machines or cloud resources,
storage, monitoring, backup and recovery work, upgrades, and staff time.
Embedding and reranking services may be billed separately from the database.

Check live pricing for `Pinecone <https://www.pinecone.io/pricing/>`_,
`Weaviate Cloud <https://weaviate.io/pricing>`_, and
`Qdrant Cloud <https://qdrant.tech/pricing/>`_. For pgvector, include the
incremental PostgreSQL capacity and operations needed by the vector workload.
Prices, included allowances, regions, and commercial plans can change; use the
provider's current calculator or quote for an estimate.

Choosing a Starting Point
-------------------------

Use these conditions to shortlist candidates, then test them with the same
representative workload:

- **PostgreSQL already meets the application's operational needs:** evaluate
  pgvector before introducing another database service.
- **A managed database with minimal infrastructure work is the priority:**
  evaluate Pinecone and managed offerings from the other projects.
- **Open-source deployment and vector-plus-keyword retrieval are required:**
  compare Weaviate and Qdrant's hybrid-search behavior and operations.
- **Filtered retrieval and vector memory controls are central:** evaluate
  Qdrant's payload indexes and quantization alongside the alternatives.
- **The workload needs a distributed cluster with separately scalable
  components:** evaluate Milvus and include its deployment dependencies in
  the operational comparison.

No vector count alone determines the right product. Query rate, vector
dimensions, metadata selectivity, update frequency, availability targets,
security requirements, and team expertise all affect the choice.

Related Topics
--------------

- See :doc:`AI Engineering Concepts <ai_engineering_concepts>` for embeddings,
  chunking, retrieval, RAG, and evaluation concepts.
- See :doc:`Agent Protocols <agent_protocols>` for communication boundaries
  used by agent applications.
