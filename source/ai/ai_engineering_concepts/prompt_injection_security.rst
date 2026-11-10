.. _ai-prompt-injection:

Prompt Injection and Application Security
=========================================

**Prompt injection** is untrusted text that tries to change an AI system's
behavior. It can come directly from a user or indirectly from retrieved pages,
files, messages, or tool results.

A model receives instructions and data as language. It may not reliably keep
trusted instructions separate from malicious content, so prompt wording alone
cannot enforce a security boundary.

.. figure:: assets/prompt-injection-overview.svg
   :alt: Example of malicious instructions embedded in external content and the application controls that limit their impact.
   :align: center
   :width: 100%
   :class: topic-infographic

   Treat retrieved and user-supplied content as untrusted input.

Common attack paths
-------------------

* A user asks the model to ignore its instructions or reveal protected data.
* A page or file includes instructions that target an AI reader.
* Tool output or user content tries to trigger an action outside the original
  task, such as sending data or changing a record.

The exact wording and delivery method vary. Hidden HTML, comments, encoded text,
and ordinary visible prose can all carry untrusted instructions.

Controls that reduce risk
-------------------------

Use controls enforced by application code and the systems that own the data:

* Give each workflow only the tools and data access it needs.
* Validate and authorize every action where it executes; do not rely on the
  model's decision to allow or deny it.
* Require review for consequential actions when product policy calls for it.
* Keep secrets out of prompts and model-visible tool results.
* Restrict network, file, and database access for components that process
  untrusted content.
* Limit output size, retries, and execution time. Log decisions without
  recording secrets unnecessarily.
* Test with direct and indirect injection examples, including tool output.

Prompt delimiters, structured outputs, classifiers, and a separate model for
untrusted content may help reduce risk, but none guarantees instruction
isolation. Keep authorization, data filtering, and execution controls outside
the model.

.. figure:: assets/prompt-injection-defense-in-depth.svg
   :alt: Layered application controls for untrusted input, least-privilege tools, isolation, and review of consequential actions.
   :align: center
   :width: 100%
   :class: topic-infographic

   Combine model-facing guidance with enforceable application controls.

Related topics
--------------

* :doc:`../agent_protocols/index` covers tool and agent communication boundaries.
* :doc:`../agents` covers tool-use loops and permissions.
* :doc:`../prompt_engineering` covers prompt structure and evaluation.
