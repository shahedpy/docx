.. _unsupervised-learning:

Unsupervised Learning: Clustering, Associations, and Reduction
==============================================================

Overview
--------

Unsupervised learning looks for structure in input data without a target label
supplied for the task. It can help explore a dataset or produce a compact
representation, but discovered groups and relationships need validation. They
do not prove that a category is real or that one event causes another.

Clustering
----------

Clustering assigns examples to groups according to a chosen notion of
similarity or density. Results depend on feature preparation, distance
measure, and algorithm assumptions.

.. list-table:: Common clustering approaches
   :header-rows: 1
   :widths: 20 31 28 21

   * - Method
     - Basic idea
     - Useful when
     - Watch for
   * - **K-means**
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
* :doc:`Supervised Learning <supervised_learning>`
* :doc:`Model Development and Selection <model_development>`

Further Reading
---------------

* `scikit-learn unsupervised learning guide <https://scikit-learn.org/stable/unsupervised_learning.html>`__
* `scikit-learn clustering guide <https://scikit-learn.org/stable/modules/clustering.html>`__
* `Fast Algorithms for Mining Association Rules in Large Databases <https://rsrikant.com/papers/vldb94.pdf>`__
