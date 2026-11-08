.. _ai-agentic-rag:

=======================================================
RAG vs Agentic RAG: Architecture and Multi-Agent Search
=======================================================

Retrieval-Augmented Generation (RAG) fundamentally changed how software engineers
ground foundation models in proprietary and dynamic facts. However, early RAG
architectures treated retrieval as a static, single-pass, feed-forward pipeline.
When faced with complex, multi-part questions, ambiguous user terminology, or
heterogeneous data distributed across local databases, live web engines, and
cloud infrastructures, traditional RAG systems fail.

**Agentic RAG** resolves these limitations by introducing autonomous reasoning
loops, memory systems, and specialized subagent orchestration into the retrieval
lifecycle. Instead of performing a single vector search, an **Aggregator Agent**
evaluates query completeness, decomposes the request into distinct subtasks,
delegates retrieval across specialized tool-enabled subagents, and iteratively
synthesizes and cross-verifies the resulting evidence.

.. figure:: assets/traditional-rag-pipeline.svg
   :alt: Architectural diagram of traditional RAG showing offline ingestion into a vector store and a single-pass runtime query flow from embedding to vector search, context augmentation, and one-shot LLM generation.
   :align: center
   :width: 100%
   :class: topic-infographic

   Traditional RAG follows a fixed, single-pass feed-forward pipeline without opportunities for query reformulation or self-correction.

Traditional RAG: Sequential Feed-Forward Pipeline
=================================================

Traditional (naive) RAG is structured around two distinct operational paths:

1. **Offline Ingestion & Indexing:** Source documents (PDFs, internal wikis, database records)
   are parsed, split into fixed or structure-aware chunks, passed through an embedding
   model, and persisted into a vector database (using indexes such as HNSW or IVF).
2. **Runtime Question Path:** A user enters a query. The application encodes the query
   with the identical embedding model, executes a Top-:math:`k` vector similarity search
   (cosine or dot product), concatenates the retrieved passages with a system prompt and
   the original question, and invokes a Large Language Model (LLM) to generate a response in
   one pass.

The Limitations of Single-Pass Retrieval
----------------------------------------

While traditional RAG is effective for localized, single-fact lookups, it suffers
from structural architectural bottlenecks in enterprise production:

* **The Semantic Search Trap:** Vector similarity measures semantic closeness in embedding
  space, not factual utility or answer completeness. A document with similar vocabulary
  may rank highly while missing the exact technical specification or updated policy.
* **Inability to Decompose Multi-Hop Questions:** Consider the query: *"Compare our Q3
  server spend across AWS and Azure against our internal budget forecasts."* A traditional
  RAG pipeline embeds this entire prompt as a single vector and searches one vector index.
  It cannot realize that this query requires three independent retrievals (AWS billing data,
  Azure invoices, and internal FP&A budget spreadsheets) followed by a comparative synthesis.
* **Zero Self-Correction or Query Reformulation:** If the initial search returns irrelevant
  passages or empty results, a naive pipeline still injects whatever it found into the
  prompt. The LLM either hallucinates an answer or returns a generic failure, unable
  to try alternative search keywords or consult alternate systems.
* **Monolithic Data Silos:** Traditional RAG typically assumes a single centralized vector store.
  It cannot natively federate live web search APIs, SQL transaction databases, and real-time
  cloud APIs simultaneously.

AI Agent Core Architecture: Reasoning, Memory, and Tools
========================================================

To understand how Agentic RAG overcomes these limitations, it is essential to examine
the core anatomy of an autonomous **AI Agent**. Unlike a passive language model that
simply predicts text completions, an AI agent functions as an active decision-making
engine operating within an environment through a continuous **perception-action loop**.

.. figure:: assets/ai-agent-core-anatomy.svg
   :alt: Architectural diagram of an autonomous AI Agent showing user goal input, the central cognitive system comprising Working and Long-Term Memory alongside ReAct and Chain-of-Thought Planning, and the Tool Execution Layer interfacing with external environments.
   :align: center
   :width: 100%
   :class: topic-infographic

   An autonomous AI agent couples a foundation model reasoning core with memory systems, iterative planning, and sandboxed tool execution.

The Three Cognitive Pillars of an AI Agent
------------------------------------------

An autonomous AI agent combines three foundational capabilities around its model core:

1. Memory Architecture
~~~~~~~~~~~~~~~~~~~~~~

A model is stateless across distinct API calls. An agent preserves cognitive continuity
using layered memory tiers:

* **Short-Term (Working) Memory:** Maintained within the immediate in-context prompt window.
  It holds the current conversation transcript, intermediate scratchpad reflections,
  recent tool invocation requests, and environment observation results.
* **Long-Term Memory:** Stored externally in vector databases, document stores, or relational
  history tables. It preserves episodic records of past interactions, historical decisions,
  and domain-specific user preferences, retrieved dynamically via semantic search when relevant.

2. Planning and Reasoning Frameworks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Rather than jumping directly to an answer, an agent formulates an execution strategy
using proven reasoning paradigms:

* **ReAct (Reason + Act):** The agent generates a verbal thought evaluating the current
  situation, issues a structured tool action, observes the environment's feedback, and
  repeats this loop until the task is complete.
* **Chain-of-Thought (CoT) and Task Decomposition:** Complex, ill-defined objectives are
  recursively broken down into ordered sub-goals and dependency trees.
* **Self-Reflection and Critique:** The agent evaluates intermediate outputs against task
  constraints. If an API call fails or returns ambiguous information, the agent reflects
  on the error and generates an alternative plan.

3. Tool Execution Layer
~~~~~~~~~~~~~~~~~~~~~~~

Tools empower agents to interact with external systems. Using structured protocols
such as :ref:`OpenAI Function Calling <ai-protocol-function-calling>` or the
:ref:`Model Context Protocol (MCP) <ai-protocol-mcp>`, the agent emits a structured intent
(e.g., JSON Schema). The host application validates permissions, executes the tool in a
secure sandbox, and returns the result as an environment observation.

Agentic RAG: Multi-Agent Orchestration and Federation
=====================================================

**Agentic RAG** marries the grounding discipline of retrieval with the dynamic autonomy
and multi-source federation of AI agents. In this paradigm, retrieval is not a single
hardcoded step—it is an autonomous subtask executed by a coordinated swarm of specialized agents.

.. figure:: assets/agentic-rag-architecture.svg
   :alt: Architectural diagram of Agentic RAG showing an Aggregator Agent with Memory and Planning tiers delegating sub-queries to specialized subagents across MCP local data servers, web search engines, and cloud platforms before final verified synthesis.
   :align: center
   :width: 100%
   :class: topic-infographic

   Agentic RAG coordinates an Aggregator Agent with specialized subagents across local MCP data servers, web search engines, and cloud infrastructures.

Key Architectural Components of Agentic RAG
-------------------------------------------

1. The Aggregator Agent (Supervisor / Router)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The Aggregator Agent serves as the primary cognitive controller:

* **Query Analysis & Goal Decomposition:** When a query arrives, the supervisor inspects
  its complexity. If the question contains multiple entities or comparative requirements,
  it formulates an execution graph of independent sub-queries.
* **Dynamic Routing:** Based on the nature of each sub-query, the supervisor routes
  requests to the best-suited specialized subagent.
* **Context Sufficiency Evaluation:** After receiving subagent responses, the aggregator
  evaluates whether the retrieved evidence is sufficient to answer the prompt. If gaps
  remain, it triggers follow-up retrieval loops.

2. Memory and Planning Integration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The aggregator maintains an execution scratchpad in its short-term memory, recording which
sources have been queried, what evidence has been established, and which questions remain
unresolved. Long-term memory provides access to domain taxonomies and prior user context.

3. Specialized Subagent Swarm
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Rather than burdening a single agent with hundreds of disjointed tools, Agentic RAG
distributes work across purpose-built subagents:

* **Local Enterprise Data Subagent (Agent 1):** Interfaces directly with private document
  repositories, internal knowledge bases, and vector stores via the
  :ref:`Model Context Protocol (MCP) <ai-protocol-mcp>`. It specializes in chunk
  filtering, semantic similarity, and metadata scoping across internal files.
* **Web & Real-Time Search Subagent (Agent 2):** Connects to external search engine APIs
  (such as Kagi, Google, or Bing) to retrieve real-time news, public documentation, API
  release notes, and fresh market intelligence.
* **Cloud & Operations Subagent (Agent 3):** Interfaces with cloud SDKs (AWS, Azure, GCP)
  to query live infrastructure status, service health endpoints, database schemas, and
  telemetry logs.

4. Multi-Source Synthesis and Verification
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Once all subagents report back, the aggregator passes the combined context to a generative
model. The model performs cross-evidence deduplication, resolves contradictions between
sources, verifies that all assertions are backed by cited source IDs, and constructs the
final grounded answer.

Architectural Comparison Matrix
===============================

The table below contrasts the fundamental characteristics of Traditional RAG, AI Agents,
and Agentic RAG:

.. list-table:: Comprehensive Architectural Comparison
   :header-rows: 1
   :widths: 16 28 28 28

   * - Dimension
     - Traditional (Naive) RAG
     - AI Agent (General Purpose)
     - Agentic RAG
   * - **Primary Goal**
     - Ground responses in a static document corpus.
     - Complete open-ended tasks and workflows autonomously.
     - Answer complex, multi-source questions with verified, grounded evidence.
   * - **Control Flow**
     - Static, sequential, feed-forward (Pipeline).
     - Dynamic, iterative perception-action loop (ReAct).
     - Supervised hierarchical orchestration (Supervisor ↔ Subagents).
   * - **Retrieval Mechanism**
     - Single-pass vector search against one index.
     - Dynamic tool calling as needed by task steps.
     - Federated retrieval across local MCP servers, web search, and cloud engines.
   * - **Query Decomposition**
     - None. Query embedded as a single monolithic vector.
     - Task-level goal decomposition.
     - Deep multi-hop query analysis, sub-query routing, and iterative refinement.
   * - **Memory & State**
     - Stateless (or simple sliding window chat buffer).
     - Layered working memory, scratchpad, and long-term episodic recall.
     - Retrieval state graph tracking evidence sufficiency and subagent findings.
   * - **Self-Correction**
     - None. Missing or wrong chunks lead directly to weak outputs.
     - Reflects on tool error messages and retries with revised inputs.
     - Evaluates retrieval quality; reformulates queries or pivots to alternate sources.
   * - **Latency Profile**
     - Fast (single retrieval + single LLM completion, typically 500ms–2s).
     - Variable (multiple iterative model calls and tool executions).
     - Moderate to High (parallel subagent retrieval + synthesis, 2s–6s).
   * - **Token & API Cost**
     - Low and highly predictable.
     - Moderate to High (compounds with loop iterations).
     - Controlled through subagent concurrency caps and prompt budgeting.
   * - **Primary Failure Modes**
     - Semantic search trap, missing evidence, hallucination on unanswerable queries.
     - Infinite loops, tool execution errors, unauthorized actions.
     - Subagent timeouts, conflicting cross-source evidence, orchestration overhead.

Implementation Blueprint: Agentic RAG Orchestrator
==================================================

The following Python example demonstrates a production-grade Agentic RAG orchestrator.
An Aggregator Agent uses tool calling and structured routing to dispatch sub-queries
across an MCP local data server and an external search API, evaluates evidence completeness,
and generates a citation-backed synthesis:

.. code-block:: python

   import asyncio
   from dataclasses import dataclass
   from typing import List, Dict, Any, Optional

   @dataclass
   class EvidenceItem:
       source_type: str  # "mcp_local", "web_search", or "cloud_infra"
       source_id: str
       content: str
       confidence_score: float

   class LocalDataSubagent:
       """Subagent 1: Queries internal documents via Model Context Protocol (MCP)."""
       async def retrieve(self, sub_query: str) -> List[EvidenceItem]:
           # In production: invokes an MCP Client over stdio or Streamable HTTP
           # to query an internal PostgreSQL/pgvector or Qdrant vector database.
           return [
               EvidenceItem(
                   source_type="mcp_local",
                   source_id="doc_internal_arch_2026.pdf#sec3",
                   content="Production microservices authenticate using mutual TLS and short-lived JWTs.",
                   confidence_score=0.94,
               )
           ]

   class WebSearchSubagent:
       """Subagent 2: Queries live internet search engines for public facts."""
       async def search(self, sub_query: str) -> List[EvidenceItem]:
           # In production: invokes Kagi, Google Search, or Bing Web APIs
           return [
               EvidenceItem(
                   source_type="web_search",
                   source_id="https://kagi.com/search?q=mtls+rfc",
                   content="RFC 8705 defines OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens.",
                   confidence_score=0.88,
               )
           ]

   class AggregatorAgent:
       """Supervisor: Coordinates query decomposition, subagent delegation, and synthesis."""

       def __init__(self):
           self.local_agent = LocalDataSubagent()
           self.web_agent = WebSearchSubagent()

       def decompose_query(self, user_query: str) -> List[Dict[str, str]]:
           """Break user goal into targeted sub-tasks mapped to specialized subagents."""
           # In production: model-generated structured JSON Plan
           return [
               {"target": "local", "query": "internal microservices authentication standard"},
               {"target": "web", "query": "OAuth 2.0 mTLS RFC specifications"},
           ]

       async def execute_retrieval(self, plan: List[Dict[str, str]]) -> List[EvidenceItem]:
           """Execute parallel retrieval tasks across specialized subagents."""
           tasks = []
           for step in plan:
               if step["target"] == "local":
                   tasks.append(self.local_agent.retrieve(step["query"]))
               elif step["target"] == "web":
                   tasks.append(self.web_agent.search(step["query"]))

           results = await asyncio.gather(*tasks, return_exceptions=True)
           collected_evidence: List[EvidenceItem] = []
           for result in results:
               if isinstance(result, list):
                   collected_evidence.extend(result)
           return collected_evidence

       def evaluate_sufficiency(self, query: str, evidence: List[EvidenceItem]) -> bool:
           """Verify that retrieved context adequately addresses all requirements."""
           # If critical evidence is missing, returns False to trigger self-correcting query rewrite
           return len(evidence) >= 2

       async def synthesize_answer(self, query: str, evidence: List[EvidenceItem]) -> Dict[str, Any]:
           """Synthesize evidence into a grounded response with source citations."""
           # Construct final prompt with deduplicated evidence
           context_blocks = "\n".join(
               f"[{e.source_id}] ({e.source_type}): {e.content}" for e in evidence
           )

           # In production: invoke Generative LLM with strict grounding instructions
           answer = (
               "Internal microservices enforce mutual TLS (mTLS) paired with short-lived JWTs "
               "as documented in internal architecture standards [doc_internal_arch_2026.pdf#sec3]. "
               "This implementation aligns with the OAuth 2.0 mTLS client authentication standard "
               "defined in RFC 8705 [https://kagi.com/search?q=mtls+rfc]."
           )

           return {
               "query": query,
               "answer": answer,
               "citations": [e.source_id for e in evidence],
               "status": "grounded_success",
           }

       async def run(self, user_query: str) -> Dict[str, Any]:
           plan = self.decompose_query(user_query)
           evidence = await self.execute_retrieval(plan)

           if not self.evaluate_sufficiency(user_query, evidence):
               # Self-correction: query reformulation loop
               fallback_plan = [{"target": "web", "query": user_query}]
               evidence.extend(await self.execute_retrieval(fallback_plan))

           return await self.synthesize_answer(user_query, evidence)

   # Example usage:
   # asyncio.run(AggregatorAgent().run("How do our microservices authenticate and does it match RFC specs?"))

Production Engineering Checklist for Agentic RAG
================================================

Deploying Agentic RAG in enterprise production requires rigorous guardrails to prevent
uncontrolled latency spikes, runaway API costs, and recursive subagent failures:

1. **Strict Recursion and Step Limits:** Every reasoning loop must enforce a hard bound
   (e.g., maximum 3 reflection iterations or 5 total tool executions per user request).
   Never allow an aggregator to retry indefinitely.
2. **Subagent Concurrency & Timeout Quotas:** Subagent requests must run asynchronously
   with aggressive timeouts (e.g., 2000ms max for web search, 1000ms max for local vector DB).
   If a subagent times out, the aggregator must gracefully degrade using the remaining context.
3. **Context Window Token Budgeting:** Prune and summarize tool responses before feeding
   them back into the aggregator's prompt window. Raw HTML or multi-megabyte JSON responses
   quickly exhaust model capacity and degrade attention.
4. **Human-in-the-Loop (HITL) for Side-Effects:** If a subagent has access to state-mutating
   tools (e.g., executing a database write or deploying a cloud resource), require explicit
   human authorization before execution. Keep retrieval strictly read-only by default.
5. **Citation Verification Gate:** Automatically cross-check generated citations against
   the actual retrieved passages before delivering the output to the client. Drop or flag
   any citation that does not match an evidence item in the retrieval graph.

When to Choose Traditional RAG vs. Agentic RAG
==============================================

.. list-table:: Decision Framework
   :header-rows: 1
   :widths: 25 35 40

   * - Scenario
     - Recommended Architecture
     - Justification
   * - **Single-Domain Document Q&A**
     - Traditional RAG
     - Static FAQs, product manuals, or HR policies have predictable phrasing and low complexity. Traditional RAG delivers sub-second latency at minimal cost.
   * - **Multi-Source Enterprise Search**
     - Agentic RAG
     - Questions span internal documentation (MCP), public customer issues (Web), and system status (Cloud). Requires dynamic subtask routing.
   * - **Multi-Hop Comparative Research**
     - Agentic RAG
     - Queries requiring comparison across multiple time periods, legal contracts, or technical options cannot be answered in one retrieval step.
   * - **Low-Latency Chatbots (< 1s SLA)**
     - Traditional RAG
     - Agent reasoning and tool iteration introduce multi-second latency overhead that violates tight interactive SLAs.
   * - **Complex Analytical Workflows**
     - Agentic RAG
     - Tasks that require executing SQL queries, evaluating data quality, and re-running queries with different parameters require iterative agent loops.

Related Topics
==============

* :doc:`production_rag` details production ingestion pipelines, chunking strategies,
  and retrieval metrics.
* :doc:`vector_database` covers dense embeddings, approximate nearest neighbors (HNSW),
  and hybrid lexical-vector search.
* :doc:`agent_protocols` explores the four communication boundaries: AG-UI, Function
  Calling, MCP, and Agent2Agent protocols.
* :ref:`ai-rag` in AI Engineering Concepts introduces the foundational retrieval pattern.
* :ref:`ai-protocol-mcp` explains how the Model Context Protocol standardizes tool and
  resource discovery.
