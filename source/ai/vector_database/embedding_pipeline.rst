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

Dimensionality reduction and unit normalization
-----------------------------------------------

1. **L2 Normalization (Unit Hypersphere):**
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

2. **Matryoshka Embeddings (Truncated Dimensions):**
   Certain modern models (e.g., ``text-embedding-3-large``, ``bge-m3``) support
   Matryoshka Representation Learning (MRL). MRL trains the model so that the
   first 256 or 512 dimensions contain the densest semantic information.
   Applications can truncate 1536-dimensional vectors to 512 dimensions with
   minimal loss in retrieval recall while slashing storage and memory
   requirements by 66%.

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
