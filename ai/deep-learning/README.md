# 🧠 Deep Learning

> Advanced neural networks with multiple layers that can learn complex patterns and representations from data.

## 📋 Table of Contents

- [Introduction](#introduction)
- [Neural Network Fundamentals](#neural-network-fundamentals)
- [Deep Learning Architectures](#deep-learning-architectures)
- [Training Techniques](#training-techniques)
- [Popular Frameworks](#popular-frameworks)
- [Applications](#applications)
- [Best Practices](#best-practices)
- [Resources](#resources)

## Introduction

Deep Learning is a subset of machine learning that uses neural networks with multiple layers (deep neural networks) to model and understand complex patterns in data. It has revolutionized fields like computer vision, natural language processing, and speech recognition.

### Key Concepts

- **Deep Neural Networks**: Networks with multiple hidden layers
- **Feature Learning**: Automatic extraction of relevant features
- **Backpropagation**: Algorithm for training neural networks
- **Gradient Descent**: Optimization technique for minimizing loss
- **Activation Functions**: Non-linear functions that introduce complexity

## Neural Network Fundamentals

### Architecture Components

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

class DeepNeuralNetwork(nn.Module):
    def __init__(self, input_size, hidden_sizes, output_size):
        super(DeepNeuralNetwork, self).__init__()
        
        # Create layers
        layers = []
        prev_size = input_size
        
        for hidden_size in hidden_sizes:
            layers.append(nn.Linear(prev_size, hidden_size))
            layers.append(nn.ReLU())
            layers.append(nn.Dropout(0.2))
            prev_size = hidden_size
        
        # Output layer
        layers.append(nn.Linear(prev_size, output_size))
        
        self.network = nn.Sequential(*layers)
    
    def forward(self, x):
        return self.network(x)

# Example usage
model = DeepNeuralNetwork(
    input_size=784,
    hidden_sizes=[512, 256, 128],
    output_size=10
)
```

## Deep Learning Architectures

### Convolutional Neural Networks (CNNs)

```python
class CNN(nn.Module):
    def __init__(self, num_classes=10):
        super(CNN, self).__init__()
        
        self.conv_layers = nn.Sequential(
            # First convolutional block
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            
            # Second convolutional block
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            
            # Third convolutional block
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((1, 1))
        )
        
        self.classifier = nn.Sequential(
            nn.Dropout(0.5),
            nn.Linear(128, num_classes)
        )
    
    def forward(self, x):
        x = self.conv_layers(x)
        x = x.view(x.size(0), -1)
        x = self.classifier(x)
        return x
```

### Recurrent Neural Networks (RNNs)

```python
class LSTM(nn.Module):
    def __init__(self, vocab_size, embed_size, hidden_size, num_layers, num_classes):
        super(LSTM, self).__init__()
        
        self.embedding = nn.Embedding(vocab_size, embed_size)
        self.lstm = nn.LSTM(embed_size, hidden_size, num_layers, 
                           batch_first=True, dropout=0.3)
        self.classifier = nn.Linear(hidden_size, num_classes)
        
    def forward(self, x):
        embedded = self.embedding(x)
        lstm_out, (hidden, cell) = self.lstm(embedded)
        
        # Use the last hidden state
        output = self.classifier(hidden[-1])
        return output
```

### Transformer Architecture

```python
class TransformerModel(nn.Module):
    def __init__(self, vocab_size, d_model, nhead, num_layers, num_classes):
        super(TransformerModel, self).__init__()
        
        self.embedding = nn.Embedding(vocab_size, d_model)
        self.pos_encoding = PositionalEncoding(d_model)
        
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=d_model,
            nhead=nhead,
            dim_feedforward=2048,
            dropout=0.1
        )
        
        self.transformer = nn.TransformerEncoder(
            encoder_layer, 
            num_layers=num_layers
        )
        
        self.classifier = nn.Linear(d_model, num_classes)
        
    def forward(self, x):
        x = self.embedding(x) * math.sqrt(self.d_model)
        x = self.pos_encoding(x)
        x = self.transformer(x)
        x = x.mean(dim=1)  # Global average pooling
        x = self.classifier(x)
        return x
```

## Training Techniques

### Advanced Optimization

```python
import torch.optim as optim
from torch.optim.lr_scheduler import CosineAnnealingLR

# Advanced optimizers
optimizer = optim.AdamW(model.parameters(), lr=0.001, weight_decay=0.01)

# Learning rate scheduling
scheduler = CosineAnnealingLR(optimizer, T_max=100, eta_min=1e-6)

# Training loop with mixed precision
scaler = torch.cuda.amp.GradScaler()

for epoch in range(num_epochs):
    for batch in dataloader:
        optimizer.zero_grad()
        
        with torch.cuda.amp.autocast():
            outputs = model(batch['input'])
            loss = criterion(outputs, batch['target'])
        
        scaler.scale(loss).backward()
        scaler.step(optimizer)
        scaler.update()
    
    scheduler.step()
```

### Regularization Techniques

```python
class RegularizedModel(nn.Module):
    def __init__(self):
        super().__init__()
        
        # Dropout for regularization
        self.dropout = nn.Dropout(0.5)
        
        # Batch normalization
        self.batch_norm = nn.BatchNorm1d(256)
        
        # Layer normalization
        self.layer_norm = nn.LayerNorm(256)
        
    def forward(self, x):
        x = self.dropout(x)
        x = self.batch_norm(x)
        x = self.layer_norm(x)
        return x

# L1 and L2 regularization
def compute_regularization_loss(model, l1_lambda=0.01, l2_lambda=0.01):
    l1_loss = 0
    l2_loss = 0
    
    for param in model.parameters():
        l1_loss += torch.norm(param, 1)
        l2_loss += torch.norm(param, 2)
    
    return l1_lambda * l1_loss + l2_lambda * l2_loss
```

## Popular Frameworks

### PyTorch

```python
# PyTorch example
import torch
import torch.nn as nn
import torchvision.transforms as transforms

# Model definition
model = nn.Sequential(
    nn.Linear(784, 512),
    nn.ReLU(),
    nn.Dropout(0.2),
    nn.Linear(512, 256),
    nn.ReLU(),
    nn.Dropout(0.2),
    nn.Linear(256, 10)
)

# Loss and optimizer
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
```

### TensorFlow/Keras

```python
# TensorFlow/Keras example
import tensorflow as tf
from tensorflow.keras import layers, models

model = models.Sequential([
    layers.Dense(512, activation='relu', input_shape=(784,)),
    layers.Dropout(0.2),
    layers.Dense(256, activation='relu'),
    layers.Dropout(0.2),
    layers.Dense(10, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)
```

## Applications

### Computer Vision

- **Image Classification**: Recognizing objects in images
- **Object Detection**: Locating and classifying objects
- **Semantic Segmentation**: Pixel-level classification
- **Face Recognition**: Identifying individuals
- **Medical Imaging**: Disease diagnosis from scans

### Natural Language Processing

- **Language Translation**: Converting between languages
- **Sentiment Analysis**: Understanding emotional tone
- **Text Generation**: Creating human-like text
- **Question Answering**: Responding to queries
- **Named Entity Recognition**: Identifying entities in text

### Speech and Audio

- **Speech Recognition**: Converting speech to text
- **Text-to-Speech**: Generating natural speech
- **Music Generation**: Creating musical compositions
- **Audio Classification**: Categorizing sound types

## Best Practices

### Model Design

```python
class BestPracticeModel(nn.Module):
    def __init__(self):
        super().__init__()
        
        # Use appropriate initialization
        self.linear = nn.Linear(512, 256)
        nn.init.kaiming_normal_(self.linear.weight)
        nn.init.zeros_(self.linear.bias)
        
        # Residual connections
        self.residual_block = ResidualBlock(256)
        
        # Gradient clipping in training loop
        torch.nn.utils.clip_grad_norm_(self.parameters(), max_norm=1.0)

class ResidualBlock(nn.Module):
    def __init__(self, dim):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(dim, dim),
            nn.ReLU(),
            nn.Linear(dim, dim)
        )
        
    def forward(self, x):
        return x + self.layers(x)  # Skip connection
```

### Training Strategies

- **Data Augmentation**: Increase dataset diversity
- **Transfer Learning**: Use pre-trained models
- **Early Stopping**: Prevent overfitting
- **Cross-Validation**: Robust model evaluation
- **Ensemble Methods**: Combine multiple models

## Resources

### Books
- "Deep Learning" by Ian Goodfellow, Yoshua Bengio, and Aaron Courville
- "Hands-On Machine Learning" by Aurélien Géron
- "Deep Learning with Python" by François Chollet

### Online Courses
- Deep Learning Specialization (Coursera)
- Fast.ai Practical Deep Learning
- MIT 6.034 Introduction to Deep Learning

### Research Papers
- "Attention Is All You Need" (Transformer)
- "ResNet: Deep Residual Learning for Image Recognition"
- "BERT: Pre-training of Deep Bidirectional Transformers"

### Tools and Libraries
- **PyTorch**: Dynamic neural network framework
- **TensorFlow**: End-to-end machine learning platform
- **Hugging Face**: Pre-trained models and datasets
- **Weights & Biases**: Experiment tracking

---

*See also: [Machine Learning](../../programming/languages/python/machine-learning/), [Large Language Models](../llm/), [Model Optimization](../optimization/)*