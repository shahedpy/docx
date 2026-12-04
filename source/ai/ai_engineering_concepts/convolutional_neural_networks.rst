.. _ai-convolutional-neural-networks:

Convolutional Neural Networks (CNNs)
====================================

A **Convolutional Neural Network (CNN)** is a specialized deep learning architecture
designed for grid-structured data—such as 2D images, video frames, spectrograms,
and spatial sensor arrays. Instead of connecting every input pixel to every hidden
neuron, CNNs slide small, learnable weight matrices (**kernels** or **filters**)
across the input tensor to extract local patterns and compose them into a hierarchy
of increasingly abstract visual features.

Overview
--------

Standard feedforward networks (:ref:`Multilayer Perceptrons <neural-networks>`) flatten
an image into a 1D vector, destroying 2D neighborhood structure and triggering a
severe parameter explosion. A single fully connected layer on a modest
:math:`224 \times 224 \times 3` RGB image (:math:`150{,}528` inputs) with
:math:`1{,}000` hidden units requires over :math:`150\text{ million}` parameters in
that first layer alone.

CNNs overcome this limitation through three structural **inductive biases**:

1. **Local Connectivity (Receptive Fields):** Each neuron in a convolutional layer
   inspects only a small spatial neighborhood (such as a :math:`3 \times 3` or
   :math:`5 \times 5` patch), preserving local pixel relationships such as edges,
   corners, and color gradients.
2. **Parameter Sharing:** The same kernel weights slide across every spatial position
   of the input. A filter trained to detect a vertical ear edge works identically
   whether the object appears in the top-left or bottom-right corner, reducing
   weights by orders of magnitude.
3. **Translation Equivariance and Invariance:** Shifting an object in the input image
   shifts its corresponding activation in the feature map (**equivariance**), while
   subsequent pooling layers make downstream predictions tolerant to small spatial
   displacements (**invariance**).

.. contents:: Table of Contents
   :local:
   :depth: 2

End-to-End CNN Forward-Pass Architecture
----------------------------------------

A classic image-classification CNN transforms a raw pixel grid into calibrated class
probabilities across five coordinated stages:

.. figure:: assets/cnn-pipeline-architecture.svg
   :alt: End-to-end convolutional neural network pipeline showing an input pixel grid with a 3x3 receptive field, convolution and ReLU feature maps, 2x2 max pooling, fully connected dense layers, and softmax class probabilities (Cat 95%, Dog 3%, Bird 2%).
   :align: center
   :width: 100%
   :class: topic-infographic

   End-to-end CNN forward pass: local receptive fields extract edge and motif feature maps, pooling compresses spatial resolution, and dense layers map global features to class probabilities.

1. Input Tensor
~~~~~~~~~~~~~~~

Digital images are represented numerically as multi-dimensional arrays (tensors) of
pixel intensities of shape :math:`(H, W, C)` (or :math:`(B, C, H, W)` in PyTorch
batches), where :math:`H` is height, :math:`W` is width, and :math:`C` is channel
depth (:math:`C = 1` for grayscale, :math:`C = 3` for RGB). Pixel values are
typically normalized (for example, scaled to :math:`[0, 1]` or standardized per
channel) before entering the first convolutional layer.

2. Convolutional Layer and Activation (ReLU)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A small **kernel** (for example, :math:`3 \times 3`) slides across the input tensor
one step at a time, computing an element-wise dot product at each spatial location.
After adding a learned scalar bias :math:`b`, an element-wise non-linear activation—most
commonly **ReLU** (:math:`\text{ReLU}(z) = \max(0, z)`)—zeros out negative
responses so the network can model non-linear visual boundaries.

3. Feature Maps (Multi-Filter Representations)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A single kernel detects only one visual pattern (such as vertical edges). A
convolutional layer applies :math:`F` independent kernels in parallel, producing a
stack of :math:`F` **feature maps** (output channels :math:`C_{\text{out}} = F`).

* **Shallow layers** learn Gabor-like edge detectors, directional gradients, and
  color-contrast filters.
* **Intermediate layers** combine low-level edges into textures, corners, contours,
  and recurring motifs.
* **Deep layers** assemble geometric motifs into semantic object parts (eyes, ears,
  wheels, fur textures) spanning large portions of the image.

4. Spatial Pooling
~~~~~~~~~~~~~~~~~~

**Pooling layers** downsample each feature map independently across spatial
dimensions (:math:`H` and :math:`W`), leaving the channel depth :math:`F` unchanged.
A :math:`2 \times 2` pooling window with stride :math:`2` halves both height and
width, reducing the spatial activation count by :math:`75\%`. This cuts downstream
memory and FLOPs, enlarges the effective receptive field of deeper layers, and
suppresses sensitivity to minor pixel shifts.

5. Fully Connected Head and Softmax Output
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Once spatial features are compact, the 3D tensor of feature maps is **flattened** into
a 1D vector (or condensed via **Global Average Pooling**) and passed into one or more
**fully connected (dense) layers** (:math:`\mathbf{z} = \mathbf{W}\mathbf{x} + \mathbf{b}`).
The final dense layer outputs one raw score (**logit**) per target class, and a
**softmax** function converts those logits into a probability distribution summing to
:math:`1.0` (for example, ``Cat: 95%``, ``Dog: 3%``, ``Bird: 2%``).

Mathematical Mechanics of Convolution and Pooling
-------------------------------------------------

.. figure:: assets/cnn-convolution-and-pooling-mechanics.svg
   :alt: Detailed numerical mechanics of a CNN: left panel shows 2D cross-correlation of a 4x4 input patch with a 3x3 Sobel vertical edge kernel producing a feature response; right panel shows 2x2 stride-2 max pooling downsampling a 4x4 matrix into 2x2.
   :align: center
   :width: 100%
   :class: topic-infographic

   Numerical mechanics: a 3x3 vertical Sobel kernel highlights directional intensity transitions, while 2x2 stride-2 max pooling retains peak local activations.

2D Discrete Cross-Correlation (CNN Convolution)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Given a 2D single-channel input matrix :math:`I` and a :math:`k \times k` kernel
:math:`K`, the output feature map value :math:`S(i, j)` at row :math:`i` and column
:math:`j` is computed by sliding :math:`K` over :math:`I` and summing element-wise
products:

.. math::

   S(i, j) = (I * K)(i, j) = \sum_{m=0}^{k-1} \sum_{n=0}^{k-1} I(i + m, j + n)\, K(m, n)

As a concrete example, consider a classical **vertical edge detector** (Sobel
horizontal-gradient kernel):

.. math::

   K = \begin{bmatrix}
   -1 & 0 & 1 \\
   -2 & 0 & 2 \\
   -1 & 0 & 1
   \end{bmatrix}

* In uniform regions (constant pixel intensity across columns), negative weights on
  the left cancel positive weights on the right, yielding :math:`S(i, j) \approx 0`.
* Across a vertical boundary where left pixels are :math:`0` and right pixels are
  :math:`2`, the weighted sum spikes to :math:`0(-1-2-1) + 0(0) + 2(1+2+1) = 8`,
  lighting up the vertical edge in the output feature map.

In classical image processing, kernels like Sobel are hand-crafted. In a CNN, every
entry of :math:`K` is a **learnable parameter** initialized randomly and optimized
end-to-end via backpropagation and gradient descent.

.. note::

   **Cross-Correlation vs. Mathematical Convolution:** Pure mathematical convolution
   flips the kernel horizontally and vertically (:math:`I(i - m, j - n) K(m, n)`).
   Deep learning libraries such as PyTorch (``nn.Conv2d``) and TensorFlow implement
   **cross-correlation** (:math:`I(i + m, j + n) K(m, n)`) without flipping the kernel,
   because a flipped learned kernel produces the exact same representational capacity
   during training.

Multi-Channel Convolution and Parameter Count
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Real images and intermediate feature maps have multiple channels (:math:`C_{\text{in}}`).
Each output filter therefore uses a 3D kernel of shape
:math:`k_h \times k_w \times C_{\text{in}}`, summing across all input channels at each
spatial position to produce one 2D output map. With :math:`C_{\text{out}}` filters
and one bias term per filter, total learnable parameters in a standard 2D
convolutional layer are:

.. math::

   \text{Parameters} = \left(k_h \cdot k_w \cdot C_{\text{in}} + 1\right) \times C_{\text{out}}

For example, a :math:`3 \times 3` layer mapping :math:`64` input channels to
:math:`128` output channels uses only :math:`(3 \times 3 \times 64 + 1) \times 128 = 73{,}856`
parameters regardless of whether the input image is :math:`64 \times 64` or
:math:`1024 \times 1024`.

Kernel Size, Stride, Padding, and Spatial Output Dimensions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Three hyperparameters control how a kernel traverses an input tensor of spatial size
:math:`W \times W` (applied symmetrically to height :math:`H` and width :math:`W`):

* **Kernel Size (:math:`K`):** Spatial footprint of the filter (commonly
  :math:`3 \times 3` or :math:`1 \times 1` for channel projection). Two stacked
  :math:`3 \times 3` layers achieve the same :math:`5 \times 5` effective receptive
  field as one :math:`5 \times 5` layer with fewer parameters (:math:`18` vs. :math:`25`
  per channel) and an extra non-linearity.
* **Stride (:math:`S`):** Number of pixels the kernel shifts between evaluations.
  :math:`S = 1` preserves resolution; :math:`S = 2` downsamples spatial dimensions by
  half.
* **Padding (:math:`P`):** Zero-valued border pixels added around the input.
  **Valid padding** (:math:`P = 0`) shrinks spatial output at every layer and gives
  corner pixels less coverage; **Same padding** (:math:`P = \lfloor K / 2 \rfloor`
  for odd :math:`K` and :math:`S = 1`) preserves :math:`H_{\text{out}} = H_{\text{in}}`.

The resulting output spatial dimension :math:`O` along each axis is:

.. math::

   O = \left\lfloor \frac{W - K + 2P}{S} \right\rfloor + 1

Pooling Mechanics: Max, Average, and Global Average Pooling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pooling aggregates activations within local :math:`K \times K` neighborhoods and
introduces **zero learnable parameters**:

* **Max Pooling (``nn.MaxPool2d``):** Emits the maximum activation in each window.
  For example, a :math:`2 \times 2` max-pool with stride :math:`2` over a
  :math:`4 \times 4` feature map reduces it to :math:`2 \times 2`:

  .. math::

     \begin{bmatrix}
     0 & 0 & 9 & 8 \\
     0 & 2 & 9 & 4 \\
     0 & 5 & 9 & 0 \\
     0 & 7 & 9 & 0
     \end{bmatrix}
     \xrightarrow{2 \times 2 \text{ MaxPool, } S=2}
     \begin{bmatrix}
     \max(0,0,0,2) & \max(9,8,9,4) \\
     \max(0,5,0,7) & \max(9,0,9,0)
     \end{bmatrix}
     =
     \begin{bmatrix}
     2 & 9 \\
     7 & 9
     \end{bmatrix}

  Max pooling excels at preserving sharp edge and texture detections even if the
  feature shifts by one pixel.

* **Average Pooling (``nn.AvgPool2d``):** Computes the arithmetic mean of each
  window, smoothing background responses rather than isolating peak activations.
* **Global Average Pooling (``nn.AdaptiveAvgPool2d((1, 1))``):** Reduces each entire
  :math:`H \times W` channel map to a single scalar average, collapsing
  :math:`(B, C, H, W)` to :math:`(B, C, 1, 1)`. Modern architectures (such as ResNet
  and ConvNeXt) use Global Average Pooling before the final linear classifier to
  support arbitrary input resolutions and eliminate parameter-heavy ``Flatten`` dense
  layers.

Softmax Classification Head
~~~~~~~~~~~~~~~~~~~~~~~~~~~

For mutually exclusive classification across :math:`K` classes, the final fully
connected layer emits a logit vector :math:`\mathbf{z} = (z_1, \dots, z_K)`. The
**softmax** operator exponentiates and normalizes these logits into calibrated
probabilities:

.. math::

   P(y = c \mid \mathbf{x}) = \text{softmax}(\mathbf{z})_c = \frac{e^{z_c}}{\sum_{j=1}^{K} e^{z_j}}

Every output probability satisfies :math:`0 < P(y = c \mid \mathbf{x}) < 1`, and
:math:`\sum_{c=1}^{K} P(y = c \mid \mathbf{x}) = 1`.

Practical PyTorch Implementation
--------------------------------

Modern CNN blocks pair ``Conv2d`` with **Batch Normalization** (``BatchNorm2d``) to
stabilize activation distributions across mini-batches, followed by ``ReLU`` and
downsampling. Using ``AdaptiveAvgPool2d((1, 1))`` keeps the classifier independent of
the exact input image size. See :ref:`ml-neural-regularization` for batch
normalization during training and serving, and :ref:`ai-neural-loss-functions`
for matching a classification head to its loss.

.. code-block:: python

   import torch
   import torch.nn as nn


   class ConvClassifier(nn.Module):
       """Compact CNN for 3-channel image classification."""

       def __init__(self, num_classes: int = 3) -> None:
           super().__init__()
           self.features = nn.Sequential(
               # Block 1: (B, 3, 64, 64) -> (B, 32, 32, 32)
               nn.Conv2d(in_channels=3, out_channels=32, kernel_size=3, padding=1, bias=False),
               nn.BatchNorm2d(32),
               nn.ReLU(inplace=True),
               nn.MaxPool2d(kernel_size=2, stride=2),

               # Block 2: (B, 32, 32, 32) -> (B, 64, 16, 16)
               nn.Conv2d(in_channels=32, out_channels=64, kernel_size=3, padding=1, bias=False),
               nn.BatchNorm2d(64),
               nn.ReLU(inplace=True),
               nn.MaxPool2d(kernel_size=2, stride=2),

               # Block 3: (B, 64, 16, 16) -> (B, 128, 16, 16)
               nn.Conv2d(in_channels=64, out_channels=128, kernel_size=3, padding=1, bias=False),
               nn.BatchNorm2d(128),
               nn.ReLU(inplace=True),
           )
           # Global Average Pooling: (B, 128, H, W) -> (B, 128, 1, 1)
           self.pool = nn.AdaptiveAvgPool2d((1, 1))
           self.classifier = nn.Sequential(
               nn.Flatten(),
               nn.Dropout(p=0.2),
               nn.Linear(128, num_classes),
           )

       def forward(self, x: torch.Tensor) -> torch.Tensor:
           x = self.features(x)
           x = self.pool(x)
           return self.classifier(x)  # Raw logits; apply CrossEntropyLoss during training


   if __name__ == "__main__":
       model = ConvClassifier(num_classes=3)
       model.eval()
       sample_batch = torch.randn(4, 3, 64, 64)
       with torch.no_grad():
           logits = model(sample_batch)
           probs = torch.softmax(logits, dim=1)
       print("Logits shape:", tuple(logits.shape))       # (4, 3)
       print("Sample probs:", probs[0].tolist())         # Sums to 1.0

Notice that ``bias=False`` is used on ``Conv2d`` whenever ``BatchNorm2d`` immediately
follows it, because BatchNorm subtracts the channel mean and learns its own shift
parameter :math:`\beta`, making a convolutional bias redundant.

Architecture Evolution and Trade-Offs
-------------------------------------

CNNs remain a core building block across computer vision, medical imaging, edge
inference, and multimodal encoders. Selecting between a dense MLP, classical CNN,
modern CNN, or Vision Transformer (ViT) depends on data scale, latency targets, and
hardware constraints:

.. list-table:: Comparison of spatial and vision model architectures
   :header-rows: 1
   :widths: 20 22 28 30

   * - Architecture
     - Spatial Inductive Bias
     - Key Mechanisms
     - Engineering Fit & Trade-Offs
   * - **Dense MLP**
     - None (permutation-agnostic)
     - Flattened all-to-all ``Linear`` layers
     - Unsuitable for raw images; massive parameter count and poor spatial generalization.
   * - **Classical CNN (LeNet, VGG)**
     - Strong (local receptive fields, translation equivariance)
     - Stacked :math:`3 \times 3` Conv + MaxPool + large Flatten MLP head
     - Simple and interpretable; heavy parameter footprint in final dense layers; degrades at high depth without residual skips.
   * - **Modern CNN (ResNet, MobileNet, ConvNeXt)**
     - Strong (hierarchical local + bottleneck mixing)
     - Residual skip connections (:math:`x + F(x)`), :math:`1 \times 1` pointwise / depthwise separable convolutions, Global Average Pooling
     - High accuracy with low latency; excels on small-to-medium datasets and edge/mobile hardware.
   * - **Vision Transformer (ViT)**
     - Weak (learns spatial layout via patch embeddings & positional encodings)
     - Patch tokenization + global :ref:`self-attention <ai-attention-mechanism>` across all image patches
     - Captures global long-range context immediately; requires large pretraining corpora or strong regularization to avoid overfitting.

Common Architectural Pitfalls and Verification
----------------------------------------------

1. **Double-Applying Softmax Before ``CrossEntropyLoss``:**
   PyTorch's ``nn.CrossEntropyLoss`` applies ``log_softmax`` internally for numerical
   stability. Returning ``torch.softmax(logits, dim=1)`` from ``forward()`` and
   passing it to ``CrossEntropyLoss`` compresses gradients and degrades convergence.
   Return raw logits from ``forward()``, and apply ``torch.softmax`` only at
   inference time when displaying probabilities.

2. **Hardcoded ``Flatten`` Dimensions Breaking on Resolution Changes:**
   Replacing ``AdaptiveAvgPool2d`` with ``nn.Linear(128 * 16 * 16, num_classes)``
   crashes with a shape mismatch error if an evaluation image arrives at
   :math:`128 \times 128` instead of :math:`64 \times 64`. Use Global Average Pooling
   (``AdaptiveAvgPool2d((1, 1))``) whenever variable input resolutions may occur.

3. **Channel-Order Mismatch (NCHW vs. NHWC):**
   PyTorch expects tensors in **channels-first** order ``(B, C, H, W)``, whereas
   NumPy, OpenCV, Pillow, and TensorFlow default to **channels-last** ``(H, W, C)``.
   Feeding an unpermuted ``(B, H, W, C)`` array into ``nn.Conv2d`` raises a channel
   count error (e.g., expected 3 channels, got 64). Convert NumPy image batches with
   ``tensor.permute(0, 3, 1, 2)``.

4. **Forgetting ``model.eval()`` During Validation or Inference:**
   Leaving a CNN in training mode keeps ``Dropout`` active and updates ``BatchNorm2d``
   running statistics on single-sample or small-batch inference inputs, causing
   non-deterministic or inaccurate predictions. Always call ``model.eval()`` and wrap
   inference in ``with torch.no_grad():``.

5. **Verification Checks:**
   Before training on real datasets, run a single-batch shape and gradient sanity
   check: confirm the forward output shape is ``(B, num_classes)``, verify
   ``torch.allclose(probs.sum(dim=1), torch.ones(B))``, and verify the model can
   overfit a tiny 8-sample batch to near-zero loss to catch broken loss wiring or
   frozen gradients early.

Related Topics
--------------

* :doc:`deep_learning_pipeline` covers PyTorch training loops, backpropagation, and GPU VRAM budgeting.
* :doc:`model_fundamentals` covers Transformer self-attention and sequence modeling.
* :doc:`../ai_paradigms` contrasts Layer 3 Deep Learning against rule-based, classical ML, generative, and agentic paradigms.
* :ref:`neural-networks` covers foundational Multilayer Perceptrons, activations, and backpropagation derivations.
* :doc:`../../devops/machine_learning_for_devops` covers distributed GPU training, checkpointing, and inference serving.
