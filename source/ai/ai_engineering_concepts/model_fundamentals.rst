.. _ai-large-language-model:

Model Fundamentals
==================

A large language model (LLM) learns statistical patterns from large amounts of
data and generates sequences of tokens. LLMs can support tasks such as
question answering, summarization, code generation, classification, and
structured data extraction.

The model is the language-processing engine, not the complete application.
Production AI systems often combine an LLM with instructions, retrieval,
tools, validation, permissions, and application code. Modern LLMs are built
on the Transformer architecture using the self-attention mechanism.
See :ref:`ai-attention-mechanism`.

.. _ai-tokens:

Tokens
------

Tokens are the small text units that a language model reads and generates.
They may be complete words, parts of words, punctuation, or whitespace.

Token count matters because it affects:

- How much context can fit in a request.
- How much an API call costs.
- How long generation may take.
- How much previous conversation or retrieved content can be included.

One word is not always one token. For example, a short word may be one token,
while a long or uncommon word may be split into multiple tokens.

.. _ai-embedding:

Embedding
---------

An embedding is a numerical representation of data. Text, images, audio, or
other content can be transformed into vectors so similar meanings sit near each
other in vector space.

Embeddings are commonly used for semantic search, recommendations, clustering,
deduplication, and retrieval-augmented generation.

At a high level:

1. Input data is passed to an embedding model.
2. The model returns a vector of numbers.
3. Similar inputs produce vectors that are close together.
4. Search or ranking systems compare vectors to find related content.

Static word embeddings assign a single fixed vector to a token regardless of
surrounding context. Modern transformer models use self-attention to generate
dynamic, contextualized embeddings where word meanings adapt to sentence
context. See :ref:`ai-attention-mechanism`. For a complete mathematical derivation
of token embedding lookup, neural encoding, mean pooling, dimensionality projection,
and vector database retrieval, see :ref:`vector-pipeline-mechanics`.

.. _ai-attention-mechanism:

Attention Mechanism and Transformers
------------------------------------

The attention mechanism enables neural networks to dynamically focus on
relevant parts of an input sequence when processing each token. Prior to
attention, :doc:`recurrent architectures (such as RNNs, LSTMs, and GRUs) <recurrent_and_sequence_models>`
processed text strictly token by token, creating information bottlenecks over
long distances and preventing parallel training across GPUs.

In 2017, Google researchers published the seminal paper `"Attention Is All
You Need" <https://arxiv.org/abs/1706.03762>`__, introducing the **Transformer**
architecture. The Transformer eliminated recurrence entirely in favor of
**self-attention**, allowing every token to compare itself against every other
token simultaneously.

.. figure:: assets/attention-mechanism-overview.svg
   :alt: Three-stage overview of the attention mechanism: Stage 1 contrasts sentence context for
         the word bank; Stage 2 illustrates token-to-token attention scoring from bank to river;
         and Stage 3 links the 2017 Google paper to modern LLMs like ChatGPT, Claude, and Gemini.
   :align: center
   :width: 100%
   :class: topic-infographic

   Attention contextualizes ambiguous words, scores relevance across tokens, and powers modern foundation models.

Context Dependency and Polysemy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Natural language is polysemous: a single word often carries multiple distinct
definitions depending on the sentence in which it appears:

- In *"The bank of the river"*, the word **bank** refers to a geographic
  waterway shoreline.
- In *"Money in the bank"*, the word **bank** refers to a financial
  institution and depository vault.

Static word embeddings (such as Word2Vec or GloVe) assign a single static
vector to each dictionary token. Consequently, static vectors fail to distinguish
between different usages of the same word.

Self-attention solves polysemy by computing **contextualized embeddings**. As a
sentence passes through transformer layers, each token's representation is
continually updated by pulling in semantic features from neighboring words. In
*"The bank of the river"*, the token *bank* attends heavily to *river*,
infusing shoreline semantics directly into *bank*'s final representation.

Self-Attention Mechanics and Scoring
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Self-attention computes token-to-token compatibility through linear vector
projections. For each input token embedding :math:`X`, the model projects three
vectors using learned weight matrices:

- **Query (:math:`Q = X W_Q`)**: Represents what the current token is seeking
  or looking for.
- **Key (:math:`K = X W_K`)**: Represents what information the token offers to
  others.
- **Value (:math:`V = X W_V`)**: Represents the actual contextual payload or
  content of the token.

The compatibility between any pair of tokens is computed using the **Scaled
Dot-Product Attention** formula:

.. math::

   \text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V

.. figure:: assets/self-attention-token-scoring.svg
   :alt: Mathematical mechanics of self-attention: input embeddings project into Query, Key, and
         Value vectors; scaled dot products undergo softmax normalization; and attention weights
         multiply values to output context-enriched representations.
   :align: center
   :width: 100%
   :class: topic-infographic

   Scaled dot-product attention computes compatibility matrices to synthesize context-enriched vectors.

The calculation proceeds in four stages:

1. **Dot product compatibility (:math:`Q K^T`)**: The query vector of the focus
   token (e.g., *bank*) is multiplied by the key vector of every token in the
   sequence (*the*, *bank*, *of*, *the*, *river*). Higher dot products indicate
   stronger semantic affinity.
2. **Dimension scaling (:math:`\sqrt{d_k}`)**: Raw dot products are divided by
   the square root of the key dimension :math:`d_k`. This prevents values from
   growing excessively large at high dimensions, which would cause the softmax
   function to saturate and yield vanishingly small gradients.
3. **Softmax normalization**: A softmax function normalizes the scaled scores into
   a probability distribution where the attention weights sum to 1.0. In a toy
   example, *river* might receive more weight than *of* when updating the
   representation for *bank*; actual weights depend on the model and input.
4. **Weighted value aggregation**: The attention weights multiply each token's
   Value vector :math:`V`. The resulting sum produces a new, enriched vector
   :math:`Z_{\text{bank}}` that incorporates information from surrounding tokens for
   downstream generation.

The Transformer Revolution and Foundation Models
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The shift from recurrent neural networks to parallel self-attention was the
critical catalyst that enabled modern generative artificial intelligence:

- **Parallel training**: Unlike RNNs that process tokens sequentially,
  transformers process all sequence positions at once. This allowed pretraining
  to scale across massive GPU clusters and web-scale datasets.
- **Long-range dependency capture**: Self-attention connects any two tokens in a
  single computational step (:math:`O(1)` path length), preventing the
  catastrophic forgetting common in deep recurrent networks.
- **Foundation for modern LLMs**: Many current language models use Transformer
  components. Their architectures and attention implementations vary.

.. _ai-transformer-architecture:

Transformer Architecture and Sequence-to-Sequence Modeling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The canonical Transformer architecture consists of an **Encoder** stack and a **Decoder** stack,
designed originally for sequence-to-sequence translation (such as translating French
*"Je suis étudiant"* into English *"I am a student"*).

.. figure:: assets/transformer-architecture-deep-dive.svg
   :alt: Detailed Transformer architecture diagram illustrating Encoder and Decoder stacks, Multi-Head Attention mechanisms, Positional Encoding, and sequence-to-sequence machine translation matrix.
   :align: center
   :width: 100%
   :class: topic-infographic

   Full Transformer encoder-decoder architecture with Multi-Head Attention equations and sequence-to-sequence translation mechanics.

Key Mathematical Equations
^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Scaled Dot-Product Attention**:
   Computes query-key alignment scaled by key dimension :math:`d_k` to maintain stable
   variance and prevent vanishing gradients during softmax normalization:

   .. math::

      \text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V

   where :math:`Q` is the Query matrix, :math:`K` is the Key matrix, :math:`V` is the
   Value matrix, and :math:`d_k` is the projection dimensionality of the keys.

2. **Multi-Head Attention**:
   Rather than performing a single attention function, Multi-Head Attention projects
   queries, keys, and values :math:`h` times with independently learned linear
   projections :math:`W_i^Q, W_i^K, W_i^V`. This allows the model to jointly attend to
   information from different representation subspaces at different positions:

   .. math::

      \text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \text{head}_2, \dots, \text{head}_h) W^O

   where each head is computed as:

   .. math::

      \text{head}_i = \text{Attention}(Q W_i^Q, K W_i^K, V W_i^V)

   and :math:`W^O \in \mathbb{R}^{h d_v \times d_{\text{model}}}` is the output projection matrix.

Encoder-Decoder Flow
^^^^^^^^^^^^^^^^^^^^

* **Encoder Stack**: Composed of :math:`N` identical layers. Each layer contains:

  1. *Multi-Head Self-Attention*: Allows every input token to gather context from all
     other tokens in the source sequence simultaneously.
  2. *Add & Norm*: Residual connection :math:`x + \text{Sublayer}(x)` followed by
     Layer Normalization (:math:`\text{LayerNorm}`).
  3. *Feed-Forward Network (FFN)*: Two linear transformations with a non-linear activation
     (e.g., ReLU or GELU) applied independently to each position:
     :math:`\text{FFN}(x) = \max(0, x W_1 + b_1) W_2 + b_2`.
  4. *Add & Norm*: Second residual connection and layer normalization.

* **Decoder Stack**: Also composed of :math:`N` identical layers with an additional sublayer:

  1. *Masked Multi-Head Self-Attention*: Prevents positions from attending to subsequent
     future tokens (causal masking), ensuring predictions depend strictly on known generated tokens.
  2. *Multi-Head Cross-Attention*: Queries (:math:`Q`) arrive from the preceding decoder
     layer, while Keys (:math:`K`) and Values (:math:`V`) arrive directly from the output
     of the Encoder stack. This connects target sequence positions with full representations
     from the source sequence.
  3. *Feed-Forward Network (FFN)*: Applies position-wise non-linear feature expansion.
  4. *Linear & Softmax Projection*: Maps the final decoder hidden representations to
     vocabulary logits, producing probability distributions over the target vocabulary.

.. legacy-anchor:: when-to-use-transformers

Transformer Use Cases
^^^^^^^^^^^^^^^^^^^^^

* Sequence-to-sequence language translation (e.g., French to English).
* Autoregressive generative modeling and Large Language Models (LLMs).
* Long-range document summarization, question answering, and contextual reasoning.
* Multimodal representation tasks including vision transformers (ViT) and speech processing.

.. _ai-small-language-models:

Small Language Models (SLMs)
----------------------------

A **Small Language Model (SLM)** is a compact language model—typically ranging from
roughly 1 billion to 10 billion parameters—designed to run efficiently on local
hardware, edge devices, or low-cost inference servers. Rather than competing with
frontier models on broad encyclopedic recall, SLMs trade parameter scale for low
latency, predictable unit economics, and data locality.

* **Deployment footprint:** With 4-bit quantization, a 3B–8B SLM often fits in
  2–6 GB of RAM or VRAM, enabling local execution on developer laptops via
  :doc:`../ollama` or low-cost single-GPU API clusters.
* **How SLMs reach production quality:** Compact models achieve strong accuracy on
  narrow workflows through curated pretraining datasets,
  :ref:`knowledge distillation <ai-model-distillation>` from larger teacher models,
  and task-specific :ref:`LoRA fine-tuning <concept-lora>`.
* **Best-fit workloads:** Classification, structured entity extraction, routing,
  summarization, autocomplete, and privacy-sensitive offline processing. Reserve
  larger frontier models for open-ended synthesis and complex multi-step planning.

.. _ai-reasoning-models:

Reasoning Models and Test-Time Compute
--------------------------------------

A **reasoning model** is trained—typically using reinforcement learning over
verifiable tasks such as mathematics, code execution, and formal logic—to
allocate extra **test-time compute** before producing its final answer. Instead of
emitting a direct answer in one pass, the model generates an extended sequence of
intermediate reasoning tokens to decompose the problem, test hypotheses, and
catch contradictions.

* **Latency and cost profile:** Intermediate reasoning tokens count toward
  generation time and billed output tokens, increasing :ref:`TTFT <genai-pillar-production>`
  and per-request cost compared to standard instruction-tuned models.
* **Configurable reasoning effort:** Many reasoning APIs expose a reasoning-effort
  or thinking-budget parameter so applications can scale compute per task.
* **Routing guidance:** Use reasoning models for multi-step debugging, complex
  architectural analysis, code migration, and constraint satisfaction. Route
  simple lookups, formatting, and latency-sensitive chat turns to fast standard
  or small language models via a :ref:`model router <llm-gateway>`.

.. _ai-inference-and-speculative-decoding:

Inference and Speculative Decoding
----------------------------------

**Inference** is the runtime execution of a trained model to compute an output
from new input, without updating model weights. In autoregressive language models,
inference consists of a compute-bound **prefill** phase (processing all input
prompt tokens in parallel to populate the :ref:`KV cache <concept-kv-cache>`)
followed by a memory-bandwidth-bound **decode** phase (generating one output
token per forward pass).

Because loading billions of model weights from GPU high-bandwidth memory for each
single generated token limits decode throughput, production serving engines use
**speculative decoding** to generate multiple tokens per verification step:

1. **Draft:** A small, fast **draft model** (or lightweight draft head)
   autoregressively proposes :math:`K` candidate continuation tokens at low cost.
2. **Verify in parallel:** The larger **target model** scores all :math:`K`
   proposed tokens simultaneously in a single parallel forward pass—similar in
   cost to one verification step rather than :math:`K` sequential passes.
3. **Accept or resample:** Matching tokens are accepted immediately. At the
   first mismatch, the token is resampled from an adjusted target distribution
   and the remaining draft suffix is discarded.

Speculative decoding is **mathematically lossless**: the resulting token
distribution matches running the target model alone, while often delivering a
2× to 3× decode speedup when the draft model achieves a high acceptance rate
(such as in code completion, structured extraction, and grounded summarization).

Related Topics
--------------

* :doc:`quantization` covers 4-bit and 8-bit weight compression for compact serving.
* :doc:`distillation` covers training compact student models from larger teachers.
* :doc:`conversation_state` covers context windows, prompt caching, and compaction.
* :doc:`../production_deployment` covers vLLM, continuous batching, and GPU sizing.
