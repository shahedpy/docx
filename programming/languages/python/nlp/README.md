# 🔤 Natural Language Processing (NLP)

> Python libraries, tools, and techniques for processing and understanding human language.

## 📋 Table of Contents

- [Introduction](#introduction)
- [Core NLP Libraries](#core-nlp-libraries)
- [Text Preprocessing](#text-preprocessing)
- [Language Models](#language-models)
- [Named Entity Recognition](#named-entity-recognition)
- [Sentiment Analysis](#sentiment-analysis)
- [Text Classification](#text-classification)
- [Information Extraction](#information-extraction)
- [Machine Translation](#machine-translation)
- [Text Generation](#text-generation)
- [Advanced Techniques](#advanced-techniques)
- [Resources](#resources)

## Introduction

Natural Language Processing (NLP) enables computers to understand, interpret, and generate human language. Python provides extensive libraries and frameworks for building sophisticated NLP applications.

### Common NLP Tasks

- **Text Classification**: Categorizing text into predefined classes
- **Named Entity Recognition**: Identifying entities in text
- **Sentiment Analysis**: Determining emotional tone
- **Machine Translation**: Converting between languages
- **Text Summarization**: Creating concise summaries
- **Question Answering**: Responding to natural language queries

## Core NLP Libraries

### NLTK (Natural Language Toolkit)

```python
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.chunk import ne_chunk
from nltk.tag import pos_tag

# Download required data
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
nltk.download('maxent_ne_chunker')
nltk.download('words')

class NLTKProcessor:
    def __init__(self):
        self.stemmer = PorterStemmer()
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
    
    def process_text(self, text):
        # Tokenization
        sentences = sent_tokenize(text)
        words = word_tokenize(text)
        
        # Remove stopwords
        filtered_words = [w for w in words if w.lower() not in self.stop_words]
        
        # Stemming and lemmatization
        stemmed = [self.stemmer.stem(w) for w in filtered_words]
        lemmatized = [self.lemmatizer.lemmatize(w) for w in filtered_words]
        
        # POS tagging
        pos_tags = pos_tag(words)
        
        # Named entity recognition
        entities = ne_chunk(pos_tags)
        
        return {
            'sentences': sentences,
            'words': words,
            'filtered_words': filtered_words,
            'stemmed': stemmed,
            'lemmatized': lemmatized,
            'pos_tags': pos_tags,
            'entities': entities
        }

# Example usage
processor = NLTKProcessor()
text = "Apple Inc. is planning to open a new store in New York City."
result = processor.process_text(text)
print(result['pos_tags'])
```

### spaCy

```python
import spacy
from spacy import displacy
import en_core_web_sm

# Load pre-trained model
nlp = spacy.load("en_core_web_sm")

class SpacyProcessor:
    def __init__(self, model="en_core_web_sm"):
        self.nlp = spacy.load(model)
    
    def process_document(self, text):
        doc = self.nlp(text)
        
        # Extract information
        tokens = [(token.text, token.lemma_, token.pos_, token.dep_) 
                 for token in doc]
        
        entities = [(ent.text, ent.label_, ent.start_char, ent.end_char) 
                   for ent in doc.ents]
        
        sentences = [sent.text for sent in doc.sents]
        
        # Noun phrases
        noun_phrases = [chunk.text for chunk in doc.noun_chunks]
        
        return {
            'tokens': tokens,
            'entities': entities,
            'sentences': sentences,
            'noun_phrases': noun_phrases,
            'doc': doc
        }
    
    def extract_relationships(self, text):
        doc = self.nlp(text)
        
        relationships = []
        for token in doc:
            if token.dep_ in ['nsubj', 'dobj']:
                subject = token.text
                verb = token.head.text
                relationships.append((subject, verb))
        
        return relationships
    
    def similarity_analysis(self, text1, text2):
        doc1 = self.nlp(text1)
        doc2 = self.nlp(text2)
        
        return doc1.similarity(doc2)

# Example usage
processor = SpacyProcessor()
text = "Apple Inc. is planning to open a new store in New York City."
result = processor.process_document(text)

# Visualize entities
displacy.render(result['doc'], style="ent", jupyter=True)
```

### Transformers (Hugging Face)

```python
from transformers import (
    AutoTokenizer, AutoModel, AutoModelForSequenceClassification,
    pipeline, AutoModelForQuestionAnswering
)
import torch

class TransformerProcessor:
    def __init__(self):
        # Initialize various models
        self.sentiment_analyzer = pipeline(
            "sentiment-analysis",
            model="cardiffnlp/twitter-roberta-base-sentiment-latest"
        )
        
        self.qa_pipeline = pipeline(
            "question-answering",
            model="distilbert-base-cased-distilled-squad"
        )
        
        self.summarizer = pipeline(
            "summarization",
            model="facebook/bart-large-cnn"
        )
        
        self.classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli"
        )
    
    def analyze_sentiment(self, text):
        """Analyze sentiment of text"""
        result = self.sentiment_analyzer(text)
        return result[0]
    
    def answer_question(self, context, question):
        """Answer questions based on context"""
        result = self.qa_pipeline(question=question, context=context)
        return result
    
    def summarize_text(self, text, max_length=130, min_length=30):
        """Generate text summary"""
        summary = self.summarizer(
            text, 
            max_length=max_length, 
            min_length=min_length, 
            do_sample=False
        )
        return summary[0]['summary_text']
    
    def classify_text(self, text, candidate_labels):
        """Zero-shot text classification"""
        result = self.classifier(text, candidate_labels)
        return result

# Example usage
processor = TransformerProcessor()

# Sentiment analysis
sentiment = processor.analyze_sentiment("I love this product!")
print(f"Sentiment: {sentiment}")

# Question answering
context = "Python is a programming language. It was created by Guido van Rossum."
question = "Who created Python?"
answer = processor.answer_question(context, question)
print(f"Answer: {answer}")

# Text classification
text = "This movie was absolutely fantastic!"
labels = ["positive", "negative", "neutral"]
classification = processor.classify_text(text, labels)
print(f"Classification: {classification}")
```

## Text Preprocessing

### Advanced Text Cleaning

```python
import re
import string
from textblob import TextBlob
import contractions

class TextPreprocessor:
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
    
    def clean_text(self, text):
        """Comprehensive text cleaning"""
        
        # Expand contractions
        text = contractions.fix(text)
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www.\S+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove mentions and hashtags
        text = re.sub(r'@\w+|#\w+', '', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))
        
        return text
    
    def normalize_text(self, text):
        """Advanced text normalization"""
        
        # Spell correction
        blob = TextBlob(text)
        corrected = str(blob.correct())
        
        # Lemmatization with POS tags
        doc = nlp(corrected)
        lemmatized = [token.lemma_ for token in doc 
                     if not token.is_stop and not token.is_punct]
        
        return ' '.join(lemmatized)
    
    def extract_features(self, text):
        """Extract various text features"""
        
        return {
            'word_count': len(text.split()),
            'char_count': len(text),
            'sentence_count': len(sent_tokenize(text)),
            'avg_word_length': sum(len(word) for word in text.split()) / len(text.split()),
            'punctuation_count': sum(1 for char in text if char in string.punctuation),
            'uppercase_count': sum(1 for char in text if char.isupper()),
            'digit_count': sum(1 for char in text if char.isdigit())
        }

# Example usage
preprocessor = TextPreprocessor()
text = "I can't believe how AMAZING this product is!!! 🎉"
cleaned = preprocessor.clean_text(text)
normalized = preprocessor.normalize_text(cleaned)
features = preprocessor.extract_features(text)
```

## Language Models

### Working with BERT

```python
from transformers import BertTokenizer, BertModel
import torch
import numpy as np

class BERTEmbeddings:
    def __init__(self, model_name='bert-base-uncased'):
        self.tokenizer = BertTokenizer.from_pretrained(model_name)
        self.model = BertModel.from_pretrained(model_name)
        self.model.eval()
    
    def get_embeddings(self, text, layer=-1):
        """Get BERT embeddings for text"""
        
        # Tokenize and encode
        encoded = self.tokenizer.encode_plus(
            text,
            add_special_tokens=True,
            max_length=512,
            padding='max_length',
            truncation=True,
            return_tensors='pt'
        )
        
        # Get hidden states
        with torch.no_grad():
            outputs = self.model(**encoded)
            hidden_states = outputs.hidden_states
        
        # Extract embeddings from specified layer
        embeddings = hidden_states[layer].squeeze(0)
        
        return embeddings.numpy()
    
    def get_sentence_embedding(self, text):
        """Get sentence-level embedding by averaging token embeddings"""
        
        embeddings = self.get_embeddings(text)
        
        # Average pooling (excluding [CLS] and [SEP] tokens)
        sentence_embedding = np.mean(embeddings[1:-1], axis=0)
        
        return sentence_embedding
    
    def similarity(self, text1, text2):
        """Calculate cosine similarity between two texts"""
        
        emb1 = self.get_sentence_embedding(text1)
        emb2 = self.get_sentence_embedding(text2)
        
        # Cosine similarity
        similarity = np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
        
        return similarity

# Example usage
bert = BERTEmbeddings()
embedding = bert.get_sentence_embedding("This is a sample sentence.")
similarity = bert.similarity("Hello world", "Hi there")
```

### Custom Language Model Training

```python
from transformers import (
    GPT2LMHeadModel, GPT2Tokenizer, GPT2Config,
    TextDataset, DataCollatorForLanguageModeling,
    Trainer, TrainingArguments
)

class CustomLanguageModel:
    def __init__(self, model_name='gpt2'):
        self.tokenizer = GPT2Tokenizer.from_pretrained(model_name)
        self.model = GPT2LMHeadModel.from_pretrained(model_name)
        
        # Add padding token
        self.tokenizer.pad_token = self.tokenizer.eos_token
    
    def prepare_dataset(self, text_file, block_size=128):
        """Prepare dataset for training"""
        
        dataset = TextDataset(
            tokenizer=self.tokenizer,
            file_path=text_file,
            block_size=block_size
        )
        
        data_collator = DataCollatorForLanguageModeling(
            tokenizer=self.tokenizer,
            mlm=False
        )
        
        return dataset, data_collator
    
    def fine_tune(self, train_dataset, data_collator, output_dir):
        """Fine-tune the language model"""
        
        training_args = TrainingArguments(
            output_dir=output_dir,
            overwrite_output_dir=True,
            num_train_epochs=3,
            per_device_train_batch_size=4,
            save_steps=1000,
            save_total_limit=2,
            prediction_loss_only=True,
            logging_steps=100
        )
        
        trainer = Trainer(
            model=self.model,
            args=training_args,
            data_collator=data_collator,
            train_dataset=train_dataset
        )
        
        trainer.train()
        trainer.save_model()
    
    def generate_text(self, prompt, max_length=100, temperature=0.8):
        """Generate text using the trained model"""
        
        inputs = self.tokenizer.encode(prompt, return_tensors='pt')
        
        with torch.no_grad():
            outputs = self.model.generate(
                inputs,
                max_length=max_length,
                temperature=temperature,
                do_sample=True,
                top_p=0.9,
                pad_token_id=self.tokenizer.eos_token_id
            )
        
        generated_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        return generated_text
```

## Named Entity Recognition

### Custom NER Model

```python
import spacy
from spacy.training import Example
import random

class CustomNERTrainer:
    def __init__(self, model_name="en_core_web_sm"):
        # Load base model or create blank
        try:
            self.nlp = spacy.load(model_name)
        except OSError:
            self.nlp = spacy.blank("en")
        
        # Add NER component if not present
        if "ner" not in self.nlp.pipe_names:
            ner = self.nlp.add_pipe("ner")
        else:
            ner = self.nlp.get_pipe("ner")
    
    def prepare_training_data(self, annotated_data):
        """Prepare training data in spaCy format"""
        
        training_data = []
        for text, annotations in annotated_data:
            doc = self.nlp.make_doc(text)
            entities = annotations.get("entities", [])
            
            example = Example.from_dict(doc, {"entities": entities})
            training_data.append(example)
        
        return training_data
    
    def train_ner(self, training_data, n_iter=30):
        """Train custom NER model"""
        
        ner = self.nlp.get_pipe("ner")
        
        # Add entity labels
        for _, annotations in training_data:
            for ent in annotations.get("entities", []):
                ner.add_label(ent[2])
        
        # Disable other pipes during training
        other_pipes = [pipe for pipe in self.nlp.pipe_names if pipe != "ner"]
        
        with self.nlp.disable_pipes(*other_pipes):
            optimizer = self.nlp.begin_training()
            
            for iteration in range(n_iter):
                random.shuffle(training_data)
                losses = {}
                
                for example in training_data:
                    self.nlp.update([example], drop=0.5, losses=losses)
                
                print(f"Iteration {iteration}, Losses: {losses}")
    
    def evaluate_model(self, test_data):
        """Evaluate NER model performance"""
        
        scores = self.nlp.evaluate(test_data)
        return scores
    
    def extract_entities(self, text):
        """Extract entities from text"""
        
        doc = self.nlp(text)
        entities = [(ent.text, ent.label_, ent.start_char, ent.end_char) 
                   for ent in doc.ents]
        
        return entities

# Example training data
TRAIN_DATA = [
    ("Apple Inc. is based in Cupertino.", 
     {"entities": [(0, 10, "ORG"), (22, 31, "GPE")]}),
    ("Elon Musk founded SpaceX in 2002.", 
     {"entities": [(0, 9, "PERSON"), (18, 24, "ORG")]}),
]

# Train custom NER
trainer = CustomNERTrainer()
training_data = trainer.prepare_training_data(TRAIN_DATA)
trainer.train_ner(training_data)
```

## Sentiment Analysis

### Multi-Modal Sentiment Analysis

```python
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import pandas as pd

class SentimentAnalyzer:
    def __init__(self):
        self.vader = SentimentIntensityAnalyzer()
        self.sentiment_pipeline = pipeline(
            "sentiment-analysis",
            model="cardiffnlp/twitter-roberta-base-sentiment-latest"
        )
    
    def textblob_sentiment(self, text):
        """TextBlob sentiment analysis"""
        blob = TextBlob(text)
        
        return {
            'polarity': blob.sentiment.polarity,
            'subjectivity': blob.sentiment.subjectivity
        }
    
    def vader_sentiment(self, text):
        """VADER sentiment analysis"""
        scores = self.vader.polarity_scores(text)
        
        return {
            'compound': scores['compound'],
            'positive': scores['pos'],
            'negative': scores['neg'],
            'neutral': scores['neu']
        }
    
    def transformer_sentiment(self, text):
        """Transformer-based sentiment analysis"""
        result = self.sentiment_pipeline(text)
        
        return {
            'label': result[0]['label'],
            'confidence': result[0]['score']
        }
    
    def ensemble_sentiment(self, text):
        """Combine multiple sentiment analysis methods"""
        
        textblob_result = self.textblob_sentiment(text)
        vader_result = self.vader_sentiment(text)
        transformer_result = self.transformer_sentiment(text)
        
        # Weighted ensemble
        polarity_score = (
            textblob_result['polarity'] * 0.3 +
            vader_result['compound'] * 0.3 +
            (1 if transformer_result['label'] == 'POSITIVE' else 
             -1 if transformer_result['label'] == 'NEGATIVE' else 0) * 
            transformer_result['confidence'] * 0.4
        )
        
        return {
            'ensemble_polarity': polarity_score,
            'textblob': textblob_result,
            'vader': vader_result,
            'transformer': transformer_result
        }
    
    def aspect_based_sentiment(self, text, aspects):
        """Analyze sentiment for specific aspects"""
        
        doc = nlp(text)
        aspect_sentiments = {}
        
        for aspect in aspects:
            # Find sentences mentioning the aspect
            relevant_sentences = []
            for sent in doc.sents:
                if aspect.lower() in sent.text.lower():
                    relevant_sentences.append(sent.text)
            
            # Analyze sentiment of relevant sentences
            if relevant_sentences:
                combined_text = ' '.join(relevant_sentences)
                sentiment = self.ensemble_sentiment(combined_text)
                aspect_sentiments[aspect] = sentiment
        
        return aspect_sentiments

# Example usage
analyzer = SentimentAnalyzer()
text = "The camera quality is excellent, but the battery life is disappointing."
aspects = ["camera", "battery"]

sentiment = analyzer.ensemble_sentiment(text)
aspect_sentiment = analyzer.aspect_based_sentiment(text, aspects)
```

## Text Classification

### Advanced Text Classification

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import pandas as pd

class TextClassifier:
    def __init__(self):
        self.vectorizers = {
            'tfidf': TfidfVectorizer(max_features=10000, stop_words='english'),
            'count': CountVectorizer(max_features=10000, stop_words='english')
        }
        
        self.models = {
            'logistic': LogisticRegression(random_state=42),
            'random_forest': RandomForestClassifier(n_estimators=100, random_state=42),
            'svm': SVC(kernel='linear', random_state=42)
        }
        
        self.transformer_classifier = pipeline(
            "text-classification",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )
    
    def prepare_data(self, texts, labels):
        """Prepare text data for classification"""
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            texts, labels, test_size=0.2, random_state=42, stratify=labels
        )
        
        return X_train, X_test, y_train, y_test
    
    def train_traditional_models(self, X_train, y_train, vectorizer_type='tfidf'):
        """Train traditional ML models"""
        
        # Vectorize text
        vectorizer = self.vectorizers[vectorizer_type]
        X_train_vec = vectorizer.fit_transform(X_train)
        
        # Train models
        trained_models = {}
        for name, model in self.models.items():
            model.fit(X_train_vec, y_train)
            trained_models[name] = model
        
        return trained_models, vectorizer
    
    def evaluate_models(self, models, vectorizer, X_test, y_test):
        """Evaluate trained models"""
        
        X_test_vec = vectorizer.transform(X_test)
        results = {}
        
        for name, model in models.items():
            predictions = model.predict(X_test_vec)
            report = classification_report(y_test, predictions, output_dict=True)
            results[name] = {
                'accuracy': report['accuracy'],
                'report': report,
                'predictions': predictions
            }
        
        return results
    
    def fine_tune_transformer(self, train_texts, train_labels, model_name="distilbert-base-uncased"):
        """Fine-tune transformer for text classification"""
        
        # Prepare dataset
        train_encodings = tokenizer(train_texts, truncation=True, padding=True)
        
        class TextDataset(torch.utils.data.Dataset):
            def __init__(self, encodings, labels):
                self.encodings = encodings
                self.labels = labels
            
            def __getitem__(self, idx):
                item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
                item['labels'] = torch.tensor(self.labels[idx])
                return item
            
            def __len__(self):
                return len(self.labels)
        
        # Create dataset
        train_dataset = TextDataset(train_encodings, train_labels)
        
        # Training arguments
        training_args = TrainingArguments(
            output_dir='./results',
            num_train_epochs=3,
            per_device_train_batch_size=16,
            per_device_eval_batch_size=64,
            warmup_steps=500,
            weight_decay=0.01,
            logging_dir='./logs',
        )
        
        # Initialize model
        model = AutoModelForSequenceClassification.from_pretrained(
            model_name, 
            num_labels=len(set(train_labels))
        )
        
        # Trainer
        trainer = Trainer(
            model=model,
            args=training_args,
            train_dataset=train_dataset
        )
        
        # Train
        trainer.train()
        
        return trainer.model
    
    def predict_with_confidence(self, text, model, vectorizer):
        """Make predictions with confidence scores"""
        
        text_vec = vectorizer.transform([text])
        
        # Get probability scores
        probabilities = model.predict_proba(text_vec)[0]
        predicted_class = model.predict(text_vec)[0]
        confidence = max(probabilities)
        
        return {
            'predicted_class': predicted_class,
            'confidence': confidence,
            'probabilities': probabilities
        }

# Example usage
classifier = TextClassifier()

# Sample data
texts = ["I love this product!", "This is terrible", "It's okay, nothing special"]
labels = ["positive", "negative", "neutral"]

X_train, X_test, y_train, y_test = classifier.prepare_data(texts, labels)
models, vectorizer = classifier.train_traditional_models(X_train, y_train)
results = classifier.evaluate_models(models, vectorizer, X_test, y_test)
```

## Information Extraction

### Relationship Extraction

```python
import spacy
from spacy.matcher import Matcher
import networkx as nx

class RelationshipExtractor:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")
        self.matcher = Matcher(self.nlp.vocab)
        
        # Define patterns for relationship extraction
        self.setup_patterns()
    
    def setup_patterns(self):
        """Setup patterns for common relationships"""
        
        # CEO of pattern
        ceo_pattern = [
            {"LOWER": {"IN": ["ceo", "chief", "executive"]}},
            {"LOWER": "of", "OP": "?"},
            {"ENT_TYPE": "ORG"}
        ]
        
        # Born in pattern
        born_pattern = [
            {"LOWER": "born"},
            {"LOWER": "in"},
            {"ENT_TYPE": "GPE"}
        ]
        
        # Works at pattern
        works_pattern = [
            {"LOWER": {"IN": ["works", "employed"]}},
            {"LOWER": {"IN": ["at", "by"]}},
            {"ENT_TYPE": "ORG"}
        ]
        
        self.matcher.add("CEO_OF", [ceo_pattern])
        self.matcher.add("BORN_IN", [born_pattern])
        self.matcher.add("WORKS_AT", [works_pattern])
    
    def extract_relationships(self, text):
        """Extract relationships from text"""
        
        doc = self.nlp(text)
        relationships = []
        
        # Use pattern matching
        matches = self.matcher(doc)
        for match_id, start, end in matches:
            span = doc[start:end]
            label = self.nlp.vocab.strings[match_id]
            relationships.append({
                'relation': label,
                'text': span.text,
                'start': start,
                'end': end
            })
        
        # Extract subject-verb-object relationships
        svo_relationships = self.extract_svo_relationships(doc)
        relationships.extend(svo_relationships)
        
        return relationships
    
    def extract_svo_relationships(self, doc):
        """Extract Subject-Verb-Object relationships"""
        
        relationships = []
        
        for token in doc:
            if token.dep_ == "ROOT" and token.pos_ == "VERB":
                # Find subject
                subject = None
                obj = None
                
                for child in token.children:
                    if child.dep_ == "nsubj":
                        subject = child
                    elif child.dep_ in ["dobj", "attr"]:
                        obj = child
                
                if subject and obj:
                    relationships.append({
                        'relation': 'SVO',
                        'subject': subject.text,
                        'verb': token.text,
                        'object': obj.text
                    })
        
        return relationships
    
    def build_knowledge_graph(self, relationships):
        """Build knowledge graph from relationships"""
        
        G = nx.Graph()
        
        for rel in relationships:
            if rel['relation'] == 'SVO':
                G.add_edge(
                    rel['subject'], 
                    rel['object'], 
                    relation=rel['verb']
                )
        
        return G
    
    def visualize_relationships(self, graph):
        """Visualize relationship graph"""
        
        import matplotlib.pyplot as plt
        
        pos = nx.spring_layout(graph)
        plt.figure(figsize=(12, 8))
        
        # Draw nodes
        nx.draw_networkx_nodes(graph, pos, node_size=1000, node_color='lightblue')
        
        # Draw edges
        nx.draw_networkx_edges(graph, pos)
        
        # Draw labels
        nx.draw_networkx_labels(graph, pos)
        
        # Draw edge labels
        edge_labels = nx.get_edge_attributes(graph, 'relation')
        nx.draw_networkx_edge_labels(graph, pos, edge_labels)
        
        plt.title("Knowledge Graph")
        plt.axis('off')
        plt.show()

# Example usage
extractor = RelationshipExtractor()
text = "Elon Musk is the CEO of Tesla. He was born in South Africa."
relationships = extractor.extract_relationships(text)
graph = extractor.build_knowledge_graph(relationships)
```

## Resources

### Essential Libraries

```python
# Installation commands
"""
pip install nltk spacy textblob
pip install transformers torch
pip install scikit-learn pandas numpy
pip install vaderSentiment contractions
python -m spacy download en_core_web_sm
"""
```

### Books and Courses
- "Natural Language Processing with Python" by Steven Bird
- "Speech and Language Processing" by Daniel Jurafsky
- "Natural Language Processing in Action" by Cole Howard
- CS224N: Natural Language Processing with Deep Learning (Stanford)

### Datasets
- **IMDB Movie Reviews**: Sentiment analysis
- **CoNLL-2003**: Named entity recognition
- **SQuAD**: Question answering
- **Common Crawl**: Large-scale text corpus
- **Wikipedia Dumps**: Encyclopedic text

### Advanced Topics
- **Attention Mechanisms**: Understanding transformer attention
- **BERT Variants**: RoBERTa, ALBERT, DeBERTa
- **GPT Models**: Text generation and completion
- **Multilingual NLP**: Cross-lingual models
- **Domain Adaptation**: Adapting models to specific domains

---

*See also: [Machine Learning](../machine-learning/), [Deep Learning](../../../../ai/deep-learning/), [Text Mining](../text-mining/)*