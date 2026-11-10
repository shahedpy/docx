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
