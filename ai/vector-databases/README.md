# 🗄️ Vector Databases

> Specialized databases designed for storing, indexing, and querying high-dimensional vector embeddings with high performance and scalability.

## 📋 Table of Contents

- [Introduction](#introduction)
- [Core Concepts](#core-concepts)
- [Popular Databases](#popular-databases)
- [Use Cases](#use-cases)
- [Implementation](#implementation)
- [Performance Considerations](#performance-considerations)
- [Best Practices](#best-practices)
- [Resources](#resources)

## Introduction

Vector databases are purpose-built to handle vector embeddings - numerical representations of data that capture semantic meaning. They enable efficient similarity search and are crucial for modern AI applications.

### Why Vector Databases?

- **Semantic Search**: Find similar content based on meaning, not just keywords
- **High Performance**: Optimized for vector operations and similarity queries
- **Scalability**: Handle millions to billions of vectors efficiently
- **Real-time Updates**: Support dynamic data insertion and updates

## Core Concepts

### Vector Embeddings

Vector embeddings are dense numerical representations that capture the semantic properties of data:

```python
# Example: Text embedding
text = "The quick brown fox"
embedding = [0.1, -0.3, 0.7, 0.2, ...]  # 768-dimensional vector
```

### Similarity Metrics

Common distance metrics for measuring vector similarity:

- **Cosine Similarity**: Measures angle between vectors
- **Euclidean Distance**: Straight-line distance in space
- **Dot Product**: Inner product of vectors
- **Manhattan Distance**: Sum of absolute differences

### Indexing Algorithms

Efficient algorithms for organizing and searching vectors:

- **HNSW** (Hierarchical Navigable Small World): Graph-based indexing
- **IVF** (Inverted File): Clustering-based approach
- **LSH** (Locality Sensitive Hashing): Hash-based similarity
- **Annoy**: Tree-based indexing for approximate search

## Popular Databases

### Cloud-Based Solutions

#### Pinecone
- **Type**: Fully managed cloud service
- **Features**: Real-time updates, metadata filtering, hybrid search
- **Pricing**: Pay-per-query model
- **Best For**: Production applications, minimal ops overhead

```python
import pinecone

# Initialize Pinecone
pinecone.init(api_key="your-api-key", environment="us-east1-gcp")

# Create index
index = pinecone.Index("example-index")

# Insert vectors
index.upsert(vectors=[
    ("doc1", [0.1, 0.2, 0.3], {"text": "Example document"}),
    ("doc2", [0.4, 0.5, 0.6], {"text": "Another document"})
])

# Query similar vectors
results = index.query(
    vector=[0.1, 0.2, 0.3],
    top_k=5,
    include_metadata=True
)
```

#### Qdrant Cloud
- **Type**: Managed service with open-source option
- **Features**: Rust-based, advanced filtering, clustering
- **Scalability**: Horizontal scaling support
- **Best For**: High-performance applications, complex filtering

### Self-Hosted Solutions

#### Weaviate
- **Type**: Open-source vector database
- **Features**: GraphQL API, multi-modal search, auto-vectorization
- **Modules**: Built-in ML models, custom transformers
- **Best For**: Complex data relationships, hybrid search

```python
import weaviate

# Connect to Weaviate
client = weaviate.Client("http://localhost:8080")

# Create schema
schema = {
    "classes": [{
        "class": "Document",
        "properties": [
            {"name": "content", "dataType": ["text"]},
            {"name": "title", "dataType": ["string"]}
        ]
    }]
}

client.schema.create(schema)

# Add data
client.data_object.create(
    data_object={
        "content": "This is a sample document",
        "title": "Sample"
    },
    class_name="Document"
)
```

#### Milvus
- **Type**: Open-source, cloud-native
- **Features**: Distributed architecture, GPU acceleration
- **Scalability**: Kubernetes-native, auto-scaling
- **Best For**: Large-scale deployments, high throughput

#### Chroma
- **Type**: Lightweight, Python-native
- **Features**: Simple API, local development friendly
- **Integration**: Easy integration with LangChain, LlamaIndex
- **Best For**: Prototyping, small to medium applications

```python
import chromadb

# Initialize client
client = chromadb.Client()

# Create collection
collection = client.create_collection("documents")

# Add documents
collection.add(
    documents=["Document 1 content", "Document 2 content"],
    metadatas=[{"source": "web"}, {"source": "book"}],
    ids=["doc1", "doc2"]
)

# Query
results = collection.query(
    query_texts=["search query"],
    n_results=5
)
```

## Use Cases

### Semantic Search

Search for documents based on meaning rather than exact keyword matches:

```python
# Traditional keyword search
search_query = "python programming"
# Returns: Documents containing "python" AND "programming"

# Semantic vector search  
search_vector = embed_text("python programming")
# Returns: Documents about programming in Python, coding tutorials, 
#          software development, even if they don't contain exact keywords
```

### Recommendation Systems

Find similar products, content, or users:

```python
# Product recommendations
user_preferences_vector = [0.2, 0.8, 0.1, ...]
similar_products = vector_db.query(
    vector=user_preferences_vector,
    filter={"category": "electronics"},
    top_k=10
)
```

### Image and Multimedia Search

Search images, audio, or video by content:

```python
# Image similarity search
image_embedding = vision_model.encode(image)
similar_images = vector_db.query(
    vector=image_embedding,
    top_k=5
)
```

### Anomaly Detection

Identify outliers in data:

```python
# Find unusual patterns
normal_behavior_vectors = [...]
test_vector = [...]

similarities = [
    cosine_similarity(test_vector, normal_vec) 
    for normal_vec in normal_behavior_vectors
]

if max(similarities) < threshold:
    print("Anomaly detected!")
```

## Implementation

### Basic Vector Store Setup

```python
from sentence_transformers import SentenceTransformer
import chromadb
import numpy as np

# Initialize embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Setup vector database
client = chromadb.Client()
collection = client.create_collection("knowledge_base")

def add_documents(documents):
    """Add documents to vector database"""
    # Generate embeddings
    embeddings = model.encode(documents)
    
    # Add to database
    collection.add(
        documents=documents,
        embeddings=embeddings.tolist(),
        ids=[f"doc_{i}" for i in range(len(documents))]
    )

def search_similar(query, top_k=5):
    """Search for similar documents"""
    # Embed query
    query_embedding = model.encode([query])
    
    # Search
    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=top_k
    )
    
    return results

# Example usage
documents = [
    "Machine learning is a subset of artificial intelligence",
    "Python is a popular programming language",
    "Vector databases store high-dimensional data",
    "Natural language processing involves text analysis"
]

add_documents(documents)
results = search_similar("AI and ML concepts")
```

### Production Setup with Filtering

```python
import pinecone
from datetime import datetime

# Production vector database setup
pinecone.init(api_key="your-key", environment="us-east1-gcp")

# Create index with metadata
index = pinecone.Index("production-index")

def add_document_with_metadata(doc_id, text, metadata):
    """Add document with rich metadata"""
    embedding = model.encode([text])[0]
    
    # Enhanced metadata
    enhanced_metadata = {
        **metadata,
        "timestamp": datetime.now().isoformat(),
        "text_length": len(text),
        "word_count": len(text.split())
    }
    
    index.upsert(vectors=[(doc_id, embedding.tolist(), enhanced_metadata)])

def advanced_search(query, filters=None, top_k=10):
    """Search with filtering and ranking"""
    query_embedding = model.encode([query])[0]
    
    # Build filter expression
    filter_expr = {}
    if filters:
        if "date_range" in filters:
            filter_expr["timestamp"] = {
                "$gte": filters["date_range"]["start"],
                "$lte": filters["date_range"]["end"]
            }
        if "category" in filters:
            filter_expr["category"] = {"$eq": filters["category"]}
    
    # Query with filters
    results = index.query(
        vector=query_embedding.tolist(),
        filter=filter_expr,
        top_k=top_k,
        include_metadata=True
    )
    
    return results

# Example usage
add_document_with_metadata(
    "tech_doc_1", 
    "Advanced machine learning techniques",
    {"category": "technology", "author": "John Doe"}
)

# Search with filters
results = advanced_search(
    "machine learning",
    filters={
        "category": "technology",
        "date_range": {
            "start": "2024-01-01T00:00:00",
            "end": "2024-12-31T23:59:59"
        }
    }
)
```

## Performance Considerations

### Index Selection

Choose the right indexing algorithm based on your needs:

- **HNSW**: Best balance of speed and accuracy
- **IVF**: Good for large datasets with acceptable accuracy trade-offs
- **Flat**: Exact search, slower but 100% accurate

### Memory Management

```python
# Optimize memory usage
index_config = {
    "index_type": "HNSW",
    "params": {
        "M": 16,           # Number of connections (lower = less memory)
        "efConstruction": 200,  # Build-time accuracy (higher = better quality)
        "ef": 100          # Search-time accuracy (higher = better results)
    }
}
```

### Batch Operations

```python
# Batch insertions for better performance
def batch_insert(documents, batch_size=100):
    for i in range(0, len(documents), batch_size):
        batch = documents[i:i + batch_size]
        embeddings = model.encode(batch)
        
        # Prepare batch data
        vectors = [
            (f"doc_{i+j}", embeddings[j].tolist(), {"text": doc})
            for j, doc in enumerate(batch)
        ]
        
        # Batch upsert
        index.upsert(vectors=vectors)
```

## Best Practices

### Data Preparation

1. **Clean Text**: Remove noise, normalize format
2. **Chunk Strategy**: Split long documents appropriately
3. **Embedding Quality**: Use appropriate models for your domain
4. **Metadata Design**: Include relevant searchable attributes

### Performance Optimization

1. **Index Tuning**: Adjust parameters for your use case
2. **Caching**: Cache frequently accessed vectors
3. **Monitoring**: Track query performance and accuracy
4. **Scaling**: Plan for data growth and query load

### Security and Privacy

1. **Access Control**: Implement proper authentication
2. **Data Encryption**: Encrypt sensitive embeddings
3. **Audit Logging**: Track access and modifications
4. **Compliance**: Meet relevant data protection requirements

## Resources

### Documentation

- [Pinecone Documentation](https://docs.pinecone.io/)
- [Weaviate Documentation](https://weaviate.io/developers/weaviate)
- [Milvus Documentation](https://github.com/milvus-io/milvus)
- [Chroma Documentation](https://docs.trychroma.com/getting-started)

### Benchmarks and Comparisons

- [ANN Benchmarks](https://github.com/erikbern/ann-benchmarks)
- [Vector Database Comparison](https://github.com/qdrant/vector-db-benchmark)

### Tools and Libraries

- **LangChain**: Vector store integrations
- **LlamaIndex**: Data framework with vector support
- **Sentence Transformers**: High-quality embeddings
- **OpenAI Embeddings**: Commercial embedding API

---

*See also: [RAG Systems](../rag/), [Large Language Models](../llm/), [Embedding Models](../embeddings/)*