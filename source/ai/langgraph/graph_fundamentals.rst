LangGraph Graph Fundamentals
============================

Start by translating a real workflow into small operations and the data they
must share. A LangGraph node reads the current state and returns an update. An
edge determines which node runs next. The state schema defines the shared
channels and, where needed, how their updates are combined.

.. figure:: assets/state-and-node-execution.svg
   :alt: START leads to a normalize node and then a draft node before END. Both nodes read one shared state object; their returned fields are merged into it.
   :align: center
   :width: 100%
   :class: topic-infographic

   State is the shared data contract between node functions.

Graph Building Blocks
---------------------

.. list-table:: Graph API concepts
   :header-rows: 1
   :widths: 18 42 40

   * - Concept
     - Responsibility
     - Design question
   * - **State**
     - Carries task input, intermediate results, and decisions between nodes.
     - Which data must survive from one step to another?
   * - **Node**
     - A Python function or compiled subgraph that reads state and returns an update.
     - What is one independently understandable unit of work?
   * - **Edge**
     - Runs a known next node or routes to a destination selected at runtime.
     - Is the next step fixed, conditional, or parallel?
   * - **Reducer**
     - Combines a channel's new value with its existing value.
     - Should this update replace, append, or otherwise merge data?

Define State Before Nodes
-------------------------

Use a schema that describes values the workflow actually passes between
steps. ``TypedDict`` is a lightweight option; a Pydantic model can add runtime
validation when state crosses an untrusted boundary. Mark outputs that are
produced later as optional in the input state shape:

.. code-block:: python

   from typing_extensions import NotRequired, TypedDict

   class DraftState(TypedDict):
       question: str
       normalized_question: NotRequired[str]
       answer: NotRequired[str]

Avoid storing values that can be cheaply recomputed, duplicated prompt text,
or credentials. Keep raw facts in state and format model prompts at the node
that needs them. This makes saved state easier to inspect and allows prompts
to change without rewriting historical state.

Write Focused Nodes
-------------------

Nodes should return only the keys they changed. LangGraph merges that partial
update into the current state; it does not require every node to rebuild the
whole state dictionary.

.. code-block:: python

   def normalize(state: DraftState) -> dict:
       return {"normalized_question": state["question"].strip()}

   def draft(state: DraftState) -> dict:
       question = state["normalized_question"]
       return {"answer": f"Draft for: {question}"}

These pure examples make the graph mechanics visible. Replace the draft body
with a model call when the application needs generation. Keep provider calls,
database writes, and tool execution behind explicit node functions so their
inputs, failures, and retry behavior can be reviewed independently.

Compile and Invoke a Small Graph
--------------------------------

``START`` and ``END`` are graph sentinels. ``compile`` checks and prepares the
declared graph; ``invoke`` runs it with an initial state and returns the final
state.

.. code-block:: python

   from langgraph.graph import END, START, StateGraph

   builder = StateGraph(DraftState)
   builder.add_node("normalize", normalize)
   builder.add_node("draft", draft)
   builder.add_edge(START, "normalize")
   builder.add_edge("normalize", "draft")
   builder.add_edge("draft", END)

   app = builder.compile()
   result = app.invoke({"question": "  How do refunds work?  "})

The result contains the original question and the values written by both
nodes. The node and edge names form an inspectable execution topology; a
workflow is not limited to a one-way chain.

Reducers and Concurrent Updates
-------------------------------

Without a reducer, a state channel's new value replaces its previous value.
For append-style updates, declare a reducer explicitly:

.. code-block:: python

   import operator
   from typing import Annotated

   class ResearchState(TypedDict):
       notes: Annotated[list[str], operator.add]

Nodes can then return only the new notes. Reducers are especially important
when parallel nodes write to the same channel. If concurrent writes have no
defined merge rule, the graph raises an update error instead of silently
choosing one result. For conversation messages, use LangGraph's
``add_messages`` reducer when message-ID-aware updates are needed.

Related Topics
--------------

* :doc:`control_flow` — Route between nodes and keep graph cycles bounded.
* :doc:`composition` — Merge parallel results and group work into subgraphs.
* :doc:`persistence_and_review` — Save graph state between invocations.

Further reading: `Define and update state <https://docs.langchain.com/oss/python/langgraph/graph-api-state>`__ and `Graph API overview <https://docs.langchain.com/oss/python/langgraph/graph-api>`__.
