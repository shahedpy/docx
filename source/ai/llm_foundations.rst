.. _genai-foundations:
.. _llm-foundations:

========================================
Generative AI and LLM Foundations Guide
========================================

This guide provides a comprehensive, production-grounded reference for
Generative AI engineering, foundation model architecture, and LLM
systems design. It progresses from foundational mental models (the 13 core LLM
architectural principles) through the autoregressive inference pipeline to senior architectural
deep dives across enterprise scaling, evaluation, and security. To see the
mechanics in sequence, start with the :ref:`worked prompt walkthrough <llm-prompt-walkthrough>`.

.. figure:: assets/genai-architecture-core-pillars.svg
   :alt: Generative AI systems architecture covering six core pillars: LLM Fundamentals, RAG Architecture, Autonomous Agents, Model Evaluation, Fine-Tuning and Alignment, and Production Deployment.
   :align: center
   :width: 100%
   :class: topic-infographic

   The six core engineering pillars of Generative AI systems architecture.

.. contents:: Table of Contents
   :depth: 2
   :local:

---

.. _llm-foundations-13-questions:

Part I: 13 Core LLM Foundations and Architectural Principles
============================================================

In AI systems engineering, developers and architects must have solid,
first-principles mental models of how language models actually work before designing
advanced systems. These 13 foundational topics span three progressive tiers
and map directly to the four stages of the LLM inference pipeline: **Tokenize → Embed → Transform → Predict**.

.. figure:: assets/llm-foundations-inference-pipeline.svg
   :alt: 13 LLM foundations architectural roadmap mapping basic, intermediate, and advanced concepts across the four stages of the LLM pipeline: Tokenize, Embed, Transform, and Predict.
   :align: center
   :width: 100%
   :class: topic-infographic

   Curriculum progression: 13 foundational principles across 3 tiers and the 4 LLM pipeline stages.

---

Tier 1: Basic Foundations & Token Mechanics
-------------------------------------------

The basic tier establishes the fundamental mechanics of how textual inputs enter
the neural network, how memory is structured, and how attention replaced sequential recurrence.

1. Token Representation and Mechanics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Core Intuitive Answer
   :class: tip

   The smallest piece of text the model reads — a word, part of a word, or a single
   character. The model never sees words the way you do; it only sees **token IDs**,
   numbers the tokenizer assigned. Tokens are also the bill: you pay for every token
   that goes in (prefill prompt) and every token that comes out (decoding generation),
   so long prompts and long answers both cost you.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Models do not process raw ASCII or Unicode strings directly. An upstream **tokenizer**
splits text into discrete subword chunks using algorithms like Byte-Pair Encoding (BPE)
or WordPiece. Each unique subword maps to an integer index within a fixed vocabulary
matrix :math:`V` (typically 32,000 to 128,000 tokens in modern LLMs such as Llama 3 or GPT-4o).

.. code-block:: python

   # Conceptual Tokenization Mapping
   text = "strawberry"
   tokens = ["str", "aw", "berry"]  # Subword chunks
   token_ids = [4821, 1024, 7592]    # Indices into vocabulary matrix

.. figure:: assets/llm-tokenization-and-generation.svg
   :alt: Text is split into model-specific subword tokens, mapped to token IDs, processed by the model, and used to score candidate next tokens before one is selected.
   :align: center
   :width: 100%
   :class: topic-infographic

   Tokenization converts text into IDs; autoregressive decoding selects one next token at a time.

Tokens preserve whitespace, leading spaces, and capitalization (e.g., ``" Apple"`` and
``"Apple"`` map to different token IDs). 

Why This Matters in Practice:
  - **The Character Blindness Trap:** Engineers frequently encounter failures when asking LLMs questions like
    *"How many 'r's are in 'strawberry'?"* or struggle with reversing words. Because the self-attention
    heads compute interactions between token IDs (``["str", "aw", "berry"]``) rather than character-level
    arrays, the model lacks direct visibility into character composition.
  - **Unit Economics Currency:** Production LLM APIs charge per million tokens. Cost and latency
    scale directly with prompt length and completion length. System prompt optimization and prompt
    prefix caching are mandatory engineering skills to control unit costs.

---

2. Context Windows and Attention Limits
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For practical conversation history strategies, including sliding windows and
summaries, see :ref:`ai-context-window`.

.. admonition:: Core Intuitive Answer
   :class: tip

   The model's working memory for one call — every token it can see at once: your
   question, the conversation history, and anything retrieved. The model is **stateless**,
   so nothing is remembered between calls; the history must be re-sent every time.
   A bigger window holds more, but every token in it costs you, and stuffing it full
   does not make the model smarter.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Foundation models possess zero persistent internal memory between HTTP requests. The context
window represents the maximum sequence length :math:`N` (e.g., 8k, 128k, or 1M tokens) that
the model's positional embeddings (e.g., Rotary Position Embedding / RoPE) and attention matrices
can process in a single forward pass.

To simulate a continuous multi-turn dialogue, the client application must serialize and re-transmit
the entire conversational history (system prompt + user messages + assistant replies + tool outputs)
with every new prompt.

Why This Matters in Practice:
  - **"Lost in the Middle" Attention Degradation:** Large context windows (128k+) allow dumping hundreds
    of pages into the prompt, but LLM retrieval accuracy degrades significantly for tokens positioned
    in the middle 60% of the context window.
  - **KV Cache VRAM Footprint:** Serving long contexts consumes immense GPU VRAM. As context length
    grows, storing the Key and Value attention matrices for each token scales linearly (:math:`O(N)`),
    introducing prefill latency and throughput bottlenecks. Clean, dense context retrieved via RAG
    consistently outperforms bloated prompt stuffing.

---

3. Vector Embeddings and Vector Databases
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Core Intuitive Answer
   :class: tip

   An embedding turns text into a list of numbers that captures its meaning, so
   texts with similar meaning sit close together in that number space. A vector database
   stores those numbers and searches by **meaning**, not by keywords — it finds the
   closest matches by distance between numbers. That is what makes search by idea
   possible, instead of search by exact word.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
An embedding model (such as ``text-embedding-3-small`` or ``bge-large``) transforms variable-length
text into a fixed-length dense vector :math:`\mathbf{v} \in \mathbb{R}^d` (e.g., :math:`d = 768` or :math:`1536`).
The model maps semantic concepts into geometric space: queries and documents sharing topical intent
produce vectors with high cosine similarity:

.. math::

   \text{Cosine Similarity}(\mathbf{u}, \mathbf{v}) = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\| \|\mathbf{v}\|}

A **vector database** (e.g., Milvus, Qdrant, Pinecone, pgvector) indexes millions of high-dimensional
vectors using Approximate Nearest Neighbor (ANN) graph algorithms (such as Hierarchical Navigable
Small World / HNSW or Inverted File Index / IVF). It executes sub-10ms nearest-neighbor searches
by traversing proximity graphs rather than performing exhaustive :math:`O(N)` brute-force scans.

Why This Matters in Practice:
  - **Dense Semantic Matching vs Sparse Lexical Matching:** Vector search captures conceptual synonyms
    (e.g., searching "heart attack" retrieves "myocardial infarction"). However, pure vector search
    fails on exact SKU identifiers, serial numbers, and syntax symbols, requiring hybrid search
    fused with BM25.

---

4. Transformer Architecture and Self-Attention
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Core Intuitive Answer
   :class: tip

   The architecture behind every modern LLM, introduced in the 2017 paper *"Attention Is
   All You Need"*. Before it, models read text one word at a time and forgot the start by
   the end; the transformer reads the whole input at once, and its attention mechanism lets
   every word weigh which other words matter to it. That one change made long context and
   large models possible.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Prior to 2017, natural language processing relied on sequential recurrent architectures:
:doc:`Recurrent Neural Networks (RNNs), Long Short-Term Memory networks (LSTMs), and Gated Recurrent
Units (GRUs) <ai_engineering_concepts/recurrent_and_sequence_models>`. These models suffered from two fundamental limitations:

1. **Sequential Compute Bottleneck:** Processing token :math:`t` strictly required the hidden
   state :math:`h_{t-1}` from the previous step. This prevented parallel training across GPUs.
2. **Vanishing Gradients and Forgetting:** Information had to be squashed through a recurrent
   vector bottleneck, causing the network to forget earlier tokens across long sentences.

Vaswani et al. (2017) discarded recurrence entirely and introduced **Scaled Dot-Product Self-Attention**:

.. math::

   \text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V

Because attention calculates token interactions across all positions simultaneously, entire
documents can be ingested in parallel during pretraining. This enabled massive GPU parallelization,
unlocked power-law neural scaling laws, and gave birth to GPT, Llama, and modern generative AI.

---

Tier 2: Intermediate Generation, Grounding & Tool Calling
---------------------------------------------------------

The intermediate tier focuses on how models synthesize text, why they produce plausible errors,
how retrieval grounds answers in factual truth, and how function calls bridge text to code execution.

5. Autoregressive Generation and Sampling Dynamics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/llm-inference-five-stages-and-sampling.svg
   :alt: The 5-stage LLM output generation pipeline showing Tokenize, Token ID mapping, Embedding projection with RoPE, Transformer self-attention layers with KV cache, and Autoregressive Prediction with temperature decoding.
   :align: center
   :width: 100%
   :class: topic-infographic

   The 5-stage inference pipeline: autoregressive next-token prediction and temperature decoding.

.. admonition:: Core Intuitive Answer
   :class: tip

   In five stages: split the text into tokens, turn tokens into IDs, embed them into numbers,
   run them through the transformer layers, then predict the next token — **one token at a time**,
   until it stops. Temperature is not a stage; it is a decoding setting that tunes how bold each
   pick is. The model never fetches an answer — it writes one, token by token.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Generating a completion involves five discrete pipeline stages:

1. **Tokenize:** The raw text prompt is partitioned into subword tokens by the tokenizer.
2. **Turn Tokens into IDs:** Subwords are looked up in the vocabulary table and mapped to integer IDs.
3. **Embed:** Token IDs index a weight matrix to yield continuous dense embedding vectors :math:`e_i`,
   one row per input token. The model encodes ordering with its positional method,
   such as rotary position embeddings (RoPE) applied to queries and keys in attention.
4. **Transform Layers:** The vectors pass through a model-specific stack of layers.
   Causal self-attention mixes information across permitted positions. Feed-forward
   sublayers update each position independently.
5. **Predict Next Token (Autoregressive Loop):** The output head projects the final hidden state through an
   unembedding matrix to produce raw vocabulary logits :math:`z \in \mathbb{R}^{|V|}`. Softmax converts
   logits into a probability distribution over all possible next tokens:

   .. math::

      P(w_i) = \frac{\exp(z_i / T)}{\sum_j \exp(z_j / T)}

   A single token is sampled from this distribution, appended to the prompt, and fed back into
   the model to generate the subsequent token. This loop repeats until the model emits an
   end-of-sequence token (e.g., ``<|endoftext|>``) or reaches the max token limit.

Decoding Dynamics: Temperature is a Setting, Not a Stage
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
- **Greedy decoding:** Chooses the highest scoring eligible token. Some APIs expose
  this as temperature zero. Use the API's greedy mode or preset rather than dividing by zero.
- **Temperature during sampling:** For :math:`T > 0`, divide logits by :math:`T`
  before softmax. A smaller temperature sharpens the distribution. A larger one
  flattens it and gives lower-scoring candidates more probability. See
  :ref:`ai-temperature-and-sampling` for the interaction with top-p and top-k.

.. _llm-prompt-walkthrough:

Worked Example: From Prompt to Next Token
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Follow the prompt ``The kettle began to`` through a dense, decoder-only
transformer. The pieces, IDs, vector coordinates, and logits below are made-up
values for a small example. A real tokenizer, chat template, and model determine
what actually enters the network.

**1. From text to token vectors.** Suppose the tokenizer produces ``"The"``,
``" kettle"``, ``" began"``, and ``" to"``, with IDs ``[11, 47, 28, 9]``.
A token can contain a whole word, a word fragment, punctuation, whitespace,
or bytes, depending on the tokenizer. ID ``47`` selects a learned row from the
input embedding table. Its numeric value carries no distance or meaning on its
own. Each row has the model's hidden width. The four rows form a sequence of
four vectors, and later layers make each vector depend on its context.

.. figure:: assets/llm-prompt-embedding-lookup.svg
   :name: llm-prompt-embedding-lookup
   :alt: A toy tokenizer assigns four IDs to the kettle prompt. ID 47 selects the embedding row for the token with a leading space before kettle.
   :align: center
   :width: 100%
   :class: topic-infographic

   Token IDs are addresses in the learned input embedding table.

Position lets the model distinguish different orders of the same tokens.
Some models add position vectors to input embeddings. Models that use RoPE
instead rotate query and key coordinates inside attention. The embedding
lookup itself is still the same wherever a particular ID occurs.

**2. Through the transformer blocks.** At the final prompt position (``" to"``),
each attention head compares that position's **query** with **keys** at permitted
positions. For full causal attention those are the current and earlier positions.
The head scales and masks the scores, applies softmax, then combines the
corresponding **value** vectors using those weights. The weights describe that
head's mixture for a single layer and position. A large weight alone does not
explain the final prediction. See :ref:`genai-pillar-llm-fundamentals` for the
attention equations.

A feed-forward network (FFN) transforms each position's vector independently
using the same sublayer weights at every position. A typical dense FFN expands
the vector, applies a nonlinearity (sometimes with a gate), and projects back to
the hidden width. Attention has already mixed context into the vector the FFN
receives. In the pre-normalization block shown below, both sublayers add an
update to their input through a residual connection. The identity path helps
gradients propagate during training, although an update can still change or
cancel earlier features. The block pattern repeats with its own weights at each
layer in a typical transformer. Layer count, width, and learned behavior vary by
model. There is no universal assignment of grammar or meaning to specific layers.

.. figure:: assets/llm-prompt-residual-block.svg
   :name: llm-prompt-residual-block
   :alt: A pre-normalization transformer block adds a causal attention update and then a per-position feed-forward update to the residual stream.
   :align: center
   :width: 100%
   :class: topic-infographic

   Attention mixes positions. The feed-forward network changes each position's features.

**3. Score the vocabulary and pick one ID.** The output head projects the final
hidden vector at ``" to"`` to one raw logit per vocabulary ID. A logit can be
negative. Softmax normalizes the scores across eligible tokens. For this
calculation, restrict them to three continuations. Logits :math:`\ln 4`,
:math:`\ln 2`, and
:math:`0` give probabilities :math:`4/7`, :math:`2/7`, and :math:`1/7` at
:math:`T=1`. With top-p set to 0.8, the first two candidates reach the threshold
(:math:`6/7`). After renormalization, the sampler draws with probabilities
:math:`2/3` and :math:`1/3` respectively. Greedy decoding instead chooses the
highest scoring valid token. In the same toy example, lowering temperature
from 1 to 0.5 raises the top probability from 4/7 to 16/21 before filtering.
For decoding controls and their limits, see
:ref:`ai-temperature-and-sampling`.

.. figure:: assets/llm-prompt-sampling.svg
   :name: llm-prompt-sampling
   :alt: Three toy logits become probabilities of four sevenths for whistle, two sevenths for boil, and one seventh for hiss. With top-p 0.8 only whistle and boil remain, with sampling probabilities of two thirds and one third.
   :align: center
   :width: 100%
   :class: topic-infographic

   Top-p sampling keeps the smallest leading group that reaches the probability threshold, then renormalizes the group.

**4. Append and repeat.** Suppose the selected ID decodes to ``" whistle"``.
The next prediction is conditioned on ``The kettle began to whistle``. The
server appends the ID directly to the sequence. It can decode and stream text
as tokens arrive without tokenizing the full prefix again. The loop ends when
it encounters an end token, another configured stop condition, or an output
limit. One generation step selects one token in ordinary decoding. A word may
span several tokens, and runtimes can use optimizations such as speculative decoding.

.. figure:: assets/llm-prompt-prefill-decode.svg
   :name: llm-prompt-prefill-decode
   :alt: Prefill processes four prompt IDs and emits the first token. Each later decode step reads earlier key and value pairs and adds one new pair for the token it consumes.
   :align: center
   :width: 100%
   :class: topic-infographic

   Prefill gives the first prediction. Later steps reuse earlier projections.
   Hover over or focus the diagram to trace the output-to-input arrows.

During **prefill**, the runtime can process prompt positions in parallel within
a layer under the causal mask. It stores their per-layer keys and values and
uses the last prompt position to score the first continuation. In ordinary
**decode**, the most recently emitted ID goes through the model to score the
next ID. The cache grows when that token is processed. Each full-attention
decode step still reads prior keys and values, and its attention work grows
with the retained prefix. See :ref:`concept-kv-cache` for the memory trade-off.

.. list-table:: What the inference loop explains in practice
   :name: llm-inference-practical-effects
   :header-rows: 1
   :widths: 31 69

   * - What you observe
     - What to measure or check
   * - API usage is reported in tokens
     - Inspect input and output token counts for the actual model and chat
       template. Billing rules vary by provider.
   * - The same prompt may vary
     - Sampling can choose different continuations. Greedy decoding reduces this
       source of variation. Backend or model changes can still affect results.
   * - Long prompts or replies take longer
     - Separate time to first token from time between output tokens. Queueing
       and prompt processing affect the former. Longer replies take more decode steps.
   * - Confident text can be wrong
     - A likely continuation is not factual verification. Check claims against
       evidence, and use retrieval or tools when the application needs them.
   * - Early turns can disappear
     - The model only sees what the application keeps or retrieves within its
       context budget. See :ref:`ai-context-window`.
   * - A chat can remember a detail
     - Ordinary inference reads the trained weights without updating them.
       In-context examples and app-managed history can change the next request.
       Fine-tuning updates parameters in a separate process.

For primary references, see the original `Transformer paper
<https://arxiv.org/abs/1706.03762>`__ and the Transformers documentation on
`generation settings <https://huggingface.co/docs/transformers/main_classes/text_generation>`__
and `KV cache strategies <https://huggingface.co/docs/transformers/kv_cache>`__.

---

6. Hallucination Causes and Mitigation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Core Intuitive Answer
   :class: tip

   A fluent, confident answer that is wrong. The model predicts the most likely next text — it
   does not recall facts from a database — so it can invent names, dates, and quotes that sound
   completely real. It happens most when the question is outside what the model was trained on,
   and no amount of confidence in the tone means it is right.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Because language models are trained via cross-entropy loss to minimize next-token prediction error
on text corpora, they optimize for **grammatical plausibility and stylistic coherence**, not factual
verification against an underlying relational truth database.

When prompted on topics outside their training distribution, ambiguous prompts, or complex multi-hop
reasoning, the attention heads select tokens that sound syntactically natural within that semantic
context. This produces confident citations of non-existent legal cases, fabricated Python library
methods, or plausible historical dates. Confidence in LLM text generation is purely stylistic,
not an indicator of truth.

---

7. Contextual Grounding and Attribution
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Core Intuitive Answer
   :class: tip

   Giving the model real sources to answer from, instead of letting it guess from memory.
   A grounded answer can be checked against its source; an ungrounded one can only be believed.
   This matters because of the **knowledge cutoff** — the date the model's training stops — after
   which it knows nothing new unless you give it fresh information. Retrieval is the usual fix:
   the model reads the passage first, then answers from it, and the source travels with the answer.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Grounding converts an open-ended generative task into a **reading comprehension and extraction task**.
Instead of relying on the model's static parametric memory, the application injects verified factual
evidence directly into the prompt context alongside strict negative conditioning:

.. code-block:: text

   You are an assistant. Answer the user query strictly using the provided source context below.
   If the answer is not directly stated in the context, respond: "I cannot find this information in the sources."
   Do not extrapolate or assume facts outside the text.

   [SOURCE CONTEXT]:
   ... verified passages with document IDs and page numbers ...

   [USER QUESTION]: ...

Grounding establishes verifiable provenance: answers can cite specific paragraph anchors, and
hallucination rates drop dramatically because the model's attention is constrained to explicit tokens.

---

8. Retrieval-Augmented Generation (RAG) Architecture
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Core Intuitive Answer
   :class: tip

   **Retrieval-Augmented Generation**: instead of asking the model from memory, you search
   your own documents first and hand it the relevant passages, so it answers from your data.
   Use it whenever the answer lives in your documents and not in the model's training — company
   docs, your notes, anything the model was never trained on. The retrieved passages also make
   the answer checkable, because the source is right there.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
RAG decouples external knowledge storage from model parameter weights:

1. **Ingestion & Indexing:** Enterprise documents (PDFs, Confluence, databases) are split into
   chunks and indexed in a hybrid store (vector embeddings + BM25 sparse index).
2. **Retrieval:** When a user asks a question, the retrieval engine fetches the top-:math:`K` most
   relevant chunks.
3. **Generation:** The retrieved chunks are formatted into the LLM prompt, and the model synthesizes
   a response grounded in the provided evidence.

When to Use RAG vs Fine-Tuning:
  - **Use RAG when:** Information is private, updates frequently (daily inventory, news), requires
    page-level citations, or must comply with strict role-based access control (RBAC).
  - **Use Fine-Tuning when:** Teaching the model a specialized output syntax (e.g., custom DSL,
    strict JSON schema), adopting a niche brand tone, or improving instruction-following efficiency.

---

9. Tool Calling and Function Calling Schemas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Core Intuitive Answer
   :class: tip

   The model asking your code to run a function, with arguments — instead of answering in words.
   The model decides which tool to use and what to pass, from the tool's name, description, and
   argument schema; your application runs it and feeds the result back. A tool call is a **request,
   not a result** — the answer only comes after your code executes it.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Models cannot execute bash commands, execute SQL queries, or browse the web natively. In tool
calling (function calling), the host application provides the LLM with JSON Schema definitions
describing available functions.

When a query requires external action, the model pauses text generation and outputs a structured
JSON payload:

.. code-block:: json

   {
     "name": "lookup_customer_order",
     "arguments": {
       "order_id": "ORD-94812",
       "include_tracking": true
     }
   }

The host application intercepts this request, validates the parameters against a Pydantic model,
executes the function in a sandboxed runtime, and appends the result to the context window with
``role: "tool"``. The model then reads this result and generates the final user-facing response.

---

Tier 3: Advanced Systems Architecture, Protocols & Governance
-------------------------------------------------------------

The advanced tier transitions from isolated prompts to interconnected agentic systems, open
protocols (MCP), enterprise application design, and real-time safety guardrails.

10. Autonomous Agents and Decision Loops
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Core Intuitive Answer
   :class: tip

   A model plus tools, working in a loop toward a goal. The model decides what to do next,
   your code runs the tools, and the results come back to the model until the goal is done or
   a limit is hit. An agent is not a smarter model — **it is a model with hands**, and the
   loop, the tools, and the stop condition are what make it an agent.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
An autonomous agent wraps a foundation model inside an iterative execution loop (such as the
ReAct pattern: Reasoning + Acting):

.. code-block:: text

   User Goal ──► [Thought: analyze state] ──► [Action: call tool] ──► [Observation: inspect output]
                       ▲                                                      │
                       └─────────────────── [Goal Satisfied?] ◄───────────────┘
                                                  │ (Yes)
                                                  ▼
                                            Final Output

Key Architectural Subsystems:
  1. **The Reasoning Loop:** Evaluates current environment state against the target objective.
  2. **Tool Execution Layer:** Deterministic sandboxed execution of APIs, databases, and code interpreters.
  3. **Memory Subsystems:** Working context memory (active scratchpad) + episodic long-term memory (vector DB).
  4. **Stop Conditions & Circuit Breakers:** Deterministic termination criteria (:math:`\text{max\_steps} \le 10`,
     token budgets, repeated action hash detection) to prevent infinite loops and runaway compute costs.

---

11. Model Context Protocol (MCP)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/mcp-connectivity-paradigm.svg
   :alt: Model Context Protocol architecture showing the M times N integration problem without MCP (10 apps times 100 tools = 1,000 integrations) versus M plus N with MCP (10 apps plus 100 tools = 110 clean connections) and the deterministic tool calling lifecycle.
   :align: center
   :width: 100%
   :class: topic-infographic

   Model Context Protocol (MCP): solving the M × N integration fragmentation with standardized JSON-RPC 2.0.

.. admonition:: Core Intuitive Answer
   :class: tip

   The **Model Context Protocol** — one standard way for AI applications to call tools.
   Without it, every application wires every tool by hand: **10 apps × 100 tools = 1,000 integrations**.
   With it, each app and each tool connects once: **10 + 100 = 110**. The protocol defines
   how tools are listed, described, and called, so any app can use any server's tools without custom code.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Before MCP, every AI framework (LangChain, LlamaIndex, Semantic Kernel) and every AI client
(Cursor, Claude Desktop, Antigravity) required bespoke integration code for every external tool
or database.

Anthropic open-sourced the Model Context Protocol (MCP) as a vendor-neutral standard built
on JSON-RPC 2.0. MCP decouples clients from servers:
- **MCP Clients:** Host applications that orchestrate models (IDEs, agent runtimes, web apps).
- **MCP Servers:** Lightweight services that expose three standardized primitives:

  1. **Tools:** Executable routines with side effects (e.g., executing SQL, writing files).
  2. **Resources:** Read-only data endpoints (e.g., database schemas, system logs).
  3. **Prompts:** Parameterized, reusable prompt templates designed by the tool author.

- **Transports:** Operates over standard input/output (``stdio``) for local tools or Server-Sent
  Events (``SSE``) for remote cloud tools.

---

12. Foundation Models vs. Production AI Applications
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/model-vs-application-architecture.svg
   :alt: Model vs Application architecture showing the bare text-predicting model kernel wrapped by the production application stack, including hybrid RAG, context memory, tool runtimes, dual-perimeter guardrails, and systematic evaluation loops.
   :align: center
   :width: 100%
   :class: topic-infographic

   Model vs. application boundary: the bare prediction kernel wrapped by production infrastructure and guardrails.

.. admonition:: Core Intuitive Answer
   :class: tip

   The model predicts text — that is all it does. The application is everything around it:
   the retrieval, the tools, the memory, the interface, the guardrails. You never ship a bare
   model; you ship an application, and most of what users judge — **speed, accuracy, safety** —
   lives in the application, not the model.

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
In enterprise system design, architects must recognize that the model
is merely a stateless mathematical compute kernel:

.. list-table:: Architectural Boundary: Model vs Application
   :header-rows: 1
   :widths: 25 35 40

   * - Dimension
     - The Bare Foundation Model
     - The Production AI Application
   * - Primary Function
     - Autoregressive next-token prediction
     - Goal achievement, user experience, and business logic
   * - State & Memory
     - Stateless; zero memory between calls
     - Session state, episodic vector memory, user preferences
   * - Knowledge Boundary
     - Frozen at pretraining knowledge cutoff
     - Real-time enterprise data via hybrid RAG retrieval
   * - Real-World Action
     - Emits textual function request tokens
     - Sandboxed tool execution, API calls, and DB transactions
   * - Quality & Safety
     - Prone to hallucination and prompt injection
     - Dual-perimeter guardrails, Pydantic schema validation, evals
   * - User Perception
     - Raw latency (prefill + decoding)
     - Streaming SSE tokens, semantic caching, responsive UI

---

13. Guardrails, Safety, and Systematic Evaluation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Core Intuitive Answer
   :class: tip

   **Guardrails** are checks that keep the model safe and on-topic — filtering what goes in
   and what comes out, and blocking actions that should need a human. **Evaluation** measures
   answers against expected ones on a test set, so you know whether the system actually works
   instead of guessing from a few good-looking replies. **Guardrails protect users; evaluation
   protects you from shipping a system that only looked good in a demo.**

Technical & Architectural Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Dual-Perimeter Guardrails (Real-Time Protection)
  - **Input Perimeter:** Evaluates user prompts before they reach the model. Detects adversarial
    prompt injections (jailbreaks), redacts Personally Identifiable Information (PII/tokens),
    and enforces tenant rate limits and topic boundaries.
  - **Output Perimeter:** Intercepts model generation before it is rendered to the user. Validates
    structured JSON against Pydantic schemas, runs factual consistency checks against retrieved
    context (hallucination blocking), filters toxic language, and halts dangerous state actions
    requiring Human-in-the-Loop (HITL) approval.

Systematic Model Evaluation (Offline & Continuous Benchmarking)
  - **Golden Test Sets:** 200–500 curated input-output test pairs covering happy paths, multi-hop
    reasoning, out-of-domain edge cases, and adversarial attacks.
  - **The RAG Triad Metrics:**
    - *Faithfulness (Groundedness):* Are all generated atomic claims substantiated by retrieved context?
    - *Context Relevance / Precision:* Are the retrieved passages focused on the query without distracting noise?
    - *Answer Relevance:* Does the completion directly address the user's intent?
  - **LLM-as-a-Judge Bias Mitigation:** Automates rubric scoring using frontier models while actively
    countering position bias (swapping A/B choices), verbosity bias, and self-enhancement bias.

---

Part II: Senior Architectural Pillars & Mathematical Deep Dives
===============================================================

Once foundational mechanics are established, production systems engineering requires deep mastery of
quantitative architecture: KV cache memory footprint, high-dimensional rotary embeddings,
hybrid rank fusion math, parameter-efficient fine-tuning (LoRA/QLoRA), alignment (DPO),
and production serving infrastructure.

---

.. _genai-pillar-llm-fundamentals:

Pillar 1: Advanced LLM Fundamentals & GPU VRAM Mechanics
--------------------------------------------------------

.. figure:: assets/genai-llm-fundamentals.svg
   :alt: LLM inference mechanics illustrating subword tokenization, continuous embeddings, self-attention with KV cache memory reuse, and temperature top-p sampling dynamics.
   :align: center
   :width: 100%
   :class: topic-infographic

   Inference mechanics: tokenization, embedding projection, self-attention KV caching, and sampling.

Core Architectural Mechanics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Continuous Embeddings & Rotary Position Embeddings (RoPE):**
   Token IDs index a weight matrix to produce dense vectors :math:`e_i \in \mathbb{R}^d`
   (e.g., :math:`d = 4096`). Modern models replace absolute positional encodings with
   **Rotary Position Embedding (RoPE)**, which rotates query and key vectors in complex 2D
   subspaces:

   .. math::

      \langle R_{\Theta, m}^d q, R_{\Theta, n}^d k \rangle = g(q, k, m - n)

   RoPE encodes relative token distance rather than absolute position, providing superior
   context-window length extrapolation.

2. **Self-Attention and Key-Value (KV) Cache:**
   Scaled dot-product attention computes interactions across all tokens:

   .. math::

      \text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V

   With a **KV cache**, a decode step computes :math:`Q`, :math:`K`, and :math:`V`
   for the newly processed token. The step reuses the keys and values of the
   retained prefix. For full attention and fixed head width, the attention
   work per layer is linear in the retained length :math:`N`. Recomputing
   attention for the entire prefix instead costs quadratic work per layer.

   KV cache memory consumption per sequence is calculated as:

   .. math::

      \text{Memory}_{\text{KV}} = 2 \times 2 \times n_{\text{layers}} \times n_{\text{kv\_heads}} \times d_{\text{head}} \times \text{seq\_len} \times \text{batch\_size} \quad (\text{bytes})

   To reduce this footprint, modern architectures transition from Multi-Head Attention (MHA)
   to **Grouped-Query Attention (GQA)**, sharing key-value heads across multiple query heads.

Architectural Principles & Production Scenarios
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario: KV Cache VRAM Calculation for 70B Model at 128k Context**

  *Analysis:*
  Using Llama 3 70B as the benchmark: :math:`n_{\text{layers}} = 80`, :math:`n_{\text{kv\_heads}} = 8` (using GQA with 8 KV heads instead of 64 query heads), :math:`d_{\text{head}} = 128`, 16-bit precision (2 bytes per parameter), batch size = 1, context length = 131,072 tokens:

  .. math::

     \text{Bytes} = 2 \times 2 \times 80 \times 8 \times 128 \times 131,072 \times 1 \approx 42.95 \text{ GB}

  Even with GQA, serving a single sequence at 128k context requires ~43 GB of VRAM solely for the KV cache, excluding model weights (~140 GB in FP16). In production, this necessitates multi-GPU tensor parallelism and memory paging systems like vLLM PagedAttention.

---

.. _genai-pillar-rag:

Pillar 2: Retrieval-Augmented Generation (RAG) Systems
------------------------------------------------------

.. figure:: assets/genai-rag-pipeline.svg
   :alt: RAG pipeline architecture showing document chunking, parallel dense vector and BM25 sparse retrieval, Reciprocal Rank Fusion, and cross-encoder reranking.
   :align: center
   :width: 100%
   :class: topic-infographic

   Production RAG architecture: document chunking, parallel hybrid retrieval, RRF, and cross-encoder reranking.

Core Architectural Mechanics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Chunking Strategies:**
   - **Fixed-size with overlap:** Simple (e.g., 512 tokens with 50-token stride), but cuts sentences and breaks tabular schemas.
   - **Recursive character splitting:** Splits hierarchically on paragraphs (`\n\n`), sentences (`\n`), and punctuation to preserve semantic boundaries.
   - **Semantic chunking:** Computes cosine distance between consecutive sentence embeddings; splits when distance exceeds a percentile threshold.
   - **Parent-Document / Small-to-Big Retrieval:** Indexes small child chunks (128 tokens) for fine-grained embedding vector matching, but returns the larger parent chunk (1024 tokens) or complete section to the LLM prompt.

2. **Vector Indexing (HNSW vs IVF):**
   - **Hierarchical Navigable Small World (HNSW):** Multi-layer proximity graph with logarithmic :math:`O(\log N)` greedy search. Delivers sub-10ms search with >95% recall, but requires high RAM consumption.
   - **Inverted File Index (IVF):** Partitions vector space into Voronoi cells via k-means. Faster build times and lower RAM footprint, but lower recall on boundary vectors.

3. **Hybrid Search (Dense + Sparse Fusion):**
   Dense vector embeddings excel at semantic intent and conceptual paraphrasing, but fail
   on exact keyword matches, SKU numbers, variable identifiers, and legal jargon.
   Sparse retrieval (BM25 or SPLADE) provides exact term-frequency matching.

   The standard production method for combining their ranks is **Reciprocal Rank Fusion (RRF)**:

   .. math::

      \text{RRF\_score}(d \in D) = \sum_{m \in M} \frac{1}{k + r_m(d)}

   where :math:`M` is the set of retrieval systems (dense and sparse), :math:`r_m(d)` is the rank
   of document :math:`d` in system :math:`m`, and :math:`k` is a smoothing constant (typically :math:`60`).
   RRF does not require score normalization between fundamentally incompatible scale distributions.

4. **Cross-Encoder Reranking:**
   Bi-encoders compute vector embeddings for queries and documents independently (:math:`O(1)` vector comparison).
   Cross-encoders feed the query and document together through full transformer self-attention
   (`[CLS] Query [SEP] Document [SEP]`), modeling all token-level cross-interactions.
   In a production two-stage pipeline, fast bi-encoder/hybrid search fetches the top 50 candidates,
   and a cross-encoder (e.g., Cohere Rerank, BGE-Reranker) rescores and extracts the top 3–5 chunks.

Architectural Principles & Production Scenarios
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario: Reciprocal Rank Fusion vs. Weighted Linear Score Combination**

  *Analysis:*
  Dense vector similarity (cosine distance bounded :math:`[-1, 1]`) and BM25 scores (unbounded positive floats dependent on document length and term frequency) have non-comparable distributions. Linear weighting (:math:`\alpha \cdot S_{\text{dense}} + (1-\alpha) \cdot S_{\text{sparse}}`) requires calibrated min-max normalization that drifts as corpus distribution shifts. RRF relies purely on ordinal rank positions, making it robust, distribution-agnostic, and parameter-free.

---

.. _genai-pillar-agents:

Pillar 3: Autonomous AI Agents & Protocol Contracts
---------------------------------------------------

.. figure:: assets/genai-autonomous-agents.svg
   :alt: Autonomous agent architecture showing the ReAct reasoning loop, tool execution layer, memory subsystems, and Model Context Protocol integration.
   :align: center
   :width: 100%
   :class: topic-infographic

   Autonomous agent architecture: ReAct cycle, deterministic tool calling, memory, and MCP.

Architectural Principles & Production Scenarios
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario: Preventing Infinite Reasoning Loops in Autonomous Agents**

  *Analysis:*
  1. **Strict Circuit Breakers:** Enforce maximum step limits (e.g., `max_iterations = 10`) and cumulative token budgets per task.
  2. **Loop Detection State Machine:** Track state hash fingerprints of `(tool_name, tool_arguments)`. If an agent invokes the identical tool with identical parameters twice consecutively, trigger a synthetic user injection prompting the agent to explain why it is repeating the action or to try an alternative strategy.
  3. **Human-in-the-Loop (HITL) Escalation:** Route execution to human supervisors when confidence falls below a threshold or when executing high-risk state changes (e.g., deleting records, sending emails).

---

.. _genai-pillar-evals:

Pillar 4: Model Evaluation (Evals) & RAG Triad
----------------------------------------------

.. figure:: assets/genai-evaluation-and-metrics.svg
   :alt: LLM evaluation pipeline illustrating golden dataset curation, LLM-as-a-judge scoring rubrics, and the RAG Triad metrics of Faithfulness, Context Precision, and Context Recall.
   :align: center
   :width: 100%
   :class: topic-infographic

   Automated evaluation pipeline: golden test datasets, LLM-as-a-judge, and RAG Triad metrics.

Core Architectural Mechanics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **LLM-as-a-Judge & Systematic Bias Mitigation:**
   Frontier models (GPT-4o, Claude 3.5 Sonnet) evaluate system outputs against explicit rubrics.
   To make LLM judges reliable, you must mitigate three systematic biases:
   - **Position Bias:** Judges favor option A over option B in pairwise evaluations. *Fix:* Run pairwise evaluations twice with swapped positions (A/B then B/A); score as a tie if outcomes contradict.
   - **Verbosity Bias:** Models favor longer, wordy answers regardless of accuracy. *Fix:* Explicitly instruct the rubric to penalize filler text and reward concise factual density.
   - **Self-Enhancement Bias:** Models score outputs from their own model family higher. *Fix:* Use cross-family judges (e.g., use Claude to grade GPT outputs, and vice versa).

2. **The RAG Triad Mathematical Definitions:**
   - **Faithfulness (Groundedness):** Measures factual consistency against retrieved context:

     .. math::

        \text{Faithfulness} = \frac{|\text{Supported Atomic Claims}|}{|\text{Total Generated Claims}|}

   - **Context Recall:** Did the retrieval system fetch all necessary ground-truth facts?

     .. math::

        \text{Context Recall} = \frac{|\text{Ground Truth Claims Retrieved}|}{|\text{Total Ground Truth Claims}|}

   - **Context Precision:** Measures the signal-to-noise ratio in retrieval ranking (NDCG or MRR of relevant chunks).

---

.. _genai-pillar-fine-tuning:

Pillar 5: Fine-Tuning, LoRA & Alignment
---------------------------------------

.. figure:: assets/genai-fine-tuning-and-alignment.svg
   :alt: Fine-tuning and alignment architecture showing the RAG vs fine-tuning decision matrix, LoRA adapter decomposition, and preference alignment via DPO.
   :align: center
   :width: 100%
   :class: topic-infographic

   Model adaptation: RAG vs fine-tuning decision rules, LoRA adapter decomposition, and DPO alignment.

Core Architectural Mechanics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Low-Rank Adaptation (LoRA & QLoRA):**
   Full parameter fine-tuning modifies all weights :math:`W_0 \in \mathbb{R}^{d \times k}`, requiring massive GPU VRAM
   for optimizer states (Adam stores 8 bytes per parameter).
   **LoRA** freezes :math:`W_0` and decomposes weight updates into two low-rank matrices:

   .. math::

      \Delta W = B \cdot A, \quad B \in \mathbb{R}^{d \times r}, \; A \in \mathbb{R}^{r \times k}, \; r \ll \min(d, k)

   The forward pass computes:

   .. math::

      h = W_0 x + \frac{\alpha}{r} (B A x)

   where :math:`r` is the rank (typically :math:`8` or :math:`16`) and :math:`\alpha` is a scaling constant.
   This trains less than 1% of the model parameters.
   **QLoRA** quantizes base weights :math:`W_0` to 4-bit NormalFloat (NF4), adds double quantization, and uses
   paged optimizers, allowing 70B models to be fine-tuned on a single 48GB GPU.

2. **Preference Alignment: DPO vs RLHF:**
   - **RLHF (Reinforcement Learning from Human Feedback):** Trains a separate reward model on human pairwise preferences (:math:`y_w \succ y_l`), then optimizes the policy model using Proximal Policy Optimization (PPO) with a KL-divergence penalty. Known for training instability and high compute overhead.
   - **DPO (Direct Preference Optimization):** Directly expresses the reward function in terms of the optimal policy:

     .. math::

        \mathcal{L}_{\text{DPO}}(\pi_\theta; \pi_{\text{ref}}) = -\mathbb{E}_{(x, y_w, y_l)} \left[ \log \sigma \left( \beta \log \frac{\pi_\theta(y_w | x)}{\pi_{\text{ref}}(y_w | x)} - \beta \log \frac{\pi_\theta(y_l | x)}{\pi_{\text{ref}}(y_l | x)} \right) \right]

     DPO bypasses the reward model and RL loop entirely, optimizing preferences via a stable binary cross-entropy loss directly on prompt-response pairs.

---

.. _genai-pillar-production:

Pillar 6: Production Engineering, Streaming & Caching
-----------------------------------------------------

.. figure:: assets/genai-production-engineering.svg
   :alt: Production GenAI serving architecture showing Server-Sent Events streaming, prompt prefix and semantic caching, model routing triage, and safety guardrails.
   :align: center
   :width: 100%
   :class: topic-infographic

   Production serving: latency streaming, dual-layer caching, smart model routing, and safety filters.

Core Architectural Mechanics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Latency Profiling (TTFT vs TPOT):**
   - **Time to First Token (TTFT):** The time taken to process the input prompt (prefill phase). Prefill is compute-bound and executed in parallel across all prompt tokens.
   - **Time per Output Token (TPOT):** The time taken to generate each subsequent token (decoding phase). Decoding is memory-bandwidth bound.
   - **Server-Sent Events (SSE):** Streaming tokens over chunked HTTP connections delivers perceived latency in the 200–300ms range, even if complete generation takes 5 seconds.

2. **Dual-Layer Caching (Semantic & Prompt Caching):**
   - **Semantic Caching:** Hashes query embeddings and performs similarity lookup against a vector store (e.g., Redis). If cosine similarity exceeds :math:`0.96`, returns the cached completion instantly (0ms LLM computation, 100% cost reduction).
   - **Prompt Prefix Caching:** Modern LLM runtimes (vLLM, Anthropic, OpenAI) cache the KV states of identical prompt prefixes across requests (system prompts, tool definitions, few-shot examples). Subsequent requests sharing that prefix skip the prefill computation, reducing TTFT by up to 80% and slashing prompt token cost.

---

Part III: Scenario-Based System Design & Production Triage Matrix
=================================================================

The following table summarizes common scenario-based system design challenges and production triage solutions in enterprise
GenAI engineering:

.. list-table:: Scenario-based GenAI System Design & Triage Matrix
   :header-rows: 1
   :widths: 22 28 50

   * - Scenario / Symptom
     - Root Cause
     - Recommended Engineering Solution
   * - High TTFT (>3s) on enterprise RAG
     - Ingestion of 30+ unranked chunks bloating prefill context
     - Add cross-encoder reranker to prune prompt to top 3–5 chunks; enable prompt prefix caching on system prompt.
   * - Model hallucinates nonexistent APIs
     - Base model knowledge cutoff or out-of-domain library
     - Do not rely on fine-tuning; implement RAG with layout-aware code chunking and strict refusal prompts for missing context.
   * - Agent enters infinite reasoning loop
     - Tool execution failure returns unhandled exception
     - Return structured error traceback to model; enforce `max_iterations = 8`; track repeated `(tool, args)` signatures.
   * - Model output intermittently breaks JSON
     - Temperature too high or prompt lacks grammar constraint
     - Set :math:`T = 0`; use constrained decoding (Outlines / vLLM guided decoding) enforcing JSON Schema state machine.
   * - Unsustainable API spend ($50k+/mo)
     - Uniform routing of all requests to frontier models
     - Deploy tiered model router; implement semantic caching on recurring queries; fine-tune 8B model for high-frequency extraction.

---

Related Topics
--------------

- For foundational neural network mechanics and training pipelines, see :doc:`ai_engineering_concepts/model_fundamentals`.
- For parameter-efficient model training and quantization, see :doc:`ai_engineering_concepts/fine_tuning`.
- For production ingestion and gateway architectures, see :doc:`production_rag/index` and :doc:`production_rag/llm_gateway`.
- For autonomous agent architectures and memory systems, see :doc:`agents`.
- For standardized tool communication protocols, see :doc:`agent_protocols/index` and :doc:`agent_protocols/mcp`.
- For production evaluation suites, see :doc:`evaluation_and_observability`.
- For decoupled FastAPI serving and containerization, see :doc:`production_deployment`.
