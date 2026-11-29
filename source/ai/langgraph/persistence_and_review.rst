LangGraph Persistence, Streaming, and Human Review
==================================================

A checkpointer saves graph state as checkpoints associated with a
``thread_id``. It enables state to continue across calls, supports
interrupt-and-resume workflows, and provides the history needed for replay or
debugging. A checkpointer is distinct from long-term application memory and
from the business database that owns authoritative records.

.. figure:: assets/checkpoint-interrupt-lifecycle.svg
   :alt: A graph records checkpoints as it progresses, pauses before a consequential action, presents a review request, then resumes with the same thread identifier after an approved or edited response.
   :align: center
   :width: 100%
   :class: topic-infographic

   A checkpoint preserves the workflow position; a human decision is supplied when the same thread resumes.

Checkpointed Threads
--------------------

Compile with a checkpointer and pass a stable thread identifier to each
invocation that belongs to the same conversation or task:

.. code-block:: python

   from langgraph.checkpoint.memory import InMemorySaver

   app = builder.compile(checkpointer=InMemorySaver())
   config = {"configurable": {"thread_id": "support-case-42"}}

   first = app.invoke({"question": "Where is my order?"}, config=config)
   follow_up = app.invoke({"question": "And the delivery date?"}, config=config)

``InMemorySaver`` is suitable for local development and examples; its data is
lost when the process exits. Use an appropriate durable checkpointer for
production and define retention, access, encryption, and cleanup policies for
saved state. A ``thread_id`` must identify exactly the intended user or task:
reusing another user's identifier can expose that thread's saved data.

.. list-table:: Python checkpointer options
   :header-rows: 1
   :widths: 22 37 41

   * - Saver
     - Package
     - Typical use
   * - ``InMemorySaver``
     - Included with ``langgraph``.
     - Experiments and examples; state disappears when the process exits.
   * - ``SqliteSaver``
     - ``langgraph-checkpoint-sqlite``
     - Local workflows that need a file-backed checkpoint store.
   * - ``PostgresSaver``
     - ``langgraph-checkpoint-postgres``
     - Production deployments that need a shared, durable database backend.

The reference examples may call the in-memory saver ``MemorySaver``; current
Python documentation uses ``InMemorySaver``. Check older snippets against the
installed package version. Database-backed checkpointers are separate
packages, and a new Postgres store must be initialized with its documented
``setup`` step before use.

Pause at a Review Boundary
--------------------------

An interrupt returns a serializable request to the caller and suspends the
graph. The application can display the pending action to an authorized
reviewer, validate the response, and resume the same thread with
``Command(resume=...)``.

.. code-block:: python

   from langgraph.types import Command, interrupt

   def approval_gate(state):
       approved = interrupt({
           "action": "send_message",
           "draft": state["draft"],
       })
       return {"approved": bool(approved)}

   config = {"configurable": {"thread_id": "case-42"}}
   paused = app.invoke(initial_state, config=config)
   # After an authorized reviewer approves or rejects:
   resumed = app.invoke(Command(resume=True), config=config)

Connect the gate to a route that executes the action only after approval and
returns an explicit result on rejection. The example shows the resume value;
production code must also authorize who may provide it and validate its
shape. Do not perform a non-idempotent side effect before ``interrupt`` in the
same node: a resumed node starts again from its beginning, so earlier code may
run more than once.

Stream Progress
---------------

Streaming exposes execution progress without waiting for the final state.
Choose a mode based on what the caller needs:

.. code-block:: python

   for update in app.stream(
       {"question": "Where is my order?"},
       config=config,
       stream_mode="updates",
   ):
       print(update)

``updates`` yields node updates, while ``values`` yields the complete state
after each step. ``messages`` streams model message chunks when a node calls
a compatible chat model. Avoid sending private state channels to a client just
because they are available to a stream consumer; filter events at the
application boundary.

Inspect and Replay Checkpoints
------------------------------

With a checkpointer, graph state history can help locate the point where a
run diverged. A replay from an earlier checkpoint re-executes later nodes; it
is not a cache hit. Model calls and external APIs may run again and can return
different results. Use idempotency keys or a reconciliation step for external
effects before enabling operator-driven replay.

For long-term facts shared across threads, use an application-owned store or
database rather than treating every checkpoint as user memory. See
:doc:`../agents` for memory scopes and retention design.

Further reading: `Persistence <https://docs.langchain.com/oss/python/langgraph/persistence>`__, `Checkpointers <https://docs.langchain.com/oss/python/langgraph/checkpointers>`__, `Interrupts <https://docs.langchain.com/oss/python/langgraph/interrupts>`__, `Streaming <https://docs.langchain.com/oss/python/langgraph/streaming>`__, and `Time travel <https://docs.langchain.com/oss/python/langgraph/use-time-travel>`__.
