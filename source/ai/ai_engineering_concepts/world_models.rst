.. _ai-world-models:

World Models
============

A **world model** predicts how an environment may change over time. Depending on
its design, it may predict video frames, latent states, or the result of an
agent's action. These models are an active research area; generated states can
be inconsistent and should not be treated as a reliable physics simulation.

   World models predict possible future states; their accuracy depends on the task and data.

.. legacy-anchor:: how-they-differ-from-text-generation

World Models and Text Generation Compared
-----------------------------------------

A text model commonly predicts the next token in a sequence. A world model
predicts a possible next state from the current state and, in some systems, an
action:

.. math::

   s_{t+1} = f(s_t, a_t)

Here, :math:`s_t` represents the current state and :math:`a_t` an action. This
is a simplified description: models may work in a learned latent space rather
than directly representing physical objects or laws.

Some systems generate video that a user can influence, while others predict
state transitions for planning or robotics research. Interactivity alone does
not guarantee accurate object persistence, collisions, or physical behavior.

   Different model types predict different kinds of outputs and state changes.

Uses and limitations
--------------------

World models can support simulated rollouts, scenario generation, and policy
evaluation. Before using them to guide real actions:

* Compare predictions with held-out observations from the target environment.
* Measure failure rates for rare events and long rollouts.
* Keep safety checks and authorization outside the generated simulation.
* Treat sim-to-real transfer as an evaluation problem; success in simulation
  does not establish real-world safety.

For connecting models with external data tools and application protocols, see
:ref:`ai-mcp`. For multi-step reasoning systems, see :ref:`ai-agents`.
