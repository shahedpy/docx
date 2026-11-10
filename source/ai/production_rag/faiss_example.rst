A Local RAG Example with FAISS
==============================

This small local example uses `Sentence Transformers <https://sbert.net>`_,
`FAISS <https://github.com/facebookresearch/faiss>`_, and Hugging Face text
generation to demonstrate embedding, retrieval, and prompt assembly. Its tiny
sample corpus and simple relevance threshold are for learning; they do not
provide production ingestion, authorization, citations, or answer validation.
Evaluate and replace those parts for a real application.

Complete End-to-End Code
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # ==============================================================================
   # 1. Ingestion: Load documents, chunk, embed, and build vector index
   # ==============================================================================
   import numpy as np
   import faiss
   from sentence_transformers import SentenceTransformer
   from transformers import pipeline

   # Sample corpus representing distinct knowledge passages
   docs = [
       "RAG combines retrieval and generation.",
       "It retrieves relevant documents from a vector store.",
       "The LLM uses the retrieved context to generate answers."
   ]

   # Initialize dense encoder (produces 384-dimensional continuous embeddings)
   model = SentenceTransformer('all-MiniLM-L6-v2')

   # Create embeddings for documents
   doc_embeddings = model.encode(docs, convert_to_numpy=True)

   # Convert to float32 (required by FAISS C++ kernels)
   doc_embeddings = doc_embeddings.astype('float32')

   # Normalize document embeddings for cosine similarity (required for IndexFlatIP)
   # Normalizing vectors to unit length means: inner_product(u, v) == cosine_similarity(u, v)
   faiss.normalize_L2(doc_embeddings)

   # Build FAISS index (cosine similarity via inner product on normalized vectors)
   dimension = doc_embeddings.shape[1]
   index = faiss.IndexFlatIP(dimension)  # Use IndexFlatIP for exact cosine similarity
   index.add(doc_embeddings)

   # Optional local text-generation model pipeline
   generator = pipeline(
       "text2text-generation",
       model="google/flan-t5-base",
       max_new_tokens=200
   )

   # ==============================================================================
   # 2. Define the RAG pipeline
   # ==============================================================================
   def rag_answer(query: str, top_k: int = 2) -> str:
       # Embed and normalize the runtime user query
       q_emb = model.encode([query], convert_to_numpy=True)
       q_emb = q_emb.astype('float32')
       faiss.normalize_L2(q_emb)

       # Similarity search: retrieve top-k nearest neighbors
       # D contains inner-product similarity scores; I contains document indices
       D, I = index.search(q_emb, top_k)

   # Demonstration only: calibrate a threshold for the model and corpus.
   # Similarity scores are not universal confidence values.
       if D[0][0] < 0.35:
           return "I do not have sufficient trusted documentation to answer this question."

       # Gather retrieved document chunks
       retrieved_docs = [docs[i] for i in I[0]]
       context = "\n\n".join(retrieved_docs)

       # Build augmented prompt with strict grounding instructions
       prompt = f"""Use the following context to answer the question.

   Context:
   {context}

   Question: {query}
   """

       # Generate answer using language model
       outputs = generator(prompt, max_new_tokens=200, do_sample=False)

       # Robust extraction: handle both causal LM and seq2seq output formats
       generated = outputs[0]['generated_text']
       if generated.startswith(prompt):
           answer = generated[len(prompt):].strip()
       else:
           answer = generated.strip()

       return answer

   # ==============================================================================
   # 3. Example Execution
   # ==============================================================================
   if __name__ == "__main__":
       query = "What is RAG?"
       answer = rag_answer(query)
       print(f"Question: {query}")
       print(f"Answer:\n{answer}")

Code Breakdown and Engineering Rationale
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **FAISS Float32 and Memory Layout:**
   FAISS algorithms are written in heavily optimized C++ and require data matrices
   to be single-precision 32-bit floating-point arrays (``numpy.float32``) in
   contiguous row-major layout (``C_CONTIGUOUS``). Calling ``doc_embeddings.astype('float32')``
   prevents segmentation faults and type mismatches.
2. **Inner Product for Cosine Similarity:**
   Standard cosine distance requires calculating the Euclidean norm of both vectors on
   every query comparison. By calling ``faiss.normalize_L2(doc_embeddings)`` once during
   offline ingestion and ``faiss.normalize_L2(q_emb)`` once per query, every vector
   has unit magnitude (:math:`\|\mathbf{v}\|_2 = 1.0`). Under unit norms:

   .. math::

      \text{Cosine}(\mathbf{q}, \mathbf{d}) = \frac{\mathbf{q} \cdot \mathbf{d}}{\|\mathbf{q}\|_2 \|\mathbf{d}\|_2} = \mathbf{q} \cdot \mathbf{d}

   ``faiss.IndexFlatIP`` computes raw dot products using SIMD instructions, achieving
   exact cosine similarity at the highest possible computation speed.
3. **Retrieval Output Matrices:**
   ``index.search(q_emb, top_k)`` returns two 2D numpy arrays:

   * ``D`` of shape ``(1, top_k)``: Contains the inner-product similarity scores
     (ranging from ``-1.0`` to ``1.0``).
   * ``I`` of shape ``(1, top_k)``: Contains the integer indices corresponding to
     the stored documents.
4. **Prompt Structure:**
   The prompt labels the context and question so their roles are clear. These
   delimiters do not prevent prompt injection; treat retrieved text as untrusted
   and enforce security in application code.

Advanced Production Extensions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In enterprise production deployments, extend this baseline pipeline with
two-stage re-ranking and metadata filtering:

1. **Neural Re-Ranking with a Cross-Encoder:**
   While the bi-encoder (``SentenceTransformer``) retrieves high-recall candidates
   quickly, a cross-encoder scores mutual token interactions to remove subtle distractors:

   .. code-block:: python

      from sentence_transformers import CrossEncoder

      reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

      def rerank_candidates(query: str, candidate_docs: list[str], top_n: int = 2) -> list[str]:
          pairs = [[query, doc] for doc in candidate_docs]
          scores = reranker.predict(pairs)
          # Sort candidate documents by descending cross-encoder score
          ranked_indices = np.argsort(scores)[::-1][:top_n]
          return [candidate_docs[i] for i in ranked_indices]

2. **Metadata and Authorization:**
   ``IndexIDMap2`` maps application IDs to FAISS positions; it does not apply
   metadata filters or enforce access control. Use a search engine with suitable
   filters, separate indexes, or a trusted authorization layer that ensures
   unauthorized passages never reach the model. Test revocation and tenant
   boundaries directly.

   The following ID map example only associates vectors with stable integer IDs:

   .. code-block:: python

      # Mapping vector IDs to integer document IDs
      base_index = faiss.IndexFlatIP(dimension)
      id_index = faiss.IndexIDMap2(base_index)
      doc_ids = np.array([101, 102, 103], dtype=np.int64)
      id_index.add_with_ids(doc_embeddings, doc_ids)
