.. _ai-interpretability:

Mechanistic Interpretability
============================

Mechanistic interpretability studies how internal model components represent
information and contribute to outputs. Researchers use activation analysis and
methods such as **Sparse Autoencoders (SAEs)** to identify features that
correlate with patterns in model inputs.

A feature is an interpretation of model activity, not necessarily a single,
clean concept. Features can be polysemantic, split across several directions,
or difficult to interpret. Results depend on the model, layer, data, and
analysis method.

Sparse Autoencoders
-------------------

An SAE is trained on a model's activations. It maps an activation vector into a
larger set of sparse feature activations, then reconstructs the original vector.
A simplified form is:

.. math::

   f = \operatorname{ReLU}(W_{\text{enc}} h + b_{\text{enc}})

   \hat{h} = W_{\text{dec}} f + b_{\text{dec}}

Here, :math:`h` is an activation vector, :math:`f` is the learned feature vector,
and :math:`\hat{h}` is its reconstruction. Researchers assess both how well the
SAE reconstructs activations and whether its features are useful to interpret.

.. legacy-anchor:: what-this-research-can-and-cannot-show

Research Capabilities and Limitations
-------------------------------------

Feature analysis can help investigate model behavior. Interventions such as
activation steering can change outputs in experiments, but they may affect
other behaviors and do not guarantee that a concept or capability is removed.
Current interpretability methods are not a substitute for application security,
evaluation, or access controls.

Related topics
--------------

* :doc:`model_fundamentals` explains Transformers and attention.
* :doc:`prompt_injection_security` covers enforceable application controls.
