.. _supervised-learning:

Supervised Learning: Classification, Regression, and Algorithms
===============================================================

Overview
--------

Supervised learning fits a model to examples containing both input features
(``X``) and a known target (``y``). The fitted model learns a functional mapping
:math:`f(X) \approx y` and then predicts targets for new, previously unseen
inputs. The target type determines the task: continuous numeric quantities call
for **regression**, while discrete categories call for **classification**.

.. figure:: ../assets/supervised-learning-foundations.svg
   :alt: Supervised learning foundations infographic showing the end-to-end pipeline from labeled data (X, y) to model training and unseen prediction, comparing continuous regression with discrete classification.
   :align: center
   :width: 100%
   :class: topic-infographic

   Supervised learning uses labeled input-output pairs to train models that map features to continuous quantities (regression) or categorical classes (classification).

The Supervised Learning Pipeline
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A supervised learning workflow follows three coordinated stages:

1. **Labeled Data Preparation**: Collect feature matrices :math:`X` alongside
   verified ground-truth targets :math:`y`.
2. **Model Training**: The learning algorithm optimizes its internal weights or
   splits (via gradient descent or information gain) to minimize the error
   between predicted :math:`\hat{y}` and actual :math:`y`.
3. **Inference on Unseen Inputs**: The frozen model applies the learned mapping
   to new observations :math:`X_{\text{new}}` without access to target labels.

.. code-block:: python

   from sklearn.linear_model import LogisticRegression
   from sklearn.model_selection import train_test_split

   # Partition labeled observations into train and held-out test sets
   X_train, X_test, y_train, y_test = train_test_split(
       X, y, test_size=0.2, random_state=42
   )

   # Train the estimator on labeled input-output pairs
   model = LogisticRegression()
   model.fit(X_train, y_train)

   # Predict discrete categories on new unseen data
   y_pred = model.predict(X_test)

Classification and Regression
------------------------------

.. list-table:: Choose the task from the target being predicted
   :header-rows: 1
   :widths: 18 26 27 29

   * - Task
     - Target
     - Example
     - Common evaluation measures
   * - **Classification**
     - A category or class label; may be binary or multiclass
     - Predict whether a transaction is fraudulent
     - Precision, recall, F1 score, ROC AUC, balanced accuracy
   * - **Regression**
     - A numeric quantity
     - Estimate next month's demand
     - MAE, MSE, RMSE, R-squared

Choose metrics based on the consequences of errors and compare them with a
baseline. Accuracy alone can hide poor performance on a rare class. See
:doc:`Evaluate Predictive Models <../model_evaluation>` for definitions,
interpretation, and code examples.

Common Algorithms
-----------------

The following methods are starting points, not a universal ranking. Compare
them on the same data split and metric, and include preprocessing in the
evaluation workflow. For an overarching visual landscape comparing core
supervised models with unsupervised clustering, see
:ref:`core-machine-learning-algorithms`.

.. list-table:: Common supervised model families
   :header-rows: 1
   :widths: 21 25 28 26

   * - Model family
     - Typical task
     - Useful properties
     - Considerations
   * - :ref:`Linear regression <linear-regression>`
     - Regression
     - Simple baseline; coefficients can be inspected
     - A linear form may not capture nonlinear relationships; review residuals
   * - :ref:`Logistic regression <logistic-regression>`
     - Classification
     - Efficient baseline; estimates class probabilities
     - A linear decision boundary may be too restrictive; scale features when
       regularization is used
   * - :ref:`Decision tree <decision-trees>`
     - Classification or regression
     - Captures nonlinear splits and interactions; small trees can be inspected
     - Deep trees can overfit and can be unstable to data changes
   * - :ref:`Random forest <random-forests>`
     - Classification or regression
     - Averages many trees trained with sample and feature variation
     - Larger ensembles cost more memory and are less directly interpretable
   * - :ref:`Gradient boosting <gradient-boosting>`
     - Classification or regression
     - Builds an additive ensemble in stages, reducing a chosen loss
     - Learning rate, tree depth, and number of stages need validation
   * - :ref:`Support vector machine (SVM) <support-vector-machines>`
     - Classification or regression
     - Margin-based methods; kernels can represent nonlinear boundaries
     - Feature scaling matters; kernel SVM training can be expensive on large
       datasets
   * - :ref:`K-nearest neighbors (KNN) <k-nearest-neighbors>`
     - Classification or regression
     - Predicts from nearby training examples; useful as a local baseline
     - Sensitive to feature scales and distance choice; prediction can be costly
   * - :ref:`Naive Bayes <naive-bayes>`
     - Classification
     - Fast probabilistic baseline, often useful for text features
     - Makes conditional-independence assumptions that may not fit the data
   * - :ref:`Neural network <neural-networks>`
     - Classification or regression
     - Can learn complex nonlinear representations
     - Often needs more data, compute, and tuning than a simple baseline

.. _linear-regression:

Linear Regression
-----------------

Linear Regression is a supervised learning algorithm used to predict a
continuous numeric target variable based on one or more predictor features. It
models the relationship between inputs and output as a linear combination of
weights and input values.

.. figure:: ../assets/linear-regression-architecture.svg
   :alt: Three-card infographic for Linear Regression showing mathematical formulation, architecture pipeline from feature input to prediction and residual error minimization, and geometric plot of house price versus size with fitted regression line.
   :align: center
   :width: 100%
   :class: topic-infographic

   Linear Regression maps continuous targets via Ordinary Least Squares (OLS) residual minimization.

Mathematical Formulation
~~~~~~~~~~~~~~~~~~~~~~~~

For a single feature (simple univariate linear regression):

.. math::

   \hat{y} = \beta_0 + \beta_1 x

where:

* :math:`\hat{y}` is the predicted continuous output.
* :math:`x` is the input feature value.
* :math:`\beta_0` is the intercept (bias), representing the expected value of :math:`y` when :math:`x = 0`.
* :math:`\beta_1` is the slope coefficient, representing the expected rate of change in :math:`y` per one-unit increase in :math:`x`.

For multiple features (multiple linear regression):

.. math::

   \hat{y} = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_n x_n = X \beta

Ordinary Least Squares (OLS) solves for the optimal parameters :math:`\beta` by
minimizing the Residual Sum of Squares (RSS):

.. math::

   \text{RSS} = \sum_{i=1}^m (y_i - \hat{y}_i)^2

The analytical closed-form solution (Normal Equation) is given by:

.. math::

   \beta = (X^T X)^{-1} X^T y

.. legacy-anchor:: when-to-use-and-core-assumptions

Use Cases and Core Assumptions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use linear regression when the target is continuous and the relationship between
predictors and the target is approximately linear. Reliable inference depends on
four core Gauss-Markov assumptions:

1. **Linearity**: The expected value of :math:`y` is a linear combination of the features.
2. **Independence**: Observations and residuals are independent of each other.
3. **Homoscedasticity**: Residuals have constant variance across all levels of :math:`x`.
4. **Normality of Residuals**: The prediction errors :math:`e_i = y_i - \hat{y}_i` are normally distributed with zero mean.

Implementation Example
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   import numpy as np
   from sklearn.linear_model import LinearRegression
   from sklearn.metrics import mean_squared_error, r2_score

   # House size (sq ft) and prices ($1,000s)
   X = np.array([[500], [1000], [1500], [2000], [2500]])
   y = np.array([150, 240, 325, 410, 495])

   model = LinearRegression()
   model.fit(X, y)

   y_pred = model.predict(X)
   print(f"Intercept (beta_0): {model.intercept_:.2f}")
   print(f"Slope (beta_1):     {model.coef_[0]:.4f}")
   print(f"R-squared:          {r2_score(y, y_pred):.3f}")
   print(f"RMSE:               {np.sqrt(mean_squared_error(y, y_pred)):.2f}")

.. _logistic-regression:

Logistic Regression
-------------------

Despite its name, Logistic Regression is a supervised algorithm designed for
**binary classification**. It models the probability that a given observation
belongs to a particular default class (such as :math:`1` versus :math:`0`).

.. figure:: ../assets/logistic-regression-architecture.svg
   :alt: Three-card infographic for Logistic Regression showing linear combination z, the sigmoid activation function S-curve, pipeline architecture from features to class decision, and decision threshold boundary at probability 0.5.
   :align: center
   :width: 100%
   :class: topic-infographic

   Logistic Regression maps linear scores through the sigmoid function into calibrated class probabilities.

Mathematical Formulation
~~~~~~~~~~~~~~~~~~~~~~~~

Logistic regression calculates a linear combination score :math:`z`, then passes
it through the standard logistic (sigmoid) activation function:

.. math::

   z = \beta_0 + \beta_1 x_1 + \dots + \beta_n x_n = \beta^T x

.. math::

   \sigma(z) = \frac{1}{1 + e^{-z}}

.. math::

   P(y=1 \mid x) = \hat{y} = \sigma(z) = \frac{1}{1 + e^{-(\beta^T x)}}

The sigmoid function maps any real-valued number from :math:`(-\infty, +\infty)`
strictly into the probability interval :math:`(0, 1)`.

Expressed in terms of the **log-odds (logit)**:

.. math::

   \ln\left(\frac{P(y=1 \mid x)}{1 - P(y=1 \mid x)}\right) = \beta_0 + \beta_1 x_1 + \dots + \beta_n x_n

Parameters are estimated using Maximum Likelihood Estimation (MLE) by
minimizing the Binary Cross-Entropy (Log-Loss):

.. math::

   J(\beta) = - \frac{1}{m} \sum_{i=1}^m \left[ y_i \ln(\hat{y}_i) + (1 - y_i) \ln(1 - \hat{y}_i) \right]

Decision Thresholds and When to Use
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use logistic regression when predicting a binary event (such as churn, fraud, or
disease diagnosis). By default, a decision threshold of :math:`0.5` is applied:

* If :math:`P(y=1 \mid x) \ge 0.5 \implies \text{Class } 1`
* If :math:`P(y=1 \mid x) < 0.5 \implies \text{Class } 0`

In high-stakes applications, adjust this decision threshold to balance false
positives against false negatives based on operational costs.

Implementation Example
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.linear_model import LogisticRegression
   from sklearn.preprocessing import StandardScaler
   from sklearn.pipeline import make_pipeline

   # Standardize features before applying regularization
   clf = make_pipeline(StandardScaler(), LogisticRegression())
   clf.fit(X_train, y_train)

   # Predict probabilities and binary labels
   probabilities = clf.predict_proba(X_test)[:, 1]
   predictions = (probabilities >= 0.5).astype(int)

.. _decision-trees:

Decision Trees
--------------

Decision Trees are non-parametric supervised algorithms used for both
classification and regression. They partition the feature space into a hierarchy
of orthogonal decision regions using simple "if-then-else" split rules.

.. figure:: ../assets/decision-tree-architecture.svg
   :alt: Three-card infographic for Decision Trees showing entropy and information gain formulas, recursive tree induction architecture, and the Play Tennis decision tree hierarchy.
   :align: center
   :width: 100%
   :class: topic-infographic

   Decision trees recursively select splits that maximize Information Gain until leaf termination.

Splitting Criteria and Information Gain
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

At each internal node, the algorithm evaluates candidate feature splits to find
the one that maximizes the purity of the resulting child nodes.

For classification, purity is commonly measured by **Entropy**:

.. math::

   H(S) = - \sum_{i=1}^c p_i \log_2(p_i)

where :math:`S` is the sample set, :math:`c` is the number of classes, and
:math:`p_i` is the proportion of samples belonging to class :math:`i`.

The **Information Gain (IG)** measures the reduction in entropy achieved by
splitting on feature :math:`A`:

.. math::

   IG(S, A) = H(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} H(S_v)

Alternatively, the **Gini Impurity** provides a computationally lighter metric:

.. math::

   \text{Gini}(S) = 1 - \sum_{i=1}^c p_i^2

For regression trees, splits minimize the Mean Squared Error (variance
reduction) of the target values within each partition.

.. legacy-anchor:: when-to-use-and-overfitting-controls

Use Cases and Overfitting Controls
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Decision trees are ideal when model transparency is mandatory or when data
contains non-linear interactions and mixed data types (numerical and
categorical). They require no feature scaling.

However, unconstrained decision trees easily overfit noisy data. Control model
complexity using:

* ``max_depth``: limits maximum tree depth.
* ``min_samples_split``: minimum examples required to split an internal node.
* ``min_samples_leaf``: minimum examples required in any terminal leaf.
* Cost-complexity pruning (``ccp_alpha``).

Implementation Example
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.tree import DecisionTreeClassifier, export_text

   tree_clf = DecisionTreeClassifier(max_depth=3, criterion="entropy", random_state=42)
   tree_clf.fit(X_train, y_train)

   print(export_text(tree_clf, feature_names=list(feature_names)))

.. _random-forests:

Random Forests
--------------

Random Forest is an ensemble learning method that constructs a large collection
of decorrelated decision trees and aggregates their predictions. It uses
**bagging** (bootstrap aggregating) combined with **random feature subspace
sampling**.

.. figure:: ../assets/random-forest-architecture.svg
   :alt: Three-card infographic for Random Forest showing bagging aggregation mode and average equations, parallel tree induction pipeline, and geometric decision boundary smoothing.
   :align: center
   :width: 100%
   :class: topic-infographic

   Random Forests average decorrelated decision trees to eliminate variance and smooth decision boundaries.

Ensemble Aggregation Formulation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For a forest of :math:`T` independently trained trees:

* **Classification (Majority Voting)**:

  .. math::

     \hat{y} = \text{mode}\left(h_1(x), h_2(x), \dots, h_T(x)\right)

* **Regression (Ensemble Average)**:

  .. math::

     \hat{y} = \frac{1}{T} \sum_{t=1}^T h_t(x)

where :math:`h_t(x)` is the prediction of the :math:`t`-th decision tree.

Two Randomization Mechanisms
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Bootstrap Sampling**: Each tree trains on a random sample of size :math:`N` drawn with replacement from the original dataset. On average, :math:`\sim 63.2\%` of examples appear in each tree; the remaining :math:`\sim 36.8\%` form the **Out-of-Bag (OOB)** sample used for internal validation.
2. **Feature Randomness**: At each candidate split, only a random subset of :math:`m` features is considered (typically :math:`m = \sqrt{p}` for classification, :math:`m = p / 3` for regression). This prevents a few dominant features from creating identical splits across trees, decorrelating the ensemble.

Averaging :math:`T` decorrelated trees with individual variance :math:`\sigma^2`
and pairwise correlation :math:`\rho` reduces total variance:

.. math::

   \text{Var}(\text{Ensemble}) = \rho \sigma^2 + \frac{1 - \rho}{T} \sigma^2

Implementation Example
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.ensemble import RandomForestClassifier

   rf_clf = RandomForestClassifier(
       n_estimators=200,
       max_features="sqrt",
       oob_score=True,
       n_jobs=-1,
       random_state=42
   )
   rf_clf.fit(X_train, y_train)
   print(f"Out-of-Bag Accuracy: {rf_clf.oob_score_:.3f}")

.. _gradient-boosting:

Gradient Boosting
-----------------

Gradient Boosting builds an ensemble of weak prediction models (typically
shallow decision trees) sequentially. Unlike Random Forests which train trees
independently in parallel, Gradient Boosting fits each new tree to the
**negative gradient (pseudo-residuals)** of the loss function evaluated on the
current ensemble.

.. figure:: ../assets/gradient-boosting-architecture.svg
   :alt: Three-card infographic for Gradient Boosting showing additive model equations, pseudo-residuals, sequential induction loop, and stage-by-stage curve fitting progression.
   :align: center
   :width: 100%
   :class: topic-infographic

   Gradient Boosting sequentially fits shallow trees to residual errors, optimizing arbitrary differentiable losses.

Sequential Additive Formulation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The final prediction after :math:`M` boosting iterations is expressed as:

.. math::

   F_M(x) = F_0(x) + \eta \sum_{m=1}^M h_m(x)

where:

* :math:`F_0(x)` is the initial constant prediction (e.g., the sample mean for MSE loss, or log-odds for binary cross-entropy).
* :math:`h_m(x)` is the weak learner tree fit to the pseudo-residuals at stage :math:`m`.
* :math:`\eta \in (0, 1]` is the **learning rate (shrinkage)**, which scales each tree's contribution to control overfitting.

At each step :math:`m`, the target for the new tree is the negative gradient of
the loss function :math:`L(y, F(x))`:

.. math::

   r_{im} = - \left[ \frac{\partial L(y_i, F(x_i))}{\partial F(x_i)} \right]_{F(x) = F_{m-1}(x)}

For squared error loss :math:`L = \frac{1}{2}(y - F)^2`, the negative gradient
equals the ordinary residual :math:`r_{im} = y_i - F_{m-1}(x_i)`.

.. legacy-anchor:: when-to-use-and-modern-frameworks

Use Cases and Modern Frameworks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Gradient boosting delivers state-of-the-art predictive performance on tabular
datasets. Key production implementations include:

* ``HistGradientBoostingClassifier``: scikit-learn's native histogram-based booster.
* `LightGBM <https://lightgbm.readthedocs.io/>`__: leaf-wise tree growth with high memory efficiency.
* `XGBoost <https://xgboost.readthedocs.io/>`__: depth-wise tree growth with exact greedy and histogram splitters.
* `CatBoost <https://catboost.ai/>`__: symmetric oblivious trees with robust categorical feature handling.

Implementation Example
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.ensemble import HistGradientBoostingClassifier

   gb_clf = HistGradientBoostingClassifier(
       learning_rate=0.05,
       max_iter=150,
       early_stopping=True,
       random_state=42
   )
   gb_clf.fit(X_train, y_train)

.. _support-vector-machines:

Support Vector Machines (SVM)
-----------------------------

Support Vector Machines find an optimal separating hyperplane that maximizes the
**geometric margin**—the perpendicular distance between the decision boundary
and the closest training points from either class. These critical frontier points
are called **support vectors**.

.. figure:: ../assets/svm-architecture.svg
   :alt: Three-card infographic for Support Vector Machines showing hyperplane equations, soft-margin optimization, kernel projection architecture, and geometric margin gutters with support vectors.
   :align: center
   :width: 100%
   :class: topic-infographic

   SVM maximizes the geometric margin between classes, relying exclusively on critical support vectors.

Mathematical Formulation
~~~~~~~~~~~~~~~~~~~~~~~~

The linear decision hyperplane is defined by:

.. math::

   w \cdot x + b = 0

The decision rule classifies a new point :math:`x` using the sign:

.. math::

   f(x) = \text{sign}(w \cdot x + b)

The perpendicular distance between the positive margin gutter (:math:`w \cdot x + b = +1`)
and the negative margin gutter (:math:`w \cdot x + b = -1`) is:

.. math::

   \text{Margin} = \frac{2}{\|w\|}

Maximizing the margin corresponds to minimizing :math:`\frac{1}{2}\|w\|^2`. The
**soft-margin formulation** introduces slack variables :math:`\xi_i` to allow
controlled misclassifications on non-separable data:

.. math::

   \min_{w, b, \xi} \frac{1}{2} \|w\|^2 + C \sum_{i=1}^m \xi_i \quad \text{subject to} \quad y_i (w \cdot x_i + b) \ge 1 - \xi_i, \quad \xi_i \ge 0

where :math:`C > 0` is the regularization hyperparameter balancing margin width
against training errors.

The Kernel Trick
~~~~~~~~~~~~~~~~

When data is not linearly separable in the original feature space, SVM projects
points into a higher-dimensional space :math:`\Phi(x)` where a linear separation
becomes possible. The **kernel trick** computes inner products in that
transformed space directly without computing the high-dimensional coordinates:

* **Radial Basis Function (RBF / Gaussian)**:

  .. math::

     K(x, x') = \exp\left(-\gamma \|x - x'\|^2\right)

* **Polynomial Kernel**:

  .. math::

     K(x, x') = (\gamma x \cdot x' + r)^d

Because SVM relies on distance metrics, **features must always be standardized**
before fitting.

Implementation Example
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.svm import SVC
   from sklearn.preprocessing import StandardScaler
   from sklearn.pipeline import make_pipeline

   svm_clf = make_pipeline(
       StandardScaler(),
       SVC(kernel="rbf", C=1.0, gamma="scale")
   )
   svm_clf.fit(X_train, y_train)

.. _k-nearest-neighbors:

K-Nearest Neighbors (KNN)
-------------------------

K-Nearest Neighbors is a non-parametric, **instance-based (lazy learning)**
algorithm. It stores all training instances and defers computation until
prediction time, classifying a new query point based on the majority vote or
average of its :math:`K` closest neighbors in feature space.

.. figure:: ../assets/knn-architecture.svg
   :alt: Three-card infographic for K-Nearest Neighbors showing Euclidean distance metrics, 5-step instance pipeline, and 2D geometric search radius enclosing K=5 neighbors.
   :align: center
   :width: 100%
   :class: topic-infographic

   KNN performs instance-based classification by evaluating distance to its K closest neighbors.

Distance Metrics and Prediction Rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The standard metric for continuous features is the **Euclidean distance**:

.. math::

   d(x, y) = \sqrt{\sum_{i=1}^n (x_i - y_i)^2}

Alternative metrics include Manhattan distance (:math:`L_1` norm:
:math:`\sum |x_i - y_i|`) and Minkowski distance.

Predictions are generated by aggregating the :math:`K` nearest neighbors:

* **Classification**:

  .. math::

     \hat{y} = \text{mode}\left(y_{i_1}, y_{i_2}, \dots, y_{i_K}\right)

* **Regression**:

  .. math::

     \hat{y} = \frac{1}{K} \sum_{k=1}^K y_{i_k}

Optional distance weighting assigns larger influence to closer neighbors:

.. math::

   w_k = \frac{1}{d(x, x_k)}

.. legacy-anchor:: when-to-use-and-scaling-considerations

Use Cases and Scaling Considerations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

KNN serves as a fast, simple baseline for small-to-medium datasets. Because it
calculates pairwise vector distances, two considerations are mandatory:

1. **Feature Scaling**: Features with larger numeric ranges dominate the Euclidean calculation. Standardize all features prior to fitting.
2. **Curse of Dimensionality**: In high-dimensional spaces, distances between all pairs of points become equidistant, degrading neighborhood contrast. Use dimensionality reduction or tree-based algorithms when feature counts are large.

Implementation Example
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.neighbors import KNeighborsClassifier
   from sklearn.preprocessing import StandardScaler
   from sklearn.pipeline import make_pipeline

   knn_clf = make_pipeline(
       StandardScaler(),
       KNeighborsClassifier(n_neighbors=5, weights="distance")
   )
   knn_clf.fit(X_train, y_train)

.. _naive-bayes:

Naive Bayes
-----------

Naive Bayes is a family of generative probabilistic classifiers based on
**Bayes' Theorem** with the "naive" assumption of conditional independence
between all pairs of input features given the class label.

.. figure:: ../assets/naive-bayes-architecture.svg
   :alt: Three-card infographic for Naive Bayes showing Bayes' theorem formula, conditional independence product assumption, pipeline architecture, and query probability comparison.
   :align: center
   :width: 100%
   :class: topic-infographic

   Naive Bayes computes fast probabilistic classifications by multiplying independent feature likelihoods.

Bayes' Theorem and Conditional Independence
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Given a class variable :math:`C` and dependent feature vector :math:`X = (x_1, \dots, x_n)`:

.. math::

   P(C \mid X) = \frac{P(X \mid C) P(C)}{P(X)}

Under the conditional independence assumption, the joint likelihood decomposes
into a product of individual conditional probabilities:

.. math::

   P(X \mid C) = \prod_{i=1}^n P(x_i \mid C)

The classification decision selects the class with the maximum posterior
probability (**MAP rule**):

.. math::

   \hat{C} = \arg\max_C \left[ P(C) \prod_{i=1}^n P(x_i \mid C) \right]

Because the denominator :math:`P(X)` is constant across all candidate classes,
it does not affect the argmax ranking and is omitted.

Laplace Smoothing
~~~~~~~~~~~~~~~~~

If a feature value never appears with a class in the training set, its estimated
likelihood becomes :math:`0`, which collapses the entire product to zero.
**Laplace smoothing** adds a pseudo-count :math:`\alpha` to resolve this:

.. math::

   P(x_i \mid C) = \frac{\text{count}(x_i, C) + \alpha}{\sum \text{count}(x_k, C) + \alpha d}

.. legacy-anchor:: when-to-use-and-model-variants

Use Cases and Model Variants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Naive Bayes trains in a single linear pass over the data, making it exceptionally
fast and memory-efficient. It is widely used in spam detection, sentiment
analysis, and high-dimensional text tagging:

* ``MultinomialNB``: for discrete word counts and term frequencies.
* ``BernoulliNB``: for binary word presence/absence indicators.
* ``GaussianNB``: for continuous numeric features modeled via normal distributions.

Implementation Example
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.feature_extraction.text import CountVectorizer
   from sklearn.naive_bayes import MultinomialNB
   from sklearn.pipeline import make_pipeline

   text_clf = make_pipeline(
       CountVectorizer(stop_words="english"),
       MultinomialNB(alpha=1.0)
   )
   text_clf.fit(X_train_text, y_train)

.. _neural-networks:

Neural Networks and Multilayer Perceptrons
------------------------------------------

A Neural Network (or Multilayer Perceptron, MLP) is a machine learning model
structured as interconnected layers of artificial neurons. By combining linear
combinations with non-linear activation functions across hidden layers, neural
networks can learn complex, hierarchical feature representations.

.. figure:: ../assets/neural-network-architecture.svg
   :alt: Three-card infographic for Neural Networks showing artificial neuron weighted sum, activation functions, forward and backward pass pipeline, and network topology with non-linear decision boundary.
   :align: center
   :width: 100%
   :class: topic-infographic

   Neural networks combine linear transformations with non-linear activations to learn arbitrary decision surfaces.

Neuron Forward Pass and Activation Functions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For neuron :math:`j` in layer :math:`l`:

1. **Weighted Linear Sum**:

   .. math::

      z_j^{(l)} = \sum_{i} w_{ij}^{(l)} a_i^{(l-1)} + b_j^{(l)}

2. **Non-linear Activation**:

   .. math::

      a_j^{(l)} = \phi\left(z_j^{(l)}\right)

Common activation functions :math:`\phi` include:

* **ReLU (Rectified Linear Unit)**: :math:`\phi(z) = \max(0, z)`. Standard default for hidden layers; avoids vanishing gradients for positive inputs.
* **Sigmoid**: :math:`\phi(z) = \frac{1}{1 + e^{-z}}`. Output layer for binary classification.
* **Softmax**: :math:`\phi(z)_k = \frac{e^{z_k}}{\sum_j e^{z_j}}`. Output layer for multi-class classification.
* **GELU / Tanh**: Common in modern transformers and recurrent models.

Backpropagation and Optimization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Neural networks train using **gradient descent** paired with the
**backpropagation** algorithm. The prediction error at the output layer is
propagated backward through the network using the chain rule of calculus:

.. math::

   \frac{\partial \text{Loss}}{\partial w_{ij}^{(l)}} = \frac{\partial \text{Loss}}{\partial a_j^{(l)}} \cdot \frac{\partial a_j^{(l)}}{\partial z_j^{(l)}} \cdot \frac{\partial z_j^{(l)}}{\partial w_{ij}^{(l)}}

Weights and biases are updated iteratively:

.. math::

   w := w - \eta \frac{\partial \text{Loss}}{\partial w}

Modern networks employ optimizers such as **AdamW** with adaptive learning
rates, momentum, and decoupled weight decay regularization.

Implementation Example
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.neural_network import MLPClassifier
   from sklearn.preprocessing import StandardScaler
   from sklearn.pipeline import make_pipeline

   mlp_clf = make_pipeline(
       StandardScaler(),
       MLPClassifier(
           hidden_layer_sizes=(64, 32),
           activation="relu",
           solver="adam",
           max_iter=300,
           random_state=42
       )
   )
   mlp_clf.fit(X_train, y_train)

Example Uses
------------

* **Classification:** spam filtering (Naive Bayes, Logistic Regression), defect
  detection (SVM, Random Forest), medical imaging (Neural Networks), or customer
  churn prediction.
* **Regression:** property valuations (Linear Regression, Gradient Boosting),
  travel time estimation, energy consumption forecasting, or algorithmic trading.
* **Decision support:** probability estimates can help prioritize review, but
  the decision threshold should reflect operational costs, capacity, and
  applicable requirements.

Related Topics
--------------

* :doc:`Machine Learning Fundamentals <fundamentals>`
* :doc:`Computational Time Complexity <time_complexity>`
* :doc:`Model Development and Selection <model_development>`
* :doc:`Evaluate Predictive Models <../model_evaluation>`
* :doc:`Unsupervised Learning: Clustering, Associations, and Reduction <unsupervised_learning>`
* :doc:`Artificial Intelligence and Transformer Architectures <../../ai/ai_engineering_concepts/index>`

Further Reading
---------------

* `scikit-learn supervised learning guide <https://scikit-learn.org/stable/supervised_learning.html>`__
* `scikit-learn linear models <https://scikit-learn.org/stable/modules/linear_model.html>`__
* `scikit-learn ensemble methods <https://scikit-learn.org/stable/modules/ensemble.html>`__
* `scikit-learn support vector machines <https://scikit-learn.org/stable/modules/svm.html>`__
* `scikit-learn neural network models <https://scikit-learn.org/stable/modules/neural_networks_supervised.html>`__
