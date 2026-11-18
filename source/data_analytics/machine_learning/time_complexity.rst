.. _machine-learning-time-complexity:

==============================================================
Computational Time Complexity of Machine Learning Algorithms
==============================================================

Overview
--------

Selecting an appropriate machine learning model requires balancing predictive accuracy
against computational constraints. While accuracy metrics (such as :math:`R^2`, F1-score,
and ROC-AUC) quantify model quality, **computational time complexity** dictates whether an
algorithm can scale to large training datasets and satisfy real-time latency Service
Level Agreements (SLAs) in production serving.

Computational time complexity in machine learning is divided into two distinct runtime
phases:

1. **Training Phase (Fit)**: The offline computation required to optimize parameters,
   evaluate split thresholds, or compute covariance matrices across :math:`n` samples
   and :math:`m` features. Training budgets typically allow minutes to days on distributed
   clusters, GPUs, or high-core server hardware.
2. **Inference Phase (Predict)**: The online evaluation required to score a single unseen
   query vector :math:`\mathbf{x} \in \mathbb{R}^m` in production. Inference budgets are
   frequently constrained by strict sub-millisecond or sub-10ms latency SLAs in user-facing
   microservices, edge devices, and transactional streaming pipelines.

This guide provides asymptotic Big-O derivations for the ten foundational machine learning
algorithms, analyzes architectural bottlenecks, and resolves common trade-offs between
offline fitting and online serving.

.. figure:: ../assets/ml-algorithm-time-complexity-matrix.svg
   :alt: Comprehensive comparative matrix illustrating training and inference computational time complexity in Big-O notation across 10 machine learning algorithms with parameter notation and architectural SLA profiles.
   :align: center
   :width: 100%
   :class: topic-infographic

   Asymptotic Big-O time complexity across training and inference phases for classical machine learning algorithms, highlighting parameter bounds and production serving latency profiles.

Parameter Notation and Variable Dictionary
------------------------------------------

The Big-O bounds throughout this guide use standardized algorithmic parameters:

.. list-table:: Algorithmic Complexity Parameters
   :header-rows: 1
   :widths: 15 25 60

   * - Parameter
     - Name
     - Description & Typical Architectural Range
   * - :math:`n`
     - Sample Count
     - Total number of observations or rows in the dataset (:math:`10^3` to :math:`10^8+`).
   * - :math:`m`
     - Feature Dimensions
     - Total number of input variables or columns (:math:`10^1` to :math:`10^5+`).
   * - :math:`n_{\text{epoch}}`
     - Training Epochs
     - Number of complete iterations over the training set in gradient optimization (:math:`10^1` to :math:`10^3`).
   * - :math:`c`
     - Class Count
     - Number of distinct target categories in classification tasks (:math:`c \ge 2`).
   * - :math:`d_{\text{tree}}`
     - Tree Depth
     - Maximum root-to-leaf path length in a decision tree (:math:`\log_2(n) \le d_{\text{tree}} \le n`).
   * - :math:`n_{\text{trees}}`
     - Ensemble Forest Size
     - Total number of independent base estimator trees in an ensemble (:math:`50` to :math:`1,000+`).
   * - :math:`n_{\text{sv}}`
     - Support Vector Count
     - Number of boundary samples defining the margin in an SVM (:math:`1 \le n_{\text{sv}} \le n`).
   * - :math:`k`
     - Cluster Count
     - Pre-specified number of geometric centroids in K-Means clustering (:math:`2` to :math:`10^2+`).
   * - :math:`i`
     - Iterations
     - Number of expectation-maximization updates until centroid convergence in K-Means (:math:`10` to :math:`300`).
   * - :math:`m^*`
     - Reduced Dimensions
     - Target subspace dimensionality in dimensionality reduction algorithms (:math:`m^* \le m`, often 2 or 3 for visualization).

---

Comparative Complexity Matrix
-----------------------------

The following table summarizes asymptotic time complexity for training and inference
across foundational supervised, unsupervised, and manifold learning algorithms:

.. list-table:: Machine Learning Computational Complexity Matrix
   :header-rows: 1
   :widths: 22 14 22 18 24

   * - Algorithm & Mechanism
     - Paradigm
     - Training Complexity
     - Inference Complexity
     - Production Serving Profile
   * - **Linear Regression (OLS)**
     - Supervised
     - :math:`\mathcal{O}(n m^2 + m^3)`
     - :math:`\mathcal{O}(m)`
     - Sub-millisecond vector dot product; bounded by cubic feature inversion :math:`m^3`.
   * - **Linear Regression (SGD)**
     - Supervised
     - :math:`\mathcal{O}(n_{\text{epoch}} \cdot n m)`
     - :math:`\mathcal{O}(m)`
     - Ideal for massive streaming datasets where :math:`m \gg 1,000`.
   * - **Logistic Regression (Binary)**
     - Supervised
     - :math:`\mathcal{O}(n_{\text{epoch}} \cdot n m)`
     - :math:`\mathcal{O}(m)`
     - Scalar sigmoid transformation; standard baseline for high-throughput ad serving.
   * - **Logistic Regression (OvR)**
     - Supervised
     - :math:`\mathcal{O}(n_{\text{epoch}} \cdot n m c)`
     - :math:`\mathcal{O}(m \cdot c)`
     - Linear scaling in number of target classes :math:`c`.
   * - **Decision Tree (CART)**
     - Supervised
     - :math:`\mathcal{O}(n \log n \cdot m)`
     - :math:`\mathcal{O}(d_{\text{tree}})`
     - Logarithmic tree traversal; bounded by depth :math:`d_{\text{tree}} \approx \log_2(n)`.
   * - **Random Forest Classifier**
     - Ensemble
     - :math:`\mathcal{O}(n_{\text{trees}} \cdot n \log n \cdot m)`
     - :math:`\mathcal{O}(n_{\text{trees}} \cdot d_{\text{tree}})`
     - Parallel CPU inference; evaluates :math:`n_{\text{trees}}` independent paths.
   * - **Support Vector Machine (SVM)**
     - Supervised
     - :math:`\mathcal{O}(n^2 m) \text{ to } \mathcal{O}(n^3 m)`
     - :math:`\mathcal{O}(m \cdot n_{\text{sv}})`
     - Training scales quadratically/cubically with samples; impractical for :math:`n > 50,000`.
   * - **K-Nearest Neighbors (KNN)**
     - Instance
     - :math:`\mathcal{O}(1)` *(Lazy)*
     - :math:`\mathcal{O}(n \cdot m)` *(Brute)*
     - **Serving bottleneck**: requires full dataset distance scan during query time.
   * - **Naive Bayes**
     - Generative
     - :math:`\mathcal{O}(n \cdot m)`
     - :math:`\mathcal{O}(m \cdot c)`
     - Single linear pass over training data; fast streaming updates.
   * - **PCA (SVD / Eigen)**
     - Unsupervised
     - :math:`\mathcal{O}(n m^2 + m^3)`
     - :math:`\mathcal{O}(m \cdot m^*)`
     - Offline covariance matrix decomposition; linear matrix-vector projection.
   * - **t-SNE**
     - Manifold
     - :math:`\mathcal{O}(n^2)`
     - :math:`\text{N/A}` *(Transductive)*
     - Cannot project unseen query points without refitting entire manifold.
   * - **K-Means Clustering**
     - Unsupervised
     - :math:`\mathcal{O}(i \cdot k \cdot n \cdot m)`
     - :math:`\mathcal{O}(k \cdot m)`
     - **Solved query complexity**: computes Euclidean distance to :math:`k` cluster centroids.

---

Algorithmic Derivations and Complexity Analysis
-----------------------------------------------

1. Linear Regression: OLS vs. Stochastic Gradient Descent
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Linear Regression models a continuous target as :math:`\hat{y} = \mathbf{w}^T \mathbf{x} + b`.
The computational complexity depends fundamentally on whether weights are solved via the
closed-form Normal Equation or iterative first-order optimization.

Ordinary Least Squares (Closed-Form Normal Equation)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The analytical OLS solution minimizes residual sum of squares:

.. math::

   \hat{\mathbf{w}} = (\mathbf{X}^T \mathbf{X})^{-1} \mathbf{X}^T \mathbf{y}

* **Training Complexity**: :math:`\mathcal{O}(n m^2 + m^3)`
  
  * Matrix multiplication :math:`\mathbf{X}^T \mathbf{X}` multiplies an :math:`m \times n`
    matrix by an :math:`n \times m` matrix, requiring :math:`\mathcal{O}(n m^2)` arithmetic
    operations.
  * Inverting the resulting :math:`m \times m` matrix (via Cholesky factorization, LU
    decomposition, or SVD) requires :math:`\mathcal{O}(m^3)` operations.
  * Matrix-vector multiplication :math:`\mathbf{X}^T \mathbf{y}` takes :math:`\mathcal{O}(n m)`,
    and multiplying by the inverted matrix takes :math:`\mathcal{O}(m^2)`.
  * **Architectural Trade-off**: OLS is exceptionally fast when feature count :math:`m` is
    small (e.g., :math:`m < 1,000`), even if sample size :math:`n` reaches tens of millions.
    However, when :math:`m > 10,000` (e.g., in genomics or text processing), the :math:`m^3`
    matrix inversion becomes computationally intractable.

* **Inference Complexity**: :math:`\mathcal{O}(m)`
  
  * Scoring a single unseen sample :math:`\mathbf{x} \in \mathbb{R}^m` computes the inner product
    :math:`\mathbf{w}^T \mathbf{x} = \sum_{j=1}^m w_j x_j`, requiring exactly :math:`m`
    multiplications and :math:`m` additions.

Stochastic Gradient Descent (SGD)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

SGD iteratively updates model weights using mini-batches or individual samples:

.. math::

   \mathbf{w}_{t+1} = \mathbf{w}_t - \eta \nabla L(\mathbf{w}_t; \mathbf{x}_i, y_i)

* **Training Complexity**: :math:`\mathcal{O}(n_{\text{epoch}} \cdot n \cdot m)`
  
  * In each epoch, the optimizer iterates through :math:`n` samples. Computing the gradient
    with respect to :math:`m` weights takes :math:`\mathcal{O}(m)` per step.
  * Unlike OLS, SGD requires no matrix inversions, making it strictly linear in both :math:`n`
    and :math:`m`.

* **Inference Complexity**: :math:`\mathcal{O}(m)` identical to OLS.

2. Logistic Regression: Binary vs. Multiclass One-vs-Rest
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Logistic Regression transforms linear scores into calibrated class probabilities via the
sigmoid or softmax function. Because log-loss has no closed-form analytical solution,
training relies on iterative optimization (such as L-BFGS, Newton-CG, or SGD).

* **Binary Classification**:
  
  * **Training**: :math:`\mathcal{O}(n_{\text{epoch}} \cdot n \cdot m)`. Each optimization
    iteration evaluates the gradient of the binary cross-entropy loss across all :math:`n`
    instances.
  * **Inference**: :math:`\mathcal{O}(m)`. Computes the linear dot product :math:`z = \mathbf{w}^T \mathbf{x} + b`
    in :math:`\mathcal{O}(m)` time, followed by scalar sigmoid evaluation :math:`\sigma(z) = \frac{1}{1 + e^{-z}}`
    in :math:`\mathcal{O}(1)`.

* **Multiclass Classification (One-vs-Rest / OvR)**:
  
  * **Training**: :math:`\mathcal{O}(n_{\text{epoch}} \cdot n \cdot m \cdot c)`. The algorithm
    trains :math:`c` independent binary classifiers, each treating one class as positive
    and all remaining :math:`c-1` classes as negative.
  * **Inference**: :math:`\mathcal{O}(m \cdot c)`. The model evaluates all :math:`c` weight
    vectors against the query input (:math:`c \times \mathcal{O}(m)`) and assigns the label
    with the maximum activation (:math:`\operatorname{argmax}_k P(y=k|\mathbf{x})`).

3. Decision Trees (CART Algorithm)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Decision Trees recursively split the feature space into axis-orthogonal rectangular
partitions to maximize node purity (Gini Impurity or Information Entropy).

* **Training Complexity**:
  
  * **Average / Balanced Tree**: :math:`\mathcal{O}(n \log n \cdot m)`. At each level of the
    tree, evaluating candidate split thresholds for :math:`m` continuous features requires
    sorting the feature values (:math:`\mathcal{O}(m \cdot n \log n)`). For a balanced tree
    with depth :math:`d \approx \log_2(n)`, summing work across all :math:`\mathcal{O}(\log n)`
    levels yields :math:`\mathcal{O}(n \log n \cdot m)`.
  * **Worst-Case Degenerate Tree**: :math:`\mathcal{O}(n^2 \cdot m)`. If splits are severely
    unbalanced (isolating only a single sample at each level), tree depth reaches :math:`n`,
    yielding :math:`\sum_{i=1}^n i \cdot m = \mathcal{O}(n^2 \cdot m)`.
  * *Optimization Note*: Histogram-based implementations (such as LightGBM or XGBoost
    ``hist``) discretize continuous features into :math:`B` discrete bins (typically 256),
    reducing split finding complexity from :math:`\mathcal{O}(m \cdot n \log n)` to
    :math:`\mathcal{O}(m \cdot n)`.

* **Inference Complexity**: :math:`\mathcal{O}(d_{\text{tree}})`
  
  * A query sample traverses the tree from root to leaf. At each internal node, it executes
    a single scalar comparison (:math:`x_j \le \theta`).
  * In a balanced tree, :math:`d_{\text{tree}} = \mathcal{O}(\log n)`. When constrained by
    hyperparameter controls (e.g., ``max_depth=12``), inference requires at most 12 scalar
    comparisons, executing in sub-microsecond latency.

4. Random Forest Classifier
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Random Forest constructs an ensemble of :math:`n_{\text{trees}}` decorrelated decision
trees using bootstrap aggregating (bagging) and random feature subsampling.

* **Training Complexity**: :math:`\mathcal{O}(n_{\text{trees}} \cdot n \log n \cdot m)`
  
  * Trains :math:`n_{\text{trees}}` independent CART trees on bootstrap samples of size :math:`n`.
  * With feature subsampling evaluating :math:`m_{\text{try}} \approx \sqrt{m}` features at each
    split, empirical complexity scales as :math:`\mathcal{O}(n_{\text{trees}} \cdot n \log n \cdot \sqrt{m})`.
  * *Concurrency Benefit*: Because individual trees are decorrelated and share no mutable
    state, training is embarrassingly parallel across CPU cores (:math:`\mathcal{O}(\frac{n_{\text{trees}} \cdot n \log n \cdot m}{p})`
    where :math:`p` is the number of processor cores via ``n_jobs=-1``).

* **Inference Complexity**: :math:`\mathcal{O}(n_{\text{trees}} \cdot d_{\text{tree}})`
  
  * The query observation must traverse all :math:`n_{\text{trees}}` trees to their respective
    leaves. The individual tree predictions are then aggregated via majority voting
    (classification) or arithmetic averaging (regression).

5. Support Vector Machines (SVM)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Support Vector Machines optimize a maximum-margin separating hyperplane by formulating a
convex quadratic programming (QP) dual problem:

.. math::

   \max_{\boldsymbol{\alpha}} \sum_{i=1}^n \alpha_i - \frac{1}{2} \sum_{i=1}^n \sum_{j=1}^n \alpha_i \alpha_j y_i y_j K(\mathbf{x}_i, \mathbf{x}_j)

* **Training Complexity**: :math:`\mathcal{O}(n^2 \cdot m) \text{ to } \mathcal{O}(n^3 \cdot m)`
  
  * Computing the kernel Gram matrix :math:`K_{ij} = K(\mathbf{x}_i, \mathbf{x}_j)` scales
    quadratically with sample count (:math:`\mathcal{O}(n^2 \cdot m)`).
  * Solving the constrained QP problem via Sequential Minimal Optimization (SMO) or LibSVM
    scales between :math:`\mathcal{O}(n^2)` (when regularization parameter :math:`C` allows
    large margins and kernel caching is effective) and :math:`\mathcal{O}(n^3)` (with hard
    margins, complex non-linear kernels, or noisy datasets).
  * **Architectural Limit**: Kernel SVMs do not scale to large datasets. For datasets exceeding
    :math:`n > 50,000` samples, training becomes prohibitive. Linear SVMs implemented via
    LibLinear avoid kernel matrix storage, achieving :math:`\mathcal{O}(n \cdot m)` training.

* **Inference Complexity**: :math:`\mathcal{O}(m \cdot n_{\text{sv}})`
  
  * For non-linear kernels (RBF, Polynomial), prediction evaluates the kernel function
    against all :math:`n_{\text{sv}}` active support vectors:
    :math:`\hat{y} = \operatorname{sign}\left( \sum_{i=1}^{n_{\text{sv}}} \alpha_i y_i K(\mathbf{x}_i, \mathbf{x}) + b \right)`.
  * If the decision surface is complex, :math:`n_{\text{sv}}` can encompass 30% to 50% of the
    training data, substantially increasing inference latency compared to simple linear models.

6. K-Nearest Neighbors (KNN): The Lazy Learning Paradox
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

K-Nearest Neighbors is a non-parametric, instance-based algorithm that constructs no explicit
mathematical parameters during training.

* **Training Complexity**: :math:`\mathcal{O}(1)` *(Lazy)*
  
  * Training simply stores pointers to the training feature matrix :math:`\mathbf{X}` and
    targets :math:`\mathbf{y}` in RAM.
  * If spatial indexing trees (KD-Tree or BallTree) are constructed to accelerate search,
    indexing requires :math:`\mathcal{O}(m \cdot n \log n)` time.

* **Inference Complexity**: :math:`\mathcal{O}(n \cdot m)` *(Brute-Force)*
  
  * For an unseen query point :math:`\mathbf{x}`, the algorithm calculates Euclidean distance
    :math:`d(\mathbf{x}, \mathbf{x}_i) = \sqrt{\sum_{j=1}^m (x_j - x_{i,j})^2}` to every one of
    the :math:`n` stored training examples (:math:`\mathcal{O}(n \cdot m)`).
  * Identifying the top :math:`k` closest neighbors using a bounded min-heap takes
    :math:`\mathcal{O}(n \log k)`.
  * **The Complexity Inversion Paradox**: While KNN eliminates training overhead, it creates
    a severe production inference bottleneck. When serving real-time requests against a
    dataset of :math:`n = 1,000,000` samples, every query requires evaluating 1,000,000 distance
    vectors, violating sub-10ms API budgets. While KD-Trees achieve :math:`\mathcal{O}(m \cdot \log n)`
    query time in low dimensions, they degrade back to :math:`\mathcal{O}(n \cdot m)` when
    :math:`m > 20` due to the curse of dimensionality.

7. Naive Bayes
~~~~~~~~~~~~~~

Naive Bayes applies Bayes' theorem under the assumption that all features are conditionally
independent given the class label:

.. math::

   P(y=k | \mathbf{x}) \propto P(y=k) \prod_{j=1}^m P(x_j | y=k)

* **Training Complexity**: :math:`\mathcal{O}(n \cdot m)`
  
  * Requires a single streaming linear pass over the dataset to compute class prior frequencies
    :math:`P(y=k)` and calculate empirical feature parameters (frequency counts for MultinomialNB;
    means :math:`\mu_{kj}` and variances :math:`\sigma^2_{kj}` for GaussianNB).
  * Scales gracefully to billions of rows with trivial out-of-core and distributed map-reduce
    implementations.

* **Inference Complexity**: :math:`\mathcal{O}(m \cdot c)`
  
  * For each of the :math:`c` candidate classes, the model multiplies :math:`m` conditional
    feature likelihoods (or sums :math:`m` log-likelihoods):
    :math:`\log P(y=k) + \sum_{j=1}^m \log P(x_j | y=k)`.

8. Principal Component Analysis (PCA)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

PCA is an unsupervised linear transformation that projects data onto orthogonal axes of
maximal variance by computing the eigenvectors of the sample covariance matrix.

* **Training (Fit) Complexity**: :math:`\mathcal{O}(n m^2 + m^3)`
  
  * Centering the data matrix and computing the :math:`m \times m` sample covariance matrix
    :math:`\boldsymbol{\Sigma} = \frac{1}{n-1} \mathbf{X}^T \mathbf{X}` requires :math:`\mathcal{O}(n m^2)`
    operations.
  * Performing full eigenvalue decomposition or Singular Value Decomposition (SVD) on the
    :math:`m \times m` covariance matrix requires :math:`\mathcal{O}(m^3)` operations.
  * *Truncated SVD*: When extracting only the top :math:`m^*` principal components using
    randomized SVD algorithms, fitting complexity drops to :math:`\mathcal{O}(n \cdot m \cdot m^*)`.

* **Inference (Transform) Complexity**: :math:`\mathcal{O}(m \cdot m^*)`
  
  * Projecting an unseen centered observation :math:`\mathbf{x} \in \mathbb{R}^m` into the
    reduced :math:`m^*`-dimensional subspace computes matrix-vector multiplication
    :math:`\mathbf{z} = \mathbf{x} \mathbf{W}_{m^*}`, where :math:`\mathbf{W}_{m^*}` is the
    :math:`m \times m^*` projection matrix.

9. t-Distributed Stochastic Neighbor Embedding (t-SNE)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

t-SNE is a non-linear manifold dimensionality reduction technique primarily used for exploratory
two- or three-dimensional data visualization.

* **Training (Fit) Complexity**: :math:`\mathcal{O}(n^2)` *(Exact)* or :math:`\mathcal{O}(n \log n)` *(Barnes-Hut)*
  
  * Exact t-SNE computes pairwise Gaussian affinities between all pairs of samples in high
    dimensions, requiring :math:`\mathcal{O}(n^2 \cdot m)` computation and :math:`\mathcal{O}(n^2)`
    memory.
  * The standard Barnes-Hut spatial decomposition constructs a quadtree (2D) or octree (3D)
    to approximate gradient evaluations in :math:`\mathcal{O}(n \log n)` time.

* **Inference (Transform) Complexity**: :math:`\text{N/A}` *(Transductive)*
  
  * **Critical Architectural Limitation**: t-SNE is a transductive, non-parametric manifold
    mapping. It optimizes low-dimensional coordinates directly for the training instances
    without learning a parametric projection function :math:`f: \mathbb{R}^m \to \mathbb{R}^2`.
  * New unseen query points cannot be projected using an inference call. Adding new points
    requires either refitting the entire dataset from scratch or training an auxiliary
    neural network (Parametric t-SNE) to approximate the embedding surface.

10. K-Means Clustering: Resolving Query Complexity
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

K-Means partitions unlabeled observations into :math:`k` spatial clusters by minimizing
within-cluster sum of squares (inertia) using Lloyd's iterative expectation-maximization algorithm.

* **Training (Fit) Complexity**: :math:`\mathcal{O}(i \cdot k \cdot n \cdot m)`
  
  * In each of the :math:`i` iterations until convergence, the algorithm performs two steps:
    
    1. **Assignment**: Computes Euclidean distance from all :math:`n` points to all :math:`k`
       centroids in :math:`m` dimensions (:math:`\mathcal{O}(k \cdot n \cdot m)`).
    2. **Update**: Recomputes the arithmetic centroid means for all :math:`k` clusters
       (:math:`\mathcal{O}(n \cdot m)`).
  * Total fitting time scales linearly with sample size :math:`n`, cluster count :math:`k`,
    and feature dimensionality :math:`m`.

* **Inference (Assigning Unseen Query Point to Nearest Cluster)**: :math:`\mathcal{O}(k \cdot m)`
  
  * Given a new observation :math:`\mathbf{x} \in \mathbb{R}^m`, the model must assign it to the
    closest cluster centroid :math:`\boldsymbol{\mu}_j`:
    
    .. math::
    
       \hat{k} = \operatorname{argmin}_{j \in \{1, \dots, k\}} \|\mathbf{x} - \boldsymbol{\mu}_j\|^2
  
  * Calculating the squared Euclidean distance to one :math:`m`-dimensional centroid requires
    :math:`m` subtractions and multiplications. Evaluating all :math:`k` centroids requires
    exactly :math:`k \times \mathcal{O}(m) = \mathcal{O}(k \cdot m)` operations.
  * *Takeaway*: Inference complexity for K-Means is completely independent of training set size
    :math:`n`. Once cluster centroids are frozen, assigning new points in production is
    exceptionally fast (e.g., :math:`k=10, m=50 \implies 500` floating-point operations).

---

Training vs. Inference Architecture
-----------------------------------

The following architectural flow diagram illustrates how computational resources and
runtime budgets differ between the offline parameter fitting phase and online serving
gateways:

.. figure:: ../assets/ml-training-vs-inference-complexity.svg
   :alt: Architectural comparison illustrating offline batch model training workflows versus online real-time inference serving pipelines and latency SLAs.
   :align: center
   :width: 100%
   :class: topic-infographic

   Offline training pipelines optimize parameters over full datasets, while serialized model artifacts enable streamlined sub-10ms scoring during online inference.

Production Serving and Latency Budgets
--------------------------------------

When deploying machine learning models into production systems, latency requirements
dictate model selection:

.. list-table:: Production Latency Tier Profiles
   :header-rows: 1
   :widths: 20 25 30 25

   * - Latency Tier
     - SLA Target
     - Target Use Cases
     - Recommended Algorithms
   * - **Ultra-Low Latency**
     - :math:`< 2\text{ms}`
     - High-frequency trading, ad bidding, fraud gateway interception
     - Linear Regression, Logistic Regression, Shallow Trees (:math:`d \le 6`)
   * - **Real-Time Interactive**
     - :math:`5\text{ms} - 25\text{ms}`
     - Search ranking, recommendations, checkout risk scoring
     - Random Forest (:math:`n_{\text{trees}} \le 100`), LightGBM / XGBoost, K-Means (:math:`k \le 50`)
   * - **Near-Real-Time**
     - :math:`50\text{ms} - 250\text{ms}`
     - Document categorization, customer support intent classification
     - Kernel SVM (small :math:`n_{\text{sv}}`), PCA + Logistic Regression, Naive Bayes
   * - **Batch Scoring**
     - Seconds to Hours
     - Nightly customer churn scoring, sales forecasting, cohort clustering
     - Large Ensemble Ensembles, High-Dimensional KNN (via FAISS index), t-SNE refitting

Benchmarking Training vs. Inference in Python
---------------------------------------------

The following script benchmarks empirical training time and single-sample inference
latency across Linear Regression, Decision Trees, Random Forest, and K-Nearest Neighbors
using ``scikit-learn`` and Python's ``timeit`` module:

.. code-block:: python

   import time
   import numpy as np
   from sklearn.datasets import make_classification
   from sklearn.linear_model import LogisticRegression
   from sklearn.tree import DecisionTreeClassifier
   from sklearn.ensemble import RandomForestClassifier
   from sklearn.neighbors import KNeighborsClassifier

   # Generate a benchmark dataset: 50,000 samples and 30 features
   n_samples = 50_000
   n_features = 30
   X, y = make_classification(
       n_samples=n_samples,
       n_features=n_features,
       n_informative=20,
       random_state=42,
   )

   single_query = X[0:1]  # Shape: (1, 30)

   models = {
       "Logistic Regression (Eager O(m))": LogisticRegression(max_iter=200),
       "Decision Tree (Eager O(d))": DecisionTreeClassifier(max_depth=12),
       "Random Forest (Ensemble O(n_trees*d))": RandomForestClassifier(n_estimators=100, max_depth=12, random_state=42),
       "K-Nearest Neighbors (Lazy O(nm))": KNeighborsClassifier(n_neighbors=5, algorithm="brute"),
   }

   print(f"Benchmark: n={n_samples:,} samples, m={n_features} features\n" + "=" * 60)

   for name, clf in models.items():
       # Measure Training (Fit) Latency
       t_start = time.perf_counter()
       clf.fit(X, y)
       fit_duration_ms = (time.perf_counter() - t_start) * 1000

       # Measure Single-Sample Inference (Predict) Latency (Averaged over 500 runs)
       n_runs = 500
       t_start = time.perf_counter()
       for _ in range(n_runs):
           _ = clf.predict(single_query)
       predict_duration_us = ((time.perf_counter() - t_start) / n_runs) * 1_000_000

       print(f"{name:40s} | Fit: {fit_duration_ms:8.2f} ms | Predict: {predict_duration_us:6.1f} µs")

**Expected Benchmark Observations**:

1. **Logistic Regression & Decision Trees**: Fit runs in tens of milliseconds, while
   prediction requires mere microseconds (:math:`< 50\,\mu\text{s}`).
2. **Random Forest**: Training scales with tree count (:math:`100\times`), and inference
   requires evaluating 100 paths (:math:`\approx 1,200\,\mu\text{s}` or :math:`1.2\,\text{ms}`).
3. **K-Nearest Neighbors**: Fit is virtually instantaneous (:math:`< 1\,\text{ms}` lazy pointer
   storage), but single-query prediction requires scanning all 50,000 points, consuming
   :math:`\approx 15,000\,\mu\text{s}` (:math:`15\,\text{ms}`)—**hundreds of times slower**
   than eager parametric models.

---

Related Topics
--------------

- :ref:`core-machine-learning-algorithms`: Foundational mathematical formulations and infographics for classical algorithms.
- :ref:`supervised-learning`: In-depth classification and regression workflows, loss functions, and scikit-learn guides.
- :ref:`unsupervised-learning`: Clustering diagnostics, PCA variance ratios, and manifold embedding principles.
- :ref:`machine-learning-model-development`: Cross-validation splits, leakage prevention, and model complexity curves.
- :doc:`Machine Learning and MLOps Fundamentals for DevOps <../../devops/machine_learning_for_devops>`: Production inference microservices, GPU sizing, and model registry lifecycle.
