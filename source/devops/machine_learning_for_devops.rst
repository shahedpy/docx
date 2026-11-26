.. _machine-learning-for-devops:

==================================================
Machine Learning and MLOps Fundamentals for DevOps
==================================================

.. figure:: assets/mlops-devops-core-concepts.svg
   :alt: Machine Learning Operations lifecycle for DevOps: offline batch training on GPU clusters with checkpointing, centralized model registry artifact storage, 24/7 autoscaled inference serving with frozen weights, and observability feedback loops tracking p95 latency and data drift.
   :align: center
   :width: 100%
   :class: topic-infographic

   Machine Learning Operations (MLOps) architecture: connecting offline batch GPU training, model registries, and 24/7 low-latency inference services.

Overview
--------

As machine learning (ML) and Large Language Models (LLMs) transition from research
notebooks into production systems, DevOps and Site Reliability Engineering (SRE)
teams must operate a fundamentally different class of workload. Unlike traditional
stateless web microservices, ML workloads introduce:

* **Dual Life Cycles**: An offline, compute-heavy **training** loop that runs
  for hours or weeks, producing an immutable model artifact; and an online,
  low-latency **inference** service that runs 24/7/365 answering user queries.
* **Specialized Hardware**: Compute shifts from standard commodity CPUs to
  power-hungry, VRAM-constrained GPUs and TPUs with specialized drivers (CUDA,
  ROCm) and high-speed interconnects (NVLink, InfiniBand).
* **State and Data Drift**: Code changes are no longer the sole cause of behavior
  changes; statistical changes in input data distributions cause model accuracy
  to degrade silently over time.
* **Non-Deterministic Outputs and Token Economics**: Language models generate
  probabilistic text where cost and execution time scale with prompt and
  generation token length.

Understanding the core vocabulary and operational mechanics of machine learning
enables DevOps engineers to properly size infrastructure, automate deployment
pipelines, prevent catastrophic cloud bills, and maintain reliable service-level
objectives (SLOs).

Production ML Serving Architecture and MLOps Loop
-------------------------------------------------

In production, the trained model artifact is only one component of a broader
serving and retraining system. A resilient ML platform connects an **API
Gateway** to an **ML Inference Service** (exposing REST/gRPC endpoints backed by
runtimes such as ONNX Runtime, Triton, or vLLM), an **Online/Offline Feature
Store** to eliminate train-serving skew, a versioned **Model Registry** for
safe promotion and rollbacks, and continuous **Observability** for latency and
statistical data drift.

.. figure:: assets/mlops-production-architecture.svg
   :alt: Two-panel MLOps diagram showing production inference routing from Client through API Gateway to an ML Inference Service backed by Feature Store, Model Registry, and Drift Observability, paired with the 5-stage MLOps continuous loop (Build, Train, Deploy, Monitor, Iterate).
   :align: center
   :width: 100%
   :class: topic-infographic

   Production ML serving architecture (online inference, feature stores, and model registries) paired with the continuous MLOps build-train-deploy-monitor-retrain cycle.

MLOps Ecosystem Tooling Stack
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Representative tools across each MLOps lifecycle layer
   :header-rows: 1
   :widths: 26 74

   * - Lifecycle Layer
     - Representative Technologies
   * - **Data & Feature Engineering**
     - Python, Pandas, NumPy, Apache Spark, Feast / Tecton (Feature Stores)
   * - **Modeling & Training**
     - scikit-learn, XGBoost, LightGBM, PyTorch, TensorFlow
   * - **Experiment & Model Tracking**
     - MLflow, Weights & Biases (W&B), DVC (data and model lineage)
   * - **Model Serving & Runtimes**
     - FastAPI, ONNX Runtime, NVIDIA Triton, TensorRT-LLM, vLLM
   * - **Monitoring & Drift Detection**
     - Prometheus, Grafana, Evidently AI, OpenTelemetry
   * - **Orchestration & Delivery**
     - Docker, Kubernetes, Apache Airflow, GitHub Actions / CI/CD

Prerequisites
-------------

* Familiarity with containerized deployments and orchestration in :doc:`Docker <docker>`
  and :doc:`Kubernetes <kubernetes/index>`.
* Understanding of service health checks, telemetry, and distributed tracing in
  :doc:`Observability <observability>`.
* Version-controlled delivery practices covered in :doc:`CI/CD Fundamentals <delivery/cicd>`.

.. _mlops-training:

Training: Offline Batch GPU Workloads
-------------------------------------

Model training is the process of teaching a neural network or algorithm to recognize
patterns by feeding it historical examples and iteratively adjusting its internal
mathematical weights.

.. figure:: assets/mlops-training-vs-inference.svg
   :alt: Comparison of machine learning training and inference: Training is a batch job taking hours or weeks on GPU clusters where weights continuously adjust and checkpointing protects against failures; Inference is a 24/7 online service where weights remain fixed, autoscaling responds to traffic spikes, and monitoring focuses on p95 latency.
   :align: center
   :width: 100%
   :class: topic-infographic

   Production characteristics of model training batch jobs versus online inference services.

Operational Profile of Training
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From an infrastructure perspective, training behaves like a high-performance batch
job:

* **Execution Duration**: Runs continuously from several hours to multiple weeks
  across single or multi-node GPU clusters (e.g., NVIDIA A100/H100 pools managed
  via Slurm, Ray, or Kubernetes with Volcano).
* **Mutable State**: Model weights are continually modified during execution as
  the optimizer minimizes the loss function.
* **Data Throughput**: Requires high-bandwidth shared storage (NFS, Lustre, or
  optimized S3 object stores) to keep GPU tensor cores saturated with data.

.. legacy-anchor:: where-training-breaks

Training Failure Modes
~~~~~~~~~~~~~~~~~~~~~~

Training runs represent significant financial investments. Common failure modes
include:

1. **Hardware Faults and Node Evictions**: In long-running multi-node jobs, the
   probability of an individual GPU or node experiencing an unrecoverable ECC
   error or network timeout approaches certainty.
2. **CUDA Out-of-Memory (OOM)**: Training requires storing not only model weights
   but also optimizer states (Adam stores two additional states per parameter)
   and intermediate activations. An uncalibrated batch size will crash the process
   with a CUDA OOM.
3. **Lost Compute and Runaway Bills**: Without automated recovery, a job that
   crashes on day six of a seven-day run wastes thousands of dollars in cloud GPU
   spend and resets progress to zero.

DevOps Best Practices for Training
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. tip::

   **Checkpoint Regularly to Object Storage**: Configure training frameworks
   (PyTorch, TensorFlow, DeepSpeed) to write model checkpoints to durable object
   storage (AWS S3, Google Cloud Storage, or Ceph) at fixed epoch intervals.
   If a host crashes or a spot instance is terminated, the batch scheduler can
   automatically reschedule the job to resume from the latest checkpoint without
   restarting from scratch.

* **Leverage Spot and Preemptible Instances**: Combine frequent checkpointing
  with cloud spot GPU instances to reduce infrastructure costs by 60% to 80%.
* **Monitor GPU Telemetry with DCGM**: Deploy the NVIDIA Data Center GPU Manager
  (DCGM) Prometheus exporter. Watch ``DCGM_FI_DEV_GPU_UTIL`` (GPU compute
  utilization) to detect CPU-bound data pipeline bottlenecks where expensive
  GPUs sit idle waiting for disk I/O.

.. _mlops-inference:

Inference: 24/7 Low-Latency Service
-----------------------------------

Model inference is the operational phase where the trained model is deployed into
production to evaluate new, unseen inputs and generate predictions or text answers.

Operational Profile of Inference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Inference behaves like a traditional online web service, with several critical
distinctions:

* **Static Weights**: The model weights and biases are completely frozen. The
  model does not learn or modify its internal numbers during inference.
* **Strict Latency SLAs**: User-facing applications expect responses in milliseconds
  (for classification/regression) or continuous low-latency token streaming via
  Server-Sent Events (SSE) for LLMs.
* **Serving Engines**: Inference is served using specialized runtime engines
  (vLLM, NVIDIA Triton, TorchServe, ONNX Runtime, TensorRT-LLM) designed for
  dynamic batching, continuous batching, and KV cache memory management.

.. legacy-anchor:: where-inference-breaks

Inference Failure Modes
~~~~~~~~~~~~~~~~~~~~~~~

* **Traffic Spikes and Queue Congestion**: Unlike CPU-bound web services where
  threads queue briefly, GPU inference queues saturate quickly. Excess requests
  lead to socket timeouts, degraded p99 latency, and dropped connections.
* **Cold-Start Latency**: Model files often range from 2 GB to over 40 GB. When
  an autoscaler spins up a new pod, downloading weights from a remote registry
  can take several minutes before the pod passes its readiness probe.

DevOps Best Practices for Inference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. tip::

   **Treat Inference Like a Production Microservice**: Autoscale inference pods
   based on queue depth and active concurrent requests (using Kubernetes KEDA or
   custom Prometheus metrics) rather than CPU utilization. Monitor p95 and p99
   latency budgets continually.

* **Pre-Warm and Local-Cache Model Weights**: Mount model artifacts from
  read-only Persistent Volumes (PVs), node-local NVMe caches, or container image
  layers to eliminate multi-gigabyte network downloads during scale-out events.
* **Implement Timeouts and Guardrails**: Configure API gateways with explicit
  client timeouts, maximum token limits, and circuit breakers to prevent rogue
  queries from hogging GPU capacity.

.. _mlops-traditional-vs-llm:

Traditional ML vs. Large Language Models (LLMs)
-----------------------------------------------

DevOps engineers frequently encounter two distinct categories of machine learning
workloads: Traditional (predictive) ML and Generative Large Language Models (LLMs).

.. figure:: assets/mlops-traditional-vs-llm.svg
   :alt: Architectural and operational comparison between Traditional ML and Large Language Models: Traditional ML uses small, task-specific models running cheaply on CPUs with low latency, requiring data drift monitoring; LLMs use billions of parameters requiring multi-GPU VRAM clusters and strict token budgeting. SREs should skip the LLM if a smaller model solves the problem.
   :align: center
   :width: 100%
   :class: topic-infographic

   Operational comparison between Traditional ML and Large Language Models (LLMs).

Architectural Comparison
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Architectural and operational comparison
   :header-rows: 1
   :widths: 22 38 40

   * - Dimension
     - Traditional Machine Learning
     - Large Language Models (LLMs)
   * - **Algorithms**
     - Decision Trees, Random Forests, XGBoost, Logistic Regression, SVM.
     - Transformers, Dense & Mixture-of-Experts (MoE) Neural Networks.
   * - **Input Data**
     - Tabular features, structured rows, numerical metrics.
     - Unstructured natural language text, code, audio, images.
   * - **Compute Profile**
     - Lightweight; runs efficiently on standard commodity CPUs.
     - Heavyweight; requires high-end multi-GPU clusters (NVIDIA A100/H100).
   * - **Model Size**
     - Megabytes to a few hundred megabytes (fits easily in RAM).
     - Billions of parameters (Gigabytes to hundreds of Gigabytes of VRAM).
   * - **Latency SLA**
     - Sub-millisecond to 10–50 ms.
     - Hundreds of milliseconds to multiple seconds (streamed tokens).
   * - **Primary Risk**
     - Silent statistical data drift over time.
     - High token cost, GPU memory exhaustion, hallucinations.

The Golden DevOps Selection Rule
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. warning::

   **If a Small Model Solves the Problem, Skip the LLM**: Deploying an LLM
   involves massive GPU costs, complex multi-GPU networking (Tensor Parallelism),
   and probabilistic output variability. For structured classification, fraud
   scoring, recommendation ranking, or tabular forecasting, a lightweight
   traditional ML model (e.g., XGBoost or LightGBM) running on cheap CPUs is
   faster, cheaper, and vastly easier to maintain in production.

.. _mlops-parameters:

Model Parameters: The Numbers the Model Learns
----------------------------------------------

Parameters are the internal mathematical weights and biases that the model adjusts
during the training phase and stores inside its model file (such as ``.safetensors``,
``.onnx``, or ``.bin``).

.. figure:: assets/mlops-gpu-memory-sizing.svg
   :alt: DevOps guide to calculating GPU memory for machine learning inference: Model weights require Parameters multiplied by precision bytes (FP16 uses 2 bytes, INT8 uses 1 byte, INT4 uses 0.5 bytes). SREs must provision 25% to 30% additional VRAM headroom for concurrent KV cache and CUDA runtime buffers to avoid out-of-memory crashes.
   :align: center
   :width: 100%
   :class: topic-infographic

   GPU VRAM sizing formula: calculating base weights, precision types, and dynamic headroom.

.. legacy-anchor:: why-devops-cares-the-vram-sizing-formula

GPU VRAM Sizing for Model Serving
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In traditional software, adding features rarely changes memory requirements by orders
of magnitude. In machine learning, **the parameter count directly dictates the
minimum GPU VRAM required to load and serve the model**.

To estimate the baseline memory required to host a model in GPU VRAM, use the
following formula:

.. math::

   \text{VRAM}_{\text{weights}} = \text{Parameters} \times \text{Bytes per Parameter}

The bytes per parameter depends on the numerical precision:

* **32-bit Floating Point (FP32)**: 4 bytes per parameter.
* **16-bit Floating Point (FP16 / BF16)**: 2 bytes per parameter (standard for
  modern production serving).
* **8-bit Quantization (INT8)**: 1 byte per parameter.
* **4-bit Quantization (INT4 / AWQ / GPTQ)**: 0.5 bytes per parameter.

Concrete Sizing Examples
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: GPU VRAM requirements by model size and precision
   :header-rows: 1
   :widths: 20 20 20 20 20

   * - Model Size
     - FP16 (2 Bytes)
     - INT8 (1 Byte)
     - INT4 (0.5 Bytes)
     - Target GPU Architecture
   * - **7 Billion (7B)**
     - ~14 GB
     - ~7 GB
     - ~3.5 GB
     - 1x NVIDIA A10G / RTX 4090 (24 GB)
   * - **13 Billion (13B)**
     - ~26 GB
     - ~13 GB
     - ~6.5 GB
     - 1x NVIDIA A100 (40 GB)
   * - **70 Billion (70B)**
     - ~140 GB
     - ~70 GB
     - ~35 GB
     - 2x A100 (80 GB) or 4x A100 (40 GB)

The Headroom Stack Rule
~~~~~~~~~~~~~~~~~~~~~~~

.. important::

   **Never Provision VRAM Equal to Raw Model Weights**: Sizing GPU VRAM solely
   based on the model weights will cause instant CUDA OOM crashes under production
   load. In addition to weights, the GPU requires:

   1. **KV Cache (Key-Value Cache)**: Stores attention states for active context
      tokens across all concurrent requests.
   2. **Activation Buffers & CUDA Overhead**: Dynamic memory used during matrix
      multiplication passes (~1.5 GB to 2 GB).

   **DevOps Rule of Thumb**: Always provision at least **1.25× to 1.35×** the raw
   model weight in total GPU VRAM to ensure headroom for concurrent active streams.
   For example, serving a 14 GB model requires at least a 20 GB to 24 GB GPU.

.. _mlops-hyperparameters:

Hyperparameters: Configuration as Code
--------------------------------------

While **parameters** are internal numbers learned *by* the model from data,
**hyperparameters** are external settings chosen *by humans* before a training run
or inference session begins.

.. figure:: assets/mlops-parameters-vs-hyperparameters.svg
   :alt: Architectural comparison of internal model parameters versus external hyperparameters: Parameters are mathematical weights and biases learned by the model during training that dictate GPU VRAM footprint; Hyperparameters are configuration settings chosen by engineers before training (learning rate, batch size, epochs) that must be managed as code in Git for experiment reproducibility.
   :align: center
   :width: 100%
   :class: topic-infographic

   Parameters (internal learned weights) versus Hyperparameters (external configuration settings).

Parameters vs. Hyperparameters
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Differences between Parameters and Hyperparameters
   :header-rows: 1
   :widths: 20 40 40

   * - Aspect
     - Parameters
     - Hyperparameters
   * - **Configuration Source**
     - The algorithm / model during training.
     - The engineer / data scientist before execution.
   * - **Storage Location**
     - Inside binary weight files (``.safetensors``).
     - In configuration files (YAML, JSON, CLI flags, Git).
   * - **Examples**
     - Neural network weights, attention matrices, biases.
     - Learning rate, batch size, epochs, temperature, top_p.
   * - **DevOps Responsibility**
     - VRAM capacity planning and artifact storage.
     - Configuration as code, Git tracking, experiment logging.

.. legacy-anchor:: where-hyperparameters-break

Hyperparameter Failure Modes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Suboptimal hyperparameters waste massive computational resources:

* An excessively high **learning rate** causes loss divergence, producing NaN
  values and wasting hundreds of GPU cluster hours.
* An oversized **batch size** triggers CUDA OOM errors during backpropagation.
* An undersized **batch size** underutilizes GPU Tensor cores, extending training
  time needlessly.

DevOps Best Practices for Hyperparameters
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. tip::

   **Keep Hyperparameters in Git and Track Every Run**: Treat all hyperparameters
   as code. Commit configuration files (e.g., ``train_config.yaml``) into Git
   alongside the code. Use experiment tracking platforms (MLflow, Weights & Biases)
   to log the exact Git commit SHA, hyperparameter dictionary, and random seed
   for every training run so results are 100% reproducible and auditable.

.. _mlops-verification:

Operational Monitoring and Verification
---------------------------------------

To ensure that machine learning systems operate reliably, configure automated
telemetry across both infrastructure and application layers.

GPU Telemetry Verification
~~~~~~~~~~~~~~~~~~~~~~~~~~

Verify that GPU hardware is actively monitored in Prometheus using DCGM exporter:

.. code-block:: bash

   # Verify DCGM exporter is serving Prometheus metrics on port 9400
   curl -s http://localhost:9400/metrics | grep -E "DCGM_FI_DEV_GPU_UTIL|DCGM_FI_DEV_FB_USED"

   # Check GPU process status and memory allocation directly
   nvidia-smi --query-gpu=index,name,utilization.gpu,memory.used,memory.total --format=csv

Key GPU Prometheus metrics to alert on:

* ``DCGM_FI_DEV_GPU_UTIL``: Percentage of time GPU kernels are executing. Alerts
  if utilization drops below 20% during batch training jobs (indicates data pipeline stalls).
* ``DCGM_FI_DEV_FB_USED`` / ``DCGM_FI_DEV_FB_FREE``: Frame buffer (VRAM) allocated.
  Alerts if VRAM exceeds 92% capacity to avert imminent CUDA OOM termination.

Inference Service Telemetry
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Track specialized inference service-level indicators (SLIs):

* **Time to First Token (TTFT)**: Latency from initial HTTP request to the arrival
  of the first streamed token (measures prompt processing throughput).
* **Time Per Output Token (TPOT)**: Average duration to generate each subsequent
  token (measures decoding speed).
* **Queue Duration**: Time requests spend waiting in the scheduler before being
  assigned to a GPU worker pod.

Data and Concept Drift Detection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Unlike traditional applications where code errors produce 5xx HTTP responses, ML
models degrade silently: inputs shift, causing predictions to become inaccurate
while the service returns 200 OK.

Implement automated drift detectors using statistical metrics:

* **Population Stability Index (PSI)**: Measures distribution shifts between
  training features and production features. A PSI > 0.2 indicates significant
  data drift requiring pipeline retraining.
* **Kolmogorov-Smirnov (KS) Test**: Validates whether continuous feature distributions
  match baseline distributions.

Troubleshooting Common MLOps Incidents
--------------------------------------

CUDA Out of Memory (OOM) Crashes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Symptom**: Process terminates abruptly with ``RuntimeError: CUDA out of memory. Tried to allocate X GiB``.

**Resolution Checklist**:

1. **Verify Headroom**: Confirm total allocated memory does not exceed 80% of
   available VRAM.
2. **Apply Quantization**: For inference, switch from FP16 (2 bytes/param) to
   INT8 (1 byte/param) or INT4 AWQ (0.5 bytes/param).
3. **Limit Max Model Context**: Reduce max sequence length (e.g., from 32k to 8k
   tokens) or reduce ``max_num_seqs`` in vLLM to cap the total KV cache footprint.
4. **Enable PagedAttention**: Use modern serving engines (vLLM) that manage KV
   cache memory dynamically with paging, eliminating memory fragmentation.

Inference Pod Cold-Start Delays
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Symptom**: Kubernetes Horizontal Pod Autoscaler (HPA) scales out new pods, but
traffic times out because pods take 5–10 minutes to become ready.

**Resolution Checklist**:

1. **De-couple Model Artifacts from Container Images**: Do not bake 20 GB models
   into Docker image layers. Instead, pre-populate read-only NFS or NVMe storage
   volumes mounted across the cluster.
2. **DaemonSet Pre-Fetching**: Deploy a Kubernetes DaemonSet or init container
   that synchronizes model weights from S3 to host storage ahead of scaling events.
3. **Model Streaming (S3FS / JuiceFS)**: Mount object stores with streaming read-ahead
   caching so the inference engine begins loading layers concurrently.

Silent Prediction Drift
~~~~~~~~~~~~~~~~~~~~~~~

**Symptom**: Service latency is nominal (p95 < 50ms), but business metrics (e.g.,
conversion rate or fraud catch rate) plummet.

**Resolution Checklist**:

1. **Inspect Feature Distributions**: Run automated daily comparisons between
   live feature distributions and the training dataset baseline.
2. **Trigger Automated Retraining**: Initiate an automated CI/CD retraining
   pipeline using the latest verified dataset snapshot.
3. **Roll Back to Last Known Good Checkpoint**: Keep historical model artifact
   versions in the model registry to allow instant rollback via GitOps.

Related Topics
--------------

* :doc:`Observability: Metrics, Logs, and Distributed Tracing <observability>`
* :doc:`CI/CD Fundamentals and Release Engineering <delivery/cicd>`
* :doc:`Docker for DevOps and Application Delivery <docker>`
* :doc:`Kubernetes Architecture and Workloads <kubernetes/index>`
* :doc:`DevSecOps and Software Supply Chain Security <security>`
* :doc:`AI Paradigms and Architecture Layers <../ai/ai_paradigms>`
* :doc:`AI Engineering Concepts and Model Fundamentals <../ai/ai_engineering_concepts/index>`
* :doc:`Production RAG Architecture and LLM Gateways <../ai/production_rag/index>`
* :doc:`Data Versioning for AI Systems <../ai/data_versioning>`
* :doc:`Machine Learning Fundamentals <../data_analytics/machine_learning/index>`
