LangGraph Routing and Control Flow
==================================

Edges define how execution moves through a graph. Use a normal edge when the
destination is known, a conditional edge when state determines the next step,
and a cycle when a workflow may repeat work. Every cycle needs a meaningful
exit condition and a separate execution limit as a backstop.

.. figure:: assets/bounded-routing-loop.svg
   :alt: A review node sends acceptable work to completion, sends work needing repair through a bounded revise loop, and routes exhausted attempts to an explicit stop result.
   :align: center
   :width: 100%
   :class: topic-infographic

   A useful cycle carries its attempt count in state and has an explicit exit when the limit is reached.

Conditional Edges
-----------------

A router is ordinary application logic. Return a declared node name or
``END``; keep the routing rule deterministic when the decision can be
expressed with ordinary code.

.. code-block:: python

   from typing import Literal
   from langgraph.graph import END

   def route_after_review(
       state: DraftState,
   ) -> Literal["finish", "revise", "stop"]:
       if state["quality_score"] >= 0.8:
           return "finish"
       if state["revision_count"] >= 2:
           return "stop"
       return "revise"

   builder.add_conditional_edges(
       "review",
       route_after_review,
       {"finish": "finish", "revise": "revise", "stop": "stop"},
   )

The route names map to nodes that must exist in the graph. The ``finish`` and
``stop`` nodes can each connect to ``END`` while returning distinct results.
This makes exhausted work visible instead of treating a failed quality check
as a successful completion.

Cycles Need Two Bounds
----------------------

Store a domain-level counter such as ``revision_count`` or ``tool_calls`` in
state. Increment it at the point where the work repeats, and route to a clear
fallback when it reaches its limit. Also set a graph execution limit as a
last-resort guard against a routing bug:

.. code-block:: python

   result = app.invoke(
       initial_state,
       config={"recursion_limit": 12},
   )

The state counter expresses intended product behavior; the recursion limit
protects the runtime from an unexpected loop. Neither is a replacement for a
budget on model calls, tool calls, elapsed time, or output size.

Command-Based Routing
---------------------

Conditional edges keep routing separate from the work that produced the
decision. A node may instead return ``Command(update=..., goto=...)`` when it
must update state and choose its destination as one operation. Avoid also
adding a static outgoing edge from that node unless both transitions are
intended; otherwise the graph may schedule both paths.

Retrieval Loops
---------------

Query rewriting, evidence grading, and iterative retrieval are application
patterns that can be expressed with the same conditional-edge and bounded-loop
mechanics. Keep the retrieval and evaluation policy in the canonical
:doc:`../agentic_rag` and :doc:`../production_rag/index` guides; this page
covers how to wire such a policy into a graph.

Parallel Branches
-----------------

When one node fans out to independent work, LangGraph can run the branches in
the same super-step. The next node can wait for all named predecessors. See
:doc:`composition` for the reducer and state-merge rules that make parallel
updates safe.

Related Topics
--------------

* :doc:`graph_fundamentals` — Define state and node responsibilities.
* :doc:`persistence_and_review` — Pause and resume execution at human review.
* :doc:`reliability_and_debugging` — Handle retries, failures, and run budgets.

Further reading: `Control flow <https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow>`__ and `Send and Command <https://docs.langchain.com/oss/python/langgraph/graph-api-send-command>`__.
