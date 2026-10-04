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

Running Models
--------------

Download model files:

.. code-block:: bash

    ollama pull MODEL_NAME

Verification and Model Management
---------------------------------

Install Ollama using its platform-specific installer and start its local
runtime. Replace ``MODEL_NAME`` with an available model tag that fits the host's
memory and disk budget:

.. code-block:: bash

   ollama pull MODEL_NAME
   ollama run MODEL_NAME
   ollama list
   ollama show MODEL_NAME
   ollama ps
   ollama stop MODEL_NAME

``pull`` downloads model files; ``run`` starts an interactive prompt and can
also download a missing model. ``ps`` lists models currently loaded in memory.
Model quality and speed depend on the model, quantization, and hardware. Keep
the local API private unless authentication and network controls are added.

- `Ollama installation <https://ollama.com/download>`__
- `Ollama CLI reference <https://docs.ollama.com/cli>`__
