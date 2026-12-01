.. _machine-learning:

Machine Learning
================

Overview
--------

Machine learning (ML) uses data and algorithms to build models that perform a
task, such as predicting an outcome or discovering structural patterns in a dataset.
A model learns patterns from examples; its usefulness depends on the analytical
question, the quality and representativeness of its data, and objective evaluation
on data it did not fit.

Start with the learning paradigms, then study data preparation, model
development, and evaluation. For metric selection and interpretation, see
:doc:`Evaluate Predictive Models <../model_evaluation>`. Later guides cover
core algorithms, ensembles, recommendation workflows, and computational
trade-offs with focused visual infographics.

Learning Path
-------------

.. toctree::
   :maxdepth: 1
   :caption: Machine Learning Topics

   fundamentals
   supervised_learning
   unsupervised_learning
   data_and_model_training
   model_development
   ensemble_learning
   collaborative_filtering
   time_complexity

.. contents:: Table of Contents
   :local:
   :depth: 2

---

.. _core-machine-learning-algorithms:

Core Machine Learning Algorithms
--------------------------------

While modern machine learning encompasses deep neural networks and large language
models, foundational classical algorithms establish the core geometric, probabilistic,
and ensemble paradigms of the field. Mastering these algorithms provides the intuition
required to select appropriate baselines, diagnose bias-variance trade-offs, and design
end-to-end predictive pipelines.

.. figure:: ../assets/machine-learning-foundational-formulas.svg
   :alt: Master infographic of foundational machine learning formulas and geometric landscapes across nine core classical algorithms.
   :align: center
   :width: 100%
   :class: topic-infographic

   Foundational Machine Learning Formulas & Geometric Landscapes: Mathematical formulations, probabilistic topologies, and decision spaces across core classical models.

1. Linear Regression
~~~~~~~~~~~~~~~~~~~~

Linear Regression models the relationship between continuous input features
:math:`X` and a continuous scalar target :math:`y` as an optimal linear combination
of feature weights and intercept bias:

.. math::

   \hat{y} = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_p x_p = X\beta

.. figure:: ../assets/core-ml-linear-regression.svg
   :alt: Linear Regression infographic showing fitted line through scatter points minimizing vertical ordinary least squares residuals.
   :align: center
   :width: 100%
   :class: topic-infographic

   Linear Regression fits an optimal continuous hyperplane by minimizing vertical Ordinary Least Squares (OLS) residual distances.

* **Core Mechanism**: Fits a straight line (in 2D) or multidimensional hyperplane that
  minimizes the Residual Sum of Squares (RSS) between observed targets :math:`y_i`
  and predicted values :math:`\hat{y}_i` via Ordinary Least Squares (OLS).
* **Geometric Intuition**: Finds the hyperplane that minimizes the vertical squared
  distances (residuals :math:`e_i = y_i - \hat{y}_i`) of all data points.
* **Core Assumptions**: Assumes linear relationships, independent observations,
  constant residual variance (homoscedasticity), and normally distributed errors.
* **Primary Use Cases**: Real estate price estimation, demand forecasting, latency
  projections, and sales trend modeling.
* **Deep Dive Guide**: See :ref:`linear-regression` for the closed-form normal
  equation, Gauss-Markov theorem, gradient descent optimization, and scikit-learn
  examples.

2. Logistic Regression
~~~~~~~~~~~~~~~~~~~~~~

Despite its regression name, Logistic Regression is the standard baseline algorithm
for **binary and multinomial classification**. It transforms a continuous linear
score :math:`z = \mathbf{w}^T \mathbf{x} + b` into a calibrated probability
:math:`P(y=1|\mathbf{x}) \in [0, 1]` via the standard logistic (sigmoid) activation
function:

.. math::

   P(y=1|\mathbf{x}) = \sigma(z) = \frac{1}{1 + e^{-z}} = \frac{1}{1 + e^{-(\mathbf{w}^T \mathbf{x} + b)}}

.. figure:: ../assets/core-ml-logistic-regression.svg
   :alt: Logistic Regression infographic showing sigmoid S-curve probability mapping between 0 and 1 with decision threshold boundary at 0.5.
   :align: center
   :width: 100%
   :class: topic-infographic

   Logistic Regression maps linear log-odds scores into calibrated class probabilities via the non-linear sigmoid S-curve.

* **Core Mechanism**: Optimizes model weights by minimizing log-loss (binary
  cross-entropy) via gradient ascent on the log-likelihood function.
* **Geometric Intuition**: The decision boundary corresponds to the linear hyperplane
  where :math:`z = 0`, producing a predicted probability of exactly :math:`P = 0.5`.
  Shifting the threshold :math:`\tau` enables tuning the balance between precision
  and recall.
* **Core Advantages**: Generates well-calibrated probabilities, requires minimal
  computational overhead, and provides readily interpretable odds ratios (:math:`e^{\beta_j}`).
* **Primary Use Cases**: Email spam classification, customer churn prediction, credit
  default estimation, and disease diagnosis.
* **Deep Dive Guide**: See :ref:`logistic-regression` for log-odds derivations,
  regularization penalties (:math:`L_1` / :math:`L_2`), and ROC-AUC threshold tuning.

3. Decision Trees
~~~~~~~~~~~~~~~~~

Decision Trees are non-parametric supervised algorithms that recursively partition
the feature space into rectangular subsets using hierarchical, feature-based yes/no
threshold splits:

.. math::

   \Delta I = I(D) - \left( \frac{|D_{\text{left}}|}{|D|} I(D_{\text{left}}) + \frac{|D_{\text{right}}|}{|D|} I(D_{\text{right}}) \right)

.. figure:: ../assets/core-ml-decision-trees.svg
   :alt: Decision Trees infographic showing hierarchical feature-based yes/no splits terminating in homogeneous leaf outcome subsets.
   :align: center
   :width: 100%
   :class: topic-infographic

   Decision Trees recursively partition the feature space into homogeneous leaf subsets using auditable orthogonal decision rules.

* **Core Mechanism**: At each internal node, the algorithm evaluates all candidate
  features and split thresholds to maximize purity gain :math:`\Delta I`, measured
  using **Gini Impurity** or **Information Entropy** for classification, or Mean
  Squared Error (MSE) variance reduction for regression.
* **Geometric Intuition**: Slices the input domain using axis-orthogonal boundaries,
  forming a piecewise-constant decision surface where each leaf node represents a
  homogeneous region.
* **Core Advantages**: White-box interpretability; natively handles mixed continuous
  and categorical data without feature normalization or scaling.
* **Key Limitation**: High variance; unconstrained trees easily memorize training noise
  and overfit without hyperparameter controls (such as ``max_depth`` and ``min_samples_leaf``).
* **Deep Dive Guide**: See :ref:`decision-trees` for split mechanics (CART algorithm),
  cost-complexity pruning, and scikit-learn tree visualization.

4. Random Forest
~~~~~~~~~~~~~~~~

Random Forest is an ensemble learning method that constructs a large collection
of decorrelated decision trees (:math:`B` estimators) using **bootstrap aggregating
(bagging)** and random feature subset selection:

.. math::

   \hat{y}_{\text{ensemble}} = \operatorname{mode}\left( \{ T_b(\mathbf{x}) \}_{b=1}^B \right) \quad \text{(classification)} \qquad \text{or} \qquad \hat{y}_{\text{ensemble}} = \frac{1}{B} \sum_{b=1}^B T_b(\mathbf{x}) \quad \text{(regression)}

.. figure:: ../assets/core-ml-random-forest.svg
   :alt: Random Forest infographic showing multiple bootstrap trees feeding individual predictions into a consensus voting aggregator.
   :align: center
   :width: 100%
   :class: topic-infographic

   Random Forest decorrelates multiple decision trees via row and feature bagging, aggregating predictions through majority voting.

* **Core Mechanism**: Combines two randomization techniques: *row bagging*
  (each tree trains on a distinct bootstrap sample drawn with replacement) and
  *feature bagging* (at each candidate split, only a random subset of :math:`m \approx \sqrt{p}`
  features is evaluated, preventing dominant features from correlating all trees).
* **Geometric Intuition**: Averages the sharp orthogonal boundaries of multiple
  trees into smooth, highly expressive non-linear decision contours.
* **Core Advantages**: Drastically reduces variance without increasing bias; provides
  reliable out-of-bag (OOB) error estimates and robust Gini feature importance rankings.
* **Primary Use Cases**: Production tabular benchmarks, fraud scoring, genomics, and
  churn risk analysis.
* **Deep Dive Guide**: See :ref:`random-forests` for ensemble variance reduction math,
  parallel tree training (``n_jobs=-1``), and hyperparameter tuning.

5. Support Vector Machine (SVM)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Support Vector Machines find an optimal separating hyperplane that maximizes the
geometric margin :math:`\frac{2}{\|\mathbf{w}\|}` between distinct classes in the feature
space:

.. math::

   \min_{\mathbf{w}, b} \frac{1}{2} \|\mathbf{w}\|^2 + C \sum_{i=1}^m \xi_i \quad \text{subject to} \quad y_i (\mathbf{w}^T \mathbf{x}_i + b) \ge 1 - \xi_i

.. figure:: ../assets/core-ml-support-vector-machine.svg
   :alt: Support Vector Machine infographic showing maximum-margin separating hyperplane and boundary-defining support vectors.
   :align: center
   :width: 100%
   :class: topic-infographic

   Support Vector Machines find an optimal separating hyperplane that maximizes the geometric margin between boundary support vectors.

* **Core Mechanism**: Formulates classification as a convex quadratic programming
  optimization. Points lying directly on the margin boundaries are called **support
  vectors**; all other points can be modified or removed without altering the decision
  boundary.
* **The Kernel Trick**: When classes are linearly inseparable in the original space,
  SVM projects inputs into higher-dimensional space using kernel functions (such as
  the Radial Basis Function / Gaussian RBF :math:`K(\mathbf{x}, \mathbf{z}) = \exp(-\gamma \|\mathbf{x} - \mathbf{z}\|^2)`),
  allowing linear separation without explicitly computing high-dimensional coordinates.
* **Core Advantages**: Highly effective in high-dimensional domains (e.g., text and gene
  expression); memory efficient because only the subset of support vectors defines the model.
* **Primary Use Cases**: Bioinformatics, text categorization, image classification,
  and handwriting recognition.
* **Deep Dive Guide**: See :ref:`support-vector-machines` for soft-margin slack
  variables (:math:`C`), dual formulation, and kernel parameter selection.

6. K-Nearest Neighbors (KNN)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

K-Nearest Neighbors is an **instance-based, non-parametric, lazy learning** algorithm.
It does not learn explicit parameters during a dedicated training phase; instead, it
stores all training instances in memory and performs computation on demand during
inference:

.. math::

   d(\mathbf{u}, \mathbf{v}) = \sqrt{\sum_{j=1}^p (u_j - v_j)^2} \qquad \hat{y} = \operatorname{argmax}_{c} \sum_{i \in \mathcal{N}_k(\mathbf{x})} I(y_i = c)

.. figure:: ../assets/core-ml-k-nearest-neighbors.svg
   :alt: K-Nearest Neighbors infographic showing query point star inside circular metric neighborhood radius with majority class voting.
   :align: center
   :width: 100%
   :class: topic-infographic

   K-Nearest Neighbors predicts query outcomes by calculating Euclidean distances to training examples and executing neighborhood voting.

* **Core Mechanism**: Given an unlabelled query point :math:`\mathbf{x}`, KNN calculates
  the distance (typically Euclidean or Manhattan) to all stored training instances,
  identifies the :math:`k` closest neighbors :math:`\mathcal{N}_k(\mathbf{x})`, and
  assigns the majority class vote (or distance-weighted average for regression).
* **Geometric Intuition**: Partitions the feature space into Voronoi cells where local
  neighborhood density determines class membership.
* **Key Vulnerability**: The **curse of dimensionality** causes distances between points
  to become uniform in high-dimensional spaces, degrading neighborhood discrimination.
  Furthermore, features must be normalized or standardized to prevent large-scale
  attributes from dominating distances.
* **Primary Use Cases**: Product recommendation engines, similarity matching, local
  anomaly detection, and spatial interpolation.
* **Deep Dive Guide**: See :ref:`k-nearest-neighbors` for spatial indexing (KD-Trees
  and BallTrees), optimal :math:`k` hyperparameter tuning, and distance metric choices.

7. Naive Bayes
~~~~~~~~~~~~~~

Naive Bayes is a family of **generative probabilistic classifiers** founded on
Bayes' Theorem with the foundational assumption of conditional feature independence
given the class label:

.. math::

   P(C_k \mid \mathbf{x}) \propto P(C_k) \prod_{j=1}^p P(x_j \mid C_k) \qquad \hat{y} = \operatorname{argmax}_{C_k} P(C_k) \prod_{j=1}^p P(x_j \mid C_k)

.. figure:: ../assets/core-ml-naive-bayes.svg
   :alt: Naive Bayes infographic showing feature likelihood decomposition, central probabilistic engine, and MAP class decision rule.
   :align: center
   :width: 100%
   :class: topic-infographic

   Naive Bayes models class-conditional feature distributions independently, predicting the maximum a posteriori (MAP) class.

* **Core Mechanism**: Computes the posterior probability of each candidate class by
  multiplying the class prior :math:`P(C_k)` by the product of individual feature
  likelihoods :math:`P(x_j \mid C_k)`. Zero-frequency issues are resolved using
  additive Laplace smoothing (:math:`\alpha = 1.0`).
* **Geometric Intuition**: In Gaussian Naive Bayes, each class is modeled as an
  axis-aligned multidimensional Gaussian ellipsoid with zero off-diagonal covariance.
* **Core Strengths**: Extremely fast :math:`O(N \cdot d)` training in a single pass;
  scales effortlessly to high-dimensional sparse text vectors; immune to the curse of
  dimensionality that impairs distance-based algorithms.
* **Primary Use Cases**: Email spam filtering, sentiment analysis, document topic
  tagging, and real-time news classification.
* **Deep Dive Guide**: See :ref:`naive-bayes` for Gaussian, Multinomial, and
  Bernoulli variants, Laplace smoothing formulations, and scikit-learn pipelines.

8. Gradient Boosting
~~~~~~~~~~~~~~~~~~~~

Gradient Boosting is an **additive ensemble algorithm** that constructs a sequence
of weak prediction models (typically shallow decision trees) stagewise, optimizing
an arbitrary differentiable loss function via functional gradient descent:

.. math::

   F_M(\mathbf{x}) = F_0(\mathbf{x}) + \sum_{m=1}^M \eta h_m(\mathbf{x}) \qquad r_{im} = -\left[\frac{\partial L(y_i, F(\mathbf{x}_i))}{\partial F(\mathbf{x}_i)}\right]_{F=F_{m-1}}

.. figure:: ../assets/core-ml-gradient-boosting.svg
   :alt: Gradient Boosting infographic showing stagewise tree addition, residual fitting, and loss function descent towards optimal convergence.
   :align: center
   :width: 100%
   :class: topic-infographic

   Gradient Boosting sequentially trains weak trees to predict pseudo-residuals, minimizing loss through additive functional gradient descent.

* **Core Mechanism**: Iteratively evaluates ensemble errors, calculates the negative
  gradient (pseudo-residuals) of the loss function, and trains a new shallow tree
  :math:`h_m(\mathbf{x})` to fit those residuals, scaled by shrinkage learning rate
  :math:`\eta \in (0, 1]`.
* **Geometric Intuition**: Performs gradient descent in function space, taking
  successive steps down the empirical loss surface to carve complex non-linear
  decision surfaces.
* **Core Strengths**: Consistently achieves state-of-the-art predictive performance
  on tabular and structured datasets; natively supports custom differentiable losses
  (Huber, quantile, cross-entropy); handles mixed feature types and missing values.
* **Primary Use Cases**: Click-through rate (CTR) prediction, customer churn modeling,
  financial credit scoring, and search ranking.
* **Deep Dive Guide**: See :ref:`gradient-boosting` for shrinkage regularization,
  stochastic subsampling, and modern implementations (LightGBM, XGBoost, CatBoost).

9. K-Means Clustering
~~~~~~~~~~~~~~~~~~~~~

K-Means is an **unsupervised partition-based clustering** algorithm that groups
:math:`n` unlabeled observations into :math:`K` distinct clusters based on geometric
similarity, minimizing the Within-Cluster Sum of Squares (WCSS / inertia):

.. math::

   J = \sum_{k=1}^K \sum_{\mathbf{x} \in S_k} \|\mathbf{x} - \boldsymbol{\mu}_k\|^2

.. figure:: ../assets/core-ml-k-means-clustering.svg
   :alt: K-Means Clustering infographic showing K=3 unlabeled clusters with iteratively converging centroid means and Voronoi partition boundaries.
   :align: center
   :width: 100%
   :class: topic-infographic

   K-Means Clustering partitions unlabeled data into K spatial clusters by iteratively recomputing centroid means until convergence.

* **Core Mechanism**: Executes Lloyd's iterative expectation-maximization algorithm
  across two alternating phases until convergence: *assignment* (allocating each
  observation :math:`\mathbf{x}_i` to its nearest centroid :math:`\boldsymbol{\mu}_k`)
  and *update* (recomputing each centroid :math:`\boldsymbol{\mu}_k = \frac{1}{|S_k|} \sum_{\mathbf{x} \in S_k} \mathbf{x}`
  as the arithmetic mean of all points assigned to that cluster).
* **Geometric Intuition**: Partitions unlabeled Euclidean space into :math:`K` convex
  Voronoi polyhedra around cluster center seeds.
* **Practical Considerations**: Sensitive to initial centroid placement (mitigated
  by :math:`k`-means++ initialization) and outliers. The user must specify :math:`K`
  in advance using diagnostic tools such as the Elbow method or Silhouette score.
* **Primary Use Cases**: Customer market segmentation, document clustering, image
  color palette quantization, and exploratory data profiling.
* **Deep Dive Guide**: See :ref:`k-means-clustering` for Lloyd's convergence proof,
  inertia plots, silhouette coefficients, and pipeline integration.

10. Perceptron
~~~~~~~~~~~~~~

The Perceptron is the foundational supervised learning algorithm for binary
classification. It computes a linear weighted sum of features and applies a hard
step activation function, updating its weights dynamically upon classification errors:

.. math::

   f(\mathbf{x}) = \operatorname{sign}\left( \sum_{j=1}^p w_j x_j + w_0 \right) = \operatorname{sign}(\mathbf{w}^T \mathbf{x} + w_0)

.. figure:: ../assets/core-ml-perceptron.svg
   :alt: Perceptron infographic showing linear separating hyperplane, weight vector, positive and negative class points, and misclassified error updates.
   :align: center
   :width: 100%
   :class: topic-infographic

   The Perceptron iteratively adjusts its linear separating hyperplane upon classification errors until convergence.

* **Core Mechanism**: Implements an online, mistake-driven update rule. When an observation
  is misclassified (:math:`y_i \ne \hat{y}_i`), weights are updated via
  :math:`\mathbf{w} \leftarrow \mathbf{w} + \eta (y_i - \hat{y}_i) \mathbf{x}_i`.
* **Novikoff's Bound**: If data is linearly separable by margin :math:`\gamma`,
  convergence is mathematically guaranteed in at most :math:`k \le (R / \gamma)^2` mistakes.
* **Core Strengths**: Fast online streaming training; extremely lightweight :math:`O(p)`
  single-dot-product inference.
* **Key Limitation**: Fails on non-linearly separable datasets (the classic XOR problem),
  which motivated multilayer neural networks with non-linear activations.
* **Deep Dive Guide**: See :ref:`perceptron` for Novikoff's theorem proof, geometric
  rotation mechanics, and scikit-learn pipelines.

11. Neural Networks (Multilayer Perceptrons)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Neural Networks (or Multilayer Perceptrons, MLPs) compose layers of artificial
neurons, alternating between affine linear combinations and non-linear activation
functions to learn arbitrary continuous representations:

.. math::

   f(\mathbf{x}) = \sigma\left( \mathbf{w}^T \mathbf{x} + w_0 \right) \qquad \mathbf{a}^{(l)} = \sigma\left( \mathbf{W}^{(l)} \mathbf{a}^{(l-1)} + \mathbf{b}^{(l)} \right)

.. figure:: ../assets/core-ml-neural-network.svg
   :alt: Neural Networks infographic showing feedforward multi-layer topology, synaptic weight connections, and forward signal activation flow.
   :align: center
   :width: 100%
   :class: topic-infographic

   Neural networks compose layered linear transformations with non-linear activation functions to approximate complex non-linear manifolds.

* **Core Mechanism**: Propagates signals forward through hidden layers applying non-linear
  activations (such as ReLU, GELU, or Sigmoid), and trains weights backward via
  the **backpropagation** algorithm using the chain rule of calculus.
* **Universal Approximation**: By Cybenko's theorem, a feedforward network with a
  single non-linear hidden layer can approximate any continuous function on compact subsets of :math:`\mathbb{R}^n`.
* **Core Strengths**: Unsurpassed representation learning on high-dimensional perception
  tasks (computer vision, speech, NLP) and complex non-linear feature interactions.
* **Key Considerations**: Requires larger training datasets and GPU resources than
  shallow baselines; uninterpretable black-box weights require post-hoc explainability tools.
* **Deep Dive Guide**: See :ref:`neural-networks` for backpropagation derivations,
  activation comparisons, and scikit-learn ``MLPClassifier`` implementations.

**Connection to language models.** A multiclass classifier can apply softmax to
its class logits to estimate a distribution over labels. A decoder-only language
model uses a Transformer to produce logits over its vocabulary for the next
token, then appends the selected token to its context and predicts again. The
output pattern is related, while the architecture and prediction target differ.
For tokenization and the full autoregressive pipeline, see
:doc:`Generative AI and LLM Foundations <../../ai/llm_foundations>`.

.. figure:: ../assets/neural-network-to-next-token.svg
   :alt: Two neural prediction paths compared: an MLP maps numeric features to class logits, softmax probabilities, and a class; a decoder Transformer maps context tokens to vocabulary logits, next-token probabilities, and a selected token that is appended before repeating.
   :align: center
   :width: 100%
   :class: topic-infographic

   Classification and autoregressive language modeling share a scores-to-probabilities pattern, but use different architectures and output spaces.

12. Principal Component Analysis (PCA)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Principal Component Analysis is the foundational **unsupervised linear dimensionality
reduction** algorithm. It transforms correlated input variables into an orthogonal
subspace of variance-maximizing principal components:

.. math::

   \mathbf{C} \mathbf{v}_j = \lambda_j \mathbf{v}_j \qquad \mathbf{Z} = (\mathbf{X} - \boldsymbol{\mu}) \mathbf{W}_k

.. figure:: ../assets/core-ml-principal-components.svg
   :alt: Principal Component Analysis infographic showing 3D point cloud projected onto orthogonal variance-maximizing eigenvectors PC1 and PC2.
   :align: center
   :width: 100%
   :class: topic-infographic

   PCA projects high-dimensional observations onto orthogonal principal axes to maximize explained variance and eliminate feature correlation.

* **Core Mechanism**: Computes the sample covariance matrix :math:`\mathbf{C} = \frac{1}{n-1}\tilde{\mathbf{X}}^T\tilde{\mathbf{X}}`
  (or applies thin SVD directly to centered data), ranks orthogonal eigenvectors by
  variance magnitude :math:`\lambda_j`, and projects data onto the top :math:`k` components.
* **Geometric Intuition**: Rotates coordinate axes to align with the natural variance
  axes of the multidimensional data ellipsoid, minimizing orthogonal reconstruction error.
* **Core Strengths**: Completely eliminates multicollinearity; dramatically compresses
  storage and inference latency; enables 2D/3D visual exploratory data analysis.
* **Key Consideration**: Features must be standardized; components are linear combinations
  of all raw attributes and lack direct single-feature physical interpretability.
* **Deep Dive Guide**: See :ref:`principal-component-analysis` for SVD equivalence,
  Scree plots, cumulative variance heuristics, and pipeline integration.

13. Gradient Descent Optimization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Gradient Descent is the universal **first-order iterative optimization engine**
that powers parameter estimation across linear regression, logistic regression,
support vector machines, and deep neural networks:

.. math::

   \boldsymbol{\theta}_{t+1} = \boldsymbol{\theta}_t - \alpha \nabla_\theta L(\boldsymbol{\theta}_t) = \boldsymbol{\theta}_t - \frac{\alpha}{n} \sum_{i=1}^n (h_\theta(\mathbf{x}_i) - y_i) \nabla_\theta h(\mathbf{x}_i)

.. figure:: ../assets/core-ml-gradient-descent.svg
   :alt: Gradient Descent infographic showing elliptical loss contours, starting point, and step trajectory descending downhill toward the global minimum.
   :align: center
   :width: 100%
   :class: topic-infographic

   Gradient Descent iteratively steps parameter vectors in the direction of steepest negative loss gradient toward the optimal minimum.

* **Core Mechanism**: Computes the gradient (vector of partial derivatives) of an objective
  loss function :math:`L(\boldsymbol{\theta})` and updates parameters in the opposite
  (steepest downhill) direction scaled by learning rate :math:`\alpha > 0`.
* **Geometric Intuition**: Navigates the multidimensional loss landscape, stepping
  perpendicularly across loss contour lines toward the global or local minimum.
* **Variants**: Compares *Batch GD* (exact loss over all :math:`N` examples),
  *Stochastic GD* (noisy, fast updates per individual sample), and *Mini-batch GD*
  (vectorized GPU batches balancing speed with stability).
* **Key Considerations**: Sensitive to learning rate choice (too large diverges,
  too small stalls); modern implementations employ adaptive momentum algorithms (AdamW).
* **Deep Dive Guide**: See :ref:`gradient-descent` for loss surface intuition,
  learning rate dynamics, vectorized NumPy code, and convergence criteria.

---

Algorithmic Trade-off and Selection Matrix
------------------------------------------

Selecting the appropriate algorithm requires matching the analytical task, data
scale, interpretability requirements, and feature distributions:

.. list-table:: Core Machine Learning Algorithms Comparison
   :header-rows: 1
   :widths: 16 14 14 26 15 15

   * - Algorithm
     - Paradigm
     - Task Type
     - Core Mechanism
     - Primary Strengths
     - Canonical Guide
   * - **Linear Regression**
     - Supervised
     - Regression
     - Ordinary Least Squares residual minimization
     - Analytical solution, exact coefficients, fast inference
     - :ref:`linear-regression`
   * - **Logistic Regression**
     - Supervised
     - Classification
     - Sigmoid probability mapping with log-loss optimization
     - Calibrated probabilities, fast training, baseline benchmark
     - :ref:`logistic-regression`
   * - **Decision Trees**
     - Supervised
     - Both
     - Recursive orthogonal yes/no feature splitting
     - Highly interpretable, no feature scaling needed, handles non-linearities
     - :ref:`decision-trees`
   * - **Random Forest**
     - Supervised
     - Both
     - Bootstrap aggregating (bagging) of decorrelated trees
     - Low variance, robust against noise, top tabular benchmark
     - :ref:`random-forests`
   * - **Support Vector Machine**
     - Supervised
     - Both
     - Maximum-margin separating hyperplane with kernel trick
     - Effective in high dimensions, convex loss, memory efficient
     - :ref:`support-vector-machines`
   * - **K-Nearest Neighbors**
     - Supervised
     - Both
     - Instance-based metric neighborhood voting
     - Zero training phase, intuitive, models irregular decision surfaces
     - :ref:`k-nearest-neighbors`
   * - **Naive Bayes**
     - Supervised
     - Classification
     - Bayes' Theorem with conditional feature independence decomposition
     - Ultra-fast :math:`O(N \cdot d)` training, high-dimensional text baseline
     - :ref:`naive-bayes`
   * - **Gradient Boosting**
     - Supervised
     - Both
     - Sequential additive decision trees fitting pseudo-residual gradients
     - State-of-the-art tabular accuracy, flexible differentiable loss
     - :ref:`gradient-boosting`
   * - **Ensemble Learning**
     - Multiple model families
     - Classification, regression, or ranking
     - Combines independent, sequential, or stacked model predictions
     - Can improve robustness when component errors differ
     - :doc:`Ensemble Learning <ensemble_learning>`
   * - **K-Means Clustering**
     - Unsupervised
     - Clustering
     - Iterative centroid expectation-maximization (Lloyd's WCSS)
     - Fast :math:`O(n \cdot K \cdot d \cdot i)`, discovers latent structure
     - :ref:`k-means-clustering`
   * - **Perceptron**
     - Supervised
     - Classification
     - Linear threshold unit with mistake-driven online update rule
     - Fast online learning, :math:`O(p)` inference, Novikoff convergence bound
     - :ref:`perceptron`
   * - **Neural Networks (MLP)**
     - Supervised
     - Both
     - Hierarchical affine projections with non-linear activation layers
     - Universal approximation, learns rich non-linear representations
     - :ref:`neural-networks`
   * - **Principal Component Analysis**
     - Unsupervised
     - Dimensionality Reduction
     - Covariance eigendecomposition & SVD variance projection
     - Removes multicollinearity, data compression, 2D/3D visualization
     - :ref:`principal-component-analysis`
   * - **Collaborative Filtering**
     - Recommendation
     - Ranking or rating prediction
     - Learns from user-item interaction patterns
     - Personalizes results without requiring item descriptions
     - :doc:`Collaborative Filtering <collaborative_filtering>`
   * - **Gradient Descent**
     - Optimization
     - Parameter Optimization
     - First-order negative loss gradient iterative stepping
     - Scalable general engine for training neural nets and regressions
     - :ref:`gradient-descent`

.. note::

   **Computational Time Complexity and Serving SLAs**:
   For complete asymptotic Big-O derivations comparing offline training time
   against real-time inference latency across these models (as well as Random Forest,
   Naive Bayes, PCA, and t-SNE), see :ref:`machine-learning-time-complexity`.

---

Choose a Learning Paradigm
--------------------------

.. list-table:: Common machine learning tasks
   :header-rows: 1
   :widths: 18 28 27 27

   * - Paradigm
     - Available examples
     - Typical goal
     - Example
   * - **Supervised learning**
     - Inputs with known target labels
     - Predict a category or numeric value for new inputs
     - Detect spam; estimate delivery time
   * - **Unsupervised learning**
     - Inputs without target labels
     - Describe structure, groups, or associations in the data
     - Segment customers; find items often bought together
   * - **Reinforcement learning**
     - An agent's actions and feedback from an environment
     - Learn a policy that improves cumulative reward
     - Control a simulated system

The choice follows the problem and available evidence. Unsupervised clusters
are not automatically meaningful categories, and an association does not show
that one event causes another.

Prerequisites
-------------

* :doc:`Data Analysis Fundamentals <../data_analysis_fundamentals>` for
  questions, data shapes, and analysis workflow.
* :doc:`Analyze Data with Python and pandas <../python_for_data_analysis>` for
  inspecting and preparing tabular data.

Related Topics
--------------

* :doc:`Evaluate Predictive Models <../model_evaluation>` for metric
  definitions, confusion matrices, and ROC-AUC curves.
* :doc:`The Modern Data Analytics Stack <../index>` for data pipelines and
  analytics architecture.
* :doc:`Machine Learning and MLOps Fundamentals for DevOps <../../devops/machine_learning_for_devops>`
  for GPU memory sizing, batch training checkpointing, and production inference services.

Further Reading
---------------

* `scikit-learn getting started guide <https://scikit-learn.org/stable/getting_started.html>`__
* `scikit-learn user guide <https://scikit-learn.org/stable/user_guide.html>`__
