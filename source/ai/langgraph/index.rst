.. _langgraph-guide:

LangGraph: Stateful Agent Workflows
===================================

LangGraph is a Python orchestration runtime for workflows whose state and
control flow need to remain explicit. A graph is made from **nodes** that do
work, **edges** that select what runs next, and shared **state** that carries
data between steps. Nodes can call models and tools, but LangGraph does not
require a particular model provider or agent design.

Use the Graph API when a task has meaningful branches or loops, needs durable
checkpoints, or must pause and resume at review boundaries. For a fixed sequence
of ordinary function calls, plain Python may be easier to operate. For a
standard model-and-tool loop, start with LangChain's higher-level
``create_agent`` API and move to a custom graph when the workflow needs finer
control.

Learning Path
-------------

1. :doc:`graph_fundamentals` — Define state, write small nodes, and compile a
   minimal graph.
2. :doc:`control_flow` — Add conditional routes, bounded cycles, and parallel
   branches.
3. :doc:`persistence_and_review` — Persist each thread, stream progress, and
   pause safely for human input.
4. :doc:`composition` — Compose reusable subgraphs and decide when a higher
   level agent is enough.
5. :doc:`reliability_and_debugging` — Place retry boundaries, contain costs,
   inspect graph structure, and test failure paths.

Prerequisites
-------------

This guide uses Python and LangGraph's current ``StateGraph`` Graph API. Install
the graph package in the environment for the project:

.. code-block:: console

   pip install -U langgraph

Add the integration package for the model or service used by the application.
Graph construction itself does not require a model API key. Keep credentials
in the application's secret manager or environment, not in graph state.

Framework Boundaries
--------------------

LangGraph provides orchestration primitives and a runtime. The application
still owns authentication, tenant isolation, tool authorization, business
records, and any external side effects. A checkpoint can resume execution; it
does not replace the authoritative database record for a payment, email, or
other business transaction.

For the broader agent loop, tool permissions, and memory scopes, see
:doc:`../agents`. Compare graph orchestration with other workflow frameworks
in :doc:`../framework_selection`. This guide focuses on LangGraph mechanics;
the canonical retrieval design and evaluation guidance remain in
:doc:`../production_rag/index` and :doc:`../agentic_rag`.

Official References
-------------------

* `LangGraph overview <https://docs.langchain.com/oss/python/langgraph/overview>`__
* `Graph API quickstart <https://docs.langchain.com/oss/python/langgraph/quickstart>`__
* `LangGraph Graph API <https://docs.langchain.com/oss/python/langgraph/graph-api>`__
* `LangChain agents and create_agent <https://docs.langchain.com/oss/python/langchain/agents>`__

.. toctree::
   :maxdepth: 1

   graph_fundamentals
   control_flow
   persistence_and_review
   composition
   reliability_and_debugging
