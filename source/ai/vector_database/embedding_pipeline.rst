.. _multimodal-embedding-generation:

Multimodal Embedding Generation
================================

An embedding pipeline transforms raw, unstructured multimodal inputs—such as
text documents, images, audio streams, and video clips—into dense numerical
vectors that can be indexed and retrieved by semantic similarity.

The model architecture, preprocessing rules, and chunking strategy dictate
the structure of the resulting vector space. Treating the embedding model as an
engineering component with defined inputs, dimensions, and normalization
guarantees reproducible retrieval quality.

.. figure:: assets/multimodal-embedding-generation.svg
   :alt: Detailed diagram of multimodal embedding generation showing text, image, audio, and video ingestion, neural encoders, and projection to high-dimensional space.
   :align: center
   :width: 100%
   :class: topic-infographic

   Multimodal raw data ingestion passes through deep neural encoders to produce normalized dense vectors in a unified semantic coordinate space.

Multimodal raw data ingestion (Stage 01)
----------------------------------------

Before data can be encoded into mathematical coordinates, it must be extracted,
cleaned, and chunked into coherent segments that fit the model's receptive
field:

1. **Text Documents and Code:**
   Raw text from markdown files, PDFs, source code, or databases contains
   varying sentence lengths and formatting artifacts.

   - *Chunking strategy:* Split text into passages of 256 to 512 tokens with a
     10–15% sliding window overlap (e.g., 50 tokens). Overlap ensures that key
     context spanning chunk boundaries is not severed.
   - *Structure retention:* Retain document headers, page numbers, and breadcrumb
     metadata to ground future citations.

2. **Images and Visual Media:**
   Images arrive in diverse aspect ratios and resolutions.

   - *Resolution standardizing:* Modern vision models resize images to fixed
     resolutions (e.g., 224×224 or 336×336 pixels) and normalize RGB color
     channels.
   - *Patch extraction:* Vision Transformers (ViT) divide the image into a grid
     of non-overlapping patches (e.g., 16×16 pixels), treating each patch
     analogously to a text token.

3. **Audio and Speech Streams:**
   Continuous audio streams (such as call recordings or podcasts) cannot be
   encoded as raw waveforms directly.

   - *Spectrogram conversion:* Audio waveforms pass through Short-Time Fourier
     Transforms (STFT) to produce Log-Mel spectrogram frames across 80 or 128
     frequency channels.
   - *Windowing:* Audio is sliced into temporal chunks (e.g., 10- to 30-second
     windows) before passing to the encoder.

4. **Video Content:**
   Video combines high-frequency visual frames and audio tracks.

   - *Keyframe sampling:* Scene-change algorithms extract representative
     keyframes (typically 1 frame per second or on dramatic visual shifts).
   - *Dual-stream encoding:* Visual frames pass to the image encoder while
     transcribed audio or acoustic features pass to the speech encoder.

Deep neural embedding encoders (Stage 02)
-----------------------------------------

Once preprocessed, each input modality passes through a dedicated deep neural
network:

* **Text Transformer Encoders (e.g., BERT, ModernBERT, BGE, text-embedding-3):**
  Input tokens pass through multi-head self-attention layers that compute
  contextual interactions across all words simultaneously. The token
  representations are condensed into a single passage vector via pooling.
* **Vision Transformers (e.g., ViT, CLIP-ViT):**
  Flattened image patches pass through linear projection layers and Transformer
  blocks, capturing spatial hierarchies, textures, and semantic objects.
* **Audio Encoders (e.g., Whisper, AudioCLIP):**
  1D convolutional blocks downsample acoustic spectrograms, followed by
  attention layers that extract phonemes, prosody, and environmental audio
  signatures.

Contrastive alignment: the shared multimodal space
--------------------------------------------------

A foundational breakthrough in vector databases is the ability to search
across different modalities—such as submitting a text query ``"red electric
guitar"`` and retrieving a catalog photograph of a Fender Stratocaster.

This cross-modal capability is powered by **contrastive learning** (pioneered by
models such as OpenAI's CLIP). During training, the text encoder and image
encoder project their respective embeddings through learned linear projection
matrices :math:`W_{text}` and :math:`W_{image}` into a shared :math:`d`-dimensional
latent space:

.. math::

   \mathbf{z}_{text} = W_{text} \mathbf{h}_{text}, \quad \mathbf{z}_{image} = W_{image} \mathbf{h}_{image}

The loss function maximizes the cosine similarity of matching text-image pairs
while minimizing the similarity of mismatched pairs. As a consequence, semantic
concepts inhabit identical geometric neighborhoods regardless of whether the
original data was text, pixels, or audio.

.. _sequence-pooling-and-projection:

Pooling and projection
----------------------

For text encoders, token vectors must be aggregated into a single vector
representing the entire passage:

* **Mean Pooling:** Averages the final hidden-state vectors of all non-padding
  tokens across the sequence length. Mean pooling generally outperforms the
  isolated ``[CLS]`` token for semantic similarity search.
* **[CLS] Token Pooling:** Uses the first special classification token vector,
  standard in earlier BERT architectures.
* **Attention Pooling:** Uses a small multi-head attention block to compute
  weighted token sums based on learned token importance.

.. figure:: assets/vector-pooling-and-projection.svg
   :alt: A toy example averages token vectors, projects the result to fewer dimensions, and stores it with a record ID and metadata.
   :align: center
   :width: 100%
   :class: topic-infographic

   Toy example of token pooling, linear projection, and metadata encapsulation.

Sentence (Pooled) Embeddings vs. Token Embeddings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every Transformer encoder first computes a separate contextual vector for **each
input token** (for example, 512 tokens produce a :math:`512 \times d` matrix).
Standard **sentence or passage embeddings** compress that variable-length matrix
into a **single fixed-size vector** (:math:`1 \times d`) via mean or ``[CLS]``
pooling.

.. list-table:: Single-Vector Sentence Embeddings vs. Multi-Vector Token Embeddings
   :header-rows: 1
   :widths: 22 39 39

   * - Dimension
     - Single-Vector Sentence / Passage Embeddings
     - Multi-Vector Token Embeddings (Late Interaction)
   * - **Representation**
     - One pooled vector per chunk (e.g., :math:`1 \times 768`).
     - One compressed vector per token (e.g., :math:`N_{\text{tokens}} \times 128`).
   * - **Storage Footprint**
     - Compact; stores a single dense array per chunk.
     - Large (10×–50× higher memory/disk); stores every non-stopword token vector.
   * - **Semantic Fidelity**
     - Averages meanings across long chunks, risking dilution of rare terms.
     - Preserves fine-grained token-level matching via MaxSim alignment.
   * - **Typical Role**
     - First-stage ANN retrieval in standard RAG and semantic search.
     - High-precision retrieval or second-stage reranking (e.g., ColBERT).

Single-vector pooling powers most production RAG indexes because of its low
memory footprint and sub-millisecond ANN lookup. When dense chunks contain
multiple distinct entities or subtle technical modifiers, **late interaction**
models preserve token-level vectors (see :ref:`rag-late-interaction-colbert`).

Dimensionality, Precision, and Unit Normalization
-------------------------------------------------

1. **Embedding Dimensionality Trade-Offs:**
   Embedding dimensionality :math:`d` governs the representational capacity and
   infrastructure footprint of the index. Common dimensions span 384 (compact
   local models), 768 (standard BERT-scale encoders), 1,024–1,536 (general
   enterprise models), and 3,072+ (high-capacity frontier encoders).

   Uncompressed FP32 vectors require :math:`4 \times d` bytes per chunk: one
   million 1,536-dimensional vectors consume **~6.14 GB** of raw vector data
   alone before HNSW graph edges (typically adding 1.5×–2× RAM). Higher
   dimensions capture finer semantic distinctions on complex domains, but
   increase memory cost, index build time, and distance-computation bandwidth
   with diminishing recall returns past task saturation.

2. **L2 Normalization (Unit Hypersphere):**
   Raw embedding vectors have varying Euclidean lengths (:math:`\|v\|_2`). Most
   vector databases and embedding providers normalize all vectors to unit length
   prior to indexing:

   .. math::

      \hat{\mathbf{v}} = \frac{\mathbf{v}}{\|\mathbf{v}\|_2} = \frac{\mathbf{v}}{\sqrt{\sum_{i=1}^d v_i^2}}

   When :math:`\|\mathbf{u}\|_2 = 1.0` and :math:`\|\mathbf{v}\|_2 = 1.0`, their
   Dot Product is mathematically identical to their Cosine Similarity:

   .. math::

      \mathbf{u} \cdot \mathbf{v} = \cos(\theta)

   This eliminates expensive square-root and division operations during online
   vector search.

3. **Matryoshka Embeddings (Truncated Dimensions) and Quantization:**
   Modern models (e.g., ``text-embedding-3-large``, ``bge-m3``, ``nomic-embed-text-v1.5``)
   support **Matryoshka Representation Learning (MRL)**. MRL trains the encoder so
   that leading subspaces (e.g., the first 256 or 512 dimensions) retain the
   densest semantic signal. Applications can slice 1,536-dimensional vectors to
   512 dimensions (and re-normalize) with minimal recall drop while cutting RAM
   by 66%. Combined with scalar (``int8``) or binary (1-bit) quantization,
   memory requirements can drop by 4× to 32×.

Practical Python example: generating embeddings
-----------------------------------------------

The following snippet demonstrates generating and normalizing text embeddings
using Hugging Face's ``sentence-transformers`` library:

.. code-block:: python

   import numpy as np
   from sentence_transformers import SentenceTransformer

   # Load lightweight, high-performance semantic embedding model
   model = SentenceTransformer("all-MiniLM-L6-v2")

   documents = [
       "PostgreSQL supports relational tables, foreign keys, and ACID transactions.",
       "Vector databases index high-dimensional embeddings using HNSW graphs.",
       "Relational engines execute deterministic B-tree index queries with SQL.",
       "Retrieval-Augmented Generation injects retrieved chunks into LLM prompts."
   ]

   # Generate dense embeddings (384 dimensions)
   embeddings = model.encode(documents, normalize_embeddings=True)

   print(f"Embedding shape: {embeddings.shape}")  # (4, 384)
   print(f"Vector norm:    {np.linalg.norm(embeddings[0]):.4f}")  # 1.0000

   # Encode a search query
   query = "How do vector databases retrieve semantic context for language models?"
   query_vec = model.encode(query, normalize_embeddings=True)

   # Calculate dot product similarity against stored documents
   scores = np.dot(embeddings, query_vec)

   for idx, score in enumerate(scores):
       print(f"Score: {score:.4f} | {documents[idx]}")

Embedding Model Families and Selection Criteria
-----------------------------------------------

Choosing an embedding model requires balancing retrieval accuracy, language
support, context length, latency, cost, and data privacy:

.. list-table:: Representative Text Embedding Models and Characteristics
   :header-rows: 1
   :widths: 22 18 16 14 30

   * - Model Family
     - Deployment
     - Max Tokens
     - Dimensions
     - Typical Strengths
   * - **all-MiniLM-L6-v2**
     - Open weights (local CPU/GPU)
     - 256–512
     - 384
     - Ultra-fast local baseline; low RAM footprint; limited long-context capacity.
   * - **BGE (bge-large / bge-m3)**
     - Open weights (local/vLLM)
     - 512 / 8,192 (M3)
     - 1,024
     - Strong multilingual, multi-granularity (dense + sparse + multi-vector in ``bge-m3``).
   * - **E5 / multilingual-e5**
     - Open weights (local/GPU)
     - 512
     - 768–1,024
     - Asymmetric ``query:`` and ``passage:`` prefixes; strong cross-lingual recall.
   * - **Nomic Embed (v1.5)**
     - Open weights (Apache 2.0)
     - 8,192
     - 64–768 (MRL)
     - Long-context open encoder with Matryoshka dimension scaling.
   * - **text-embedding-3 (small / large)**
     - Hosted API (OpenAI)
     - 8,191
     - 256–3,072 (MRL)
     - High general-domain recall, MRL truncation support, zero GPU ops.
   * - **Cohere Embed v3**
     - Hosted API / Private VPC
     - 512
     - 1,024
     - Explicit ``search_document`` vs. ``search_query`` input types; native int8/binary support.
   * - **Voyage (voyage-3 / voyage-code-3)**
     - Hosted API
     - 32,000
     - 256–2,048 (MRL)
     - Specialized variants for source code, legal, and financial retrieval.

**Model Selection Checklist:**

1. **Chunk-Limit Compatibility:** Verify that the model's maximum token window
   comfortably exceeds your chunk size so text is never silently truncated.
2. **Domain and Language Coverage:** Test technical jargon, code identifiers, and
   non-English corpora directly; general public benchmarks such as MTEB do not
   guarantee ranking quality on private enterprise domains.
3. **Operational Constraints:** Balance API per-token fees and network egress
   policies against self-hosted GPU throughput, latency SLAs, and storage budgets.

Query and Document Encoder Alignment
------------------------------------

A frequent architectural question is whether queries and indexed documents can use
different embedding models. **In general, they cannot.** Two independently trained
embedding models organize concepts along completely unrelated coordinate axes, even
when they share the same dimensionality (e.g., two different 768-dimensional
models). Computing dot products or cosine similarity across unaligned spaces yields
random scores.

Two valid architectures allow controlled asymmetry between queries and documents:

* **Task-Prefix Asymmetry (Shared Weights):** Models such as E5 and Cohere Embed
  use the **same model weights** trained with asymmetric input prefixes (e.g.,
  ``"query: ..."`` for short search queries and ``"passage: ..."`` for longer
  documents) to account for length and phrasing asymmetry.
* **Jointly Trained Dual Encoders:** Architectures such as Dense Passage Retrieval
  (DPR) or CLIP train separate query/text and passage/image towers simultaneously
  using a shared contrastive loss so both encoders project into a single aligned
  coordinate manifold.

Unless your models were explicitly co-trained into a shared space, query and
document encoders must remain identical and strictly version-matched.

Lifecycle and re-indexing rules
-------------------------------

* **Model immutability:** Never mix vectors produced by different models or
  different versions in the same index. An update to the embedding model
  requires a complete re-indexing of the entire corpus.
* **Content versioning:** Store a SHA-256 fingerprint or version tag of the raw
  source text with each vector record. If source content changes, regenerate
  its vector; if identical, skip processing to save GPU compute.
* **Chunking revisions:** If chunking parameters (size, overlap, separators)
  are modified, rebuild the index in a staging collection before routing
  production traffic.

Related topics
--------------

* :doc:`fundamentals`: Overview of the 5-stage vector retrieval architecture.
* :doc:`indexing_algorithms`: How HNSW graphs and IVF-PQ compress and index vectors.
* :doc:`similarity_search`: Measuring distance with Cosine, Dot Product, and L2 metrics.
* :doc:`operations`: Managing index migrations, deletes, and tenant scoping.
