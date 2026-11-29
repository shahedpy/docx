LangGraph Reliability, Debugging, and Cost Controls
===================================================

Reliable graphs make the unit of work, retry boundary, and external side
effects visible. A retry is useful for a transient failure; it does not repair
invalid output, an incorrect route, or a workflow that has no stopping rule.

.. figure:: assets/retry-boundaries-and-side-effects.svg
   :alt: A workflow validates input, calls an external provider with a bounded retry, then performs an external write protected by an idempotency key. Node events feed a trace; exhausted retries return an explicit failure.
   :align: center
   :width: 100%
   :class: topic-infographic

   Align each retry policy with the failure and side effects of that node.

Place Retry Boundaries Around Safe Work
---------------------------------------

Configure retries on the node that owns a transient provider or network call.
Do not retry a whole graph when only one node failed, and do not automatically
retry a node that may have already committed a non-idempotent side effect.

.. code-block:: python

   from langgraph.types import RetryPolicy

   builder.add_node(
       "fetch_remote_data",
       fetch_remote_data,
       retry_policy=RetryPolicy(max_attempts=3),
   )

Classify failures before deciding what to do:

.. list-table:: Failure handling by cause
   :header-rows: 1
   :widths: 27 36 37

   * - Failure
     - Response
     - Guard
   * - Transient provider or network error
     - Retry the affected node with a bounded policy.
     - Set attempt, timeout, and total-run budgets.
   * - Invalid or low-quality result
     - Validate it, then route to repair, review, or a clear fallback.
     - Bound repair loops and model calls.
   * - Ambiguous external write outcome
     - Reconcile the result before attempting another write.
     - Use an application idempotency key and authoritative record.
   * - Unexpected programming error
     - Surface it with trace context and correct the defect.
     - Do not convert unknown failures into success-shaped output.

Node Boundaries and Idempotency
-------------------------------

Split nodes where it improves observability, recovery, or ownership. A node
that combines several unrelated external calls creates a broad retry unit; a
failure late in that node may repeat earlier work. Excessively small nodes
also add state transitions and operational complexity, so use boundaries
that correspond to independently understandable work.

Treat graph execution as at-least-once around retry, interrupt, and replay
boundaries. External actions such as sending an email or charging a payment
need application-level idempotency and reconciliation. A graph checkpoint
does not make an external service transaction atomic with the graph state.

Inspect the Graph and Test Its Decisions
----------------------------------------

Render the compiled topology to check that intended routes and cycles are
present:

.. code-block:: python

   print(app.get_graph().draw_mermaid())

Test nodes as ordinary functions, test routing rules with boundary values,
then run graph-level scenarios that cover:

* Every intended conditional branch, including the exhausted-loop outcome.
* Retry exhaustion and the failure result returned to the caller.
* A parallel merge where more than one node writes to a shared channel.
* Interrupt and resume with the same thread identifier.
* Re-entry or replay around an external action without duplicating it.

Stub model and service calls for deterministic control-flow checks. Keep a
small set of integration scenarios that exercise real serialization,
checkpointer behavior, and tool contracts. For the wider evaluation process,
see :doc:`../evaluation_and_observability`.

Budget the Whole Path
---------------------

Estimate cost from the maximum number of visits to each model- or
service-calling node, including loop iterations and retry attempts:

.. code-block:: text

   estimated run cost = sum(node visits × attempts × unit cost)

Add tool, storage, and tracing costs. A parallel fan-out usually reduces
elapsed time toward the slowest branch plus join overhead, while the total
work and cost still include every branch. Measure actual usage and latency
from traces, then compare it with the designed upper bound.

When LangGraph Fits
-------------------

Use LangGraph when explicit branching, repeated steps, pause/resume, or
checkpointed state solve a real application requirement. A graph with no
conditional routes, loops, or durability needs may be clearer as a normal
function. A standard tool loop may need only LangChain's ``create_agent``.
See :doc:`../framework_selection` for a workload-based comparison.

Further reading: `Fault tolerance <https://docs.langchain.com/oss/python/langgraph/fault-tolerance>`__, `Configure nodes <https://docs.langchain.com/oss/python/langgraph/graph-api-nodes>`__, `Visualize your graph <https://docs.langchain.com/oss/python/langgraph/graph-api-visualize>`__, and `Test a graph <https://docs.langchain.com/oss/python/langgraph/test>`__.
