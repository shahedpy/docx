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

To pull and run model:

.. code-block:: bash

    ollama pull [model_name]
