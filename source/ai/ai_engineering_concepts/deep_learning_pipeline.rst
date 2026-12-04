.. _ai-deep-learning-pipeline:

Deep Learning Pipeline: Training Loops and Inference Mechanics
==============================================================

Understanding the deep learning lifecycle gives engineers the intuition required
to diagnose why models fail, select appropriate loss functions, fine-tune models
effectively, and optimize low-latency inference serving on specialized hardware.

Start with :ref:`neural-networks` for neurons, hidden layers, and activation
functions, and :ref:`gradient-descent` for learning rates and mini-batches.

.. figure:: ../assets/ml-deep-learning-pipeline.svg
   :alt: Diagram illustrating the deep learning lifecycle from PyTorch training loops and backpropagation to the transformer multi-head self-attention core and GPU inference serving.
   :align: center
   :width: 100%
   :class: topic-infographic

   Deep learning workflows contrast training loops (backward pass) with low-latency GPU inference serving (forward pass only).

Overview
--------

A deep learning pipeline operates in two fundamentally distinct execution modes:

* **Training (Optimization):** Computes predictions via a forward pass, calculates error
  using a loss function, evaluates gradients via backpropagation (autograd), and updates
  model weights using an optimizer. Requires substantial VRAM to store weights, activations,
  gradients, and optimizer states.
* **Inference (Serving):** Executes only the forward pass to produce predictions or tokens.
  Gradients are disabled (``torch.no_grad()``), dramatically reducing memory footprint
  and computation overhead.

.. _ai-neural-forward-pass:

Forward Propagation Through Layers
----------------------------------

Forward propagation computes an output in both training and inference. For
one example, let :math:`a^{(0)} = x`. A dense layer with input width
:math:`d_{\ell-1}` and output width :math:`d_\ell` computes

.. math::

   z^{(\ell)} = W^{(\ell)}a^{(\ell-1)} + b^{(\ell)}, \qquad
   a^{(\ell)} = \phi^{(\ell)}(z^{(\ell)}).

Here :math:`W^{(\ell)}` has shape :math:`d_\ell \times d_{\ell-1}` and
:math:`b^{(\ell)}` contains one bias per output unit. With examples stored as
rows in a batch, the equivalent affine operation is :math:`A W^T + b`,
broadcasting the bias across the batch.

.. figure:: assets/dense-forward-pass.svg
   :alt: Input features 1 and 2 produce hidden preactivations minus 1 and 2. ReLU changes them to 0 and 2. The output layer produces logit 3 and sigmoid maps it to 0.953.
   :align: center
   :width: 100%
   :class: topic-infographic

   The hidden layer transforms the features and the output layer turns that representation into one logit.

For :math:`x=(1,2)`, the first hidden unit computes :math:`1-2=-1`, and
the second computes :math:`1+2-1=2`. ReLU gives :math:`a^{(1)}=(0,2)`.
The output unit computes :math:`z=-1\cdot 0+2\cdot 2-1=3`. For binary
inference the sigmoid probability is about :math:`0.953`. In training,
pass the raw logit :math:`3` to the fused binary cross-entropy loss.

.. _ai-neural-loss-functions:

Loss Functions and Output Contracts
-----------------------------------

The loss maps predictions and targets to a scalar objective, often the
mean of per-example losses in a mini-batch. Match the network's output and
target format to the loss. For regression, see the full definitions of
:ref:`mean squared error <ml-mse>` and :ref:`mean absolute error <ml-mae>`.

.. list-table:: Output and target formats for common PyTorch losses
   :header-rows: 1
   :widths: 18 45 37

   * - Task
     - Loss and effect
     - Model output and target
   * - Regression
     - ``MSELoss`` squares residuals and emphasizes large errors. ``L1Loss``
       uses absolute residuals and is less sensitive to outliers.
     - Numeric predictions and numeric targets of the same shape.
   * - Binary or multilabel classification
     - ``BCEWithLogitsLoss`` combines sigmoid and binary cross-entropy.
     - One raw logit per label and floating-point targets of the same shape,
       typically zeros and ones. Multilabel outputs model independent labels.
   * - Single-label multiclass classification
     - ``CrossEntropyLoss`` uses log-softmax to score the target class.
     - :math:`C` raw logits per example and one integer class index per
       example in :math:`[0,C-1]` for hard labels.

For a binary target :math:`y` and sigmoid probability :math:`p`, the per-example
loss is :math:`-[y\log p + (1-y)\log(1-p)]`. For a hard multiclass target
:math:`c` and softmax probabilities :math:`p_1,\dots,p_C`, the loss is
:math:`-\log p_c`, equivalent to :math:`-\sum_j y_j\log p_j` for a one-hot
target. Giving the correct class probability 0.9 costs about 0.105, while 0.1
costs about 2.303. Keep logits in the training path for numerical stability.
Apply sigmoid or softmax when callers need probabilities. See the PyTorch
references for `binary cross-entropy with logits
<https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html>`__
and `cross-entropy
<https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html>`__.

.. _ai-neural-backpropagation:

Backpropagation and the Chain Rule
----------------------------------

Backpropagation computes the derivative of the loss with respect to every
trainable parameter. The optimizer then uses those gradients to update the
parameters. At branches, contributions from every downstream path add together.

.. figure:: assets/neuron-backpropagation.svg
   :alt: The forward pass moves from weighted sum to sigmoid to loss. The backward pass starts at the loss and multiplies the local derivatives to obtain the weight gradient.
   :align: center
   :width: 100%
   :class: topic-infographic

   Forward evaluation records the intermediate values. The backward pass follows the dependencies in reverse.

For a single sigmoid neuron and a half-squared error on one example, define
:math:`z=w^Tx+b`, :math:`a=\sigma(z)`, and :math:`L=\tfrac12(a-y)^2`.
The chain rule gives

.. math::

   \delta = \frac{\partial L}{\partial z}
          = (a-y)a(1-a), \qquad
   \frac{\partial L}{\partial w_i}=\delta x_i, \qquad
   \frac{\partial L}{\partial b}=\delta.

For :math:`x=(1,2)`, :math:`y=1`, and zero weights and bias, :math:`a=0.5`
and :math:`\delta=-0.125`. The weight gradients are :math:`(-0.125,-0.25)`
and the bias gradient is :math:`-0.125`. One gradient descent step with
:math:`\eta=0.4` yields :math:`w=(0.05,0.10)` and :math:`b=0.05`. Recompute
the forward pass and the loss drops from :math:`0.125` to about :math:`0.091`
on this example. The half-squared objective makes the derivatives easy to
inspect here. Use the loss contract above for a binary classification model.

PyTorch Training Loop Mechanics
-------------------------------

Every neural network model trains through an iterative four-step optimization cycle:

1. **Zero Gradients:** Reset accumulated gradients from previous batches (``optimizer.zero_grad()``).
2. **Forward Pass:** Pass input features through network layers to compute predictions.
3. **Loss Computation & Backward Pass:** Compare predictions against ground-truth labels and
   propagate gradients backwards through the computational graph (``loss.backward()``).
4. **Optimizer Step:** Update parameter weights along the calculated gradient trajectory (``optimizer.step()``).

.. code-block:: python

   import torch
   import torch.nn as nn
   from torch.utils.data import DataLoader, TensorDataset

   # 1. Define modular neural network architecture
   class SimpleClassifier(nn.Module):
       def __init__(self, input_dim: int, hidden_dim: int, num_classes: int):
           super().__init__()
           self.network = nn.Sequential(
               nn.Linear(input_dim, hidden_dim),
               nn.ReLU(),
               nn.Dropout(p=0.2),
               nn.Linear(hidden_dim, num_classes)
           )

       def forward(self, x: torch.Tensor) -> torch.Tensor:
           return self.network(x)

   # 2. Setup synthetic data, loss function, and optimizer
   torch.manual_seed(7)
   features = torch.randn(1000, 32)
   labels = (features[:, 0] - features[:, 1] > 0).long()
   dataset = TensorDataset(features, labels)
   dataloader = DataLoader(dataset, batch_size=32, shuffle=True)

   model = SimpleClassifier(input_dim=32, hidden_dim=64, num_classes=2)
   criterion = nn.CrossEntropyLoss()
   optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-2)

   # 3. Standard training loop
   model.train()
   for epoch in range(5):
       total_loss = 0.0
       for batch_x, batch_y in dataloader:
           optimizer.zero_grad()               # Reset gradients from previous step
           predictions = model(batch_x)        # Forward pass
           loss = criterion(predictions, batch_y)  # Compute loss
           loss.backward()                     # Backward pass (autograd chain rule)
           optimizer.step()                    # Update model parameters
           total_loss += loss.item() * batch_y.size(0)

       avg_loss = total_loss / len(dataset)
       print(f"Epoch {epoch + 1}: Loss = {avg_loss:.4f}")

For validation, call ``model.eval()`` and run the forward and loss computation
under ``torch.no_grad()``. Record validation loss separately and restore
``model.train()`` before the next training epoch. For optimizer state and
learning-rate behavior, see :ref:`ml-gradient-optimizers`. For dropout, early
stopping, and batch normalization, see :ref:`ml-neural-regularization`.

Model Selection by Workload
---------------------------

.. list-table:: Deep learning applications and practical checks
   :header-rows: 1
   :widths: 30 32 38

   * - Workload
     - Starting point
     - Validation focus
   * - Image classification, detection, or segmentation
     - :doc:`convolutional_neural_networks` for spatial features and
       :ref:`ai-transfer-learning` for labeled datasets with limited examples.
     - Split by image source, device, or patient where relevant. Report
       task-specific metrics and inspect subgroup errors.
   * - Perception for autonomous systems
     - Pair a visual detector or segmenter with a temporal model where
       predictions need to stay consistent across frames.
     - Evaluate whole sequences across lighting and weather conditions.
       Measure inference latency on the target hardware.
   * - Speech or time-series forecasting
     - :doc:`recurrent_and_sequence_models` for stateful streams. Compare with
       a temporal convolution or attention model if long context matters.
     - Measure latency and use chronological splits for forecasting.
   * - Translation, text generation, or classification
     - :ref:`ai-transformer-architecture` for context across tokens.
     - Evaluate on representative input lengths, languages, and domains.
   * - Recommendation and ranking
     - Start with :doc:`../../data_analytics/machine_learning/collaborative_filtering`.
       Compare with learned embeddings and a ranking model when interactions
       are abundant.
     - Use time-based splits and check performance for new users and items.
   * - Compression, denoising, or anomaly scoring
     - :ref:`ml-autoencoders` to learn a representation by reconstruction.
     - Compare against a simple baseline and choose thresholds on held-out data.
   * - Synthetic image generation
     - A `generative adversarial network <https://arxiv.org/abs/1406.2661>`__
       trains a generator against a discriminator that distinguishes real
       and generated samples.
     - Check both realism and diversity. Samples can look plausible while
       covering only a narrow part of the training distribution.

GPU Memory Budgeting & Serving
------------------------------

When deploying models to GPUs (e.g., NVIDIA A100, H100, L4):

* **Model Parameter Footprint:** A 7-billion parameter model in 16-bit floating point
  (FP16/BF16) requires :math:`7 \times 10^9 \times 2 \text{ bytes} \approx 14\text{ GB}`
  of VRAM just to load the weights.
* **KV Cache Overhead:** During autoregressive decoding, cached Key and Value vectors
  grow linearly with sequence length and batch concurrency.
* **Quantization:** Techniques such as INT8 and INT4 quantization (AWQ, GPTQ) compress
  weights, allowing larger models to fit into smaller GPU memory footprints with minimal
  loss in accuracy.

Related Topics
--------------

* :doc:`model_fundamentals` — Foundation model architectures and self-attention.
* :doc:`fine_tuning` — Parameter-Efficient Fine-Tuning (PEFT) and LoRA.
* :doc:`quantization` — Precision reduction and weight compression strategies.
* :doc:`../../devops/machine_learning_for_devops` — Batch GPU training, checkpointing, and 24/7 inference serving.
