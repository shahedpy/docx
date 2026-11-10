Ollama
======

.. figure:: assets/ollama-topic-map.svg
   :alt: A remote registry provides model layers through ollama pull. On the local machine, the
         Ollama runtime loads those files, accepts a CLI or application prompt, and generates
         response tokens.
   :align: center
   :width: 100%
   :class: topic-infographic

   Model files and inference live on the local host.

Ollama downloads and runs open-weight models on macOS, Linux, and Windows. A
hosted inference account is not needed to run a local model. Its local HTTP API
also provides an OpenAI-compatible endpoint for supported client workflows.

For model concepts—quantization formats, distillation, and context windows—see
:ref:`ai-quantization` and :ref:`ai-model-distillation` in
:doc:`ai_engineering_concepts/index`.

Installation
------------

Download the platform installer from `ollama.com/download <https://ollama.com/download>`__
and follow its instructions. On macOS, Ollama runs as a background menu-bar
application after installation.

Verify the installation:

.. code-block:: bash

   ollama --version

Running Models
--------------

Download a model and start an interactive prompt:

.. code-block:: bash

   ollama pull MODEL_NAME
   ollama run MODEL_NAME

``pull`` downloads model weights from the Ollama registry. ``run`` starts the
model in an interactive terminal session and also downloads the model if it is
not already present. Exit the session with ``/bye`` or ``Ctrl+D``.

Model Management
----------------

.. code-block:: bash

   ollama list              # Models downloaded on this machine
   ollama show MODEL_NAME   # Architecture, parameters, quantization, context length
   ollama ps                # Models currently loaded in memory
   ollama stop MODEL_NAME   # Unload a model from memory
   ollama rm MODEL_NAME     # Delete a model from disk

``ps`` shows which models occupy GPU or CPU memory. Use ``stop`` to free memory
before loading a large model on constrained hardware.

Choosing a Model
----------------

Pick a model that fits within available memory. The figures below are rough
starting points, not a fit guarantee:

.. list-table:: Model size and memory requirements
   :header-rows: 1
   :widths: 20 20 30 30

   * - Parameter count
     - Quantization
     - Approximate VRAM or RAM
     - Typical use
   * - 1B–3B
     - Q4_K_M
     - 1 – 3 GB
     - Fast completions, simple tasks, edge devices
   * - 7B–8B
     - Q4_K_M
     - 5 – 6 GB
     - General coding and chat; runs on most laptops
   * - 13B–14B
     - Q4_K_M
     - 8 – 10 GB
     - Better reasoning; needs 16 GB RAM or a mid-range GPU
   * - 32B–34B
     - Q4_K_M
     - 20 – 24 GB
     - Strong reasoning; needs a high-memory GPU or Apple M-series with 32 GB+
   * - 70B and larger
     - Q4_K_M
     - 40 GB+
     - Near-frontier quality; requires a multi-GPU or Apple M-series with 64 GB+

Common open-weight model families available on the registry include
**Llama** (Meta), **Mistral** and **Mixtral** (Mistral AI), **Gemma**
(Google), **Qwen** (Alibaba), **Phi** (Microsoft), and **DeepSeek**.
Memory use also depends on the model file, quantization, context length, KV
cache, runtime overhead, and how much work runs on the GPU or CPU. Test the
models on the tasks you care about. Browse available tags at
`ollama.com/library <https://ollama.com/library>`__.

Model tags identify a particular size or variant and can change over time.
Use ``ollama show MODEL_NAME`` to inspect a downloaded model's format.

API Server and OpenAI-Compatible Endpoint
-----------------------------------------

Ollama exposes a local REST API on ``http://localhost:11434`` by default.
The ``/api/chat`` and ``/api/generate`` endpoints follow Ollama's native
format. The ``/v1/chat/completions`` endpoint is OpenAI-compatible, allowing
direct use of the ``openai`` Python library or any client that accepts a
custom base URL.

.. code-block:: python

   from openai import OpenAI

   client = OpenAI(
       base_url="http://localhost:11434/v1",
       api_key="ollama",          # Required by the client but not validated locally
   )

   response = client.chat.completions.create(
       model="llama3.2",
       messages=[{"role": "user", "content": "Explain model quantization briefly."}],
   )
   print(response.choices[0].message.content)

Streaming works with the same client by setting ``stream=True``.

To listen beyond the local machine, set the host environment variable before
starting Ollama:

.. code-block:: bash

   OLLAMA_HOST=0.0.0.0 ollama serve

The local server does not provide built-in authentication. Keep it bound to
localhost unless you have configured appropriate network access controls and
an authenticated gateway.

Modelfile: Custom Models and System Prompts
-------------------------------------------

A ``Modelfile`` defines a custom model variant derived from an existing base.
Use it to set a persistent system prompt, change parameters, or bundle a
template for a specific task.

.. code-block:: text

   FROM llama3.2

   SYSTEM """
   You are a concise technical assistant. Answer in plain English.
   Cite sources when available. If you do not know, say so.
   """

   PARAMETER temperature 0.2
   PARAMETER top_p 0.9

Build and run the custom model:

.. code-block:: bash

   ollama create my-assistant -f Modelfile
   ollama run my-assistant

The ``PARAMETER`` directive sets any sampling parameter supported by the
underlying model. See the `Modelfile reference
<https://docs.ollama.com/reference/modelfile>`__ for the full list of
directives.

Troubleshooting
---------------

**Model loads slowly or falls back to CPU**
   If VRAM is insufficient, Ollama may offload layers to CPU. Check the
   running model with ``ollama ps``. Try a smaller model or a less compressed
   quantization if memory allows, then compare output quality on your task.

**``ollama: command not found``**
   The Ollama command is not on the ``PATH``. Confirm installation completed,
   then open a new terminal. Check the installer's instructions for your
   platform if the command remains unavailable.

**Port 11434 already in use**
   Check whether an Ollama server is already running. ``ollama stop
   MODEL_NAME`` unloads a model; it does not stop the server. On macOS or
   Linux, ``lsof -i :11434`` can help identify which process owns the port.

**Model output quality is poor**
   Try a larger model or a lower quantization level for the same model
   (for example ``Q5_K_M`` instead of ``Q4_K_M``). Adjust the system
   prompt using a ``Modelfile``.

Related Topics
--------------

* :ref:`ai-quantization` — Quantization formats (GGUF, AWQ, NF4) and
  precision tiers.
* :ref:`ai-model-distillation` — How small student models are trained from
  frontier teachers.
* :doc:`ai_engineering_concepts/index` — Context windows, temperature, and
  sampling parameters.
* `Ollama CLI reference <https://docs.ollama.com/cli>`__
* `Ollama library <https://ollama.com/library>`__
* `Modelfile reference <https://docs.ollama.com/reference/modelfile>`__
