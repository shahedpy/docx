.. _ai-hallucinations:

Answer Reliability and Sampling
===============================

A model can produce fluent but incorrect or unsupported answers. It does not
necessarily check claims against an authoritative source, so evaluate outputs
against the task and evidence rather than judging by tone alone.

.. figure:: assets/hallucination-mitigation-overview.svg
   :alt: A model may generate unsupported claims; retrieval, refusal behavior, and citation checks can help detect or reduce them.
   :align: center
   :width: 100%
   :class: topic-infographic

   Retrieval and review can reduce risk, but do not guarantee correctness.

Ways to improve reliability
---------------------------

* Retrieve relevant, permitted source material when answers depend on current
  or private facts. See :doc:`Production RAG <../production_rag/index>`.
* Tell the model what sources to use and how to respond when evidence is missing.
* Return source identifiers and check that citations exist and support the
  associated claims.
* Validate structured output in application code. Reject malformed or
  unauthorized values.
* Evaluate the complete workflow on representative questions, including cases
  where the correct action is to abstain or ask for clarification.

.. _ai-structured-outputs:

Structured Outputs
------------------

**Structured outputs** constrain a model's response to conform to an explicit
schema, typically a JSON Schema. Instead of relying solely on prompt phrasing
such as "reply in JSON," the application passes a typed contract to the model
API or constrained decoder so the generated payload matches expected keys,
types, and allowed enum values.

Choosing between prompting, schemas, and tool calls
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Ways to structure model output
   :header-rows: 1
   :widths: 24 38 38

   * - Approach
     - How it works
     - Best fit and limits
   * - Prompt-only formatting
     - Instructions ask for JSON or Markdown fields without decoder enforcement.
     - Simple prototypes; models can still emit extra prose, missing keys, or invalid syntax.
   * - Schema-constrained output
     - A JSON Schema constrains token generation to match required fields and types.
     - Reliable parsing for extraction, classification, UI payloads, and RAG answers with citations.
   * - Function / tool calling
     - The model proposes a named function call and arguments for the host to run.
     - Invoking APIs, databases, and external actions; see :ref:`ai-protocol-function-calling`.

Example response schema
~~~~~~~~~~~~~~~~~~~~~~~

Keep schemas concise, flat where practical, and explicit about required fields
and allowed values:

.. code-block:: json

   {
     "type": "object",
     "properties": {
       "category": {
         "type": "string",
         "enum": ["billing", "bug", "access", "unknown"]
       },
       "priority": {
         "type": "string",
         "enum": ["low", "medium", "high"]
       },
       "needs_human_review": {
         "type": "boolean"
       },
       "summary": {
         "type": "string",
         "description": "One-sentence factual summary based only on the input."
       }
     },
     "required": ["category", "priority", "needs_human_review", "summary"],
     "additionalProperties": false
   }

Validation and design safeguards
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Distinguish syntax from truth:** A valid schema guarantees field names and
  JSON types, not factual accuracy. Verify record IDs, dates, citations, and
  business rules in application code after parsing.
* **Provide an escape hatch:** Include explicit ``unknown``, ``null``, or
  ``abstained`` options so strict schemas do not force the model to guess when
  evidence is missing.
* **Handle refusals and truncation:** Check for API refusal fields or
  token-limit truncation (for example, incomplete JSON when output exceeds
  ``max_tokens``) before treating output as complete.
* **Limit schema complexity:** Deeply nested objects, huge unions, or vague field
  descriptions increase latency and formatting errors; document each field's
  purpose clearly.

See `OpenAI's Structured Outputs guide
<https://developers.openai.com/api/docs/guides/structured-outputs>`__ for
provider-specific schema rules and strict-mode support.

.. _ai-temperature-and-sampling:

Temperature and Sampling
------------------------

A model API may use **temperature**, **Top-P**, or **Top-K** to control how it
selects the next token. Support, defaults, and interactions vary by model and
provider. Sampling settings change output variation; they do not verify facts or
guarantee deterministic or correct results.

.. figure:: assets/temperature-sampling-overview.svg
   :alt: Illustrative example showing how lower and higher temperatures change a token probability distribution.
   :align: center
   :width: 100%
   :class: topic-infographic

   Temperature changes the shape of token probabilities; the example is illustrative.

Temperature scales model logits before softmax:

.. math::

   P(w_i) = \frac{\exp(z_i / T)}{\sum_j \exp(z_j / T)}

Here, :math:`z_i` is a logit and :math:`T` is temperature. Lower values make
the distribution more concentrated; higher values make it flatter. At zero,
some APIs use greedy decoding. Exact behavior depends on the implementation.

.. figure:: assets/temperature-softmax-distribution.svg
   :alt: Illustration of temperature scaling with complementary Top-P and Top-K sampling filters.
   :align: center
   :width: 100%
   :class: topic-infographic

   Temperature and token filters affect selection, not factuality.

Top-P keeps a set of likely tokens up to a cumulative probability threshold.
Top-K limits selection to a fixed number of high-scoring tokens. Do not change
multiple settings at once when diagnosing output changes; compare them on a
representative evaluation set and follow the provider's current guidance.
