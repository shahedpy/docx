LangGraph Composition: Agents, Subgraphs, and Parallel Work
===========================================================

Composition keeps a workflow understandable as its responsibilities grow.
Use a higher-level agent when its standard model-and-tool loop fits. Use
subgraphs to encapsulate a multi-step capability, and parallel branches when
independent work can run at the same time.

.. figure:: assets/parallel-branches-and-subgraphs.svg
   :alt: A parent node fans out to documentation and catalog searches that run in parallel, then joins their updates. A separately outlined child research graph contains several internal steps but is exposed to its parent as one node.
   :align: center
   :width: 100%
   :class: topic-infographic

   Parallel branches reduce elapsed time for independent work; subgraphs hide internal detail behind a reusable graph boundary.

Choose the Right Abstraction
----------------------------

* **High-level agent:** LangChain's ``create_agent`` supplies the common model,
  tool, and loop setup. Use it when the application needs a standard agent
  harness and does not need to own every transition.
* **Custom graph:** Use ``StateGraph`` when the workflow needs application
  specific branches, repeatable steps, human interrupts, or explicit recovery
  boundaries.
* **Subgraph:** Compile a group of nodes as a graph and add it to a parent
  graph when the child has a coherent responsibility, state contract, or
  lifecycle.

LangChain agents use LangGraph primitives underneath, so starting with
``create_agent`` does not require implementing the lower-level graph directly.
Older examples may use ``langgraph.prebuilt.create_react_agent``; check the
current LangChain agent documentation and migration notes before adopting that
API in new code. A custom graph can also reuse lower-level helpers such as
``ToolNode`` when they fit the workflow.

Parallel Fan-Out and Fan-In
---------------------------

Independent branches can run concurrently. An edge with multiple source
nodes makes the destination wait until each predecessor in that group has
finished:

.. code-block:: python

   import operator
   from typing import Annotated
   from typing_extensions import TypedDict

   class ResearchState(TypedDict):
       query: str
       findings: Annotated[list[str], operator.add]
       summary: str

   builder.add_node("search_docs", search_docs)
   builder.add_node("search_catalog", search_catalog)
   builder.add_node("merge", merge_findings)
   builder.add_edge("plan", "search_docs")
   builder.add_edge("plan", "search_catalog")
   builder.add_edge(["search_docs", "search_catalog"], "merge")

Both branches write to ``findings``, so its reducer defines how those updates
are combined. Parallelism can reduce elapsed time; it does not reduce the
work, provider calls, or total cost. When an order matters, or results need a
deterministic merge, encode that requirement explicitly instead of depending
on branch completion order.

Subgraphs as Reusable Nodes
---------------------------

Compile a child graph and add it to a parent graph as a node. Direct composition
works when parent and child share compatible state channels. When their
schemas differ, call the child inside a wrapper node that maps parent state to
child input and maps the child output back to parent state. This makes the
data boundary visible and keeps private child fields from leaking into the
parent workflow.

Use a subgraph when it clarifies ownership, lets a multi-step capability be
reasoned about independently, or gives the parent a meaningful reusable unit.
Do not split a short linear function into a subgraph just to reduce the number
of visible nodes; extra state contracts and debugging context have a cost.

Related Topics
--------------

* :doc:`control_flow` — Conditional edges and bounded cycles.
* :doc:`persistence_and_review` — Checkpointing and approval gates.
* :doc:`../agent_orchestration` — Multi-agent topology and coordination.
* :doc:`../framework_selection` — Compare frameworks by workload and required control.

Further reading: `LangChain agents <https://docs.langchain.com/oss/python/langchain/agents>`__ and `LangGraph subgraphs <https://docs.langchain.com/oss/python/langgraph/use-subgraphs>`__.
