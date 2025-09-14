# 🔄 RAG (Retrieval-Augmented Generation)

> RAG combines retrieval systems with generative models to provide accurate, contextual responses by augmenting language models with relevant external knowledge.

## 📋 Table of Contents

- [Introduction](#introduction)
- [Architecture](#architecture)
- [RAG Pipeline](#rag-pipeline)
- [Types of RAG](#types-of-rag)
- [Implementation](#implementation)
- [Optimization Strategies](#optimization-strategies)
- [Evaluation](#evaluation)
- [Best Practices](#best-practices)
- [Resources](#resources)

## Introduction

Retrieval-Augmented Generation (RAG) addresses the limitations of large language models by providing them with access to external, up-to-date information. This approach combines the fluency of generative models with the accuracy of information retrieval.

### Why RAG?

- **Factual Accuracy**: Reduces hallucinations by grounding responses in real data
- **Up-to-date Information**: Access to current information beyond training cutoff
- **Domain Expertise**: Incorporate specialized knowledge bases
- **Transparency**: Ability to cite sources and verify information
- **Cost Efficiency**: Avoid retraining large models for new information

## Architecture

### Core Components

```
┌─────────────┐    ┌──────────────┐    ┌─────────────┐
│    Query    │───▶│   Retrieval  │───▶│ Generation  │
│             │    │    System    │    │   Model     │
└─────────────┘    └──────────────┘    └─────────────┘
                           │
                   ┌──────────────┐
                   │  Knowledge   │
                   │     Base     │
                   └──────────────┘
```

### System Components

1. **Knowledge Base**: Collection of documents, data, or information
2. **Retrieval System**: Finds relevant information based on queries
3. **Generation Model**: Produces responses using retrieved context
4. **Orchestrator**: Coordinates retrieval and generation processes

## RAG Pipeline

### Step-by-Step Process

1. **Query Processing**: Clean and prepare the input query
2. **Retrieval**: Find relevant documents or passages
3. **Context Formation**: Combine query with retrieved information
4. **Generation**: Produce response using language model
5. **Post-processing**: Format and validate the output

### Detailed Pipeline

```python
def rag_pipeline(query: str) -> str:
    # Step 1: Process query
    processed_query = preprocess_query(query)
    
    # Step 2: Retrieve relevant documents
    relevant_docs = retriever.search(processed_query, top_k=5)
    
    # Step 3: Form context
    context = format_context(relevant_docs)
    
    # Step 4: Generate response
    prompt = f"Context: {context}\n\nQuestion: {query}\n\nAnswer:"
    response = llm.generate(prompt)
    
    # Step 5: Post-process
    final_answer = postprocess_response(response, relevant_docs)
    
    return final_answer
```

## Types of RAG

### Naive RAG

The simplest form of RAG with basic retrieve-then-generate approach:

- **Process**: Query → Retrieve → Generate
- **Pros**: Simple to implement, fast
- **Cons**: Limited context understanding, basic relevance

### Advanced RAG

Enhanced with preprocessing and post-processing:

- **Query Enhancement**: Query rewriting, expansion
- **Retrieval Refinement**: Reranking, filtering
- **Context Optimization**: Compression, summarization

### Modular RAG

Flexible, component-based architecture:

- **Specialized Modules**: Different retrievers for different data types
- **Adaptive Routing**: Dynamic selection of retrieval strategies
- **Multi-step Reasoning**: Iterative retrieve-and-reason cycles

### Self-RAG

Model determines when and what to retrieve:

- **Adaptive Retrieval**: Model decides if external information is needed
- **Self-Reflection**: Evaluates quality of retrieved information
- **Iterative Improvement**: Refines retrieval based on generation quality

## Implementation

### Basic RAG with LangChain

```python
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
from langchain.llms import OpenAI
from langchain.chains import RetrievalQA
from langchain.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter

# Step 1: Load and prepare documents
loader = TextLoader("knowledge_base.txt")
documents = loader.load()

# Split documents into chunks
text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
texts = text_splitter.split_documents(documents)

# Step 2: Create vector store
embeddings = OpenAIEmbeddings()
vectorstore = Chroma.from_documents(texts, embeddings)

# Step 3: Set up retrieval chain
llm = OpenAI(temperature=0)
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=vectorstore.as_retriever(search_kwargs={"k": 4})
)

# Step 4: Query the system
def ask_question(question: str) -> str:
    response = qa_chain.run(question)
    return response

# Example usage
answer = ask_question("What is machine learning?")
print(answer)
```

### Custom RAG Implementation

```python
import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Tuple
import openai

class CustomRAGSystem:
    def __init__(self, documents: List[str]):
        self.documents = documents
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.document_embeddings = self._create_embeddings()
        self.llm_client = openai.OpenAI()
    
    def _create_embeddings(self) -> np.ndarray:
        """Create embeddings for all documents"""
        return self.embedding_model.encode(self.documents)
    
    def retrieve(self, query: str, top_k: int = 3) -> List[Tuple[str, float]]:
        """Retrieve most relevant documents"""
        query_embedding = self.embedding_model.encode([query])
        
        # Calculate similarities
        similarities = np.dot(query_embedding, self.document_embeddings.T)[0]
        
        # Get top-k most similar documents
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        
        results = [
            (self.documents[i], similarities[i]) 
            for i in top_indices
        ]
        
        return results
    
    def generate(self, query: str, context_docs: List[str]) -> str:
        """Generate response using retrieved context"""
        context = "\n\n".join(context_docs)
        
        prompt = f"""
        Use the following context to answer the question. If the answer cannot be found in the context, say so.

        Context:
        {context}

        Question: {query}

        Answer:
        """
        
        response = self.llm_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.3
        )
        
        return response.choices[0].message.content
    
    def query(self, question: str, top_k: int = 3) -> Dict:
        """Full RAG pipeline"""
        # Retrieve relevant documents
        retrieved_docs = self.retrieve(question, top_k)
        context_docs = [doc for doc, score in retrieved_docs]
        
        # Generate response
        answer = self.generate(question, context_docs)
        
        return {
            "answer": answer,
            "sources": retrieved_docs,
            "context": context_docs
        }

# Example usage
documents = [
    "Machine learning is a subset of artificial intelligence that focuses on algorithms.",
    "Python is a popular programming language for data science and AI.",
    "Vector databases store high-dimensional embeddings for similarity search.",
    "RAG systems combine retrieval and generation for better AI responses."
]

rag_system = CustomRAGSystem(documents)
result = rag_system.query("What is machine learning?")

print(f"Answer: {result['answer']}")
print(f"Sources: {[f'{doc[:50]}... (score: {score:.3f})' for doc, score in result['sources']]}")
```

### Advanced RAG with Reranking

```python
from sentence_transformers import CrossEncoder
import chromadb

class AdvancedRAGSystem:
    def __init__(self):
        # Embedding model for initial retrieval
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Cross-encoder for reranking
        self.reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')
        
        # Vector database
        self.client = chromadb.Client()
        self.collection = self.client.create_collection("knowledge_base")
        
        self.llm_client = openai.OpenAI()
    
    def add_documents(self, documents: List[str]):
        """Add documents to the knowledge base"""
        embeddings = self.embedding_model.encode(documents)
        
        self.collection.add(
            documents=documents,
            embeddings=embeddings.tolist(),
            ids=[f"doc_{i}" for i in range(len(documents))]
        )
    
    def hybrid_retrieve(self, query: str, initial_k: int = 20, final_k: int = 5) -> List[Dict]:
        """Two-stage retrieval with reranking"""
        # Stage 1: Initial retrieval using embeddings
        query_embedding = self.embedding_model.encode([query])
        
        initial_results = self.collection.query(
            query_embeddings=query_embedding.tolist(),
            n_results=initial_k
        )
        
        # Stage 2: Rerank using cross-encoder
        candidates = initial_results['documents'][0]
        
        # Score query-document pairs
        pairs = [(query, doc) for doc in candidates]
        rerank_scores = self.reranker.predict(pairs)
        
        # Sort by rerank scores
        ranked_docs = sorted(
            zip(candidates, rerank_scores), 
            key=lambda x: x[1], 
            reverse=True
        )
        
        return [
            {"text": doc, "score": float(score)} 
            for doc, score in ranked_docs[:final_k]
        ]
    
    def generate_with_citations(self, query: str, context_docs: List[Dict]) -> Dict:
        """Generate response with source citations"""
        # Prepare context with document IDs
        context_parts = []
        for i, doc in enumerate(context_docs):
            context_parts.append(f"[{i+1}] {doc['text']}")
        
        context = "\n\n".join(context_parts)
        
        prompt = f"""
        Answer the question using the provided context. Include citations [1], [2], etc. when referencing specific information.

        Context:
        {context}

        Question: {query}

        Answer (include citations):
        """
        
        response = self.llm_client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=600,
            temperature=0.2
        )
        
        return {
            "answer": response.choices[0].message.content,
            "sources": context_docs
        }
    
    def advanced_query(self, question: str) -> Dict:
        """Advanced RAG pipeline with reranking and citations"""
        # Retrieve and rerank
        relevant_docs = self.hybrid_retrieve(question)
        
        # Generate with citations
        result = self.generate_with_citations(question, relevant_docs)
        
        return result

# Example usage
advanced_rag = AdvancedRAGSystem()

# Add knowledge base
documents = [
    "Artificial Intelligence (AI) is the simulation of human intelligence in machines.",
    "Machine Learning is a subset of AI that uses statistical techniques.",
    "Deep Learning uses neural networks with multiple layers.",
    "Natural Language Processing (NLP) enables computers to understand human language."
]

advanced_rag.add_documents(documents)

# Query with advanced features
result = advanced_rag.advanced_query("How does machine learning relate to AI?")
print(f"Answer: {result['answer']}")
print(f"\nSources:")
for i, source in enumerate(result['sources'], 1):
    print(f"[{i}] {source['text']} (score: {source['score']:.3f})")
```

## Optimization Strategies

### Query Enhancement

```python
def enhance_query(original_query: str) -> List[str]:
    """Generate multiple query variations"""
    
    # Query expansion
    expansion_prompt = f"""
    Generate 3 different ways to ask this question:
    "{original_query}"
    
    Variations:
    1.
    2.
    3.
    """
    
    # Use LLM to generate variations
    response = llm.generate(expansion_prompt)
    variations = parse_variations(response)
    
    return [original_query] + variations

def multi_query_retrieve(query: str, top_k: int = 5) -> List[str]:
    """Retrieve using multiple query variations"""
    query_variations = enhance_query(query)
    
    all_results = []
    for variant in query_variations:
        results = retriever.search(variant, top_k=top_k)
        all_results.extend(results)
    
    # Remove duplicates and rerank
    unique_results = deduplicate_and_rerank(all_results)
    
    return unique_results[:top_k]
```

### Context Optimization

```python
def optimize_context(retrieved_docs: List[str], max_tokens: int = 2000) -> str:
    """Optimize context for token limits"""
    
    # Summarize long documents
    summarized_docs = []
    for doc in retrieved_docs:
        if len(doc.split()) > 200:
            summary = summarize_document(doc)
            summarized_docs.append(summary)
        else:
            summarized_docs.append(doc)
    
    # Combine and truncate if necessary
    context = "\n\n".join(summarized_docs)
    
    if len(context.split()) > max_tokens:
        context = truncate_context(context, max_tokens)
    
    return context
```

### Iterative RAG

```python
def iterative_rag(query: str, max_iterations: int = 3) -> str:
    """Iterative retrieval and generation"""
    
    current_query = query
    accumulated_context = []
    
    for iteration in range(max_iterations):
        # Retrieve relevant documents
        docs = retriever.search(current_query, top_k=3)
        accumulated_context.extend(docs)
        
        # Generate intermediate response
        context = "\n".join(accumulated_context)
        response = llm.generate(f"Context: {context}\nQuery: {query}")
        
        # Check if more information is needed
        if is_complete_answer(response):
            return response
        
        # Generate follow-up query
        current_query = generate_followup_query(query, response)
    
    # Final response with all accumulated context
    final_context = "\n".join(accumulated_context)
    return llm.generate(f"Context: {final_context}\nQuery: {query}")
```

## Evaluation

### Retrieval Metrics

```python
def evaluate_retrieval(queries: List[str], relevant_docs: List[List[str]]) -> Dict:
    """Evaluate retrieval quality"""
    
    precision_scores = []
    recall_scores = []
    
    for query, relevant in zip(queries, relevant_docs):
        retrieved = retriever.search(query, top_k=10)
        
        # Calculate precision and recall
        relevant_retrieved = set(retrieved) & set(relevant)
        
        precision = len(relevant_retrieved) / len(retrieved) if retrieved else 0
        recall = len(relevant_retrieved) / len(relevant) if relevant else 0
        
        precision_scores.append(precision)
        recall_scores.append(recall)
    
    return {
        "precision": np.mean(precision_scores),
        "recall": np.mean(recall_scores),
        "f1": 2 * np.mean(precision_scores) * np.mean(recall_scores) / 
              (np.mean(precision_scores) + np.mean(recall_scores))
    }
```

### Generation Quality

```python
def evaluate_generation(questions: List[str], answers: List[str], ground_truth: List[str]) -> Dict:
    """Evaluate answer quality"""
    
    # BLEU score for n-gram overlap
    bleu_scores = [calculate_bleu(answer, truth) for answer, truth in zip(answers, ground_truth)]
    
    # Semantic similarity
    similarity_scores = [
        semantic_similarity(answer, truth) 
        for answer, truth in zip(answers, ground_truth)
    ]
    
    # Factual accuracy (using fact-checking model)
    accuracy_scores = [
        check_factual_accuracy(answer, question) 
        for answer, question in zip(answers, questions)
    ]
    
    return {
        "bleu": np.mean(bleu_scores),
        "semantic_similarity": np.mean(similarity_scores),
        "factual_accuracy": np.mean(accuracy_scores)
    }
```

## Best Practices

### Document Preparation

1. **Chunking Strategy**: Balance between context and specificity
2. **Preprocessing**: Clean, normalize, and structure documents
3. **Metadata**: Include relevant metadata for filtering
4. **Quality Control**: Ensure document quality and relevance

### Retrieval Optimization

1. **Hybrid Search**: Combine semantic and keyword search
2. **Reranking**: Use cross-encoders for better relevance
3. **Filtering**: Apply metadata filters when appropriate
4. **Caching**: Cache frequent queries and results

### Generation Enhancement

1. **Prompt Engineering**: Craft effective prompts for LLM
2. **Temperature Control**: Balance creativity and consistency
3. **Output Formatting**: Structure responses appropriately
4. **Citation**: Include source references when possible

### System Design

1. **Modularity**: Design flexible, swappable components
2. **Monitoring**: Track performance and quality metrics
3. **Feedback Loop**: Incorporate user feedback for improvement
4. **Scalability**: Plan for data and query volume growth

## Resources

### Frameworks and Libraries

- **LangChain**: Comprehensive RAG framework
- **LlamaIndex**: Data framework for LLM applications
- **Haystack**: Open-source NLP framework
- **RAGAs**: RAG evaluation framework

### Research Papers

- [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401) - Original RAG paper
- [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906) - Dense retrieval methods
- [FiD: Fusion-in-Decoder](https://arxiv.org/abs/2007.01282) - Advanced generation techniques

### Tools and Services

- **Vector Databases**: Pinecone, Weaviate, Chroma
- **Embedding Models**: OpenAI, Sentence Transformers
- **LLM APIs**: OpenAI, Anthropic, Google Gemini
- **Evaluation Tools**: RAGAS, TruLens, Weights & Biases

---

*See also: [Vector Databases](/ai/vector-databases/), [Large Language Models](/ai/llm/), [Prompt Engineering](/ai/prompting/)*