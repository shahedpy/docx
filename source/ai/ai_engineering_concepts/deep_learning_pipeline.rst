.. _ai-deep-learning-pipeline:

Deep Learning Pipeline: Training Loops and Inference Mechanics
==============================================================

Understanding the deep learning lifecycle gives engineers the intuition required
to diagnose why models fail, select appropriate loss functions, fine-tune models
effectively, and optimize low-latency inference serving on specialized hardware.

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
   features = torch.randn(1000, 32)
   labels = torch.randint(0, 2, (1000,))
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
           total_loss += loss.item()

       avg_loss = total_loss / len(dataloader)
       print(f"Epoch {epoch + 1}: Loss = {avg_loss:.4f}")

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
