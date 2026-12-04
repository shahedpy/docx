.. _unsupervised-learning:

Unsupervised Learning: Clustering, Associations, and Reduction
==============================================================

Overview
--------

Unsupervised learning looks for latent structure, natural groupings, and
geometric manifolds in input data without target labels (:math:`y`) supplied for
the task. It is primarily used to explore datasets, uncover customer cohorts,
and produce compact low-dimensional representations. Because no ground-truth
"correct answers" exist, discovered patterns require domain validation and
stability checks before informing decisions.

.. figure:: ../assets/unsupervised-learning-foundations.svg
   :alt: Unsupervised learning foundations infographic showing discovery workflow from unlabeled data (X) to latent insights, comparing clustering into cohort groups with dimensionality reduction for compression and visualization.
   :align: center
   :width: 100%
   :class: topic-infographic

   Unsupervised learning discovers hidden patterns in unlabeled data, primarily through clustering (grouping by similarity) and dimensionality reduction (compressing features while preserving variance).

The Unsupervised Learning Paradigm
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Unlike supervised algorithms that minimize prediction errors against known
labels, unsupervised methods discover geometric or probabilistic topology:

* **Clustering**: Partitions unlabeled observations into distinct subsets or
  density clusters so that items in the same group are more similar to each
  other than to those in other groups (e.g., customer segmentation).
* **Dimensionality Reduction**: Projects high-dimensional feature spaces onto a
  smaller set of informative orthogonal or manifold dimensions while preserving
  as much variance or neighborhood structure as possible (e.g., PCA, t-SNE,
  UMAP).

.. code-block:: python

   from sklearn.cluster import KMeans
   from sklearn.decomposition import PCA

   # 1. Clustering: Partition unlabeled data into K=3 customer cohorts
   kmeans = KMeans(n_clusters=3, random_state=42)
   cluster_labels = kmeans.fit_predict(X)

   # 2. Dimensionality reduction: Compress features to 2D for visualization
   pca = PCA(n_components=2)
   X_2d = pca.fit_transform(X)

Clustering
----------

Clustering assigns examples to groups according to a chosen notion of
similarity or density. Results depend on feature preparation, distance
measure, and algorithm assumptions. For a high-level comparison of K-Means
alongside foundational supervised algorithms, see
:ref:`core-machine-learning-algorithms`.

.. list-table:: Common clustering approaches
   :header-rows: 1
   :widths: 20 31 28 21

   * - Method
     - Basic idea
     - Useful when
     - Watch for
   * - :ref:`K-means <k-means-clustering>`
     - Assigns examples to a chosen number of centroids and reduces
       within-cluster squared distances
     - Clusters are compact and roughly similar in scale
     - Choose the number of clusters; scale features; outliers and elongated
       groups can mislead it
   * - **Hierarchical clustering**
     - Builds a nested tree of merged or divided groups
     - The hierarchy itself is useful or the number of groups is not known in
       advance
     - Linkage and distance choices change the result; large datasets can be
       expensive
   * - **DBSCAN**
     - Connects dense neighborhoods and can mark sparse examples as noise
     - Clusters have irregular shapes and noise points matter
     - Density parameters and varying density can make results difficult to
       choose

There is no single best clustering method or universal meaning for a cluster
label. Use domain knowledge and stability checks alongside internal scores.
The silhouette coefficient compares within-cluster cohesion with separation
from the nearest other cluster; higher values usually indicate clearer
separation under the selected distance, but do not prove practical usefulness.

.. _k-means-clustering:

K-Means Clustering
~~~~~~~~~~~~~~~~~~

K-Means is an unsupervised partition-based algorithm that groups :math:`n` unlabeled
observations into :math:`K` distinct, non-overlapping clusters. Each observation belongs
to the cluster with the nearest centroid (mean vector), minimizing within-cluster
variance.

Key Equations and Mathematical Objective
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The objective of K-Means is to find cluster assignments :math:`C = \{C_1, C_2, \dots, C_K\}`
that minimize the Within-Cluster Sum of Squares (WCSS), also known as inertia:

.. math::

   J = \sum_{i=1}^{K} \sum_{x \in C_i} \|x - \mu_i\|^2

where:

* :math:`K` is the predefined number of clusters.
* :math:`C_i` is the set of data points assigned to cluster :math:`i`.
* :math:`\mu_i` is the geometric centroid (mean coordinate) of cluster :math:`i`.
* :math:`x` represents an individual data point vector in feature space.

During each iteration, the cluster centroid :math:`\mu_i` is updated as the arithmetic
mean of all sample vectors assigned to :math:`C_i`:

.. math::

   \mu_i = \frac{1}{|C_i|} \sum_{x \in C_i} x

where :math:`|C_i|` denotes the number of observations belonging to cluster :math:`i`.

.. legacy-anchor:: when-to-use-k-means

K-Means Use Cases
^^^^^^^^^^^^^^^^^

* When discovering natural, latent groupings in unlabeled numeric data.
* When clusters are roughly spherical, convex, and of comparable variance and scale.
* When working with large datasets where fast :math:`O(n \cdot K \cdot d \cdot \text{iterations})`
  linear scalability is required compared to :math:`O(n^2)` or :math:`O(n^3)` hierarchical methods.

.. figure:: ../assets/k-means-clustering-architecture.svg
   :alt: K-Means clustering architecture and iterative loop: Step 1 sets K and initializes centroids; Step 2 assigns points to nearest centroids; Step 3 updates cluster centroids to sample means; and Step 4 checks convergence until assignments stabilize.
   :align: center
   :width: 100%
   :class: topic-infographic

   K-Means partitions data by alternating between nearest-centroid assignment and centroid mean recalculation until convergence.

.. legacy-anchor:: how-the-algorithm-works-iterative-loop

K-Means Iterative Algorithm
^^^^^^^^^^^^^^^^^^^^^^^^^^^

K-Means executes Lloyd's algorithm through an iterative 4-step convergence cycle:

1. **Choose :math:`K` and initialize centroids**: Select the number of clusters :math:`K`.
   Initialize :math:`K` cluster centroids randomly or using the ``k-means++`` seeding
   heuristic, which spaces out initial centers probabilistically to prevent poor local minima.
2. **Assign points to nearest centroid**: Compute the Euclidean distance between every
   point :math:`x` and each centroid :math:`\mu_i`. Assign :math:`x` to the cluster
   whose center is closest:

   .. math::

      c^{(j)} = \arg\min_{i} \|x^{(j)} - \mu_i\|^2

3. **Update centroids**: Recalculate each centroid :math:`\mu_i` as the arithmetic mean
   of all data points newly assigned to that cluster.
4. **Evaluate convergence**: Repeat steps 2 and 3 until cluster assignments no longer
   change, centroid shifts fall below a tolerance threshold (:math:`\varepsilon`), or the
   maximum iteration limit is reached.

Implementation Example
^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

   import numpy as np
   from sklearn.cluster import KMeans
   from sklearn.datasets import make_blobs

   # Generate synthetic two-dimensional cluster data
   X, _ = make_blobs(n_samples=300, centers=3, cluster_std=0.60, random_state=42)

   # Instantiate and fit K-Means with k-means++ centroid initialization
   kmeans = KMeans(n_clusters=3, init="k-means++", max_iter=300, n_init=10, random_state=42)
   cluster_labels = kmeans.fit_predict(X)

   # Extract final centroids and within-cluster sum of squares (inertia)
   centroids = kmeans.cluster_centers_
   wcss = kmeans.inertia_
   print(f"Cluster centroids:\n{centroids}")
   print(f"Final WCSS (Inertia): {wcss:.2f}")

Association Rule Learning
-------------------------

Association rules describe items that occur together in transaction data. A
rule ``A -> B`` says that transactions containing item set ``A`` also contain
``B`` at some observed rate. The rule is descriptive, not a causal claim or
necessarily a prediction about a future transaction.

* **Support** is the fraction of transactions containing both ``A`` and ``B``.
* **Confidence** is the fraction of transactions containing ``A`` that also
  contain ``B``.
* **Lift** is confidence divided by the overall support of ``B``. A lift above
  1 indicates co-occurrence more often than expected under independence in the
  observed data; it does not establish causality.

Apriori is a classic frequent-itemset algorithm. Association-rule analysis can
support market-basket exploration, but rules should be checked for sample size,
time effects, and usefulness before they inform a product or business action.

Dimensionality Reduction
------------------------

Dimensionality reduction represents data with fewer features. **Feature
selection** keeps a subset of the original features; **feature extraction**
creates new features from them.

* **Principal component analysis (PCA)** projects numeric data onto
  orthogonal directions that capture variance. Scaling may be appropriate when
  features use different units. PCA is unsupervised and can discard variation
  that matters for a target.
* **Truncated singular value decomposition (Truncated SVD)** provides a
  low-rank representation and can work with sparse matrices without centering
  them, which is useful for some text features.
* **t-distributed stochastic neighbor embedding (t-SNE)** is primarily a
  visualization technique for local neighborhoods. Distances between far
  apart groups in a t-SNE plot should not be read as precise global distances.

Linear Discriminant Analysis (LDA) is different: it uses class labels and is a
supervised method, so it does not belong with unsupervised PCA. Any scaling,
feature selection, or projection must be fitted inside the training folds when
it is used in a predictive evaluation; see :doc:`Model Development and
Selection <model_development>`.

.. _principal-component-analysis:

Principal Component Analysis (PCA)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Principal Component Analysis (PCA) is an **unsupervised linear dimensionality
reduction** algorithm. It transforms a dataset of possibly correlated features into
a set of linearly uncorrelated orthogonal variables called **principal components**,
ranked such that the first few components account for as much of the total variance
as possible.

.. figure:: ../assets/pca-architecture.svg
   :alt: Principal Component Analysis architecture infographic detailing spectral covariance theory, the 5-stage transformation pipeline, and 3D geometric projection with Scree plot variance diagnostics.
   :align: center
   :width: 100%
   :class: topic-infographic

   PCA orthogonalizes feature spaces by computing eigenvectors of the sample covariance matrix to maximize explained variance along ranked principal axes.

Key Equations and Spectral Formulation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Given a feature matrix :math:`\mathbf{X} \in \mathbb{R}^{n \times p}` with :math:`n`
observations and :math:`p` features, PCA follows a rigorous spectral formulation:

1. **Mean Centering and Standardization**:

   Each feature vector is centered by subtracting its empirical mean :math:`\boldsymbol{\mu} = \frac{1}{n} \sum_{i=1}^n \mathbf{x}_i`:

   .. math::

      \tilde{\mathbf{X}} = \mathbf{X} - \mathbf{1}\boldsymbol{\mu}^T \qquad \text{or standardized} \qquad z_{ij} = \frac{x_{ij} - \mu_j}{\sigma_j}

2. **Sample Covariance Matrix**:

   The empirical covariance matrix :math:`\mathbf{C} \in \mathbb{R}^{p \times p}` measures pairwise linear associations between all features:

   .. math::

      \mathbf{C} = \frac{1}{n-1} \tilde{\mathbf{X}}^T \tilde{\mathbf{X}}

3. **Eigendecomposition**:

   Because :math:`\mathbf{C}` is symmetric and positive semi-definite, the spectral theorem guarantees :math:`p` real eigenvalues :math:`\lambda_j \ge 0` and mutually orthogonal eigenvectors :math:`\mathbf{v}_j`:

   .. math::

      \mathbf{C} \mathbf{v}_j = \lambda_j \mathbf{v}_j \quad \text{subject to} \quad \|\mathbf{v}_j\|_2 = 1

4. **Orthogonal Subspace Projection**:

   Eigenvectors are sorted in descending order of eigenvalue (:math:`\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_p`).
   Selecting the top :math:`k` eigenvectors forms the projection matrix :math:`\mathbf{W}_k = [\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_k] \in \mathbb{R}^{p \times k}`.
   The reduced coordinates :math:`\mathbf{Z} \in \mathbb{R}^{n \times k}` are computed via matrix multiplication:

   .. math::

      \mathbf{Z} = \tilde{\mathbf{X}} \mathbf{W}_k

5. **Singular Value Decomposition (SVD) Equivalence**:

   In modern numerical packages (such as scikit-learn), PCA avoids forming the full :math:`p \times p` covariance matrix :math:`\mathbf{C}` by applying thin Singular Value Decomposition (SVD) directly to :math:`\tilde{\mathbf{X}}`:

   .. math::

      \tilde{\mathbf{X}} = \mathbf{U} \boldsymbol{\Sigma} \mathbf{V}^T

   where the right-singular vectors :math:`\mathbf{V}` are exactly identical to the eigenvectors :math:`\mathbf{W}`, and the singular values relate to the eigenvalues via :math:`\lambda_j = \frac{\sigma_j^2}{n-1}`.

6. **Explained Variance Ratio (EVR) and Scree Diagnostics**:

   The proportion of total dataset variance explained by the :math:`j`-th principal component is:

   .. math::

      \text{EVR}_j = \frac{\lambda_j}{\sum_{m=1}^p \lambda_m} = \frac{\sigma_j^2}{\sum_{m=1}^p \sigma_m^2}

7. **Reconstruction and Reconstruction Error**:

   Data can be reconstructed back into the original :math:`p`-dimensional feature space from the :math:`k`-dimensional latent representations:

   .. math::

      \hat{\mathbf{X}} = \mathbf{Z} \mathbf{W}_k^T + \mathbf{1}\boldsymbol{\mu}^T

   The reconstruction error (residual Mean Squared Error) equals the sum of the discarded eigenvalues: :math:`\frac{1}{n} \|\tilde{\mathbf{X}} - \hat{\mathbf{X}}\|_F^2 = \sum_{j=k+1}^p \lambda_j`.

Geometrical Interpretation
^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Variance Maximization**: The first principal component :math:`\mathbf{v}_1` represents
  the axis along which the data points exhibit the highest variance. The second
  principal component :math:`\mathbf{v}_2` is strictly orthogonal to :math:`\mathbf{v}_1`
  and captures the largest remaining variance.
* **Orthogonal Coordinate Rotation**: PCA rotates the Cartesian axes to align with
  the natural orthogonal axes of the data ellipsoid, eliminating all linear correlation
  (off-diagonal covariance) between coordinates.
* **Dual Equivalence**: Maximizing the projected variance onto the subspace is mathematically
  equivalent to minimizing the sum of squared orthogonal perpendicular distances
  from the original data points to the subspace.

The 5-Stage PCA Execution Pipeline
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Stage 1 (Feature Standardization)**: Subtract mean :math:`\mu_j` and divide by standard deviation :math:`\sigma_j`. Unstandardized features with large numerical units (such as annual salary in dollars) will artificially dominate eigenvalues.
2. **Stage 2 (Thin SVD Computation)**: Decompose :math:`\tilde{\mathbf{X}} = \mathbf{U} \boldsymbol{\Sigma} \mathbf{V}^T` in :math:`O(n \cdot p \cdot \min(n, p))` time.
3. **Stage 3 (Component Selection)**: Retain :math:`k` components based on a cumulative explained variance threshold (typically :math:`\ge 85\%` or :math:`\ge 90\%`) or the Scree plot elbow.
4. **Stage 4 (Projection)**: Transform original records into :math:`k`-dimensional coordinates :math:`\mathbf{Z} = \tilde{\mathbf{X}}\mathbf{W}_k`.
5. **Stage 5 (Audit & Diagnostics)**: Check reconstruction fidelity and inspect factor loadings (:math:`\mathbf{v}_j` coefficients) to interpret which raw features contribute to each component.

Code Implementation (Python - Scikit-Learn)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

   import numpy as np
   from sklearn.decomposition import PCA
   from sklearn.preprocessing import StandardScaler
   from sklearn.pipeline import Pipeline

   # 1. Pipeline integrating standardization with PCA (k=3 components)
   pca_pipeline = Pipeline([
       ("scaler", StandardScaler()),
       ("pca", PCA(n_components=3, random_state=42))
   ])

   # 2. Fit and transform training observations
   Z = pca_pipeline.fit_transform(X_train)

   # 3. Inspect explained variance ratios and cumulative sum
   pca_model = pca_pipeline.named_steps["pca"]
   evr = pca_model.explained_variance_ratio_
   cumulative_evr = np.cumsum(evr)

   print(f"Individual Explained Variance per Component: {evr}")
   print(f"Cumulative Explained Variance: {cumulative_evr[-1]:.4f}")

   # 4. Optional: Specify variance threshold directly (e.g. 95% variance retained)
   pca_95 = Pipeline([
       ("scaler", StandardScaler()),
       ("pca", PCA(n_components=0.95, svd_solver="full"))
   ])
   Z_95 = pca_95.fit_transform(X_train)
   print(f"Components retained for 95% variance: {Z_95.shape[1]}")

Core Assumptions
^^^^^^^^^^^^^^^^

1. **Linearity**: Assumes data structures lie on or near a linear subspace. Complex non-linear manifolds (such as concentric circles or Swiss-roll topologies) require non-linear methods like Kernel PCA, t-SNE, or UMAP.
2. **Variance Represents Information**: Assumes directions with larger variance correspond to interesting underlying signal, while low-variance directions correspond to noise.
3. **Scale Sensitivity**: Sensitive to the relative scale of variables; standardization is mandatory unless features already share identical physical units.
4. **Gaussian-Shaped Ellipsoids**: Works optimally when data is roughly elliptically distributed; severe outliers can significantly tilt principal axes.

Advantages
^^^^^^^^^^

* **Eliminates Multicollinearity**: Produces strictly orthogonal features, resolving unstable coefficient estimation in downstream linear and logistic regression models.
* **Significant Data Compression**: Drastically reduces storage, memory, and inference latency by discarding low-variance noise dimensions.
* **Effective Exploratory Visualization**: Projects high-dimensional feature spaces (e.g. 500 features) down to 2D or 3D for intuitive scatter plotting.
* **Fast and Convex**: Closed-form SVD solution avoids local minima or iterative convergence traps.

Disadvantages and Limitations
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Reduced Feature Interpretability**: Principal components are linear combinations of all original features, making it harder to explain individual feature impacts to stakeholders.
* **Unsupervised Risk**: Because PCA does not consider the target label :math:`y`, a low-variance direction discarded by PCA might contain the critical signal needed to predict the target.
* **Sensitive to Outliers**: Extreme outliers exert excessive leverage on the covariance matrix, distorting principal axes.

Scikit-Learn Hyperparameters Reference
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table:: Key Scikit-Learn Hyperparameters for PCA
   :header-rows: 1
   :widths: 20 18 15 47

   * - Parameter
     - Type
     - Default
     - Description and Tuning Effect
   * - ``n_components``
     - int, float, or str
     - ``None``
     - Number of components to keep. If integer, keeps exact :math:`k` dimensions. If float :math:`0 < \text{val} < 1`, selects minimum components such that cumulative variance :math:`\ge \text{val}`. If ``'mle'``, uses Minka's MLE.
   * - ``svd_solver``
     - str
     - ``'auto'``
     - Solver type: ``'auto'``, ``'full'`` (exact standard LAPACK), ``'arpack'`` (efficient for :math:`k \ll p`), or ``'randomized'`` (Halko et al. algorithm for fast large-scale approximate SVD).
   * - ``whiten``
     - bool
     - ``False``
     - When ``True``, divides component coordinates by the singular values, ensuring components have unit variance (:math:`\text{Var}(Z_j) = 1`).
   * - ``random_state``
     - int
     - ``None``
     - Used when ``svd_solver == 'randomized'`` or ``'arpack'`` to ensure reproducible decomposition.

Real-World Applications
^^^^^^^^^^^^^^^^^^^^^^^

* **High-Dimensional Tabular Profiling**: Compressing hundreds of demographic, telemetry, and transactional features into compact representation vectors.
* **Multicollinearity Elimination**: Preprocessing collinear economic indicators before fitting econometric Ordinary Least Squares models.
* **Bioinformatics and Genomics**: Visualizing gene expression microarrays across patient cohorts to identify disease subtypes.
* **Computer Vision and Eigenfaces**: Compressing image pixel matrices into low-dimensional face subspace representations for facial recognition.

.. _ml-autoencoders:

Autoencoders and Reconstruction
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Start with :ref:`neural-networks` for the layer mechanics. An autoencoder
learns an encoder :math:`f_\theta` that maps an input :math:`x` to a latent
code :math:`z` and a decoder :math:`g_\phi` that reconstructs the input from
that code:

.. math::

   z = f_\theta(x), \qquad \hat{x}=g_\phi(z), \qquad
   L(x,\hat{x})=\frac{1}{d}\sum_{j=1}^{d}(x_j-\hat{x}_j)^2.

For numeric features this is one possible reconstruction loss. Scale features
when their units differ so one high-variance measurement does not dominate.
Training targets come from the inputs, which makes reconstruction a
self-supervised learning task.

.. figure:: ../assets/autoencoder-bottleneck.svg
   :alt: An encoder compresses five input features into two latent coordinates. A decoder expands them into five reconstructed features, which are compared with the input during training.
   :align: center
   :width: 100%
   :class: topic-infographic

   A bottleneck limits the information that reaches the decoder.

* **Undercomplete autoencoder** limits the latent dimension. Compare its
  reconstruction error and downstream usefulness with PCA at the same width.
* **Denoising autoencoder** takes a corrupted input and reconstructs the clean
  input. Choose corruption that reflects the expected noise at deployment.
* **Sparse autoencoder** penalizes active latent features or limits how many
  can be active at once. The latent space can be wider than the input. See
  :ref:`ai-interpretability` for an application to model activations.
* **Variational autoencoder (VAE)** learns a distribution over latent codes.
  Its objective balances reconstruction with a penalty that brings the
  approximate posterior toward a chosen prior. Sampling the prior and decoding
  can generate new examples.

For anomaly scoring, train on representative normal data, measure
reconstruction error on held-out examples, and choose a threshold using an
acceptable false-positive rate and known anomalies where available. Some
anomalies reconstruct well, and normal changes in operating conditions can
raise error. Validate both cases before alerting on reconstruction error.
For the design variants, see the `Deep Learning book's autoencoder chapter
<https://www.deeplearningbook.org/contents/autoencoders.html>`__.

Evaluation Without Labels
-------------------------

When no reference labels exist, a single score cannot establish that a
clustering or low-dimensional representation is correct. Consider:

* whether the result is stable across reasonable data samples and parameter
  choices;
* whether the chosen distance and internal metrics match the data and task;
* whether people familiar with the domain can interpret the groups or rules;
* whether the structure supports a useful, ethical, and testable next step.

If trustworthy reference labels are available for an audit, external metrics
can compare clusters with those labels. Such a comparison is no longer a purely
label-free evaluation and should not turn exploratory groupings into assumed
ground-truth categories.

Related Topics
--------------

* :doc:`Machine Learning Fundamentals <fundamentals>`
* :doc:`Computational Time Complexity <time_complexity>`
* :doc:`Supervised Learning <supervised_learning>`
* :doc:`Model Development and Selection <model_development>`

Further Reading
---------------

* `scikit-learn unsupervised learning guide <https://scikit-learn.org/stable/unsupervised_learning.html>`__
* `scikit-learn clustering guide <https://scikit-learn.org/stable/modules/clustering.html>`__
* `Fast Algorithms for Mining Association Rules in Large Databases <https://rsrikant.com/papers/vldb94.pdf>`__
