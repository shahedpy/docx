.. _rag-data-cleaning:

Data Cleaning and Document Preparation for RAG
==============================================

Data preparation is the single biggest architectural lever determining whether a
retrieval-augmented generation (RAG) system succeeds in production. Upstream document
quality sets a hard mathematical ceiling on retrieval performance: no embedding model,
cross-encoder re-ranker, or reasoning prompt can recover critical facts dropped,
garbled, or stripped during extraction.

.. figure:: assets/rag-data-cleaning-pipeline.svg
   :alt: Seven-stage RAG data preparation pipeline showing source ingestion, layout-aware extraction, sanitization, hierarchy structuring, multi-tier deduplication, metadata enrichment, and structural chunking with pre-index quality validation.
   :align: center
   :width: 100%
   :class: topic-infographic

   The seven-stage data preparation pipeline: upstream extraction, sanitization, and structuring determine downstream retrieval precision.

The Uncomfortable Ratio in Production AI
----------------------------------------

Engineering teams regularly spend weeks benchmarking embedding models, experimenting
with frontier language models, or fine-tuning prompts to eliminate hallucinations.
Yet the vast majority of retrieval failures originate in upstream data defects:

.. list-table:: Production Symptoms vs. Upstream Data Defects
   :header-rows: 1
   :widths: 35 65

   * - Reported Runtime Symptom
     - Actual Upstream Root Cause in Corpus
   * - *"The model hallucinated."*
     - The correct chunk was never retrieved because extraction dropped it or encoding corrupted the text.
   * - *"Retrieval precision is poor."*
     - The answer was split across an arbitrary fixed-size chunk boundary.
   * - *"The model cites the wrong source."*
     - The same content exists across six duplicate files (v2, v3, FAQs, Slack summaries) without deduplication.
   * - *"Cosine similarity scores are all ~0.70."*
     - Every chunk carries identical legal disclaimer, header, or navigation boilerplate, compressing vector variance.
   * - *"The model says 'I don't know'."*
     - The PDF extractor flattened a multi-column table into a single space-separated string, destroying cell associations.

.. note::

   **The Uncomfortable Ratio:** In production RAG architectures, data preparation
   accounts for **80% or more of the measurable retrieval quality gains**. Foundation
   model selection is secondary compared to the cleanliness and structural fidelity of
   the indexed corpus.

The Seven-Stage Data Preparation Pipeline
-----------------------------------------

Most basic tutorials jump directly from raw documents to character-based text chunking,
omitting the intermediate stages where information silently dies. A production-grade
ingestion pipeline executes seven disciplined stages:

1. **Source Ingestion:** Collecting multi-format enterprise data (PDFs, HTML portals,
   Word DOCX, Excel spreadsheets, Notion pages, and Slack threads) with immutable source
   URIs and byte-level fingerprints.
2. **Layout-Aware Extraction:** Extracting text, bounding boxes, and tabular geometry
   while respecting multi-column layouts and routing scanned documents to OCR.
3. **Normalization and Sanitization:** Resolving Unicode discrepancies (NFKC),
   de-ligaturing composite glyphs (``fi``, ``fl``, ``ffi``), repairing hyphenated line
   breaks, and stripping recurring boilerplate.
4. **Hierarchy and Structure Preservation:** Building heading stack breadcrumbs,
   preserving markdown tables, and serializing wide tables into declarative row sentences.
5. **Multi-Tier Deduplication:** Eliminating exact byte duplicates, near-duplicate
   revisions via shingle overlap, and semantic duplicates via vector clustering.
6. **Metadata Enrichment:** Appending provenance attributes for auditable citations,
   taxonomy tags for hybrid filtering, and role-based access control (RBAC) scopes.
7. **Structural Chunking & Quality Gate:** Splitting text along logical section boundaries,
   enforcing token limits to prevent silent model truncation, and rejecting symbol noise.

Document Extraction: Naive Flattening vs. Structure Preservation
----------------------------------------------------------------

The text extracted by generic parsers rarely matches what a human sees on a printed page.
Naive extraction tools sequentially traverse PDF content streams without layout
awareness, introducing two critical failure modes.

.. figure:: assets/rag-extraction-and-structure-preservation.svg
   :alt: Comparison of naive linear extraction versus layout-aware block extraction for multi-column documents, and flattened strings versus structured markdown and row sentences for tabular grids.
   :align: center
   :width: 100%
   :class: topic-infographic

   Document extraction failure modes: naive extraction interleaves multi-column text and destroys table matrices; layout-aware extraction preserves semantic relationships.

Multi-Column Ingestion Failure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Standard PDF streams store text as positioned glyph commands rather than structured
paragraphs. When a two-column financial report is parsed naively from left to right:

* **Visual Page:** Column 1 states *"Revenue grew 14% in 2024 across European sectors"*,
  while Column 2 states *"Costs fell sharply due to supply chain efficiencies"*.
* **Naive Linear Scan:** Interleaves lines across column boundaries:
  ``"Revenue grew Costs fell 14% in 2024 sharply due across European..."``
* **Downstream Consequence:** The resulting text soup produces a vector embedding that
  matches neither revenue queries nor cost queries. When retrieved, the language model
  reads syntactical nonsense and hallucinates.

Tabular Grid Destruction
~~~~~~~~~~~~~~~~~~~~~~~~

Tables encode dense two-dimensional relationships where every cell depends on its row and
column headers. Naive parsers collapse tables into a flat space-separated string:

.. code-block:: text

   # Naive Flattening
   "Region Plan Q1 MRR Q2 MRR EMEA Pro $4.2M $5.1M APAC Ent $3.3M $3.9M"

In this flattened format, the model cannot reliably determine whether ``$4.2M`` belongs
to EMEA or APAC, or whether it corresponds to Q1 or Q2.

To preserve tabular semantics:

1. **Small Tables (fits within chunk token budget):** Preserve the table as a clean
   Markdown grid with explicit column delimiters:

   .. code-block:: markdown

      | Region | Plan | Q1 MRR | Q2 MRR |
      | :--- | :--- | :--- | :--- |
      | EMEA | Pro | $4.2M | $5.1M |
      | APAC | Ent | $3.3M | $3.9M |

2. **Large Tables (spans dozens of rows/columns):** Decompose each row into an
   independently retrievable declarative sentence:

   .. code-block:: python

      def table_to_sentences(headers: list[str], rows: list[list[str]], caption: str = "") -> list[str]:
          """Convert tabular rows into standalone declarative sentences for retrieval."""
          sentences = []
          for row in rows:
              facts = ", ".join(f"{h} is {v}" for h, v in zip(headers, row) if v)
              prefix = f"{caption.strip()}: " if caption else ""
              sentences.append(f"{prefix}{facts}.".strip())
          return sentences

   This produces self-contained retrieval units such as:
   ``"2024 Regional MRR: Region is EMEA, Plan is Pro, Q1 MRR is $4.2M, Q2 MRR is $5.1M."``

Images, Charts, and Embedded Visual Figures
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Technical PDFs, architecture manuals, and slide decks store critical facts inside
diagrams, charts, screenshots, and scanned pages that plain text extractors skip
silently:

* **Scanned Pages (Image-Only PDFs):** Route image-only pages through Optical
  Character Recognition (OCR) engines such as ``pytesseract``, PaddleOCR, or cloud
  document-intelligence parsers to recover searchable text while preserving layout
  reading order.
* **Diagrams, Charts, and Figures:** Pass cropped figure images to a Vision-Language
  Model (VLM) during offline ingestion to generate a structured textual summary
  (capturing chart axes, trend values, system components, and labels) stored as a
  searchable chunk linked to the original figure asset.
* **Visual-Native Page Indexing:** For visually dense corpora (slides, blueprints,
  complex financial filings), pair text chunks with multimodal image embeddings or
  late-interaction page retrieval (see :ref:`rag-multimodal-architectures`).

Extractor Selection Matrix
~~~~~~~~~~~~~~~~~~~~~~~~~~

Match the extraction library to the document format rather than defaulting to habit:

.. list-table:: PDF & Document Extractor Matrix
   :header-rows: 1
   :widths: 22 28 50

   * - Tool / Library
     - Best Suited For
     - Implementation Snippet
   * - **pypdf**
     - Single-column text-based PDFs without complex grids.
     - .. code-block:: python

          from pypdf import PdfReader
          text = "\n".join(p.extract_text() for p in PdfReader(path).pages)
   * - **PyMuPDF (fitz)**
     - Multi-column layouts, reports, and academic papers requiring block detection.
     - .. code-block:: python

          import fitz
          # Blocks preserve column reading order: (x0, y0, x1, y1, text, block_no, block_type)
          blocks = fitz.open(path)[0].get_text("blocks")
   * - **pdfplumber**
     - Financial reports, rate cards, and structured tabular grids.
     - .. code-block:: python

          import pdfplumber
          with pdfplumber.open(path) as pdf:
              tables = [page.extract_tables() for page in pdf.pages]
   * - **pytesseract + pdf2image**
     - Scanned contracts, signed agreements, and image-only PDF pages.
     - .. code-block:: python

          import pytesseract
          from pdf2image import convert_from_path
          images = convert_from_path(path)
          text = "\n".join(pytesseract.image_to_string(img) for img in images)

.. tip::

   **The Five-Document Inspection Rule:** Before writing a custom parsing script, print
   page 1 of five representative documents across your corpus and inspect the extracted
   text by hand. Five minutes of visual inspection eliminates weeks of debugging
   mysterious downstream retrieval failures.

Encoding, Glyph Sanitization, and Whitespace Repair
---------------------------------------------------

Invisible character discrepancies and line-break artifacts undermine keyword searches
(BM25) and subword tokenization alike.

Unicode NFKC Normalization and Ligature Removal
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

PDF typesetting engines frequently substitute letter combinations with single composite
glyphs called ligatures (such as ``ﬁ`` for ``fi``, ``ﬂ`` for ``fl``, and ``ﬃ`` for
``ffi``). In addition, documents frequently contain non-breaking spaces (``\xa0``) and
zero-width spaces (``\u200b``).

.. code-block:: python

   import re
   import unicodedata

   LIGATURES = {
       "ﬁ": "fi",
       "ﬂ": "fl",
       "ﬃ": "ffi",
       "ﬄ": "ffl",
       "ﬀ": "ff",
       "ﬅ": "st",
   }

   def normalise_text(text: str) -> str:
       """Normalize Unicode representation, remove ligatures, and sanitize whitespace."""
       # 1. Unicode Compatibility Decomposition followed by Canonical Composition
       text = unicodedata.normalize("NFKC", text)

       # 2. Replace known PDF ligature glyphs
       for lig, repl in LIGATURES.items():
           text = text.replace(lig, repl)

       # 3. Strip zero-width spaces, soft hyphens, and non-breaking spaces
       text = text.replace("\u200b", "").replace("\xad", "").replace("\xa0", " ")

       return text

**Why this is not cosmetic:**
If a user submits the query *"financial reporting"*, but the chunk contains the single
composite glyph ``ﬁnancial reporting``:

* **BM25 Keyword Search:** Produces **zero matches**, as the inverted index treats
  ``ﬁnancial`` as a completely distinct term from ``financial``.
* **Dense Embedding Search:** The subword tokenizer splits ``ﬁnancial`` into unusual
  byte fallback tokens, skewing the vector embedding and lowering cosine similarity.
* **Invariant:** Always normalize at ingest time. Query-time fixes cannot repair
  unnormalized vectors already committed to the vector database.

Line-Break De-Hyphenation and Paragraph Restoration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Justified text in books, legal codes, and corporate reports splits words across line
boundaries using hyphens. Left untreated, ``"require-ments"`` will never match
``"requirements"``.

.. code-block:: python

   def fix_whitespace_and_hyphens(text: str) -> str:
       """Reassemble words broken across line breaks and normalize paragraph spacing."""
       # 1. Rejoin words split across line breaks (e.g. require-\nments -> requirements)
       text = re.sub(r"(\w+)-\s*\n\s*(\w+)", r"\1\2", text)

       # 2. Replace isolated single newlines within paragraphs with single spaces
       #    Preserves double newlines (\n\n) as paragraph boundaries
       text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)

       # 3. Collapse multiple consecutive blank lines into exactly one break
       text = re.sub(r"\n{3,}", "\n\n", text)

       return text.strip()

Boilerplate Removal and Signal Protection
-----------------------------------------

Repeated running headers, footers, copyright notices, and page markers
(e.g., *"Acme Corp Confidential | Page 14 of 240"*) poison chunk embeddings.

Why Boilerplate Destroys Chunk Discriminability
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Shared Signal Dilution:** When hundreds of chunks share the identical 15-token
   disclaimer, those shared tokens dominate the dense embedding calculation. Unrelated
   documents look artificially similar to the vector retriever.
2. **Score Compression:** Cosine similarity scores between queries and chunks cluster
   tightly around ``~0.70`` to ``~0.75``. This prevents re-rankers from establishing a
   meaningful margin between highly relevant passages and irrelevant matches.

Statistical Header and Footer Detection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Instead of hand-crafting brittle regex patterns, use frequency analysis across pages to
identify and purge repeating chrome:

.. code-block:: python

   from collections import Counter

   def find_boilerplate(pages: list[str], threshold: float = 0.60) -> set[str]:
       """Identify lines that appear on more than a threshold percentage of pages."""
       counts = Counter(
           line.strip()
           for p in pages
           for line in set(p.split("\n"))
           if line.strip()
       )
       cutoff = len(pages) * threshold
       # Return recurring lines longer than 3 characters (avoids stripping isolated numbers)
       return {line for line, count in counts.items() if count >= cutoff and len(line) > 3}

   def strip_boilerplate(pages: list[str], boilerplate: set[str]) -> list[str]:
       """Remove detected boilerplate lines from all document pages."""
       cleaned_pages = []
       for page in pages:
           kept_lines = [
               line for line in page.split("\n")
               if line.strip() not in boilerplate
           ]
           cleaned_pages.append("\n".join(kept_lines))
       return cleaned_pages

For HTML web scrapes, use dedicated article-extraction libraries such as
``trafilatura`` or ``readability-lxml`` to remove navigational bars, sidebars, cookie
banners, and footers prior to downstream processing.

Structure Preservation: Headings as Essential Context
-----------------------------------------------------

A chunk stripped of its structural hierarchy loses its operational meaning.

Consider an isolated passage extracted from an employee benefits manual:

.. code-block:: text

   # Flat Chunk
   "...must be submitted within 30 days of the qualifying event."

Retrieved in isolation, neither the language model nor a human reader can identify which
policy this applies to (Health Insurance, Parental Leave, or 401k Enrollment).

Prepending Hierarchical Heading Breadcrumbs
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

By parsing heading tags (``H1``, ``H2``, ``H3``) or font size hierarchies, each text
block can inherit its full contextual path:

.. code-block:: text

   # Structured Chunk
   "Employee Handbook > Benefits > Life Events: Claims must be submitted within 30 days of the qualifying event."

Building the Heading Stack in Python:

.. code-block:: python

   def build_heading_path(blocks: list[dict]) -> list[dict]:
       """Prepend hierarchical heading breadcrumbs to content blocks."""
       path = {}
       structured_blocks = []

       for b in blocks:
           if b.get("type") == "heading":
               level = b["level"]
               path[level] = b["text"]
               # Prune deeper sub-headings when stepping up in hierarchy
               path = {k: v for k, v in path.items() if k <= level}
           else:
               trail = " > ".join(path[k] for k in sorted(path.keys()))
               structured_blocks.append({
                   **b,
                   "heading_path": trail,
                   "full_text": f"{trail}\n\n{b['text']}" if trail else b["text"]
               })

       return structured_blocks

.. important::

   **Highest-Return Engineering Move:** Prepending the hierarchical heading breadcrumb
   path to each chunk before vector embedding is one of the highest-ROI improvements in
   RAG engineering. It injects vital domain entities into the embedding space without
   distorting the surrounding prose.

Multi-Tier Deduplication and Version Conflict Governance
--------------------------------------------------------

Duplicate documents and outdated policy revisions degrade retrieval capacity and inject
catastrophic factual contradictions.

.. figure:: assets/rag-deduplication-and-version-governance.svg
   :alt: Three-tier deduplication architecture (exact, near, semantic) and version conflict resolution mechanisms (index current only, metadata filtering, recency re-ranking).
   :align: center
   :width: 100%
   :class: topic-infographic

   Deduplication strategies and version conflict governance: eliminate wasted top-k retrieval capacity and prevent conflicting factual assertions.

The Cost of Duplicates in Retrieval
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When an organization indexes five revisions of an employee refund policy (v1, v2, v3,
an intranet FAQ, and a support email thread), a query for *"refund timeline"* with
``top_k = 5`` will return **five copies of the identical policy**. Every diverse
context slot is wasted, completely starving the model of other necessary documents.

The Three Deduplication Tiers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Deduplication Tiers: Cost vs. Precision
   :header-rows: 1
   :widths: 20 25 35 20

   * - Tier
     - Mechanism
     - Target Redundancy
     - Computational Cost
   * - **1. Exact Deduplication**
     - Normalize whitespace and lowercase text; evaluate SHA-256 hash.
     - Byte-for-byte identical files, re-uploaded forms, identical sections.
     - **Cheap:** :math:`O(1)` hash set lookup.
   * - **2. Near Deduplication**
     - Character or word :math:`n`-gram shingling with Jaccard similarity :math:`> 0.90` (or MinHash / SimHash).
     - Slightly reworded policies, minor template edits, PDF revisions.
     - **Moderate:** :math:`O(N \log N)` min-hash clustering.
   * - **3. Semantic Deduplication**
     - Pairwise cosine similarity of dense embeddings :math:`> 0.95`.
     - Paraphrased explanations across wikis, emails, and chat summaries.
     - **Costly:** Vector similarity matrix evaluation.

Python Implementation:

.. code-block:: python

   import hashlib
   import re
   import numpy as np

   def exact_hash(text: str) -> str:
       """Generate normalized SHA-256 hash for exact deduplication."""
       norm = re.sub(r"\s+", " ", text.strip().lower())
       return hashlib.sha256(norm.encode("utf-8")).hexdigest()

   def jaccard_similarity(set_a: set, set_b: set) -> float:
       """Compute Jaccard similarity between two shingle sets."""
       union_len = len(set_a | set_b)
       return len(set_a & set_b) / union_len if union_len else 0.0

   def filter_semantic_duplicates(embeddings: list[np.ndarray], threshold: float = 0.95) -> list[int]:
       """Return indices of unique embeddings, filtering near-identical vectors."""
       keep_indices = []
       for i, emb in enumerate(embeddings):
           if all(np.dot(emb, embeddings[j]) < threshold for j in keep_indices):
               keep_indices.append(i)
       return keep_indices

The Contradiction Hazard: Version Governance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Version conflicts are deduplication's harder sibling:

* **Policy v2:** *"Refund requests must be filed within 14 days."*
* **Policy v3:** *"Refund requests must be filed within 30 days."*

If both versions exist in the index, the language model will either pick one at random
or synthesize a blended hallucination (e.g. *"Refunds are allowed between 14 and 30 days"*).

To resolve version conflicts, enforce three controls:

1. **Index Current Only:** Ingestion workflows must reject superseded documents. When
   Policy v3 is published, Policy v2 chunks must be deleted from the index.
2. **Metadata Filtering:** Include a ``status`` tag on all chunks and enforce a hard
   filter at query time: ``filter={"status": "current"}``.
3. **Recency-Weighted Re-Ranking:** Boost documents with fresher ``effective_date``
   values during cross-encoder re-ranking.

.. warning::

   **The Core Governance Question:** *"Who in your organization is responsible for
   marking a document superseded?"* If nobody owns deprecation, the vector index will
   inevitably drift into contradiction over time.

Metadata Enrichment and Pre-Index Quality Gates
-----------------------------------------------

Raw text chunks alone are insufficient for enterprise operations. Every chunk must be
enriched with structured metadata and passed through automated quality gates before
insertion into the vector database.

.. figure:: assets/rag-chunk-validation-and-index-sync.svg
   :alt: Pre-index chunk quality validation gates (silent truncation trap, symbol density, minimum tokens) alongside incremental content hashing and atomic document lifecycle updates.
   :align: center
   :width: 100%
   :class: topic-infographic

   Chunk quality validation gates and incremental index synchronization: prevent truncated vectors and zombie chunks.

Enterprise Chunk Metadata Schema
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Enrich chunks with four categories of metadata attributes:

.. code-block:: python

   from dataclasses import dataclass

   @dataclass
   class ChunkMetadata:
       # 1. Provenance: essential for inline UI citations and debugging
       source_id: str          # Stable document identifier (e.g., "doc_hr_policy_2024")
       source_title: str       # Human-readable title ("Employee Expense Policy 2024")
       source_uri: str         # Canonical link or storage path
       page_number: int        # Exact page or sheet index
       heading_path: str       # Structural hierarchy ("Expenses > Travel > Per Diem")

       # 2. Filtering: enables hybrid search and metadata pre-filtering
       doc_type: str           # "policy", "runbook", "invoice", "api_spec"
       department: str         # "finance", "engineering", "legal"
       effective_date: str     # ISO 8601 date ("2024-01-01")
       status: str             # "current", "superseded", "draft"

       # 3. Access Control (Security Layer)
       allowed_roles: list[str]# ["employee", "finance_admin"]
       tenant_id: str          # Multi-tenant isolation boundary ("tenant_acme_corp")

       # 4. Operational Telemetry
       token_count: int        # Exact subword token length
       chunk_index: int        # Position within parent document (0, 1, 2...)
       content_hash: str       # SHA-256 fingerprint of chunk text

.. note::

   **Security Rule:** Enforce access control and tenant boundaries at the database
   retrieval layer (using vector filter expressions), **never via prompt instructions**.
   A model instructed to *"ignore confidential paragraphs if the user is not an admin"*
   remains vulnerable to prompt injection and leakage.

Pre-Index Quality Validation Gate
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Validate every candidate chunk before generating embeddings:

.. code-block:: python

   def validate_chunk(text: str, token_limit: int = 512, min_tokens: int = 20) -> list[str]:
       """Validate candidate chunk text against quality constraints."""
       issues = []
       tokens = len(text.split())  # Replace with model tokenizer in production

       # 1. Check minimum context floor
       if tokens < min_tokens:
           issues.append("too_short")

       # 2. Check maximum embedding window (The Silent Truncation Trap)
       if tokens > token_limit:
           issues.append("exceeds_embedding_limit")

       # 3. Alphanumeric density check (detects OCR noise and binary blobs)
       alnum_chars = sum(c.isalnum() for c in text)
       if len(text) > 0 and (alnum_chars / len(text)) < 0.60:
           issues.append("mostly_symbols")

       # 4. Structural completeness check
       if not re.search(r"[.!?]\s*$", text.strip()):
           issues.append("no_sentence_boundary")

       return issues

.. warning::

   **The Silent Truncation Trap:** Embedding models truncate text exceeding their context
   window **without raising an error or warning**. If a 900-token chunk is passed to an
   embedding model with a 512-token limit, the final 400 tokens are silently discarded.
   The tail of the chunk is never vectorized, creating an invisible blind spot.

Incremental Index Synchronization
---------------------------------

Data cleaning is not a one-time migration script; it is an ongoing, event-driven
pipeline. A production synchronization engine must prevent orphaned zombie chunks
and support incremental updates.

.. code-block:: python

   import hashlib

   def sync_document(doc_id: str, raw_content: bytes, vector_store) -> str:
       """Synchronize document chunks incrementally, preventing orphaned records."""
       current_hash = hashlib.sha256(raw_content).hexdigest()
       stored_meta = vector_store.get_document_metadata(doc_id)

       # Skip unchanged documents (converts hours of re-indexing into seconds)
       if stored_meta and stored_meta.get("content_hash") == current_hash:
           return "unchanged"

       # ATOMIC UPDATE: Delete old chunks BEFORE writing new ones
       # If a doc shrank from 10 chunks to 6, this purges chunks 7-10 (zombie orphans)
       vector_store.delete_chunks(filter={"source_id": doc_id})

       # Extract, clean, structure, and chunk new content
       clean_chunks = process_document_pipeline(raw_content, doc_id)

       # Upsert new chunks with fresh content hash
       vector_store.upsert(
           chunks=clean_chunks,
           source_id=doc_id,
           content_hash=current_hash
       )
       return "reindexed"

Three Lifecycle Invariants:

1. **Atomic Replacement (Update):** Always purge existing chunks for ``source_id``
   before writing replacement chunks. This prevents old chunks from lingering as
   invisible zombies when document revisions shrink in size.
2. **Deletion Propagation (Delete):** When a source file is removed from cloud storage or
   a wiki, propagate the deletion to the vector database immediately to prevent stale
   answers and data compliance violations.
3. **Reprocessing (Model Change):** If the embedding model or text normalization logic is
   upgraded, re-encode and rebuild the entire corpus. Do not mix vectors from different
   embedding models or normalizers within the same index space.

Deterministic Retrieval Evaluation and Diagnostic Matrix
---------------------------------------------------------

To confirm that data cleaning changes actually improve retrieval, measure performance
scientifically using deterministic benchmarks rather than subjective "vibes".

.. figure:: assets/rag-retrieval-evaluation-and-error-diagnosis.svg
   :alt: Deterministic retrieval evaluation workflow using Hit Rate and MRR metrics alongside the production root-cause diagnostic matrix.
   :align: center
   :width: 100%
   :class: topic-infographic

   Deterministic retrieval benchmarking and diagnostic matrix: evaluate retrieval accuracy with cheap mathematical metrics; trace runtime bugs to upstream data defects.

The Three-Step Scientific Evaluation Cycle
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Build a Golden Evaluation Set (30–50 Questions):** Curate a fixed benchmark of real
   user queries paired with their expected ground-truth chunk IDs.
2. **Isolate Exactly One Variable:** Measure baseline retrieval metrics, then alter
   exactly one data cleaning rule (e.g., adding heading path prefixes or stripping
   boilerplate).
3. **Re-Measure and Decide:** Re-evaluate the golden set. Adopt the modification if
   retrieval metrics improve; immediately revert if a regression occurs.

.. code-block:: python

   def evaluate_retrieval(eval_set: list[dict], retriever, k: int = 5) -> dict[str, float]:
       """Evaluate retrieval hit rate and MRR deterministically without an LLM."""
       hits = 0
       reciprocal_ranks = []

       for case in eval_set:
           retrieved_chunks = retriever.search(case["query"], top_k=k)
           retrieved_ids = [chunk.id for chunk in retrieved_chunks]
           expected_ids = set(case["expected_chunk_ids"])

           # Hit Rate @ k: did at least one expected chunk appear in top-k?
           if expected_ids & set(retrieved_ids):
               hits += 1
               # Find rank of first matching chunk (1-indexed)
               rank = next(i + 1 for i, cid in enumerate(retrieved_ids) if cid in expected_ids)
               reciprocal_ranks.append(1.0 / rank)
           else:
               reciprocal_ranks.append(0.0)

       return {
           "hit_rate": hits / len(eval_set),
           "mrr": sum(reciprocal_ranks) / len(eval_set)
       }

.. note::

   **Zero LLM in the Loop:** Measuring retrieval using Hit Rate and Mean Reciprocal
   Rank (MRR) requires zero language model inference. The benchmark executes in seconds,
   costs \$0.00, and provides 100% deterministic feedback.

Production Diagnostic Root-Cause Matrix
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When users or evaluators report RAG defects, use this diagnostic matrix to identify the
underlying data cause before touching system prompts:

.. list-table:: Production RAG Root-Cause Diagnostic Matrix
   :header-rows: 1
   :widths: 30 40 30

   * - Reported Symptom
     - Underlying Data Cause
     - Engineering Remediation
   * - *"Answer is half right"*
     - Crucial qualification split across an arbitrary chunk boundary.
     - Switch to structure-aware chunking; split along paragraph and section lines.
   * - *"Similarity scores cluster ~0.70"*
     - Repeating headers/footers dominate vector embeddings.
     - Implement statistical boilerplate removal (``find_boilerplate`` >60% cutoff).
   * - *"Top-k returns identical content"*
     - Redundant documents and cross-wiki duplicates populate index.
     - Activate multi-tier deduplication (exact hash, MinHash shingles, semantic cosine).
   * - *"Cites outdated policy"*
     - Superseded files remain indexed; old chunks were not purged.
     - Enforce atomic updates (delete old chunks before upsert) and ``status="current"`` metadata filters.
   * - *"Numbers and tables are wrong"*
     - Tables flattened into space-separated strings during extraction.
     - Use ``pdfplumber`` or convert wide tables to declarative row sentences.
   * - *"Works for some docs, fails on others"*
     - Extractor fails on complex formats (multi-column or scanned images).
     - Implement layout-aware block extraction (``fitz``) and fallback OCR.
   * - *"Retrieval degraded after model swap"*
     - Embedding model changed without re-indexing the existing corpus.
     - Fully reprocess and re-encode all document chunks; never mix vector spaces.

Production Pipeline Checklist
-----------------------------

Run through this sixteen-point audit checklist before blaming language model accuracy:

.. list-table:: Production Data Pipeline Checklist
   :header-rows: 1
   :widths: 25 25 25 25

   * - Extraction Integrity
     - Structure & Hierarchy
     - Text Sanitization
     - Freshness & Deduplication
   * - [ ] Inspect 5 docs by hand
     - [ ] Heading paths prepended
     - [ ] Unicode normalized (NFKC)
     - [ ] Near-deduplication active
   * - [ ] Multi-column order checked
     - [ ] Provenance metadata saved
     - [ ] Line-break hyphens joined
     - [ ] Atomic updates purge old
   * - [ ] Tables preserved as grids/rows
     - [ ] Access control (RBAC) enforced
     - [ ] Boilerplate stripped (>60%)
     - [ ] Baseline metrics recorded
   * - [ ] OCR pipeline for scans
     - [ ] Pre-index truncation gate
     - [ ] Ligatures replaced (fi, fl)
     - [ ] Full re-index on model swap

.. tip::

   **Sixteen Audit Boxes:** Every unticked box in this checklist represents a cheaper,
   faster, and more permanent fix than swapping your embedding model or expanding
   your context window budget.

Related Topics
--------------

* :doc:`ingestion` covers chunking strategies (fixed, structure-aware, semantic, parent-child), dense embedding generation, and L2 vector normalization.
* :doc:`retrieval_and_generation` covers two-stage retrieval (bi-encoders and cross-encoders), context formatting, and citation generation.
* :doc:`llm_gateway` covers centralized LLM gateway caching, query deduplication, model routing, and cost telemetry.
* :doc:`faiss_example` provides a hands-on Python implementation of vector indexing and cosine similarity search.
* :doc:`operations` covers observability tracing, evaluation rubrics, and token budgeting.
* :doc:`../vector_database/index` covers vector similarity metrics and indexing algorithms (HNSW, IVF).
