.. _ai-context-window:

Conversation State and Context
==============================

The **context window** is the amount of input and generated output a model can
process in one request. It may include instructions, the user's question,
conversation history, retrieved material, tool results, and the model's reply.

.. figure:: assets/context-window-budget.svg
   :alt: A schematic context strip separates instructions and requests, conversation history, retrieved material, tool results, and reserved output.
   :align: center
   :width: 100%
   :class: topic-infographic

   Relevant input and reserved output share a finite context budget.

Include the material needed for the current task. Summarize, remove, or retrieve
older information when it is no longer useful. See :ref:`ai-stateless-models` for
ways to manage multi-turn conversations.

.. _ai-stateless-models:

Managing Conversation State
---------------------------

A model does not normally update its weights or retain conversation history
between independent requests. Applications provide context by resending selected
messages or, where available, using a provider's conversation-state feature.
These mechanisms are separate from the model's learned parameters. Check the
provider's behavior, storage, and retention controls instead of assuming that
requests share state automatically.

.. figure:: assets/stateless-models-and-context-state.svg
   :alt: Independent model requests receive context from the application; retaining more history increases input size.
   :align: center
   :width: 100%
   :class: topic-infographic

   The application or API feature manages conversation state.

If the full history grows by roughly the same number of tokens per turn, each
later request contains more input than the previous one. Over many turns, the
cumulative input can grow approximately quadratically. Prompt caching may reduce
repeated-prefix processing or cost, depending on the provider, model, and request;
it does not remove context limits or make every turn free.

Common strategies
-----------------

* **Full history:** Keep prior turns in the request. This preserves the available
  transcript but increases input size and can exceed the context limit.
* **Sliding window:** Keep recent turns and drop older ones. This bounds the
  included history, but may lose important details.
* **Summary:** Compress older turns into a shorter note and keep recent turns.
  Summaries save space but can omit or distort details; keep source records when
  exact history matters.
* **Prompt caching:** Some providers can reuse processing for repeated prompt
  prefixes. Eligibility, latency effects, and pricing vary; check current
  provider documentation and measure the workload.

Related topics
--------------

* :doc:`model_fundamentals` explains tokens and embeddings.
* :doc:`output_reliability` covers answer quality, structured outputs, and sampling.
* :doc:`../production_rag/index` covers retrieved context and source handling.
* :ref:`ai-agent-memory` covers short-term session state and long-term memory for agents.
