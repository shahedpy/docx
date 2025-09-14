# ⚡ AI Model Optimization

> Techniques and methods to improve AI model performance, efficiency, and deployment readiness.

## 📋 Table of Contents

- [Introduction](#introduction)
- [Model Compression](#model-compression)
- [Quantization](#quantization)
- [Pruning](#pruning)
- [Knowledge Distillation](#knowledge-distillation)
- [Hardware Optimization](#hardware-optimization)
- [Inference Optimization](#inference-optimization)
- [Memory Optimization](#memory-optimization)
- [Tools and Frameworks](#tools-and-frameworks)
- [Best Practices](#best-practices)

## Introduction

AI model optimization involves reducing model size, improving inference speed, and maintaining accuracy while making models suitable for deployment in resource-constrained environments.

### Optimization Goals

- **Model Size Reduction**: Decrease memory footprint
- **Inference Speed**: Faster prediction times
- **Energy Efficiency**: Lower power consumption
- **Accuracy Preservation**: Maintain model performance
- **Hardware Compatibility**: Enable deployment on various devices

## Model Compression

### Quantization

Convert model weights and activations to lower precision formats:

```python
import torch
import torch.quantization as quantization

# Post-training quantization
def quantize_model(model, calibration_data):
    model.eval()
    
    # Prepare model for quantization
    quantized_model = quantization.quantize_dynamic(
        model,
        {torch.nn.Linear},  # Specify layers to quantize
        dtype=torch.qint8
    )
    
    return quantized_model

# Quantization-aware training
class QuantizedModel(torch.nn.Module):
    def __init__(self, original_model):
        super().__init__()
        self.quant = torch.quantization.QuantStub()
        self.model = original_model
        self.dequant = torch.quantization.DeQuantStub()
    
    def forward(self, x):
        x = self.quant(x)
        x = self.model(x)
        x = self.dequant(x)
        return x

# Apply quantization
model.qconfig = torch.quantization.get_default_qconfig('fbgemm')
torch.quantization.prepare_qat(model, inplace=True)
```

### Pruning

Remove unnecessary model parameters:

```python
import torch.nn.utils.prune as prune

def apply_structured_pruning(model, pruning_ratio=0.3):
    """Apply structured pruning to remove entire neurons/channels"""
    
    for name, module in model.named_modules():
        if isinstance(module, torch.nn.Linear):
            # Magnitude-based pruning
            prune.l1_unstructured(module, name='weight', amount=pruning_ratio)
        
        elif isinstance(module, torch.nn.Conv2d):
            # Channel pruning
            prune.ln_structured(
                module, 
                name='weight', 
                amount=pruning_ratio, 
                n=2, 
                dim=0
            )
    
    return model

def apply_unstructured_pruning(model, sparsity=0.5):
    """Apply unstructured pruning to individual weights"""
    
    parameters_to_prune = []
    for name, module in model.named_modules():
        if isinstance(module, (torch.nn.Linear, torch.nn.Conv2d)):
            parameters_to_prune.append((module, 'weight'))
    
    prune.global_unstructured(
        parameters_to_prune,
        pruning_method=prune.L1Unstructured,
        amount=sparsity
    )
    
    return model
```

## Knowledge Distillation

Transfer knowledge from large teacher models to smaller student models:

```python
import torch.nn.functional as F

class DistillationLoss(torch.nn.Module):
    def __init__(self, alpha=0.7, temperature=4.0):
        super().__init__()
        self.alpha = alpha
        self.temperature = temperature
        self.ce_loss = torch.nn.CrossEntropyLoss()
    
    def forward(self, student_logits, teacher_logits, targets):
        # Soft targets from teacher
        soft_teacher = F.softmax(teacher_logits / self.temperature, dim=1)
        soft_student = F.log_softmax(student_logits / self.temperature, dim=1)
        
        # Distillation loss
        distillation_loss = F.kl_div(
            soft_student, 
            soft_teacher, 
            reduction='batchmean'
        ) * (self.temperature ** 2)
        
        # Student loss on true labels
        student_loss = self.ce_loss(student_logits, targets)
        
        # Combined loss
        total_loss = (
            self.alpha * distillation_loss + 
            (1 - self.alpha) * student_loss
        )
        
        return total_loss

def train_with_distillation(student_model, teacher_model, dataloader):
    teacher_model.eval()
    student_model.train()
    
    distillation_criterion = DistillationLoss()
    optimizer = torch.optim.Adam(student_model.parameters())
    
    for batch in dataloader:
        inputs, targets = batch
        
        # Teacher predictions (no gradients)
        with torch.no_grad():
            teacher_outputs = teacher_model(inputs)
        
        # Student predictions
        student_outputs = student_model(inputs)
        
        # Compute distillation loss
        loss = distillation_criterion(
            student_outputs, 
            teacher_outputs, 
            targets
        )
        
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
```

## Hardware Optimization

### GPU Optimization

```python
# Mixed precision training
from torch.cuda.amp import autocast, GradScaler

scaler = GradScaler()

for batch in dataloader:
    optimizer.zero_grad()
    
    with autocast():
        outputs = model(inputs)
        loss = criterion(outputs, targets)
    
    scaler.scale(loss).backward()
    scaler.step(optimizer)
    scaler.update()

# Memory-efficient attention
def memory_efficient_attention(q, k, v, chunk_size=1024):
    """Compute attention in chunks to save memory"""
    seq_len = q.size(1)
    attention_output = torch.zeros_like(q)
    
    for i in range(0, seq_len, chunk_size):
        end_idx = min(i + chunk_size, seq_len)
        q_chunk = q[:, i:end_idx]
        
        # Compute attention for this chunk
        scores = torch.matmul(q_chunk, k.transpose(-2, -1))
        scores = F.softmax(scores, dim=-1)
        chunk_output = torch.matmul(scores, v)
        
        attention_output[:, i:end_idx] = chunk_output
    
    return attention_output
```

### Mobile Optimization

```python
# Model optimization for mobile deployment
def optimize_for_mobile(model):
    # Convert to TorchScript
    traced_model = torch.jit.trace(model, example_input)
    
    # Optimize for mobile
    optimized_model = torch.jit.optimize_for_inference(traced_model)
    
    # Save for mobile
    optimized_model._save_for_lite_interpreter("model_mobile.ptl")
    
    return optimized_model

# ONNX conversion for cross-platform deployment
def convert_to_onnx(model, input_shape):
    dummy_input = torch.randn(input_shape)
    
    torch.onnx.export(
        model,
        dummy_input,
        "model.onnx",
        export_params=True,
        opset_version=11,
        do_constant_folding=True,
        input_names=['input'],
        output_names=['output'],
        dynamic_axes={
            'input': {0: 'batch_size'},
            'output': {0: 'batch_size'}
        }
    )
```

## Inference Optimization

### Batching and Caching

```python
class OptimizedInference:
    def __init__(self, model, max_batch_size=32):
        self.model = model
        self.max_batch_size = max_batch_size
        self.cache = {}
    
    def predict_batch(self, inputs):
        """Batch multiple inputs for efficient inference"""
        batch_size = len(inputs)
        predictions = []
        
        for i in range(0, batch_size, self.max_batch_size):
            batch = inputs[i:i + self.max_batch_size]
            batch_tensor = torch.stack(batch)
            
            with torch.no_grad():
                batch_predictions = self.model(batch_tensor)
            
            predictions.extend(batch_predictions)
        
        return predictions
    
    def predict_with_cache(self, input_tensor):
        """Cache predictions for repeated inputs"""
        input_hash = hash(input_tensor.data.tobytes())
        
        if input_hash in self.cache:
            return self.cache[input_hash]
        
        with torch.no_grad():
            prediction = self.model(input_tensor)
        
        self.cache[input_hash] = prediction
        return prediction
```

### Model Parallelism

```python
class ParallelModel(torch.nn.Module):
    def __init__(self, model_parts):
        super().__init__()
        self.model_parts = torch.nn.ModuleList(model_parts)
        
        # Distribute across GPUs
        for i, part in enumerate(self.model_parts):
            device = f'cuda:{i % torch.cuda.device_count()}'
            part.to(device)
    
    def forward(self, x):
        for i, part in enumerate(self.model_parts):
            device = f'cuda:{i % torch.cuda.device_count()}'
            x = x.to(device)
            x = part(x)
        
        return x
```

## Memory Optimization

### Gradient Checkpointing

```python
import torch.utils.checkpoint as checkpoint

class MemoryEfficientModel(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.layer1 = torch.nn.Linear(1000, 1000)
        self.layer2 = torch.nn.Linear(1000, 1000)
        self.layer3 = torch.nn.Linear(1000, 1000)
    
    def forward(self, x):
        # Use gradient checkpointing to save memory
        x = checkpoint.checkpoint(self.layer1, x)
        x = checkpoint.checkpoint(self.layer2, x)
        x = self.layer3(x)
        return x
```

### Memory Profiling

```python
def profile_memory_usage(model, input_tensor):
    """Profile memory usage during forward pass"""
    torch.cuda.reset_peak_memory_stats()
    
    # Forward pass
    output = model(input_tensor)
    
    # Memory statistics
    peak_memory = torch.cuda.max_memory_allocated()
    current_memory = torch.cuda.memory_allocated()
    
    print(f"Peak memory usage: {peak_memory / 1024**2:.2f} MB")
    print(f"Current memory usage: {current_memory / 1024**2:.2f} MB")
    
    return output
```

## Tools and Frameworks

### PyTorch Optimization

```python
# TorchScript compilation
def compile_model(model, example_input):
    # Trace the model
    traced_model = torch.jit.trace(model, example_input)
    
    # Or use scripting for dynamic control flow
    scripted_model = torch.jit.script(model)
    
    return traced_model

# DeepSpeed optimization
import deepspeed

def setup_deepspeed(model, config):
    model_engine, optimizer, _, _ = deepspeed.initialize(
        model=model,
        config_params=config
    )
    return model_engine
```

### TensorFlow Optimization

```python
import tensorflow as tf

# TensorFlow Lite conversion
def convert_to_tflite(model):
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    
    # Optimization settings
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    converter.target_spec.supported_types = [tf.float16]
    
    # Convert
    tflite_model = converter.convert()
    
    return tflite_model

# Graph optimization
def optimize_graph(model):
    # Convert to concrete function
    concrete_func = tf.function(model).get_concrete_function(
        tf.TensorSpec(shape=[None, 224, 224, 3], dtype=tf.float32)
    )
    
    # Optimize graph
    optimized_graph = tf.compat.v1.graph_util.optimize_for_inference(
        concrete_func.graph.as_graph_def(),
        input_node_names=['input'],
        output_node_names=['output'],
        placeholder_type_enum=tf.float32.as_datatype_enum
    )
    
    return optimized_graph
```

## Best Practices

### Optimization Strategy

1. **Profile First**: Identify bottlenecks before optimizing
2. **Measure Baseline**: Establish performance metrics
3. **Incremental Optimization**: Apply techniques one at a time
4. **Validate Accuracy**: Ensure optimization doesn't hurt performance
5. **Test on Target Hardware**: Optimize for deployment environment

### Common Pitfalls

- Over-optimization leading to accuracy loss
- Ignoring inference latency requirements
- Not considering hardware constraints
- Premature optimization without profiling

### Performance Monitoring

```python
import time
import psutil
import GPUtil

class PerformanceMonitor:
    def __init__(self):
        self.metrics = {}
    
    def measure_inference_time(self, model, inputs, num_runs=100):
        model.eval()
        
        # Warmup
        for _ in range(10):
            with torch.no_grad():
                _ = model(inputs)
        
        # Measure
        start_time = time.time()
        for _ in range(num_runs):
            with torch.no_grad():
                _ = model(inputs)
        
        avg_time = (time.time() - start_time) / num_runs
        return avg_time
    
    def measure_memory_usage(self):
        cpu_memory = psutil.virtual_memory().percent
        gpu_memory = GPUtil.getGPUs()[0].memoryUtil * 100
        
        return {
            'cpu_memory': cpu_memory,
            'gpu_memory': gpu_memory
        }
```

## Resources

### Books
- "Efficient Deep Learning" by Gaurav Menghani
- "TinyML" by Pete Warden and Daniel Situnayake
- "Deep Learning at Scale" by Suneeta Mall

### Tools
- **PyTorch Mobile**: Mobile deployment
- **TensorFlow Lite**: Edge device optimization
- **ONNX Runtime**: Cross-platform inference
- **Apache TVM**: Tensor compiler stack
- **DeepSpeed**: Large-scale model training

### Research Papers
- "Lottery Ticket Hypothesis"
- "BERT Distillation for Task-Specific Models"
- "EfficientNet: Rethinking Model Scaling"

---

*See also: [Small Language Models](../slm/), [Edge Computing](../edge-computing/), [Deep Learning](../deep-learning/)*