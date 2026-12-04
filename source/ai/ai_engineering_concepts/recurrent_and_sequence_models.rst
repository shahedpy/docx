.. _ai-recurrent-sequence-models:

Recurrent and Sequence Models: RNN, LSTM, and GRU
=================================================

Sequential data—such as sensor telemetry, financial time series, speech audio,
and natural language—carries meaning in temporal order. **Recurrent Neural
Networks (RNNs)** and their gated variants (**LSTM** and **GRU**) process
sequences one step at a time while maintaining a running hidden state that
summarizes prior context.

While Transformers have replaced recurrent models as the backbone of large
language models, understanding recurrence and gating remains essential for
low-memory streaming inference, edge time-series forecasting, and appreciating
why self-attention transformed modern AI.

.. contents:: Table of Contents
   :local:
   :depth: 2

.. figure:: assets/rnn-lstm-gru-gates.svg
   :alt: Three-panel architectural comparison of recurrent sequence models showing an unrolled Vanilla RNN passing hidden state across time steps, an LSTM cell with Forget, Input, and Output gates protecting a cell state highway, and a streamlined GRU cell with Reset and Update gates.
   :align: center
   :width: 100%
   :class: topic-infographic

   Recurrent architectures progress from a single unrolled hidden state (RNN) to gated memory control (LSTM and GRU).

Vanilla Recurrent Neural Networks (RNNs)
----------------------------------------

A standard feedforward network treats every input independently. A **Vanilla RNN**
introduces a feedback loop: at each time step :math:`t`, the network consumes
the current input :math:`x_t` together with the previous hidden state
:math:`h_{t-1}` to produce an updated hidden state :math:`h_t`:

.. math::

   h_t = \tanh(W_h h_{t-1} + W_x x_t + b) \qquad \hat{y}_t = \text{softmax}(W_y h_t + b_y)

**The Vanishing Gradient Bottleneck**:

During training via Backpropagation Through Time (BPTT), gradients flow
backward through products of time-step Jacobians. For this RNN the local
Jacobian is :math:`\operatorname{diag}(1-h_t^2)W_h`, so gradient behavior
depends on both the recurrent weights and the activations along the sequence.
Repeated contractions can erase signals from distant steps; repeated
amplification can destabilize updates. Gradient clipping limits exploding
gradients. Gated cells give gradients another path through time.

Long Short-Term Memory (LSTM)
-----------------------------

**Long Short-Term Memory (LSTM)** networks mitigate vanishing gradients with
two coupled states: the **hidden state (:math:`h_t`)** exposes information to
the next step and the **cell state (:math:`C_t`)** carries an additive memory
update across time steps. The direct cell-state path scales its gradient by
the forget gate on each step. Values near one can preserve that signal longer.

Three learned sigmoid (:math:`\sigma \in (0, 1)`) gates regulate what enters,
remains in, and leaves the cell state:

1. **Forget Gate (:math:`f_t`)**: Decides which historical components in
   :math:`C_{t-1}` should be erased based on the current input and prior hidden state:

   .. math::

      f_t = \sigma(W_f [h_{t-1}, x_t] + b_f)

2. **Input Gate (:math:`i_t`) and Candidate Update (:math:`\tilde{C}_t`)**:
   Determines which new information from :math:`x_t` should be written into the
   cell state:

   .. math::

      i_t = \sigma(W_i [h_{t-1}, x_t] + b_i) \qquad \tilde{C}_t = \tanh(W_c [h_{t-1}, x_t] + b_c)

   The cell state updates additively rather than solely through multiplicative
   squashing:

   .. math::

      C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t

3. **Output Gate (:math:`o_t`)**: Filters the updated cell state through
   :math:`\tanh` to expose the current step's hidden state :math:`h_t`:

   .. math::

      o_t = \sigma(W_o [h_{t-1}, x_t] + b_o) \qquad h_t = o_t \odot \tanh(C_t)

**Operational Strengths & Trade-offs**:

* Can preserve longer dependencies than a vanilla RNN, depending on the learned gates and task.
* Higher parameter count (four internal weight matrices per layer) increases
  memory usage and training latency compared to simpler gated units.

Gated Recurrent Unit (GRU)
--------------------------

The **Gated Recurrent Unit (GRU)** simplifies LSTM by merging the cell state and
hidden state into a single vector :math:`h_t` and replacing three gates with two:

1. **Reset Gate (:math:`r_t`)**: Controls how much of the previous hidden state
   :math:`h_{t-1}` contributes when proposing the candidate state :math:`\tilde{h}_t`.
2. **Update Gate (:math:`z_t`)**: Simultaneously decides how much of the old
   state to retain (:math:`1 - z_t`) and how much of the new candidate state to
   blend in (:math:`z_t`):

   .. math::

      z_t = \sigma(W_z [h_{t-1}, x_t]) \qquad r_t = \sigma(W_r [h_{t-1}, x_t])

   .. math::

      \tilde{h}_t = \tanh(W [r_t \odot h_{t-1}, x_t]) \qquad h_t = (1 - z_t) \odot h_{t-1} + z_t \odot \tilde{h}_t

Because GRUs eliminate the separate cell state and third gate, they contain
roughly 25% fewer parameters than LSTMs, converge faster on smaller datasets,
and fit tighter edge compute budgets while achieving comparable accuracy on many
time-series tasks.

PyTorch Sequence Model Skeleton
-------------------------------

The snippet below demonstrates a two-layer LSTM classifier over sequence inputs
(such as sensor windows or token embeddings):

.. code-block:: python

   import torch
   import torch.nn as nn

   class SequenceClassifier(nn.Module):
       def __init__(self, input_dim: int, hidden_dim: int, num_classes: int):
           super().__init__()
           self.lstm = nn.LSTM(
               input_size=input_dim,
               hidden_size=hidden_dim,
               num_layers=2,
               batch_first=True,
               dropout=0.2,
           )
           self.head = nn.Linear(hidden_dim, num_classes)

       def forward(self, x: torch.Tensor) -> torch.Tensor:
           # x shape: (batch, seq_len, input_dim)
           _, (h_n, _) = self.lstm(x)
           # Use final layer's hidden state h_n[-1] for sequence classification
           return self.head(h_n[-1])

Architecture Selection: CNN vs. RNN/LSTM/GRU vs. Transformer
------------------------------------------------------------

Selecting a deep learning backbone requires matching the model's inductive bias
and scaling complexity to the data topology and serving constraints.

.. figure:: assets/dl-architecture-comparison.svg
   :alt: Three-column comparison of CNNs (spatial grids and sliding kernels), RNN/LSTM/GRU networks (sequential O(1) streaming hidden state), and Transformers (parallel self-attention across all tokens).
   :align: center
   :width: 100%
   :class: topic-infographic

   Choosing between CNNs, recurrent models, and Transformers based on data topology, path length, and parallelism.

.. list-table:: Deep learning architecture comparison
   :header-rows: 1
   :widths: 16 20 22 22 20

   * - Architecture
     - Primary Data Topology
     - Training Parallelism
     - Core Strength
     - Key Limitation
   * - **CNN**
     - 2D/3D spatial grids (images, spectrograms)
     - High across spatial filters
     - Translation equivariance and local parameter sharing
     - Needs deep stacks or dilated kernels for global context
   * - **Vanilla RNN**
     - Short 1D sequences
     - Low (sequential step-by-step)
     - Minimal state footprint
     - Vanishing gradients on long horizons
   * - **LSTM**
     - Medium time series, streaming telemetry
     - Low (sequential step-by-step)
     - Cell state highway captures long-term dependencies
     - Slower training than Transformers; higher parameter count than GRU
   * - **GRU**
     - Edge time series, lightweight sequence modeling
     - Low (sequential step-by-step)
     - Fewer gates and faster convergence than LSTM
     - Sequential dependency still blocks parallel training
   * - **Transformer**
     - Token sequences, long documents, multimodal patches
     - Full sequence parallelism on GPUs
     - :math:`O(1)` path length between any two tokens via self-attention
     - Quadratic :math:`O(N^2)` attention cost and KV cache VRAM growth

Related Topics
--------------

* :doc:`model_fundamentals` — How Transformers and self-attention replaced
  sequential recurrence for foundation models.
* :doc:`convolutional_neural_networks` — Spatial kernels, pooling layers, and
  computer vision pipelines.
* :doc:`deep_learning_pipeline` — Training loops, backpropagation, and GPU
  inference mechanics.
* :doc:`../../data_analytics/machine_learning/supervised_learning` — Activation
  functions, perceptrons, and multilayer perceptrons.
