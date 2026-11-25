.. _core-ai-concepts:

Core AI Concepts and Systems Mechanics
======================================

Overview
--------

Modern Artificial Intelligence (AI) and Generative Large Language Models (LLMs)
are complex software systems engineered across two complementary dimensions:
**internal neural parameters** that govern how models learn and compute representations,
and **external system runtimes** that control memory, efficiency, and autonomous actions.

Understanding these foundational concepts provides software engineers, system
architects, and DevOps professionals with clear mental models and actionable
mechanics for building fast, cost-efficient, and reliable AI systems.

.. figure:: assets/core-ai-concepts-overview.svg
   :alt: Architectural overview of 8 fundamental AI concepts: Attention, KV Cache, Temperature, Mixture of Experts, Quantization, LoRA, Knowledge Distillation, and Agent Harness.
   :align: center
   :width: 100%
   :class: topic-infographic

   The 8 foundational concepts and systems mechanics governing modern foundation models and autonomous runtimes.

.. list-table:: Architectural Comparison of the 8 Core AI Concepts
   :header-rows: 1
   :widths: 16 22 22 22 18

   * - Concept
     - Real-World Analogy
     - Core Mechanism
     - Primary Benefit
     - Systems Trade-Off
   * - **01. Attention**
     - Highlighting key words
     - Softmax dot-product token weighting
     - Dynamic contextual word understanding
     - :math:`O(N^2)` quadratic compute scaling
   * - **02. KV Cache**
     - Consulting study notes
     - GPU VRAM caching of prior K and V tensors
     - Eliminates redundant prompt recomputation
     - High linear VRAM consumption
   * - **03. Temperature**
     - Daily order vs. new dish
     - Divides raw logits by :math:`T` before softmax
     - Tunable determinism vs. exploration
     - High values increase hallucination risks
   * - **04. Mixture of Experts**
     - Front desk routing to specialists
     - Gating router activates Top-:math:`K` networks
     - Massive parameter capacity with sparse FLOPs
     - Router collapse and all-to-all communication
   * - **05. Quantization**
     - Photo file compression
     - Lower-bit weight storage (FP16 to INT4/NF4)
     - ~75% reduction in GPU memory footprint
     - Slight loss in numerical precision/perplexity
   * - **06. LoRA**
     - Sticky notes on a textbook
     - Low-rank decomposition update :math:`\Delta W = B \cdot A`
     - Fast fine-tuning with :math:`< 1\%` parameters
     - Restricted to specific task adaptation scope
   * - **07. Distillation**
     - Senior engineer mentoring junior
     - Student trained on softened teacher logits
     - High reasoning quality in small, cheap runtime
     - Cannot surpass teacher performance bounds
   * - **08. Agent Harness**
     - Car chassis around the engine
     - Context, tools, memory, loop, and permissions
     - Turns static model into autonomous actor
     - Runtime orchestration and failure surface

---

.. _concept-attention:

01. Attention: Dynamic Token Relevance
--------------------------------------

Concept and Mental Model
~~~~~~~~~~~~~~~~~~~~~~~~

Natural language is deeply contextual and polysemous: the meaning of a word depends
critically on other words in the sentence. The **attention mechanism** allows a model
to look back across earlier words in a sequence and dynamically assign relevance scores
to each token when deciding what to process or predict next.

.. admonition:: Real-World Analogy
   :class: tip

   **Highlighting the Key Words in a Long Sentence:** When reading *"The cat sat on
   the mat because it was tired"*, a human reader immediately connects *"it"* to *"cat"*.
   Attention acts like an automated highlighter that illuminates *"cat"* with 70% intensity
   while leaving irrelevant filler words unhighlighted.

.. figure:: assets/ai-concept-01-attention.svg
   :alt: Self-attention token scoring showing the pronoun 'it' directing 70% attention weight to 'cat'.
   :align: center
   :width: 100%
   :class: topic-infographic

   Self-attention calculates dynamic token-to-token affinity weights across the context sequence.

Mathematical Mechanics
~~~~~~~~~~~~~~~~~~~~~~

Introduced in the landmark 2017 paper *"Attention Is All You Need"*, scaled dot-product
attention projects every input token vector into three vectors:

1. **Query (:math:`Q`):** *"What information am I looking for?"*
2. **Key (:math:`K`):** *"What information label do I possess?"*
3. **Value (:math:`V`):** *"What is my actual semantic payload?"*

The attention matrix is computed as:

.. math::

   \text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V

where :math:`d_k` is the dimensionality of the key vectors (used as a scaling factor
to prevent vanishing gradients in softmax). In decoder-only autoregressive models
(such as GPT, Llama, and Claude), an upper-triangular **causal attention mask**
sets future token positions to :math:`-\infty` before softmax, ensuring tokens cannot
peek ahead.

Systems Engineering Considerations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Quadratic Complexity (:math:`O(N^2)`):** Because every token computes dot-products
  against every preceding token, memory and compute scale quadratically with sequence
  length :math:`N`.
* **Kernel Optimizations:** Modern production engines use **FlashAttention**
  (FlashAttention-1/2/3) to tile computation within GPU SRAM, avoiding redundant
  HBM memory read/writes and dramatically reducing latency.

For the mathematical evolution from recurrent networks to multi-head self-attention,
see :ref:`ai-attention-mechanism`.

---

.. _concept-kv-cache:

02. KV Cache: Autoregressive State Reuse
----------------------------------------

Concept and Mental Model
~~~~~~~~~~~~~~~~~~~~~~~~

When generating text, an autoregressive language model produces output one token at
a time. Without caching, generating token :math:`N` would require recomputing the
Key (:math:`K`) and Value (:math:`V`) projections for all previous :math:`N-1` tokens
from scratch on every step, leading to an unacceptable :math:`O(N^2)` latency penalty.

The **KV Cache** stores the already computed Key and Value tensor representations of
previous tokens in GPU high-bandwidth memory (VRAM). On subsequent generation steps,
the model only computes :math:`Q, K, V` for the single new token, reading earlier
tensors directly from the cache.

.. admonition:: Real-World Analogy
   :class: tip

   **Keeping Study Notes Instead of Rereading the Book:** When writing a summary
   chapter by chapter, you consult your existing notes rather than starting from
   page 1 of the textbook every time you write a new sentence.

.. figure:: assets/ai-concept-02-kv-cache.svg
   :alt: Comparison of LLM token generation with and without KV cache, showing work reduction from 15 to 5 operations.
   :align: center
   :width: 100%
   :class: topic-infographic

   KV caching transforms autoregressive token decoding from quadratic recomputation into constant-time steps.

Compute Comparison: With vs. Without Cache
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Consider generating 5 tokens: *"The sky is so blue"*:

* **Without KV Cache:**
  Step 1 (1 token) + Step 2 (2 tokens) + Step 3 (3 tokens) + Step 4 (4 tokens) + Step 5 (5 tokens)
  = **15 units of compute**. For 2,048 tokens, this requires over 2 million matrix operations.
* **With KV Cache:**
  Tokens 1 through 4 are pre-computed and saved in memory. Step 5 only computes the single
  new token *"blue"* and concatenates its :math:`K, V` vectors to the cache: **5 units of compute**.

VRAM Sizing and Memory Scaling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

While the KV cache eliminates redundant computation, it introduces a severe memory
bottleneck. The memory footprint in bytes per active sequence is:

.. math::

   \text{Memory}_{\text{KV Cache}} = 2 \times 2 \times n_{\text{layers}} \times n_{\text{heads}} \times d_{\text{head}} \times N_{\text{seq}} \times \text{BytesPerElement}

where the first 2 accounts for storing both Keys and Values, and the second 2 accounts
for floating-point precision (e.g. 16-bit FP16).

.. list-table:: Architectural KV Cache Mitigations in Production Serving
   :header-rows: 1
   :widths: 25 35 40

   * - Architecture
     - Mechanism
     - Production Benefit
   * - **Multi-Head Attention (MHA)**
     - Separate :math:`K, V` heads for each :math:`Q` head
     - Full expressiveness, highest VRAM usage
   * - **Grouped-Query Attention (GQA)**
     - Multiple :math:`Q` heads share a single :math:`K, V` head
     - 4× to 8× lower KV cache memory (used in Llama 3)
   * - **PagedAttention (vLLM)**
     - Virtual memory paging for KV cache chunks
     - Eliminates VRAM fragmentation, increases batch throughput 2–4×

---

.. _concept-temperature:

03. Temperature: The Sampling and Creativity Dial
-------------------------------------------------

Concept and Mental Model
~~~~~~~~~~~~~~~~~~~~~~~~

Foundation models do not directly emit text strings. The final linear projection layer
produces an unnormalized vector of scores called **logits** across the entire vocabulary
(e.g., 128,000 tokens). Before picking the next token, these logits are converted into
a probability distribution via the softmax function.

**Temperature (:math:`T`)** is a hyperparameter that scales logits before softmax,
controlling the entropy and variance of the distribution.

.. admonition:: Real-World Analogy
   :class: tip

   **Your Usual Order vs. Trying Something Adventurous:** A low temperature is like
   ordering your favorite dish every day—predictable, consistent, and safe. A high
   temperature is like closing your eyes and pointing at a random item on the menu.

.. figure:: assets/ai-concept-03-temperature.svg
   :alt: Temperature dial and probability distribution comparison showing low temperature concentrating likelihood onto 'blue'.
   :align: center
   :width: 100%
   :class: topic-infographic

   Temperature controls logit dispersion: low values create sharp peaks, while high values flatten probabilities.

Mathematical Formulation
~~~~~~~~~~~~~~~~~~~~~~~~

Given logit :math:`z_i` for token :math:`i` in vocabulary :math:`V`:

.. math::

   P(w_i) = \frac{\exp(z_i / T)}{\sum_{j \in V} \exp(z_j / T)}

* **When :math:`T \to 0` (Greedy Decoding / Argmax):** The highest logit dominates
  completely (:math:`P \to 1.0`), suppressing all alternative tokens.
* **When :math:`T = 1.0`:** Standard unmodified softmax probabilities as learned
  during pretraining.
* **When :math:`T > 1.0`:** The distribution flattens toward uniform probability,
  increasing the likelihood of selecting low-probability exploratory tokens.

Recommended Production Settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Temperature Configuration Guide by Workload
   :header-rows: 1
   :widths: 20 18 32 30

   * - Workload
     - Setting
     - Primary Goal
     - Failure Mode if Inverted
   * - **Code, SQL, JSON**
     - ``T = 0.0 – 0.2``
     - Syntax correctness, strict schema adhesion
     - Syntax errors, invalid JSON keys at :math:`T > 0.5`
   * - **Classification, QA**
     - ``T = 0.1 – 0.3``
     - Factual extraction, deterministic answers
     - Hallucinated facts at high temperature
   * - **Technical Writing**
     - ``T = 0.5 – 0.7``
     - Natural sentence flow and readability
     - Robotic, repetitive phrasing at :math:`T = 0.0`
   * - **Brainstorming**
     - ``T = 0.8 – 1.0``
     - Diverse perspective generation, creative fiction
     - Mode collapse and identical suggestions

For deeper sampling strategies including Top-:math:`P` (Nucleus) and Min-:math:`P`
filtering, see :doc:`output_reliability <ai_engineering_concepts/output_reliability>`.

---

.. _concept-mixture-of-experts:

04. Mixture of Experts: Sparse Routing Architecture
---------------------------------------------------

Concept and Mental Model
~~~~~~~~~~~~~~~~~~~~~~~~

In a standard **dense** neural network, every weight in every layer runs for every
single token. As models scale to hundreds of billions of parameters, dense execution
becomes computationally prohibitive.

A **Mixture of Experts (MoE)** architecture replaces dense Feed-Forward Network (FFN)
layers with multiple smaller, independent sub-networks called **experts**. A lightweight
**gating router** inspects each incoming token and activates only a small subset
(e.g., Top-2 out of 8 experts).

.. admonition:: Real-World Analogy
   :class: tip

   **A Hospital Front Desk Routing to Specialists:** When you enter a medical center,
   the receptionist evaluates your symptoms and directs you to a cardiologist or
   orthopedist. You do not get examined by every doctor on staff.

.. figure:: assets/ai-concept-04-mixture-of-experts.svg
   :alt: Mixture of Experts sparse routing architecture showing token 'gene' routed to Expert 5 and Expert 8.
   :align: center
   :width: 100%
   :class: topic-infographic

   MoE gating networks route individual tokens to specialized experts, decoupling parameter capacity from compute FLOPs.

Routing Mechanics
~~~~~~~~~~~~~~~~~

The output of an MoE layer for token input :math:`x` is a weighted sum over the top-:math:`K`
selected experts:

.. math::

   y = \sum_{i \in \text{TopK}} G(x)_i \cdot E_i(x)

where :math:`E_i(x)` is the output of expert :math:`i`, and :math:`G(x)` is the gating
softmax distribution:

.. math::

   G(x) = \text{TopK}\left(\text{softmax}\left(x \cdot W_g + \epsilon\right)\right)

Case Study: Mixtral 8×7B
^^^^^^^^^^^^^^^^^^^^^^^^

The open-weights model **Mixtral 8×7B** demonstrates the efficiency of sparse routing:

* **Total Parameters:** 46.7 Billion parameters across all weights.
* **Active Parameters Per Token:** Only 12.9 Billion parameters (2 of 8 experts per token).
* **Inference Speed:** Runs at the speed and FLOPs cost of a ~13B dense model, but
  delivers the reasoning capability and benchmark accuracy of a ~70B dense model.

Production Engineering Challenges
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **VRAM Memory Requirement:** While compute FLOPs match a 13B model, **all 47B
   parameters must reside in GPU memory** (requires ~90 GB VRAM in FP16 or ~25 GB in 4-bit).
2. **Router Collapse:** Without regularization, the router may send all tokens to 1 or 2
   favored experts. Production training uses an **auxiliary load-balancing loss** to
   distribute tokens evenly across all experts.
3. **All-to-All Communication Overhead:** In multi-GPU clusters using expert parallelism,
   routing tokens between GPUs introduces network latency bottlenecks.

---

.. _concept-quantization:

05. Model Quantization: Precision and Memory Compression
--------------------------------------------------------

Concept and Mental Model
~~~~~~~~~~~~~~~~~~~~~~~~

Neural networks are typically trained using 32-bit (FP32) or 16-bit (FP16/BF16)
floating-point representations. However, serving a 70B parameter model in FP16 requires
at least 140 GB of VRAM solely to load the weights—requiring multiple high-end enterprise GPUs.

**Quantization** maps continuous floating-point weights into lower-bit discrete representations
(e.g., 8-bit integers or 4-bit NormalFloat).

.. admonition:: Real-World Analogy
   :class: tip

   **Compressing a High-Resolution Photo:** Converting an uncompressed RAW image (50 MB)
   into a high-quality JPEG (3 MB) shrinks the file by 94% while retaining virtually
   all visible visual detail for the human eye.

.. figure:: assets/ai-concept-05-quantization.svg
   :alt: Quantization comparison showing 16-bit 28 GB model compressed to 4-bit 7 GB footprint.
   :align: center
   :width: 100%
   :class: topic-infographic

   Quantization slashes GPU memory requirements by up to 75%, allowing large models to run on consumer hardware.

Memory Estimation Formula
~~~~~~~~~~~~~~~~~~~~~~~~~

The baseline memory required to hold model weights in VRAM is estimated as:

.. math::

   \text{Memory (GB)} \approx \text{Parameters (Billions)} \times \frac{\text{Bits per Weight}}{8} \times 1.2

where the :math:`1.2` factor accounts for memory fragmentation, metadata, and overhead.

.. list-table:: Weight Precision and VRAM Sizing for Common Model Scales
   :header-rows: 1
   :widths: 20 20 20 20 20

   * - Precision
     - Bits / Weight
     - 7B Model
     - 14B Model
     - 70B Model
   * - **FP16 / BF16**
     - 16 bits
     - ~14 GB
     - ~28 GB
     - ~140 GB
   * - **INT8**
     - 8 bits
     - ~7 GB
     - ~14 GB
     - ~70 GB
   * - **INT4 / AWQ / GPTQ**
     - 4 bits
     - ~3.5 GB
     - ~7 GB
     - ~35 GB

Quantization Paradigms
~~~~~~~~~~~~~~~~~~~~~~

* **Post-Training Quantization (PTQ):** Quantizes pre-trained weights without retraining.
  Algorithms like **AWQ (Activation-aware Weight Quantization)** protect salient weight
  channels identified during a calibration run.
* **GGUF Runtime Format:** Optimized for CPU and Apple Silicon unified memory inference
  via ``llama.cpp`` and Ollama.
* **Quantization-Aware Training (QAT):** Simulates low-precision rounding during fine-tuning,
  recovering virtually 100% of full-precision accuracy.

For practical GGUF and Ollama deployment workflows, see :doc:`quantization <ai_engineering_concepts/quantization>`
and :doc:`ollama`.

---

.. _concept-lora:

06. LoRA: Low-Rank Adaptation
-----------------------------

Concept and Mental Model
~~~~~~~~~~~~~~~~~~~~~~~~

Full fine-tuning of foundation models requires calculating and storing optimizer states
and gradients for every parameter. For a 70B model, this requires hundreds of gigabytes
of VRAM and produces multi-gigabyte checkpoints for every customized task.

**Low-Rank Adaptation (LoRA)** freezes the pre-trained base model weights :math:`W_0`
and decomposes the weight update matrix :math:`\Delta W` into two small, low-rank
trainable matrices :math:`B` and :math:`A`.

.. admonition:: Real-World Analogy
   :class: tip

   **Sticky Notes on a Textbook:** Instead of rewriting and reprinting an entire 500-page
   reference volume for a new course, you attach small, targeted sticky notes in relevant
   chapters. The original textbook remains clean and unchanged.

.. figure:: assets/ai-concept-06-lora.svg
   :alt: LoRA architecture showing frozen base model paired with low-rank trainable adapter matrices B and A.
   :align: center
   :width: 100%
   :class: topic-infographic

   LoRA freezes base weights and trains low-rank adapter matrices B and A, reducing trainable parameters to under 1%.

Mathematical Formulation
~~~~~~~~~~~~~~~~~~~~~~~~

For a pre-trained weight matrix :math:`W_0 \in \mathbb{R}^{d \times k}`, the forward pass
with LoRA is modified as:

.. math::

   h = W_0 x + \Delta W x = W_0 x + \frac{\alpha}{r} (B \cdot A) x

where:

* :math:`A \in \mathbb{R}^{r \times k}` is initialized from a Gaussian distribution.
* :math:`B \in \mathbb{R}^{d \times r}` is initialized to zero (so :math:`\Delta W = 0` at training start).
* :math:`r \ll \min(d, k)` is the rank (typically :math:`r = 8` or :math:`16`).
* :math:`\alpha` is a constant scaling factor (typically :math:`\alpha = 2r`).

Production Benefits: Multi-Tenant Adapter Swapping
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Parameter Efficiency:** Trains fewer than 1% of total parameters. A 70B parameter model's
   LoRA adapter is typically only **50 MB to 200 MB** on disk.
2. **Dynamic Serving (S-LoRA / vLLM):** In production API clusters, a single base model
   remains pinned in GPU VRAM, while hundreds of distinct customer or task adapters are
   swapped in milliseconds per request.
3. **QLoRA Integration:** Combines 4-bit base model quantization (NF4) with 16-bit LoRA
   adapters, enabling full fine-tuning of 70B models on a single consumer GPU (24 GB VRAM).

For fine-tuning strategies vs. retrieval-augmented generation, see :doc:`fine_tuning <ai_engineering_concepts/fine_tuning>`.

---

.. _concept-distillation:

07. Distillation: Teacher-Student Compression
---------------------------------------------

Concept and Mental Model
~~~~~~~~~~~~~~~~~~~~~~~~

Large models (e.g., 70B+ parameters) possess deep reasoning capabilities but suffer
from high latency and significant inference serving costs. Smaller models (e.g., 3B parameters)
are fast and cheap but lack foundational reasoning depth.

**Knowledge Distillation** trains a compact **student model** to mimic the behavior,
probabilities, and reasoning traces of a powerful **teacher model**.

.. admonition:: Real-World Analogy
   :class: tip

   **A Senior Engineer Mentoring a Junior Developer:** A principal engineer does not make
   the apprentice read every whitepaper they read over a 20-year career. Instead, the mentor
   explains their decision rationale and critiques the apprentice's work, accelerating
   competence.

.. figure:: assets/ai-concept-07-distillation.svg
   :alt: Knowledge distillation showing teacher model transferring soft logit distributions to a student model.
   :align: center
   :width: 100%
   :class: topic-infographic

   Distillation transfers soft output distributions ("dark knowledge") from large teachers to compact student runtimes.

Algorithmic Mechanics
~~~~~~~~~~~~~~~~~~~~~

Distillation exploits the **dark knowledge** embedded in the teacher's softened output
probability distribution. For example, when classifying animal images, the teacher might assign:
`cat: 85%`, `dog: 14%`, `car: 0.001%`. This relative similarity between cat and dog contains
valuable semantic information lost in hard binary labels (`cat: 100%`).

The distillation loss function combines standard cross-entropy loss on ground-truth labels
with Kullback-Leibler (KL) divergence on softened probabilities:

.. math::

   \mathcal{L} = (1 - \alpha) \mathcal{L}_{\text{CE}}(y, \hat{y}_S) + \alpha T^2 \mathcal{D}_{\text{KL}}\left(P_T^T \parallel P_S^T\right)

where :math:`P^T` represents softmax probabilities scaled by temperature :math:`T > 1`.

Distillation Paradigms in Modern AI
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Logit-Based Distillation:** Requires direct white-box access to the teacher model's
  output logit vectors during training.
* **Sequence-Level Dataset Synthesis:** Black-box distillation where the teacher generates
  hundreds of thousands of synthetic examples, Chain-of-Thought (CoT) rationales, or code solutions,
  which are filtered and used to fine-tune the student model.
* **Operational Value:** Produces compact 1B–8B models that run at 100+ tokens/second on
  standard CPU/edge hardware while maintaining 85–90% of the frontier model's task quality.

For evaluation and validation procedures, see :ref:`ai-model-distillation`.

---

.. _concept-agent-harness:

08. Agent Harness: The Operational Runtime
------------------------------------------

Concept and Mental Model
~~~~~~~~~~~~~~~~~~~~~~~~

A standalone foundation model is merely a statistical next-token predictor: it cannot
interact with the external world, maintain persistent memory across sessions, execute code,
or verify that its output adheres to safety boundaries.

An **Agent Harness** is the outer software architecture that encloses the language model,
transforming it from a passive text completion engine into an active, goal-driven
autonomous agent.

.. admonition:: Real-World Analogy
   :class: tip

   **The Model is the Engine; the Harness is the Car:** A powerful V8 combustion engine
   cannot transport you anywhere on its own. It requires a chassis, fuel line, steering wheel,
   brakes, and dashboard sensors to function as an automobile.

.. figure:: assets/ai-concept-08-agent-harness.svg
   :alt: Agent harness runtime loop enclosing the model engine with tools, memory, permissions, and context.
   :align: center
   :width: 100%
   :class: topic-infographic

   The agent harness provides the perception-reasoning-action loop, memory stores, and sandboxed tool interfaces.

Core Subsystems of an Agent Harness
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Context & Prompt Orchestrator:**
   Dynamically manages the token budget, serializes conversation history, injects system prompts,
   and incorporates retrieved RAG documents into the model's active context window.

2. **Tool Execution Engine & Protocols:**
   Parses tool calls emitted by the model, executes them via standardized protocols
   (such as **Model Context Protocol / MCP** or REST APIs), captures tool outputs, and feeds
   them back into the prompt loop.

3. **Memory Systems:**

   - **Short-Term Scratchpad:** Working memory within the current turn execution loop.
   - **Episodic & Long-Term Memory:** Persistent vector databases and relational stores
     recording previous conversations, learned preferences, and task outcomes.

4. **Permissions & Security Guardrails:**
   Enforces human-in-the-loop approvals for high-stakes actions (such as database migrations
   or external email dispatches), prevents prompt injection attacks, and limits blast radius.

The Closed-Loop Execution Cycle
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   ┌────────────────────────────────────────────────────────┐
   │                  AGENT HARNESS LOOP                    │
   │                                                        │
   │   1. PERCEIVE ──> Read environment state & user goal   │
   │         │                                              │
   │   2. REASON   ──> Model plans next step or selects tool│
   │         │                                              │
   │   3. ACT      ──> Harness executes tool in sandbox     │
   │         │                                              │
   │   4. OBSERVE  ──> Tool output captured & inspected     │
   │         │                                              │
   │   5. VERIFY   ──> Safety checks & goal completion test │
   └────────────────────────────────────────────────────────┘

.. note::

   *"Same model + better harness = dramatically better agent."* The majority of real-world
   agent performance gains come not from swapping the underlying model, but from refining
   error-recovery loops, sandboxed tool definitions, and structured context budgeting.

For complete agent architectures, ReAct patterns, and MCP client/server standards,
see :doc:`AI Agents <agents>` and :doc:`Agent Protocols <agent_protocols/index>`.

---

Architectural Decision Matrix
-----------------------------

When designing production generative AI systems, use this matrix to select the right
mechanisms based on your operational constraints:

.. list-table:: Production Architectural Decision Matrix
   :header-rows: 1
   :widths: 22 26 26 26

   * - Engineering Need
     - Recommended Technique
     - Primary Mechanism
     - Key Verification Gate
   * - **Reduce Streaming Latency**
     - KV Caching & PagedAttention
     - Reuse cached :math:`K, V` tensors
     - Benchmark Time-to-First-Token (TTFT) vs. Inter-Token Latency (ITL)
   * - **Enforce Deterministic Code**
     - Low Temperature (:math:`T = 0.0`)
     - Greedy decoding on logits
     - Automated JSON schema validation and unit test suites
   * - **Scale Model Capacity on Budget**
     - Mixture of Experts (MoE)
     - Sparse Top-:math:`K` routing
     - Monitor GPU VRAM capacity vs. compute FLOP utilization
   * - **Fit Model on Edge / Consumer GPU**
     - 4-bit Quantization (AWQ/GGUF)
     - Lower-bit integer mapping
     - Measure task perplexity and accuracy degradation on held-out set
   * - **Adapt Model to Custom Domain**
     - LoRA / QLoRA Fine-Tuning
     - Low-rank matrix decomposition
     - Compare benchmark scores against base model + few-shot prompt
   * - **Deploy Cheap, Low-Latency API**
     - Knowledge Distillation
     - Teacher-to-student soft logit loss
     - Evaluate reasoning retention and failure edge cases
   * - **Build Autonomous Action Systems**
     - Agent Harness with MCP
     - Closed-loop tool orchestration
     - Test recursion limits, sandboxed tool bounds, and blast radius

---

Related Guides and Deep Dives
-----------------------------

- :doc:`AI Paradigms and Architecture Continuum <ai_paradigms>`: The evolution from deterministic rules to autonomous agents.
- :doc:`Generative AI and LLM Foundations Guide <llm_foundations>`: Deep dive into the 13 foundational LLM principles and senior engineering pillars.
- :doc:`Model Fundamentals <ai_engineering_concepts/model_fundamentals>`: Tokenization, vector embeddings, and self-attention mechanics.
- :doc:`Model Quantization Guide <ai_engineering_concepts/quantization>`: In-depth precision formats (GGUF, GPTQ, AWQ, NF4).
- :doc:`Fine-Tuning and LoRA <ai_engineering_concepts/fine_tuning>`: Parameter-efficient adaptation strategies vs. RAG.
- :doc:`Cache-Augmented Generation (CAG) and RAG Comparison <cache_augmented_generation>`: Precomputing corpus KV caches for zero-retrieval knowledge grounding.
- :doc:`Model Distillation <ai_engineering_concepts/distillation>`: Training student models using teacher outputs.
- :doc:`Output Reliability and Sampling <ai_engineering_concepts/output_reliability>`: Temperature, Top-:math:`P`, and hallucination mitigation.
- :doc:`AI Agents and Reusable Skills <agents>`: Autonomous loops, ReAct patterns, memory, and safety controls.
- :doc:`Agent Protocols and MCP <agent_protocols/index>`: Function calling and Model Context Protocol architecture.
