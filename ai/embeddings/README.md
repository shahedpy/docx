# 🔢 Embedding Models

> Vector representations that capture semantic meaning of text, images, and other data types for machine learning and similarity search applications.

## 📋 Table of Contents

- [Introduction](#introduction)
- [Types of Embeddings](#types-of-embeddings)
- [Text Embeddings](#text-embeddings)
- [Multimodal Embeddings](#multimodal-embeddings)
- [Training Methods](#training-methods)
- [Popular Models](#popular-models)
- [Implementation](#implementation)
- [Evaluation](#evaluation)
- [Applications](#applications)
- [Best Practices](#best-practices)
- [Resources](#resources)

## Introduction

Embedding models transform discrete data (text, images, audio) into continuous vector representations that capture semantic relationships. These dense vectors enable machines to understand and process human language and other data types mathematically.

### Key Concepts

- **Dense Vectors**: Fixed-size numerical representations
- **Semantic Similarity**: Vectors close in space represent similar concepts
- **Dimensionality**: Typical sizes range from 128 to 4096 dimensions
- **Distance Metrics**: Cosine similarity, Euclidean distance, dot product
- **Vector Space**: High-dimensional space where embeddings exist

### Why Embeddings Matter

- **Semantic Understanding**: Capture meaning beyond keyword matching
- **Similarity Search**: Find related content efficiently
- **Transfer Learning**: Pre-trained representations for downstream tasks
- **Dimensionality Reduction**: Compress sparse data into dense vectors
- **Clustering**: Group similar items together
- **Recommendation Systems**: Find relevant content for users

## Types of Embeddings

### Word Embeddings

**Traditional Approaches:**
- **Word2Vec**: Skip-gram and CBOW models
- **GloVe**: Global vectors for word representation
- **FastText**: Subword information for out-of-vocabulary words

**Contextual Embeddings:**
- **BERT**: Bidirectional encoder representations
- **GPT**: Generative pre-trained transformer embeddings
- **T5**: Text-to-text transfer transformer

### Sentence Embeddings

**Specialized Models:**
- **Sentence-BERT**: BERT-based sentence embeddings
- **Universal Sentence Encoder**: Google's sentence embedding model
- **InstructOR**: Instruction-following embedding model
- **E5**: Text embeddings by weakly-supervised contrastive pre-training

### Document Embeddings

**Long-form Content:**
- **Doc2Vec**: Document-level embeddings
- **LongFormer**: Extended attention for long documents
- **Hierarchical Attention**: Multi-level document processing

## Text Embeddings

### Word-Level Embeddings

**Word2Vec Implementation:**
```python
from gensim.models import Word2Vec
import numpy as np

class Word2VecEmbeddings:
    def __init__(self, sentences, vector_size=100, window=5, min_count=1):
        self.model = Word2Vec(
            sentences=sentences,
            vector_size=vector_size,
            window=window,
            min_count=min_count,
            workers=4
        )
    
    def get_embedding(self, word):
        try:
            return self.model.wv[word]
        except KeyError:
            return np.zeros(self.model.vector_size)
    
    def similarity(self, word1, word2):
        return self.model.wv.similarity(word1, word2)
    
    def most_similar(self, word, topn=10):
        return self.model.wv.most_similar(word, topn=topn)
```

### Sentence-Level Embeddings

**Sentence-BERT Usage:**
```python
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class SentenceEmbeddings:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)
    
    def encode(self, sentences, batch_size=32):
        """Encode sentences into embeddings"""
        return self.model.encode(sentences, batch_size=batch_size)
    
    def similarity(self, sentences1, sentences2):
        """Compute similarity between two sets of sentences"""
        embeddings1 = self.encode(sentences1)
        embeddings2 = self.encode(sentences2)
        return cosine_similarity(embeddings1, embeddings2)
    
    def find_similar(self, query, corpus, top_k=5):
        """Find most similar sentences in corpus"""
        query_embedding = self.encode([query])
        corpus_embeddings = self.encode(corpus)
        
        similarities = cosine_similarity(query_embedding, corpus_embeddings)[0]
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        return [(corpus[i], similarities[i]) for i in top_indices]
```

### Custom Embedding Training

**Contrastive Learning:**
```python
import torch
import torch.nn as nn
import torch.nn.functional as F

class ContrastiveEmbeddingModel(nn.Module):
    def __init__(self, vocab_size, embedding_dim, hidden_dim):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.encoder = nn.LSTM(embedding_dim, hidden_dim, batch_first=True)
        self.projection = nn.Linear(hidden_dim, embedding_dim)
    
    def forward(self, input_ids):
        embedded = self.embedding(input_ids)
        _, (hidden, _) = self.encoder(embedded)
        return F.normalize(self.projection(hidden[-1]), dim=-1)

class ContrastiveLoss(nn.Module):
    def __init__(self, temperature=0.07):
        super().__init__()
        self.temperature = temperature
    
    def forward(self, anchor, positive, negative):
        # Positive similarity
        pos_sim = F.cosine_similarity(anchor, positive, dim=-1) / self.temperature
        
        # Negative similarities
        neg_sim = F.cosine_similarity(
            anchor.unsqueeze(1), negative.unsqueeze(0), dim=-1
        ) / self.temperature
        
        # Contrastive loss
        logits = torch.cat([pos_sim.unsqueeze(1), neg_sim], dim=1)
        labels = torch.zeros(anchor.size(0), dtype=torch.long)
        
        return F.cross_entropy(logits, labels)
```

## Multimodal Embeddings

### Vision-Language Models

**CLIP (Contrastive Language-Image Pre-training):**
```python
import torch
import clip
from PIL import Image

class CLIPEmbeddings:
    def __init__(self, model_name="ViT-B/32"):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model, self.preprocess = clip.load(model_name, device=self.device)
    
    def encode_text(self, texts):
        """Encode text into embeddings"""
        tokens = clip.tokenize(texts).to(self.device)
        with torch.no_grad():
            text_features = self.model.encode_text(tokens)
            text_features /= text_features.norm(dim=-1, keepdim=True)
        return text_features.cpu().numpy()
    
    def encode_image(self, images):
        """Encode images into embeddings"""
        if isinstance(images, list):
            images = torch.stack([self.preprocess(img) for img in images])
        images = images.to(self.device)
        
        with torch.no_grad():
            image_features = self.model.encode_image(images)
            image_features /= image_features.norm(dim=-1, keepdim=True)
        return image_features.cpu().numpy()
    
    def text_image_similarity(self, texts, images):
        """Calculate similarity between text and images"""
        text_features = self.encode_text(texts)
        image_features = self.encode_image(images)
        
        similarity = text_features @ image_features.T
        return similarity
```

### Audio-Text Embeddings

**Whisper + Text Embeddings:**
```python
import whisper
from sentence_transformers import SentenceTransformer

class AudioTextEmbeddings:
    def __init__(self):
        self.whisper_model = whisper.load_model("base")
        self.text_model = SentenceTransformer('all-MiniLM-L6-v2')
    
    def encode_audio(self, audio_path):
        """Convert audio to text and then to embeddings"""
        # Transcribe audio
        result = self.whisper_model.transcribe(audio_path)
        text = result["text"]
        
        # Generate text embedding
        embedding = self.text_model.encode([text])
        return embedding[0], text
    
    def audio_similarity(self, audio_paths):
        """Calculate similarity between audio files"""
        embeddings = []
        transcripts = []
        
        for path in audio_paths:
            embedding, transcript = self.encode_audio(path)
            embeddings.append(embedding)
            transcripts.append(transcript)
        
        embeddings = np.array(embeddings)
        similarity_matrix = cosine_similarity(embeddings)
        
        return similarity_matrix, transcripts
```

## Training Methods

### Contrastive Learning

**SimCLR Framework:**
```python
class SimCLR(nn.Module):
    def __init__(self, base_encoder, projection_dim=128):
        super().__init__()
        self.encoder = base_encoder
        self.projection_head = nn.Sequential(
            nn.Linear(base_encoder.output_dim, base_encoder.output_dim),
            nn.ReLU(),
            nn.Linear(base_encoder.output_dim, projection_dim)
        )
    
    def forward(self, x):
        features = self.encoder(x)
        projections = self.projection_head(features)
        return F.normalize(projections, dim=-1)

def nt_xent_loss(z1, z2, temperature=0.5):
    """Normalized Temperature-scaled Cross Entropy Loss"""
    batch_size = z1.shape[0]
    
    # Concatenate representations
    z = torch.cat([z1, z2], dim=0)
    
    # Compute similarity matrix
    sim_matrix = torch.mm(z, z.t()) / temperature
    
    # Create labels
    labels = torch.cat([torch.arange(batch_size) + batch_size,
                       torch.arange(batch_size)], dim=0)
    
    # Mask out self-similarity
    mask = torch.eye(2 * batch_size, dtype=torch.bool)
    sim_matrix = sim_matrix.masked_fill(mask, -float('inf'))
    
    # Compute loss
    loss = F.cross_entropy(sim_matrix, labels)
    return loss
```

### Metric Learning

**Triplet Loss:**
```python
class TripletLoss(nn.Module):
    def __init__(self, margin=1.0):
        super().__init__()
        self.margin = margin
    
    def forward(self, anchor, positive, negative):
        pos_dist = F.pairwise_distance(anchor, positive, p=2)
        neg_dist = F.pairwise_distance(anchor, negative, p=2)
        
        loss = F.relu(pos_dist - neg_dist + self.margin)
        return loss.mean()

class TripletNetwork(nn.Module):
    def __init__(self, embedding_net):
        super().__init__()
        self.embedding_net = embedding_net
    
    def forward(self, anchor, positive, negative):
        anchor_embedding = self.embedding_net(anchor)
        positive_embedding = self.embedding_net(positive)
        negative_embedding = self.embedding_net(negative)
        
        return anchor_embedding, positive_embedding, negative_embedding
    
    def get_embedding(self, x):
        return self.embedding_net(x)
```

### Self-Supervised Learning

**Masked Language Modeling:**
```python
class MLMEmbeddingTrainer:
    def __init__(self, model, tokenizer, mask_prob=0.15):
        self.model = model
        self.tokenizer = tokenizer
        self.mask_prob = mask_prob
    
    def mask_tokens(self, inputs):
        """Randomly mask tokens for MLM training"""
        labels = inputs.clone()
        
        # Create random mask
        probability_matrix = torch.full(labels.shape, self.mask_prob)
        masked_indices = torch.bernoulli(probability_matrix).bool()
        
        labels[~masked_indices] = -100  # Only compute loss on masked tokens
        
        # Replace masked tokens with [MASK] token
        mask_token_id = self.tokenizer.mask_token_id
        inputs[masked_indices] = mask_token_id
        
        return inputs, labels
    
    def train_step(self, batch):
        inputs, labels = self.mask_tokens(batch['input_ids'])
        
        outputs = self.model(input_ids=inputs, labels=labels)
        loss = outputs.loss
        
        return loss
```

## Popular Models

### Text Embedding Models

**Sentence Transformers:**
```python
# Popular pre-trained models
models = {
    'all-MiniLM-L6-v2': 'Small, fast, good quality',
    'all-mpnet-base-v2': 'Best quality, slower',
    'multi-qa-MiniLM-L6-cos-v1': 'Optimized for QA',
    'paraphrase-multilingual-MiniLM-L12-v2': 'Multilingual support',
    'all-distilroberta-v1': 'Balanced speed/quality'
}

def compare_models(texts, model_names):
    results = {}
    
    for name in model_names:
        model = SentenceTransformer(name)
        embeddings = model.encode(texts)
        
        # Measure speed and quality
        start_time = time.time()
        _ = model.encode(texts)
        speed = time.time() - start_time
        
        results[name] = {
            'embeddings': embeddings,
            'speed': speed,
            'dimension': embeddings.shape[1]
        }
    
    return results
```

### Commercial APIs

**OpenAI Embeddings:**
```python
import openai

class OpenAIEmbeddings:
    def __init__(self, api_key, model="text-embedding-ada-002"):
        openai.api_key = api_key
        self.model = model
    
    def get_embedding(self, text):
        response = openai.Embedding.create(
            input=text,
            model=self.model
        )
        return response['data'][0]['embedding']
    
    def get_embeddings(self, texts, batch_size=100):
        embeddings = []
        
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i+batch_size]
            response = openai.Embedding.create(
                input=batch,
                model=self.model
            )
            
            batch_embeddings = [item['embedding'] for item in response['data']]
            embeddings.extend(batch_embeddings)
        
        return np.array(embeddings)
```

**Cohere Embeddings:**
```python
import cohere

class CohereEmbeddings:
    def __init__(self, api_key, model="embed-english-v2.0"):
        self.client = cohere.Client(api_key)
        self.model = model
    
    def get_embeddings(self, texts):
        response = self.client.embed(
            texts=texts,
            model=self.model
        )
        return np.array(response.embeddings)
```

## Implementation

### Embedding Pipeline

```python
class EmbeddingPipeline:
    def __init__(self, model_name, cache_dir=None):
        self.model = SentenceTransformer(model_name, cache_folder=cache_dir)
        self.embeddings_cache = {}
    
    def preprocess_text(self, text):
        """Text preprocessing pipeline"""
        # Clean and normalize text
        text = text.lower().strip()
        text = re.sub(r'\s+', ' ', text)  # Normalize whitespace
        text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
        return text
    
    def embed_with_cache(self, texts):
        """Embed texts with caching"""
        new_texts = []
        embeddings = []
        
        for text in texts:
            processed_text = self.preprocess_text(text)
            
            if processed_text in self.embeddings_cache:
                embeddings.append(self.embeddings_cache[processed_text])
            else:
                new_texts.append(processed_text)
        
        # Embed new texts
        if new_texts:
            new_embeddings = self.model.encode(new_texts)
            
            # Update cache
            for text, embedding in zip(new_texts, new_embeddings):
                self.embeddings_cache[text] = embedding
            
            embeddings.extend(new_embeddings)
        
        return np.array(embeddings)
    
    def build_index(self, texts, index_type='faiss'):
        """Build similarity search index"""
        embeddings = self.embed_with_cache(texts)
        
        if index_type == 'faiss':
            import faiss
            
            # Create FAISS index
            dimension = embeddings.shape[1]
            index = faiss.IndexFlatIP(dimension)  # Inner product
            
            # Normalize embeddings for cosine similarity
            faiss.normalize_L2(embeddings)
            index.add(embeddings.astype('float32'))
            
            return index, embeddings
        
        return None, embeddings
    
    def search(self, query, index, corpus, top_k=5):
        """Search for similar texts"""
        query_embedding = self.embed_with_cache([query])
        
        # Normalize for cosine similarity
        import faiss
        faiss.normalize_L2(query_embedding)
        
        # Search
        scores, indices = index.search(query_embedding.astype('float32'), top_k)
        
        results = []
        for score, idx in zip(scores[0], indices[0]):
            results.append({
                'text': corpus[idx],
                'score': float(score),
                'index': int(idx)
            })
        
        return results
```

### Batch Processing

```python
class BatchEmbeddingProcessor:
    def __init__(self, model, batch_size=32, device='cuda'):
        self.model = model
        self.batch_size = batch_size
        self.device = device
    
    def process_large_dataset(self, texts, output_file=None):
        """Process large datasets efficiently"""
        total_batches = len(texts) // self.batch_size + 1
        all_embeddings = []
        
        for i in tqdm(range(0, len(texts), self.batch_size)):
            batch = texts[i:i + self.batch_size]
            
            # Process batch
            batch_embeddings = self.model.encode(
                batch,
                batch_size=self.batch_size,
                device=self.device,
                show_progress_bar=False
            )
            
            all_embeddings.append(batch_embeddings)
            
            # Save intermediate results
            if output_file and i % (self.batch_size * 10) == 0:
                np.save(f"{output_file}_checkpoint_{i}.npy", 
                       np.vstack(all_embeddings))
        
        # Combine all embeddings
        final_embeddings = np.vstack(all_embeddings)
        
        if output_file:
            np.save(output_file, final_embeddings)
        
        return final_embeddings
```

## Evaluation

### Intrinsic Evaluation

**Similarity Benchmarks:**
```python
def evaluate_similarity(model, benchmark_data):
    """Evaluate on similarity benchmarks like STS-B"""
    predictions = []
    ground_truth = []
    
    for item in benchmark_data:
        sentence1, sentence2, score = item
        
        # Get embeddings
        emb1 = model.encode([sentence1])[0]
        emb2 = model.encode([sentence2])[0]
        
        # Calculate cosine similarity
        similarity = cosine_similarity([emb1], [emb2])[0][0]
        
        predictions.append(similarity)
        ground_truth.append(score)
    
    # Calculate Spearman correlation
    correlation = spearmanr(predictions, ground_truth)[0]
    return correlation

def evaluate_clustering(embeddings, labels):
    """Evaluate clustering quality"""
    from sklearn.cluster import KMeans
    from sklearn.metrics import adjusted_rand_score, silhouette_score
    
    # Perform k-means clustering
    n_clusters = len(set(labels))
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    predicted_labels = kmeans.fit_predict(embeddings)
    
    # Calculate metrics
    ari = adjusted_rand_score(labels, predicted_labels)
    silhouette = silhouette_score(embeddings, predicted_labels)
    
    return {'ari': ari, 'silhouette': silhouette}
```

### Extrinsic Evaluation

**Downstream Task Performance:**
```python
def evaluate_classification(embeddings, labels, test_size=0.2):
    """Evaluate embeddings on classification task"""
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score, f1_score
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        embeddings, labels, test_size=test_size, random_state=42
    )
    
    # Train classifier
    classifier = LogisticRegression(random_state=42)
    classifier.fit(X_train, y_train)
    
    # Evaluate
    y_pred = classifier.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred, average='weighted')
    
    return {'accuracy': accuracy, 'f1': f1}

def evaluate_retrieval(query_embeddings, doc_embeddings, relevance_labels):
    """Evaluate information retrieval performance"""
    from sklearn.metrics import average_precision_score
    
    # Calculate similarities
    similarities = cosine_similarity(query_embeddings, doc_embeddings)
    
    # Calculate metrics for each query
    ap_scores = []
    for i, (sim_scores, labels) in enumerate(zip(similarities, relevance_labels)):
        ap = average_precision_score(labels, sim_scores)
        ap_scores.append(ap)
    
    mean_ap = np.mean(ap_scores)
    return {'map': mean_ap, 'ap_scores': ap_scores}
```

## Applications

### Semantic Search

```python
class SemanticSearchEngine:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.documents = []
    
    def index_documents(self, documents):
        """Index a collection of documents"""
        self.documents = documents
        
        # Generate embeddings
        embeddings = self.model.encode(documents, show_progress_bar=True)
        
        # Create FAISS index
        import faiss
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dimension)
        
        # Normalize and add to index
        faiss.normalize_L2(embeddings)
        self.index.add(embeddings.astype('float32'))
    
    def search(self, query, top_k=10):
        """Search for relevant documents"""
        if self.index is None:
            raise ValueError("Index not built. Call index_documents first.")
        
        # Encode query
        query_embedding = self.model.encode([query])
        
        # Normalize
        import faiss
        faiss.normalize_L2(query_embedding)
        
        # Search
        scores, indices = self.index.search(
            query_embedding.astype('float32'), top_k
        )
        
        results = []
        for score, idx in zip(scores[0], indices[0]):
            results.append({
                'document': self.documents[idx],
                'score': float(score),
                'rank': len(results) + 1
            })
        
        return results
```

### Recommendation System

```python
class EmbeddingRecommendationSystem:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)
        self.user_embeddings = {}
        self.item_embeddings = {}
    
    def encode_items(self, items):
        """Encode item descriptions into embeddings"""
        descriptions = [item['description'] for item in items]
        embeddings = self.model.encode(descriptions)
        
        for item, embedding in zip(items, embeddings):
            self.item_embeddings[item['id']] = embedding
    
    def create_user_profile(self, user_id, liked_items, weights=None):
        """Create user profile from liked items"""
        if weights is None:
            weights = [1.0] * len(liked_items)
        
        # Get embeddings for liked items
        item_embeds = [self.item_embeddings[item_id] for item_id in liked_items]
        
        # Weighted average
        user_embedding = np.average(item_embeds, axis=0, weights=weights)
        self.user_embeddings[user_id] = user_embedding
    
    def recommend(self, user_id, exclude_items=None, top_k=10):
        """Recommend items for a user"""
        if user_id not in self.user_embeddings:
            raise ValueError(f"User {user_id} not found")
        
        user_embedding = self.user_embeddings[user_id]
        
        # Calculate similarities
        similarities = []
        for item_id, item_embedding in self.item_embeddings.items():
            if exclude_items and item_id in exclude_items:
                continue
            
            similarity = cosine_similarity([user_embedding], [item_embedding])[0][0]
            similarities.append((item_id, similarity))
        
        # Sort and return top recommendations
        similarities.sort(key=lambda x: x[1], reverse=True)
        return similarities[:top_k]
```

### Clustering and Classification

```python
class EmbeddingClusterer:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)
    
    def cluster_texts(self, texts, n_clusters=None, method='kmeans'):
        """Cluster texts based on embeddings"""
        # Generate embeddings
        embeddings = self.model.encode(texts)
        
        if method == 'kmeans':
            from sklearn.cluster import KMeans
            
            if n_clusters is None:
                # Use elbow method to find optimal clusters
                n_clusters = self.find_optimal_clusters(embeddings)
            
            clusterer = KMeans(n_clusters=n_clusters, random_state=42)
            cluster_labels = clusterer.fit_predict(embeddings)
            
        elif method == 'hierarchical':
            from sklearn.cluster import AgglomerativeClustering
            
            if n_clusters is None:
                n_clusters = 5  # Default
            
            clusterer = AgglomerativeClustering(n_clusters=n_clusters)
            cluster_labels = clusterer.fit_predict(embeddings)
        
        # Group texts by cluster
        clusters = {}
        for text, label in zip(texts, cluster_labels):
            if label not in clusters:
                clusters[label] = []
            clusters[label].append(text)
        
        return clusters, cluster_labels
    
    def find_optimal_clusters(self, embeddings, max_k=10):
        """Find optimal number of clusters using elbow method"""
        from sklearn.cluster import KMeans
        
        inertias = []
        k_range = range(2, min(max_k + 1, len(embeddings)))
        
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=42)
            kmeans.fit(embeddings)
            inertias.append(kmeans.inertia_)
        
        # Find elbow point (simplified)
        differences = np.diff(inertias)
        elbow_point = np.argmax(differences) + 2  # +2 because range starts at 2
        
        return elbow_point
```

## Best Practices

### Model Selection

**Choosing the Right Model:**
```python
def benchmark_embedding_models(texts, tasks):
    """Benchmark different embedding models on multiple tasks"""
    models = [
        'all-MiniLM-L6-v2',
        'all-mpnet-base-v2',
        'all-distilroberta-v1',
        'paraphrase-multilingual-MiniLM-L12-v2'
    ]
    
    results = {}
    
    for model_name in models:
        model = SentenceTransformer(model_name)
        model_results = {}
        
        # Speed benchmark
        start_time = time.time()
        embeddings = model.encode(texts[:100])  # Sample for speed test
        speed = time.time() - start_time
        
        # Task performance
        all_embeddings = model.encode(texts)
        
        for task_name, task_data in tasks.items():
            if task_name == 'similarity':
                score = evaluate_similarity(model, task_data)
            elif task_name == 'classification':
                score = evaluate_classification(all_embeddings, task_data['labels'])
            elif task_name == 'clustering':
                score = evaluate_clustering(all_embeddings, task_data['labels'])
            
            model_results[task_name] = score
        
        model_results['speed'] = speed
        model_results['dimension'] = embeddings.shape[1]
        results[model_name] = model_results
    
    return results
```

### Performance Optimization

**Efficient Embedding Generation:**
```python
class OptimizedEmbeddingGenerator:
    def __init__(self, model_name, device='cuda', batch_size=32):
        self.model = SentenceTransformer(model_name, device=device)
        self.batch_size = batch_size
        self.cache = {}
    
    def encode_with_optimization(self, texts, use_cache=True):
        """Optimized encoding with caching and batching"""
        if use_cache:
            # Check cache
            cached_embeddings = []
            new_texts = []
            
            for text in texts:
                if text in self.cache:
                    cached_embeddings.append(self.cache[text])
                else:
                    new_texts.append(text)
            
            # Encode new texts
            if new_texts:
                new_embeddings = self.model.encode(
                    new_texts,
                    batch_size=self.batch_size,
                    convert_to_numpy=True,
                    normalize_embeddings=True
                )
                
                # Update cache
                for text, embedding in zip(new_texts, new_embeddings):
                    self.cache[text] = embedding
                
                # Combine cached and new embeddings
                all_embeddings = cached_embeddings + new_embeddings.tolist()
            else:
                all_embeddings = cached_embeddings
        else:
            all_embeddings = self.model.encode(
                texts,
                batch_size=self.batch_size,
                convert_to_numpy=True,
                normalize_embeddings=True
            )
        
        return np.array(all_embeddings)
```

### Quality Assurance

**Embedding Quality Checks:**
```python
def validate_embeddings(embeddings, texts):
    """Validate embedding quality"""
    checks = {}
    
    # 1. Check for NaN or infinite values
    checks['has_nan'] = np.isnan(embeddings).any()
    checks['has_inf'] = np.isinf(embeddings).any()
    
    # 2. Check dimension consistency
    checks['consistent_dimensions'] = len(set(emb.shape[0] for emb in embeddings)) == 1
    
    # 3. Check for zero embeddings
    zero_embeddings = np.all(embeddings == 0, axis=1).sum()
    checks['zero_embeddings_count'] = zero_embeddings
    
    # 4. Check distribution
    mean_norm = np.mean(np.linalg.norm(embeddings, axis=1))
    std_norm = np.std(np.linalg.norm(embeddings, axis=1))
    checks['mean_norm'] = mean_norm
    checks['std_norm'] = std_norm
    
    # 5. Check for duplicates
    unique_texts = set(texts)
    checks['duplicate_texts'] = len(texts) - len(unique_texts)
    
    return checks
```

## Resources

### Pre-trained Models

**Hugging Face Hub:**
- sentence-transformers/all-MiniLM-L6-v2
- sentence-transformers/all-mpnet-base-v2
- sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- sentence-transformers/multi-qa-MiniLM-L6-cos-v1

**Commercial APIs:**
- OpenAI text-embedding-ada-002
- Cohere embed-english-v2.0
- Google Universal Sentence Encoder
- AWS Bedrock Titan Embeddings

### Research Papers

- "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks"
- "SimCSE: Simple Contrastive Learning of Sentence Embeddings"
- "E5: Text Embeddings by Weakly-Supervised Contrastive Pre-training"
- "Improving Deep Learning using Generic Data Augmentation"

### Tools and Libraries

**Core Libraries:**
- sentence-transformers: Easy-to-use sentence embeddings
- transformers: Hugging Face transformer models
- faiss: Efficient similarity search
- annoy: Approximate nearest neighbors

**Specialized Tools:**
- txtai: Semantic search and similarity
- chromadb: Vector database for embeddings
- pinecone: Managed vector database
- weaviate: Open-source vector search engine

### Evaluation Datasets

**Similarity Tasks:**
- STS Benchmark (STS-B)
- SICK-Relatedness
- SemEval Semantic Textual Similarity

**Classification Tasks:**
- IMDB Movie Reviews
- AG News
- 20 Newsgroups

**Clustering Tasks:**
- Reuters-21578
- 20 Newsgroups
- Bibtex

---

*See also: [Vector Databases](../vector-databases/), [RAG Systems](../rag/), [Natural Language Processing](../../programming/languages/python/nlp/)*