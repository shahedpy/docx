.. _ai-quantization:

Model Quantization
==================

Quantization stores model weights at lower precision. This can reduce memory
requirements and may improve inference speed on supported hardware. It can also
affect output quality. Results depend on the model, quantization method, runtime,
and workload.

A rough estimate for weight storage is:

.. math::

   \text{weight memory in bytes} \approx \text{parameter count} \times \frac{\text{bits per weight}}{8}

For example, 7 billion parameters stored at 16 bits require about 14 GB for
weights alone. Runtime memory also includes activations, context/KV cache,
metadata, and implementation overhead.

.. figure:: assets/model-quantization-overview.svg
   :alt: Model weights are converted from higher-precision values to a lower-precision representation before inference.
   :align: center
   :width: 100%
   :class: topic-infographic

   Lower precision can reduce weight memory; measure quality and speed on the target workload.

Formats and methods
-------------------

.. figure:: assets/quantization-precision-matrix.svg
   :alt: Example formats and precision levels, with approximate weight-memory trade-offs.
   :align: center
   :width: 100%
   :class: topic-infographic

   Memory figures are estimates; quantization formats and runtimes are not directly interchangeable.

* **GGUF:** A model file format commonly used with ``llama.cpp`` and Ollama.
  It supports several quantization variants; compare the runtime's supported
  formats and model-specific guidance.
* **GPTQ and AWQ:** Post-training weight quantization methods used by compatible
  inference runtimes. Calibration and runtime support affect results.
* **NF4 and QLoRA:** NF4 is a low-bit format used in some quantized training
  workflows, including QLoRA. It is not a general replacement for inference
  formats such as GGUF.

Choose by measurement
---------------------

1. Confirm that the model and runtime support the format and target hardware.
2. Measure memory use and generation speed with the expected context length and
   concurrency.
3. Compare output quality on representative tasks, including known edge cases.
4. Keep the unquantized or higher-precision baseline for comparison.

See :doc:`../ollama` for local model workflows and :ref:`ai-model-distillation`
for training a smaller model from teacher outputs.
