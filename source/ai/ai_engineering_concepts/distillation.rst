.. _ai-model-distillation:

Model Distillation
==================

**Knowledge distillation** trains a smaller *student* model using outputs or
signals from a larger *teacher* model. It can make a task-specific model cheaper
to run, but the student may lose capabilities or behave differently from the
teacher. Measure the result on the tasks that matter.

Common approaches
-----------------

* **Generated examples:** Ask the teacher for candidate answers to representative
  prompts, review them, then train the student on selected input/output pairs.
  This does not require access to the teacher's weights.
* **Intermediate targets:** Some methods train on intermediate outputs or
  rationales. Use only signals that are available and appropriate for the task.
* **Logit distillation:** When the teacher's probability scores are available,
  train the student to match them, often with a divergence loss. This requires
  access to more than ordinary text responses.

Generated examples need quality checks. Remove incorrect, sensitive, duplicated,
or unsuitable outputs before training. Check the provider's terms and applicable
data licenses before using hosted model outputs for training.

Evaluate before deployment
--------------------------

Compare the student against the teacher and the unmodified student baseline on a
held-out set. Measure task quality, latency, memory, operating cost, and failure
cases. A small model's local deployment may avoid sending inference requests to
a hosted API; it still requires suitable hardware and local security controls.

Distillation is often combined with fine-tuning or quantization. See
:doc:`fine_tuning` and :doc:`quantization`.
