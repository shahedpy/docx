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
