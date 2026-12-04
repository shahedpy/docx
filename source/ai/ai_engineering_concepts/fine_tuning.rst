.. _ai-fine-tuning-prompt-engineering:

Fine-Tuning and Prompting
=========================

Prompt engineering changes the instructions and examples sent with a request.
Fine-tuning updates model parameters using training examples. Start with a clear
prompt and evaluation set; fine-tune only when tests show that prompting does not
meet a stable behavior requirement.

.. figure:: assets/fine-tuning-overview.svg
   :alt: Prompting supplies instructions at request time; fine-tuning trains model parameters on examples.
   :align: center
   :width: 100%
   :class: topic-infographic

   Fine-tuning may reduce repeated instructions, but does not remove the need for evaluation or validation.

.. _ai-transfer-learning:

Transfer Learning from Pretrained Models
----------------------------------------

Transfer learning reuses representations learned on a source task for a target
task. For example, an image encoder pretrained on general photographs can
provide edges and texture features for a small industrial defect dataset.
Replace the original classifier with a head for the target labels.

.. figure:: assets/transfer-learning-parameter-updates.svg
   :alt: Both transfer learning routes use a pretrained backbone and a new head. Feature extraction updates the head alone, while fine-tuning updates selected backbone blocks and the head.
   :align: center
   :width: 100%
   :class: topic-infographic

   Choose which pretrained parameters the target task can update.

1. Train the new head with the backbone frozen to establish a validation
   baseline. In PyTorch, disable gradients for frozen parameters and keep
   the frozen backbone in evaluation mode if batch-normalization statistics
   should stay fixed.
2. If the frozen features miss target-specific cues, unfreeze selected layers
   and compare on the same split. Update the optimizer's parameter groups to
   include the newly trainable weights. A smaller learning rate for pretrained
   layers can help preserve useful features.
3. Retain the checkpoint that generalizes best to the target and compare with
   a model trained from scratch when the domains differ substantially.

For a runnable vision example, see the `PyTorch transfer learning tutorial
<https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html>`__.

.. legacy-anchor:: when-fine-tuning-may-help

Fine-Tuning Use Cases
---------------------

Consider fine-tuning when the task, output pattern, or style is stable and you
have representative examples. Parameter-efficient methods such as LoRA train
adapter parameters while keeping the base weights fixed. Their resource savings
and effect on quality depend on the model, data, and training setup.

Fine-tuning is usually a poor fit for information that changes often. Use a
maintained data source and retrieval when an application needs current or private
facts. See :doc:`Production RAG <../production_rag/index>`.

.. figure:: assets/fine-tuning-vs-prompting-tradeoffs.svg
   :alt: Comparison of prompting and fine-tuning across iteration speed, example data needs, runtime input, and suitable tasks.
   :align: center
   :width: 100%
   :class: topic-infographic

   Compare the approaches on your task and workload.

Decision checklist
------------------

1. Define success with representative examples and a held-out evaluation set.
2. Try a clear prompt, a few examples, and application-side output validation.
3. If a repeated behavior still fails, compare a fine-tuned model with the same
   baseline and evaluation set.
4. Check for regressions, data handling requirements, training and serving costs,
   and ongoing model maintenance.

There is no universal training-set size or cost advantage. Use the evaluation
results to decide whether the extra training and operations work is worthwhile.

.. _ai-fine-tuning-vs-rag:

Fine-Tuning vs. RAG
-------------------

Fine-tuning adapts behavior using examples. Retrieval-augmented generation (RAG)
searches an external source and supplies relevant material at request time.

.. list-table:: Choose based on the failure you need to address
   :header-rows: 1
   :widths: 20 40 40

   * - Need
     - Consider fine-tuning
     - Consider RAG
   * - Stable output behavior
     - Style, classification, or task patterns that prompting does not handle reliably.
     - Retrieved examples may help, but facts and behavior still need evaluation.
   * - Current or private facts
     - Training may become stale and does not provide a source citation by itself.
     - Retrieve permitted data and preserve source identifiers for review.
   * - Updating content
     - New behavior may require another training run and evaluation.
     - Update or re-index the source, depending on the retrieval system.
   * - Evidence
     - Training examples do not show which source supports each answer.
     - Retrieved passages can be shown, but citations must be checked.

The approaches can be combined, but each adds maintenance. Evaluate the baseline,
retrieval, fine-tuning, and combined system on the same representative cases.

For prompt patterns, see :doc:`../prompt_engineering`. For retrieval design, see
:doc:`Production RAG <../production_rag/index>`.
