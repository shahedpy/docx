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
   * - :ref:`Perceptron <perceptron>`
     - Classification
     - Atomic binary linear classifier; online mistake-driven weight updates
     - Fails on non-linearly separable data (XOR); sensitive to unscaled inputs
   * - :ref:`Neural network <neural-networks>`
     - Classification or regression
     - Can learn complex nonlinear representations
     - Often needs more data, compute, and tuning than a simple baseline

.. _linear-regression:

Linear Regression
-----------------

Linear Regression is a foundational supervised learning algorithm used to model
the relationship between a continuous scalar target variable (:math:`y`) and
one or more predictor features (:math:`\mathbf{x}`) using an optimal linear
combination of feature weights and intercept bias.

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

   \hat{y} = mx + b = \beta_0 + \beta_1 x

where:

* :math:`\hat{y}` is the predicted continuous output.
* :math:`x` is the input feature value.
* :math:`\beta_0` (or :math:`b`) is the intercept (bias), representing the expected value of :math:`y` when :math:`x = 0`.
* :math:`\beta_1` (or :math:`m`) is the slope coefficient, representing the expected rate of change in :math:`y` per one-unit increase in :math:`x`.

For multiple features (multiple linear regression):

.. math::

   \hat{y} = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_n x_n = \mathbf{w}^T \mathbf{x} + b = X \beta

where :math:`X \in \mathbb{R}^{m \times (n+1)}` is the design matrix including an initial column of ones for intercept bias, and :math:`\beta \in \mathbb{R}^{n+1}` is the parameter vector.

Ordinary Least Squares (OLS) solves for the optimal parameters :math:`\beta` by
minimizing the Residual Sum of Squares (RSS):

.. math::

   \text{RSS} = \sum_{i=1}^m (y_i - \hat{y}_i)^2 = \|y - X\beta\|_2^2

The analytical closed-form solution (Normal Equation) is given by:

.. math::

   \beta = (X^T X)^{-1} X^T y

Geometrical Interpretation
~~~~~~~~~~~~~~~~~~~~~~~~~~

Geometrically, Linear Regression fits an optimal separating surface through
scattered observations in Euclidean feature space:

* **2-Dimensional Space (:math:`d=1`)**: The model forms a best-fit straight line (:math:`y = mx + b`).
* **3-Dimensional Space (:math:`d=2`)**: The model forms a flat 2D planar surface.
* **Higher Dimensions (:math:`d \ge 3`)**: The model defines an optimal continuous hyperplane.

The OLS optimization minimizes the **vertical Euclidean distance** (residual
error :math:`e_i = y_i - \hat{y}_i`) between each observed data point and the
fitted hyperplane. Note that OLS does not minimize perpendicular orthogonal
distances (which is the objective of Principal Component Analysis / Total Least
Squares), but strictly minimizes vertical error along the target dimension.

.. legacy-anchor:: when-to-use-and-core-assumptions

When to Use and Practical Selection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use Linear Regression when:

* The target variable is continuous and numeric.
* The underlying relationship between predictors and the target is approximately linear.
* Exact parameter interpretability is required for regulatory, scientific, or business auditing.
* A fast, computationally lightweight baseline model is needed.

**Practical Examples**:

* **House Price Prediction**: Estimating market value based on square footage, bedroom count, and age.
* **Salary Benchmarking**: Modeling compensation based on years of experience, education, and geographic tier.
* **Sales and Demand Forecasting**: Projecting future product sales volume based on marketing spend and seasonality.

Code Implementation (Scikit-Learn)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   import numpy as np
   from sklearn.linear_model import LinearRegression
   from sklearn.metrics import mean_squared_error, r2_score
   from sklearn.model_selection import train_test_split

   # Sample synthetic dataset: Feature matrix X and continuous target y
   X = np.array([[1], [2], [3], [4], [5], [6], [7], [8]])
   y = np.array([2.1, 3.9, 6.2, 8.0, 10.1, 11.9, 14.2, 15.8])

   # Partition into training and test splits
   X_train, X_test, y_train, y_test = train_test_split(
       X, y, test_size=0.25, random_state=42
   )

   # Initialize and fit Linear Regression model
   model = LinearRegression(fit_intercept=True)
   model.fit(X_train, y_train)

   # Predict and evaluate performance metrics
   y_pred = model.predict(X_test)
   print(f"Mean Squared Error (MSE): {mean_squared_error(y_test, y_pred):.4f}")
   print(f"R-squared Score (R2):     {r2_score(y_test, y_pred):.4f}")
   print(f"Learned Slope (w):        {model.coef_[0]:.4f}")
   print(f"Learned Intercept (b):    {model.intercept_:.4f}")

Core Assumptions
~~~~~~~~~~~~~~~~

Reliable statistical inference from Linear Regression requires satisfying the
classical Gauss-Markov assumptions:

1. **Linear Relationship**: A linear functional relationship exists between features :math:`X` and target :math:`y`.
2. **No Multicollinearity**: Independent variables are not perfectly or highly correlated with one another in multiple regression.
3. **Homoscedasticity**: The variance of the error terms :math:`e_i` remains constant across all values of :math:`X` (:math:`\text{Var}(e_i) = \sigma^2`).
4. **Independence of Observations**: Residual errors are mutually independent with zero autocorrelation (:math:`\text{Cov}(e_i, e_j) = 0` for :math:`i \ne j`).
5. **Normality of Residuals**: Residuals follow a normal distribution with zero mean (:math:`e_i \sim \mathcal{N}(0, \sigma^2)`).

Advantages
~~~~~~~~~~

* **Simplicity and Intuitiveness**: Straightforward mathematical formulation with minimal computational barrier.
* **Rapid Training and Scoring**: Closed-form Normal Equation runs in :math:`O(n \cdot d^2)` time; inference executes in instantaneous :math:`O(d)` latency.
* **High Interpretability**: Coefficients directly quantify the expected change in target per unit change in predictor.
* **Effective on Linearly Separable Data**: Serves as the standard benchmark against which all non-linear regressors are judged.

Disadvantages and Limitations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Non-Linear Inflexibility**: Underfits and fails to capture complex curved patterns without manual feature transformations.
* **Sensitivity to Outliers**: Squared error penalty disproportionately weights extreme deviations, tilting the regression slope.
* **Strict Assumptions**: Gauss-Markov assumptions are frequently violated in real-world messy tabular datasets.
* **Multicollinearity Vulnerability**: Highly correlated features cause unstable matrix inversion (:math:`X^T X \approx 0`), inflating parameter variance.

Scikit-Learn Hyperparameters Reference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Key Scikit-Learn Hyperparameters for LinearRegression
   :header-rows: 1
   :widths: 22 18 15 45

   * - Parameter
     - Type
     - Default
     - Description and Tuning Effect
   * - ``fit_intercept``
     - bool
     - ``True``
     - Whether to calculate intercept :math:`\beta_0`. Set to ``False`` if data is already centered around origin.
   * - ``copy_X``
     - bool
     - ``True``
     - If ``True``, copies :math:`X`; otherwise may overwrite input array in-place to conserve memory.
   * - ``n_jobs``
     - int or None
     - ``None``
     - Number of CPU cores used for parallel computation when solving multi-target regression problems.
   * - ``positive``
     - bool
     - ``False``
     - When set to ``True``, restricts all coefficients to non-negative values (useful for physical quantities).

Real-World Applications
~~~~~~~~~~~~~~~~~~~~~~~

* **Financial Econometrics**: Estimating asset beta and systematic market risk in the Capital Asset Pricing Model (CAPM).
* **Real Estate Appraisal**: Generating automated property valuation models (AVMs) for mortgage underwriting.
* **Supply Chain and Retail**: Predicting store-level demand based on price elasticity, promotion spend, and regional demographics.
* **Utilities and Energy**: Forecasting peak electricity grid load based on temperature forecasts and industrial cycles.

.. _logistic-regression:

Logistic Regression
-------------------

Despite its regression name, Logistic Regression is the standard baseline
supervised algorithm for **binary and multinomial classification**. It models
the probability that a given observation belongs to a particular class by
passing a linear combination of input features through the non-linear
**Sigmoid activation function**.

.. figure:: ../assets/logistic-regression-architecture.svg
   :alt: Three-card infographic for Logistic Regression showing linear combination z, the sigmoid activation function S-curve, pipeline architecture from features to class decision, and decision threshold boundary at probability 0.5.
   :align: center
   :width: 100%
   :class: topic-infographic

   Logistic Regression maps linear scores through the sigmoid function into calibrated class probabilities.

Mathematical Formulation
~~~~~~~~~~~~~~~~~~~~~~~~

Logistic regression calculates a continuous linear combination score :math:`z`,
then maps it into the bounded probability interval :math:`(0, 1)` via the standard
logistic (sigmoid) function:

.. math::

   z = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_n x_n = \mathbf{w}^T \mathbf{x} + b

.. math::

   \sigma(z) = \frac{1}{1 + e^{-z}}

.. math::

   P(y=1 \mid \mathbf{x}) = \hat{y} = \sigma(z) = \frac{1}{1 + e^{-(\mathbf{w}^T \mathbf{x} + b)}}

The classification decision selects the default class when predicted probability
meets or exceeds a chosen decision threshold :math:`\tau` (default :math:`0.5`):

.. math::

   \hat{y} = \begin{cases} 1 & \text{if } \sigma(z) \ge 0.5 \\ 0 & \text{if } \sigma(z) < 0.5 \end{cases}

Expressed in terms of the **log-odds (logit)**:

.. math::

   \ln\left(\frac{P(y=1 \mid \mathbf{x})}{1 - P(y=1 \mid \mathbf{x})}\right) = \mathbf{w}^T \mathbf{x} + b

Model parameters :math:`\mathbf{w}` and :math:`b` are estimated using Maximum
Likelihood Estimation (MLE) by minimizing Binary Cross-Entropy (Log-Loss):

.. math::

   J(\mathbf{w}, b) = - \frac{1}{m} \sum_{i=1}^m \left[ y_i \ln(\hat{y}_i) + (1 - y_i) \ln(1 - \hat{y}_i) \right]

Geometrical Interpretation
~~~~~~~~~~~~~~~~~~~~~~~~~~

Geometrically, Logistic Regression constructs a linear decision boundary
hyperplane in feature space:

* The decision boundary corresponds to the hyperplane where :math:`z = 0`, yielding exactly :math:`P(y=1 \mid \mathbf{x}) = \sigma(0) = 0.5`.
* **2-Dimensional Space**: The decision boundary is a straight line separating class :math:`0` from class :math:`1`.
* **3-Dimensional Space**: The decision boundary is a planar surface.
* **Higher Dimensions**: The boundary is a separating hyperplane.

The sigmoid S-curve translates perpendicular distance from the decision boundary
into calibrated probabilities. Points situated deep inside the positive region
approach probability :math:`1.0`, while points situated deep inside the negative
region approach probability :math:`0.0`.

When to Use and Practical Selection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use Logistic Regression when:

* The target variable is categorical (binary or multinomial).
* Calibrated probability outputs (e.g., risk scoring) are required rather than arbitrary classification margins.
* A transparent, computationally efficient linear baseline is needed.
* The boundary between classes is approximately linearly separable.

**Practical Examples**:

* **Email Spam Detection**: Classifying incoming emails as spam (:math:`1`) or ham (:math:`0`).
* **Customer Churn Forecasting**: Predicting whether a subscriber will cancel service next month.
* **Credit Default Risk**: Assessing the likelihood that a borrower will default on loan obligations.
* **Clinical Disease Diagnosis**: Estimating the probability of disease presence given diagnostic lab biomarkers.

Code Implementation (Python - Scikit-Learn)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   import numpy as np
   from sklearn.linear_model import LogisticRegression
   from sklearn.metrics import accuracy_score, classification_report
   from sklearn.model_selection import train_test_split

   # Sample synthetic classification dataset
   X = np.array([[1.0], [1.5], [2.0], [2.8], [3.2], [4.5], [5.0], [5.5], [6.0]])
   y = np.array([0, 0, 0, 0, 1, 1, 1, 1, 1])

   # Partition into training and test splits
   X_train, X_test, y_train, y_test = train_test_split(
       X, y, test_size=0.33, random_state=42
   )

   # Initialize and fit Logistic Regression model
   model = LogisticRegression(penalty="l2", C=1.0)
   model.fit(X_train, y_train)

   # Predict discrete class labels and calibrated probabilities
   y_pred = model.predict(X_test)
   y_proba = model.predict_proba(X_test)

   print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.4f}")
   print(f"Probabilities (P(y=0), P(y=1)):\n{y_proba}")

Core Assumptions
~~~~~~~~~~~~~~~~

1. **Binary or Categorical Target**: The dependent variable is discrete (binary or multinomial).
2. **Independence of Observations**: Observations are independently sampled without autocorrelation.
3. **Little or No Multicollinearity**: Predictor features must not be highly correlated with one another.
4. **Linearity of Log-Odds**: A linear relationship exists between the independent features and the logit (log-odds) of the target.
5. **Adequate Sample Size**: Asymptotic Maximum Likelihood Estimation requires sufficient sample size (typically :math:`\ge 10` observations per feature per class).

Advantages
~~~~~~~~~~

* **Efficiency and Speed**: Extremely fast training and evaluation with negligible computational footprint.
* **Calibrated Probabilistic Output**: Produces genuine class probabilities (:math:`[0, 1]`) rather than uncalibrated scores.
* **Interpretability**: Exponentiated coefficients (:math:`e^{w_j}`) represent odds ratios, enabling clear risk factor communication.
* **Less Prone to Overfitting**: Regularization (:math:`L_1`, :math:`L_2`, ElasticNet) effectively prevents overfitting in moderate dimensions.

Disadvantages and Limitations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Linear Boundary Constraint**: Incapable of solving complex non-linear classification problems without manual feature engineering.
* **Sensitive to Outliers**: Extreme data points can distort MLE log-loss convergence and shift decision boundaries.
* **Feature Engineering Dependent**: Requires manual transformation (interaction terms, polynomial splines) for non-linear frontiers.
* **Complete Separation Failure**: If a feature perfectly separates classes, MLE coefficients diverge to infinity without regularization.

Scikit-Learn Hyperparameters Reference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Key Scikit-Learn Hyperparameters for LogisticRegression
   :header-rows: 1
   :widths: 22 18 15 45

   * - Parameter
     - Type
     - Default
     - Description and Tuning Effect
   * - ``penalty``
     - str or None
     - ``'l2'``
     - Regularization norm: ``'l1'`` (Lasso / sparsity), ``'l2'`` (Ridge / weight shrinkage), ``'elasticnet'``, or ``None``.
   * - ``C``
     - float
     - ``1.0``
     - Inverse regularization strength (:math:`C = 1/\lambda`). Smaller values enforce stronger regularization.
   * - ``solver``
     - str
     - ``'lbfgs'``
     - Optimization algorithm: ``'lbfgs'`` (general), ``'liblinear'`` (small datasets / L1), ``'saga'`` (large / elasticnet).
   * - ``max_iter``
     - int
     - ``100``
     - Maximum iterations taken for solvers to converge. Increase if convergence warnings appear.
   * - ``class_weight``
     - dict or ``'balanced'``
     - ``None``
     - Weights assigned to classes. Set to ``'balanced'`` to automatically adjust weights inversely proportional to frequencies.

Real-World Applications
~~~~~~~~~~~~~~~~~~~~~~~

* **Cybersecurity**: Real-time malicious URL and phishing email detection.
* **Healthcare and Epidemiology**: Assessing patient risk for chronic conditions (e.g. cardiovascular disease, diabetes).
* **Subscription Services**: Predicting customer churn likelihood to trigger proactive retention offers.
* **Financial Services**: Fraud detection in credit card transaction authorization streams.

.. _decision-trees:

Decision Trees
--------------

Decision Trees are non-parametric supervised learning algorithms used for both
classification and regression. They partition the feature space into a hierarchy
of orthogonal decision regions using simple "if-then-else" split rules,
mimicking human decision-making workflows.

.. figure:: ../assets/decision-tree-architecture.svg
   :alt: Three-card infographic for Decision Trees showing entropy and information gain formulas, recursive tree induction architecture, and the Play Tennis decision tree hierarchy.
   :align: center
   :width: 100%
   :class: topic-infographic

   Decision trees recursively select splits that maximize Information Gain until leaf termination.

Splitting Criteria and Information Gain
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

At each internal node, the algorithm evaluates candidate feature splits to find
the one that maximizes the purity of the resulting child subsets.

For classification, purity is commonly measured by **Shannon Entropy**:

.. math::

   H(S) = - \sum_{i=1}^c p_i \log_2(p_i)

where :math:`S` is the sample set, :math:`c` is the number of classes, and
:math:`p_i` is the proportion of samples belonging to class :math:`i`.

The **Information Gain (IG)** measures the reduction in entropy achieved by
splitting dataset :math:`S` on feature :math:`A`:

.. math::

   IG(S, A) = H(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} H(S_v)

Alternatively, the **Gini Impurity** provides a computationally lighter metric:

.. math::

   \text{Gini}(S) = 1 - \sum_{i=1}^c p_i^2

For regression trees, splits minimize the Mean Squared Error (variance
reduction) of the target values within each partition:

.. math::

   \Delta \text{Var}(S, A) = \text{Var}(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} \text{Var}(S_v)

Geometrical Interpretation
~~~~~~~~~~~~~~~~~~~~~~~~~~

Geometrically, Decision Trees partition feature space into **orthogonal,
axis-aligned hyper-rectangles**:

* Each internal split introduces a decision boundary perpendicular to a single feature axis (:math:`x_j \le \theta`).
* Consecutive splits recursively subdivide regions into progressively smaller rectangular subspaces.
* Final leaf regions correspond to terminal predictions: assigning the majority class for classification, or the mean target value for regression.

Because splits are strictly axis-aligned, decision trees approximate diagonal or
curved boundaries via fine-grained staircase patterns, which can become
over-complex if tree depth is unconstrained.

.. legacy-anchor:: when-to-use-and-overfitting-controls

When to Use and Overfitting Controls
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use Decision Trees when:

* Model transparency, auditability, and human interpretability are mandatory.
* Data exhibits non-linear relationships, threshold cutoffs, and complex feature interactions.
* Dataset contains mixed numerical and categorical features without scaling.
* Rapid feature importance ranking is needed.

**Practical Examples**:

* **Credit Loan Approval**: Creating transparent underwriting rules for loan eligibility.
* **Clinical Triage Protocols**: Emergency department decision checklists based on vitals and symptoms.
* **Customer Segmentation**: Profiling user segments based on behavioral thresholds.
* **Agriculture Decision Systems**: Diagnosing crop disease based on leaf symptoms and weather conditions.

Code Implementation (Python - Scikit-Learn)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.datasets import load_iris
   from sklearn.metrics import accuracy_score
   from sklearn.model_selection import train_test_split
   from sklearn.tree import DecisionTreeClassifier, export_text

   # Sample dataset: Iris classification
   X, y = load_iris(return_X_y=True)

   # Partition into training and test splits
   X_train, X_test, y_train, y_test = train_test_split(
       X, y, test_size=0.2, random_state=42
   )

   # Initialize and fit Decision Tree with max_depth limit
   model = DecisionTreeClassifier(criterion="entropy", max_depth=3, random_state=42)
   model.fit(X_train, y_train)

   # Predict and evaluate accuracy
   y_pred = model.predict(X_test)
   print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.4f}")

   # Display human-readable text representation of tree logic
   print(export_text(model, feature_names=["sepal_len", "sepal_wid", "petal_len", "petal_wid"]))

Core Assumptions
~~~~~~~~~~~~~~~~

1. **Non-Parametric**: No assumptions regarding underlying feature or target distributions.
2. **Orthogonal Partitioning**: Assumes decision surfaces can be approximated through axis-aligned splits.
3. **Feature Split Relevance**: Assumes features contain informative cut-points that reduce subset impurity.
4. **Greedy Locality**: Assumes greedy top-down recursive splitting yields an effective decision hierarchy.

Advantages
~~~~~~~~~~

* **White-Box Transparency**: Fully explainable rules easily understood and verified by non-technical stakeholders.
* **Zero Feature Scaling Needed**: Invariant to monotonic feature transformations (no standardization or normalization required).
* **Handles Mixed Data Types**: Natively supports both numerical and categorical features.
* **Automatic Feature Selection**: Internal splits prioritize the most informative features, ignoring irrelevant dimensions.

Disadvantages and Limitations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Severe Overfitting Risk**: Deep unpruned trees memorize training noise, leading to high generalization variance.
* **High Instability**: Small variations in training data can yield an entirely different tree architecture.
* **Axis-Aligned Limitation**: Cannot model smooth diagonal boundaries efficiently, creating stepped artifacts.
* **Greedy Sub-Optimality**: Greedy node-level split choices may miss the globally optimal tree structure.

Scikit-Learn Hyperparameters Reference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Key Scikit-Learn Hyperparameters for DecisionTreeClassifier
   :header-rows: 1
   :widths: 22 18 15 45

   * - Parameter
     - Type
     - Default
     - Description and Tuning Effect
   * - ``criterion``
     - str
     - ``'gini'``
     - Function to measure split quality: ``'gini'`` for Gini impurity, ``'entropy'`` or ``'log_loss'`` for Information Gain.
   * - ``max_depth``
     - int or None
     - ``None``
     - Maximum depth of the tree. Primary knob to combat overfitting; restrict to 3–6 for readable models.
   * - ``min_samples_split``
     - int or float
     - ``2``
     - Minimum number of samples required to split an internal node. Higher values enforce conservative splitting.
   * - ``min_samples_leaf``
     - int or float
     - ``1``
     - Minimum number of samples required to be at a leaf node. Prevents single-sample terminal memorization.
   * - ``max_features``
     - int, float, str
     - ``None``
     - Number of features to consider when looking for the best split (``'sqrt'``, ``'log2'``).
   * - ``ccp_alpha``
     - non-negative float
     - ``0.0``
     - Complexity parameter used for Minimal Cost-Complexity Pruning. Greater values prune more branches.

Real-World Applications
~~~~~~~~~~~~~~~~~~~~~~~

* **Automated Underwriting**: Auditable loan eligibility assessment in banking.
* **Clinical Triage**: Evidence-based decision protocols in hospital emergency admissions.
* **Quality Assurance in Manufacturing**: Identifying defective component root causes in production lines.
* **Regulatory Compliance**: Systems where legal standards demand human-auditable decision explanations.

.. _random-forests:

Random Forests
--------------

Random Forest is a premier ensemble learning algorithm that constructs a large
collection of decorrelated decision trees and aggregates their predictions. It
combines **Bagging (Bootstrap Aggregating)** with **Random Feature Subspace
Selection** to dramatically reduce model variance without increasing bias.

.. figure:: ../assets/random-forest-architecture.svg
   :alt: Three-card infographic for Random Forest showing bagging aggregation mode and average equations, parallel tree induction pipeline, and geometric decision boundary smoothing.
   :align: center
   :width: 100%
   :class: topic-infographic

   Random Forests average decorrelated decision trees to eliminate variance and smooth decision boundaries.

Ensemble Aggregation Formulation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For a forest of :math:`B` independently trained decision trees:

* **Classification (Majority Voting)**:

  .. math::

     \hat{y} = \text{mode}\left(h_1(\mathbf{x}), h_2(\mathbf{x}), \dots, h_B(\mathbf{x})\right)

* **Regression (Ensemble Average)**:

  .. math::

     \hat{y} = \frac{1}{B} \sum_{b=1}^B h_b(\mathbf{x})

where :math:`h_b(\mathbf{x})` is the prediction of the :math:`b`-th tree.

The theoretical variance of an ensemble of :math:`B` trees, each with individual
variance :math:`\sigma^2` and pairwise correlation :math:`\rho`, is given by:

.. math::

   \text{Var}(\text{Ensemble}) = \rho \sigma^2 + \frac{1 - \rho}{B} \sigma^2

As :math:`B \to \infty`, the second term vanishes, leaving :math:`\rho \sigma^2`.
Random Forest minimizes this remaining variance by driving down tree
correlation :math:`\rho` through random feature subsets.

Two Randomization Mechanisms
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Bootstrap Sampling (Bagging)**: Each tree trains on a random sample of size :math:`N` drawn with replacement from the original dataset. On average, :math:`\sim 63.2\%` of unique examples appear in each tree; the remaining :math:`\sim 36.8\%` form the **Out-of-Bag (OOB)** sample used for internal validation.
2. **Feature Randomness**: At each candidate split, only a random subset of :math:`m` features is considered (typically :math:`m = \sqrt{p}` for classification, :math:`m = p / 3` for regression). This prevents dominant features from dictating every split across trees, effectively decorrelating the ensemble.

Geometrical Interpretation
~~~~~~~~~~~~~~~~~~~~~~~~~~

While each individual tree carves out sharp, axis-aligned rectangular boxes, the
ensemble average combines hundreds of distinct partition boundaries:

* The aggregation smooths out the jagged, staircase-like edges into a smooth, curved, highly generalized decision envelope.
* Isolated noise spikes from single overfitted trees are outvoted by the broader forest consensus.
* Complex multi-modal data clusters are modeled accurately without losing generalization robustness.

When to Use and Practical Selection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use Random Forest when:

* High predictive accuracy is demanded on structured/tabular datasets.
* Data contains non-linear interactions and mixed feature distributions.
* Single decision trees overfit the training data.
* Robust feature importance rankings and built-in OOB validation are required.

**Practical Examples**:

* **Credit Card Fraud Detection**: Identifying fraudulent transactions from high-volume payment streams.
* **Medical Disease Diagnosis**: Predicting patient health outcomes and disease risks from multi-panel diagnostics.
* **Financial Stock Trend Analysis**: Classifying market movements based on macro-indicators and financial ratios.
* **Customer Churn Prevention**: Ranking retention risk across enterprise SaaS client accounts.

Code Implementation (Python - Scikit-Learn)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.datasets import load_breast_cancer
   from sklearn.ensemble import RandomForestClassifier
   from sklearn.metrics import accuracy_score
   from sklearn.model_selection import train_test_split

   # Sample dataset: Breast cancer diagnostic classification
   X, y = load_breast_cancer(return_X_y=True)

   # Partition into training and test splits
   X_train, X_test, y_train, y_test = train_test_split(
       X, y, test_size=0.25, random_state=42
   )

   # Initialize and fit Random Forest with OOB scoring enabled
   model = RandomForestClassifier(
       n_estimators=100,
       max_features="sqrt",
       oob_score=True,
       random_state=42,
       n_jobs=-1
   )
   model.fit(X_train, y_train)

   # Predict and evaluate performance metrics
   y_pred = model.predict(X_test)
   print(f"Test Accuracy Score: {accuracy_score(y_test, y_pred):.4f}")
   print(f"Out-of-Bag (OOB) Score: {model.oob_score_:.4f}")

Core Assumptions
~~~~~~~~~~~~~~~~

1. **Non-Parametric Base**: Assumes no strict functional forms for feature distributions.
2. **Tree Diversity**: Assumes individual trees in the ensemble are sufficiently diverse and decorrelated.
3. **Adequate Ensemble Size**: Sufficient number of trees (:math:`B \ge 100`) to stabilize variance.
4. **Independent Observations**: Training observations are sampled independently from the problem domain.

Advantages
~~~~~~~~~~

* **Top-Tier Predictive Performance**: Consistently ranks among the best out-of-the-box algorithms for tabular data.
* **Resistant to Overfitting**: Bagging and random subspace projections make it far more robust than single decision trees.
* **Handles Non-Linearities and Missing Values**: Seamlessly models non-linear interactions without feature scaling.
* **Built-in Out-of-Bag (OOB) Validation**: Provides cross-validation estimates without separate holdout splits.

Disadvantages and Limitations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Computational and Memory Cost**: Training hundreds of trees is slower and requires substantial RAM storage.
* **Reduced Interpretability**: Black-box ensemble loses the transparent visual simplicity of a single decision tree.
* **Regression Extrapolation Inability**: Cannot predict values outside the range observed in the training targets.
* **Biased Toward Categorical Variables with Many Levels**: Features with many levels can dominate importance metrics.

Scikit-Learn Hyperparameters Reference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Key Scikit-Learn Hyperparameters for RandomForestClassifier
   :header-rows: 1
   :widths: 22 18 15 45

   * - Parameter
     - Type
     - Default
     - Description and Tuning Effect
   * - ``n_estimators``
     - int
     - ``100``
     - Number of trees in the forest. More trees improve stability and reduce variance without overfitting risk.
   * - ``max_depth``
     - int or None
     - ``None``
     - Maximum depth of individual trees. Default expands nodes until all leaves are pure or contain few samples.
   * - ``max_features``
     - int, float, str
     - ``'sqrt'``
     - Number of features considered at each split: ``'sqrt'`` (:math:`\sqrt{p}`) for classification, ``1.0`` (:math:`p/3`) for regression.
   * - ``min_samples_split``
     - int or float
     - ``2``
     - Minimum samples required to split an internal node. Higher values constrain tree growth.
   * - ``min_samples_leaf``
     - int or float
     - ``1``
     - Minimum samples required at a leaf node. Higher values smooth the model and reduce variance.
   * - ``bootstrap``
     - bool
     - ``True``
     - Whether bootstrap samples are used when building trees. If ``False``, the whole dataset is used for each tree.
   * - ``oob_score``
     - bool
     - ``False``
     - Whether to compute out-of-bag estimates to generalize unseen test accuracy without separate validation sets.

Real-World Applications
~~~~~~~~~~~~~~~~~~~~~~~

* **Financial Risk & Anti-Fraud**: Flagging anomalous transactions and unauthorized card usage.
* **Genomics and Bioinformatics**: Identifying high-impact genetic biomarkers associated with disease predisposition.
* **Predictive Maintenance**: Detecting mechanical sensor anomalies before hardware component breakdown.
* **Autonomous Driving**: Multi-sensor fusion and obstacle classification in perception pipelines.

.. _gradient-boosting:

Gradient Boosting
-----------------

Gradient Boosting is a premier ensemble learning algorithm that constructs an
additive model sequentially in a stage-wise manner. Unlike Random Forests which
train trees independently in parallel, Gradient Boosting trains each new weak
learner (typically shallow decision trees) to fit the **negative gradient
(pseudo-residuals)** of the loss function evaluated on the existing ensemble.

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

   F_M(\mathbf{x}) = F_0(\mathbf{x}) + \sum_{m=1}^M \eta h_m(\mathbf{x})

where:

* :math:`F_0(\mathbf{x})` is the initial constant baseline prediction (e.g., sample mean for MSE loss, or log-odds for binary cross-entropy):

  .. math::

     F_0(\mathbf{x}) = \arg\min_{\gamma} \sum_{i=1}^n L(y_i, \gamma)

* :math:`h_m(\mathbf{x})` is the weak learner decision tree fit to the pseudo-residuals at stage :math:`m`.
* :math:`\eta \in (0, 1]` is the **learning rate (shrinkage)**, which scales each tree's contribution to prevent overfitting.

At each step :math:`m`, the target for the new tree is the negative gradient of
the loss function :math:`L(y, F(\mathbf{x}))`:

.. math::

   r_{im} = - \left[ \frac{\partial L(y_i, F(\mathbf{x}_i))}{\partial F(\mathbf{x}_i)} \right]_{F(\mathbf{x}) = F_{m-1}(\mathbf{x})}

For squared error loss :math:`L = \frac{1}{2}(y - F)^2`, the negative gradient
equals the ordinary residual :math:`r_{im} = y_i - F_{m-1}(\mathbf{x}_i)`.

Geometrical Interpretation
~~~~~~~~~~~~~~~~~~~~~~~~~~

Geometrically, Gradient Boosting optimizes predictions directly in **function
space** via functional gradient descent:

* Rather than updating parameter weights in a fixed equation, the algorithm updates the prediction function itself by adding new functional steps.
* At each stage :math:`m`, the algorithm calculates the steepest descent direction on the empirical loss surface and fits a new weak tree to that gradient vector.
* Successive models push the cumulative prediction down the loss surface toward the global minimum, constructing nuanced, non-linear decision frontiers.

.. legacy-anchor:: when-to-use-and-modern-frameworks

When to Use and Modern Frameworks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use Gradient Boosting when:

* Maximum predictive accuracy is required on structured, tabular datasets.
* Complex feature interactions, non-linear dynamics, and missing values exist.
* Sufficient compute is available for iterative hyperparameter tuning and early stopping validation.
* Out-of-the-box performance on competitive data benchmarks is desired.

**Practical Examples**:

* **Search Engine Result Ranking**: Ranking document relevance for search queries.
* **Click-Through Rate (CTR) Estimation**: Predicting user click likelihood on web advertisements.
* **Customer Churn Prediction**: Modeling attrition probabilities for high-value enterprise accounts.
* **Demand Forecasting**: Projecting regional supply requirements in retail logistics.

Key production frameworks include:

* ``HistGradientBoostingClassifier``: scikit-learn's native histogram-based booster.
* `LightGBM <https://lightgbm.readthedocs.io/>`__: leaf-wise tree growth with high memory efficiency.
* `XGBoost <https://xgboost.readthedocs.io/>`__: depth-wise tree growth with exact greedy and histogram splitters.
* `CatBoost <https://catboost.ai/>`__: symmetric oblivious trees with robust categorical feature handling.

Code Implementation (Python - Scikit-Learn)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.datasets import load_breast_cancer
   from sklearn.ensemble import GradientBoostingClassifier
   from sklearn.metrics import accuracy_score
   from sklearn.model_selection import train_test_split

   # Sample dataset
   X, y = load_breast_cancer(return_X_y=True)

   # Partition into training and test splits
   X_train, X_test, y_train, y_test = train_test_split(
       X, y, test_size=0.25, random_state=42
   )

   # Initialize and fit Gradient Boosting model
   model = GradientBoostingClassifier(
       n_estimators=100,
       learning_rate=0.1,
       max_depth=3,
       random_state=42
   )
   model.fit(X_train, y_train)

   # Predict and evaluate performance metrics
   y_pred = model.predict(X_test)
   print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.4f}")
   print(f"Feature Importances:\n{model.feature_importances_[:5]}")

Core Assumptions
~~~~~~~~~~~~~~~~

1. **Iterative Signal Learnability**: The relationship between features and target can be learned iteratively through additive combinations of weak learners.
2. **Informative Residuals**: Prior model residual errors contain learnable signal rather than pure irreducible noise.
3. **Continuous Differentiability**: The loss function :math:`L(y, F)` must be continuously differentiable to compute pseudo-residuals.
4. **Data Representativeness**: Training dataset is sufficiently representative of real-world operational distributions.

Advantages
~~~~~~~~~~

* **State-of-the-Art Tabular Accuracy**: Consistently delivers benchmark-leading performance on structured tabular datasets.
* **Custom Loss Flexibility**: Supports arbitrary differentiable loss functions (Huber, quantile, exponential, cross-entropy).
* **Captures Non-Linear Dynamics**: Inherently captures intricate feature interactions and non-linear thresholds.
* **Built-in Feature Importance**: Provides granular feature importance metrics and partial dependence analysis.

Disadvantages and Limitations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Hyperparameter Sensitivity**: Highly sensitive to learning rate, tree depth, and iteration counts; requires systematic tuning.
* **Sequential Training Bottleneck**: Sequential tree building cannot be parallelized across stages as easily as Random Forest.
* **Overfitting Vulnerability**: Can overfit noisy datasets if learning rate is too large or early stopping is disabled.
* **Lower Interpretability**: Harder to interpret than simple linear models or individual decision trees.

Scikit-Learn Hyperparameters Reference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Key Scikit-Learn Hyperparameters for GradientBoostingClassifier
   :header-rows: 1
   :widths: 22 18 15 45

   * - Parameter
     - Type
     - Default
     - Description and Tuning Effect
   * - ``n_estimators``
     - int
     - ``100``
     - Number of boosting stages to perform. Higher values improve fit but increase overfitting risk; use early stopping.
   * - ``learning_rate``
     - float
     - ``0.1``
     - Shrinkage factor :math:`\eta \in (0, 1]`. Smaller values (0.01–0.05) improve generalization but require more trees.
   * - ``max_depth``
     - int
     - ``3``
     - Maximum depth of individual weak regression trees. Typically kept shallow (3–6) to control complexity.
   * - ``subsample``
     - float
     - ``1.0``
     - Fraction of samples used for training each tree (Stochastic Gradient Boosting). Values :math:`< 1.0` reduce variance.
   * - ``loss``
     - str
     - ``'log_loss'``
     - Loss function to optimize: ``'log_loss'`` or ``'exponential'`` for classification; ``'squared_error'``, ``'huber'`` for regression.
   * - ``min_samples_split``
     - int or float
     - ``2``
     - Minimum samples required to split an internal node. Higher values enforce conservative splits.

Real-World Applications
~~~~~~~~~~~~~~~~~~~~~~~

* **AdTech Click-Through Rate (CTR)**: Modeling user engagement likelihood on online advertisements.
* **Web Search Ranking**: Learning to rank algorithms for document and web page retrieval.
* **Financial Risk & Underwriting**: Credit scoring, loan default modeling, and insurance pricing.
* **Predictive Maintenance**: Forecasting remaining useful life (RUL) of industrial machinery.

.. _support-vector-machines:

Support Vector Machines (SVM)
-----------------------------

Support Vector Machines find an optimal separating hyperplane that maximizes the
**geometric margin**—the perpendicular distance between the decision boundary
and the closest training points from either class. These critical frontier points
are called **Support Vectors**.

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

   \mathbf{w}^T \mathbf{x} + b = 0

The decision rule classifies a new observation :math:`\mathbf{x}` using the sign:

.. math::

   f(\mathbf{x}) = \text{sign}(\mathbf{w}^T \mathbf{x} + b)

The perpendicular distance between the positive margin gutter (:math:`\mathbf{w}^T \mathbf{x} + b = +1`)
and the negative margin gutter (:math:`\mathbf{w}^T \mathbf{x} + b = -1`) is:

.. math::

   \text{Margin} = \frac{2}{\|\mathbf{w}\|}

Maximizing the margin corresponds to minimizing :math:`\frac{1}{2}\|\mathbf{w}\|^2`.
The **soft-margin formulation** introduces slack variables :math:`\xi_i` to allow
controlled misclassifications on non-separable data:

.. math::

   \min_{\mathbf{w}, b, \xi} \frac{1}{2} \|\mathbf{w}\|^2 + C \sum_{i=1}^m \xi_i \quad \text{subject to} \quad y_i (\mathbf{w}^T \mathbf{x}_i + b) \ge 1 - \xi_i, \quad \xi_i \ge 0

where :math:`C > 0` is the regularization hyperparameter balancing margin width
against training margin violations.

The Kernel Trick
~~~~~~~~~~~~~~~~

When data is not linearly separable in the original feature space, SVM projects
points into a higher-dimensional Hilbert space :math:`\Phi(\mathbf{x})` where a
linear separation becomes possible. The **kernel trick** computes inner products
in that transformed space directly without evaluating the high-dimensional
coordinates explicitly:

.. math::

   K(\mathbf{x}_i, \mathbf{x}_j) = \langle \Phi(\mathbf{x}_i), \Phi(\mathbf{x}_j) \rangle

Common kernel functions include:

* **Linear**: :math:`K(\mathbf{x}_i, \mathbf{x}_j) = \mathbf{x}_i^T \mathbf{x}_j`
* **Radial Basis Function (RBF / Gaussian)**: :math:`K(\mathbf{x}_i, \mathbf{x}_j) = \exp\left(-\gamma \|\mathbf{x}_i - \mathbf{x}_j\|^2\right)`
* **Polynomial**: :math:`K(\mathbf{x}_i, \mathbf{x}_j) = (\gamma \mathbf{x}_i^T \mathbf{x}_j + r)^d`
* **Sigmoid**: :math:`K(\mathbf{x}_i, \mathbf{x}_j) = \tanh(\gamma \mathbf{x}_i^T \mathbf{x}_j + r)`

Geometrical Interpretation
~~~~~~~~~~~~~~~~~~~~~~~~~~

Geometrically, SVM identifies the maximum-margin corridor separating binary classes:

* The central decision boundary is the hyperplane :math:`\mathbf{w}^T \mathbf{x} + b = 0`.
* The boundaries of the corridor are the margin gutters :math:`\mathbf{w}^T \mathbf{x} + b = \pm 1`.
* Only observations lying directly on or inside the margin gutters are **Support Vectors**; all other interior training instances can be moved or deleted without changing the decision boundary.
* In linear SVM, the boundary is a straight hyperplane; under the RBF kernel, it forms smooth, closed, or curved non-linear classification envelopes in the original feature space.

When to Use and Practical Selection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use Support Vector Machines when:

* Datasets have small to medium sample sizes (:math:`N < 50,000`) and high dimensionality (:math:`d \gg N`).
* Clear margins of separation exist between target classes.
* Complex non-linear decision boundaries require flexible kernel transformations.
* Memory-efficient serving is required (only support vectors are stored).

**Practical Examples**:

* **Facial Recognition**: Identifying individual faces in high-dimensional pixel space.
* **Bioinformatics and Genomics**: Classifying tumor types from gene expression microarray data.
* **Handwriting and Character Recognition**: Classifying optical character recognition (OCR) symbols.
* **Text Categorization**: Classifying legal documents and patent filings into categorical hierarchies.

Code Implementation (Python - Scikit-Learn)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.datasets import load_breast_cancer
   from sklearn.metrics import accuracy_score
   from sklearn.model_selection import train_test_split
   from sklearn.preprocessing import StandardScaler
   from sklearn.svm import SVC

   # Sample dataset
   X, y = load_breast_cancer(return_X_y=True)

   # Partition into training and test splits
   X_train, X_test, y_train, y_test = train_test_split(
       X, y, test_size=0.25, random_state=42
   )

   # Mandatory: standardize features so all dimensions have zero mean and unit variance
   scaler = StandardScaler()
   X_train_scaled = scaler.fit_transform(X_train)
   X_test_scaled = scaler.transform(X_test)

   # Initialize and fit Support Vector Classifier with RBF kernel
   model = SVC(kernel="rbf", C=1.0, gamma="scale")
   model.fit(X_train_scaled, y_train)

   # Predict and evaluate performance metrics
   y_pred = model.predict(X_test_scaled)
   print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.4f}")
   print(f"Number of Support Vectors: {len(model.support_)}")

Core Assumptions
~~~~~~~~~~~~~~~~

1. **Class Separability**: Classes are linearly or softly separable in original or kernel feature space.
2. **Independent Observations**: Observations are independently sampled from the target domain.
3. **Mandatory Feature Scaling**: Features must be standardized so distance calculations are not distorted by disparate scales.
4. **Margin Existence**: A meaningful geometric separation corridor exists between classes.

Advantages
~~~~~~~~~~

* **High-Dimensional Efficacy**: Highly effective in high-dimensional feature spaces, including text and genomics.
* **Memory Efficiency**: Only the subset of support vectors is retained in memory for inference.
* **Versatility via Kernels**: Custom kernel functions enable modeling of intricate non-linear decision surfaces.
* **Strong Generalization Foundations**: Rooted in structural risk minimization, avoiding empirical overfitting.

Disadvantages and Limitations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **High Computational Training Complexity**: Quadratic to cubic scaling (:math:`O(N^2)` to :math:`O(N^3)`), making it impractical for massive datasets (:math:`N > 100,000`).
* **Sensitivity to Noise and Outliers**: Overlapping classes near the margin degrade performance.
* **Mandatory Feature Scaling**: Unscaled features ruin distance metrics and margin positioning.
* **No Direct Probability Calibration**: Class probabilities must be estimated via expensive Platt scaling cross-validation.

Scikit-Learn Hyperparameters Reference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Key Scikit-Learn Hyperparameters for SVC
   :header-rows: 1
   :widths: 22 18 15 45

   * - Parameter
     - Type
     - Default
     - Description and Tuning Effect
   * - ``C``
     - float
     - ``1.0``
     - Regularization parameter. High :math:`C` forces strict margins with few violations; low :math:`C` allows wider margins with more violations.
   * - ``kernel``
     - str
     - ``'rbf'``
     - Kernel type: ``'linear'``, ``'rbf'``, ``'poly'``, ``'sigmoid'``.
   * - ``gamma``
     - str or float
     - ``'scale'``
     - Kernel coefficient for ``'rbf'``, ``'poly'``, ``'sigmoid'``. Large :math:`\gamma` creates tight, high-variance decision boundaries around support vectors.
   * - ``degree``
     - int
     - ``3``
     - Degree of the polynomial kernel function (used only when ``kernel='poly'``).
   * - ``probability``
     - bool
     - ``False``
     - Whether to enable Platt scaling probability estimates (slows training significantly).

Real-World Applications
~~~~~~~~~~~~~~~~~~~~~~~

* **Biometric Authentication**: High-precision face recognition and fingerprint verification.
* **Cancer Genomics**: Molecular subtype classification using high-dimensional gene expression microarrays.
* **Document and Authorship Attribution**: Classifying legal texts, patents, and disputed literary works.
* **Bioinformatics**: Protein secondary structure and fold recognition.

.. _k-nearest-neighbors:

K-Nearest Neighbors (KNN)
-------------------------

K-Nearest Neighbors is a non-parametric, **instance-based (lazy learning)**
algorithm. It does not learn an explicit parametric model during training;
instead, it stores all training observations and performs computation on demand
during inference by identifying the :math:`K` closest neighbors to a query point.

.. figure:: ../assets/knn-architecture.svg
   :alt: Three-card infographic for K-Nearest Neighbors showing Euclidean distance metrics, 5-step instance pipeline, and 2D geometric search radius enclosing K=5 neighbors.
   :align: center
   :width: 100%
   :class: topic-infographic

   KNN performs instance-based classification by evaluating distance to its K closest neighbors.

Distance Metrics and Prediction Rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The standard metric for continuous features is the **Euclidean distance** (:math:`L_2` norm):

.. math::

   d(\mathbf{x}, \mathbf{y}) = \sqrt{\sum_{i=1}^n (x_i - y_i)^2}

Alternative distance metrics include:

* **Manhattan Distance (:math:`L_1` norm)**: :math:`d(\mathbf{x}, \mathbf{y}) = \sum_{i=1}^n |x_i - y_i|`
* **Minkowski Distance (:math:`L_p` norm)**: :math:`d(\mathbf{x}, \mathbf{y}) = \left(\sum_{i=1}^n |x_i - y_i|^p\right)^{1/p}`

Predictions are generated by aggregating the :math:`K` nearest neighbors:

* **Classification (Majority Voting)**:

  .. math::

     \hat{y} = \arg\max_c \sum_{i \in N_K(\mathbf{x})} \mathbb{I}(y_i = c)

* **Regression (Average Prediction)**:

  .. math::

     \hat{y} = \frac{1}{K} \sum_{i \in N_K(\mathbf{x})} y_i

Optional distance weighting assigns larger influence to closer neighbors:

.. math::

   w_i = \frac{1}{d(\mathbf{x}, \mathbf{x}_i) + \epsilon}

Geometrical Interpretation
~~~~~~~~~~~~~~~~~~~~~~~~~~

Geometrically, KNN identifies metric neighborhoods in multi-dimensional feature space:

* When :math:`K=1`, the algorithm decomposes the feature space into a **Voronoi tessellation**, where each polyhedral cell contains points closest to a single training instance.
* **Small :math:`K` (e.g. :math:`K=1`)**: Creates intricate, fragmented decision boundaries that are highly sensitive to noise points (high variance, overfitting).
* **Large :math:`K`**: Smooths the decision boundaries, creating broad regional consensus boundaries (high bias, underfitting).
* Query predictions evaluate an expanding metric hypersphere centered at the query vector until :math:`K` points are enclosed.

.. legacy-anchor:: when-to-use-and-scaling-considerations

When to Use and Scaling Considerations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use K-Nearest Neighbors when:

* The dataset is small to medium-sized where storage and inference latency permit.
* Decision boundaries are highly non-linear or irregular with multiple cluster modes.
* Zero training phase (:math:`O(1)`) is needed without offline parameter fitting.
* New training instances arrive continuously and must be incorporated immediately.

**Practical Examples**:

* **Recommendation Systems**: Collaborative filtering recommending products based on similar user histories.
* **Pattern Recognition**: Optical character recognition (OCR) and gesture classification.
* **Personalized Healthcare**: Matching patient biomarker panels to historical case records.
* **Spatial Anomaly Detection**: Identifying localized geographic anomalies in environmental monitoring.

Code Implementation (Python - Scikit-Learn)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.datasets import load_iris
   from sklearn.metrics import accuracy_score
   from sklearn.model_selection import train_test_split
   from sklearn.neighbors import KNeighborsClassifier
   from sklearn.preprocessing import StandardScaler

   # Sample dataset
   X, y = load_iris(return_X_y=True)

   # Partition into training and test splits
   X_train, X_test, y_train, y_test = train_test_split(
       X, y, test_size=0.25, random_state=42
   )

   # Mandatory: standardize features so scale differences do not distort distance
   scaler = StandardScaler()
   X_train_scaled = scaler.fit_transform(X_train)
   X_test_scaled = scaler.transform(X_test)

   # Initialize and fit KNN classifier with K=5
   model = KNeighborsClassifier(n_neighbors=5, metric="euclidean", weights="uniform")
   model.fit(X_train_scaled, y_train)

   # Predict and evaluate performance metrics
   y_pred = model.predict(X_test_scaled)
   print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.4f}")

Core Assumptions
~~~~~~~~~~~~~~~~

1. **Spatial Locality Assumption**: Data points that are close in feature space share the same class or similar continuous targets.
2. **Proper Feature Scaling**: All features must be normalized or standardized to prevent large-magnitude features from dominating distance calculations.
3. **Limited Noise**: Training data must have low noise, as mislabeled instances directly distort neighborhood voting.
4. **Meaningful Distance Metric**: The chosen metric (Euclidean, Manhattan) accurately reflects semantic similarity in the domain.

Advantages
~~~~~~~~~~

* **Simplicity and Transparency**: Very intuitive concept with zero mathematical assumptions about data distributions.
* **No Training Phase**: Instant :math:`O(1)` training (lazy learning); model updates simply append new data points.
* **Handles Multi-Class Naturally**: Naturally accommodates multi-class classification and complex non-linear topologies.
* **Flexible Distance Metrics**: Accommodates various domain-specific distance metrics (Euclidean, Manhattan, Hamming).

Disadvantages and Limitations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Slow Inference Latency**: Evaluating distances against all :math:`N` points costs :math:`O(N \cdot d)` per query without spatial trees.
* **High Memory Consumption**: Must retain the entire training dataset in active memory.
* **Curse of Dimensionality**: In high dimensions, pairwise distances become uniform, destroying neighborhood contrast.
* **Sensitive to Scale and Noise**: Unscaled features or irrelevant noise dimensions severely degrade accuracy.

Scikit-Learn Hyperparameters Reference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Key Scikit-Learn Hyperparameters for KNeighborsClassifier
   :header-rows: 1
   :widths: 22 18 15 45

   * - Parameter
     - Type
     - Default
     - Description and Tuning Effect
   * - ``n_neighbors``
     - int
     - ``5``
     - Number of neighbors :math:`K` to query. Smaller values overfit noise; larger values smooth boundaries.
   * - ``weights``
     - str or callable
     - ``'uniform'``
     - Weight function: ``'uniform'`` (all votes equal), ``'distance'`` (inversely proportional to distance).
   * - ``metric``
     - str or callable
     - ``'minkowski'``
     - Distance metric: ``'minkowski'``, ``'euclidean'``, ``'manhattan'``, ``'chebyshev'``.
   * - ``p``
     - int
     - ``2``
     - Power parameter for Minkowski metric: :math:`p=1` for Manhattan distance, :math:`p=2` for Euclidean distance.
   * - ``algorithm``
     - str
     - ``'auto'``
     - Search algorithm: ``'auto'``, ``'ball_tree'``, ``'kd_tree'``, ``'brute'``.

Real-World Applications
~~~~~~~~~~~~~~~~~~~~~~~

* **Collaborative Filtering**: Finding similar user profiles for media and e-commerce recommendations.
* **Handwritten Digit Recognition**: Classifying numeric digits from pixel intensity distance profiles.
* **Spatial Real Estate Appraisal**: Pricing homes based on recent sales of neighboring properties.
* **Local Anomaly Detection**: Flagging equipment sensor profiles that lack nearby normal neighbors.

.. _naive-bayes:

Naive Bayes
-----------

Naive Bayes is a family of generative probabilistic classifiers founded on
**Bayes' Theorem** with the foundational "naive" assumption of conditional
independence between all features given the class label.

.. figure:: ../assets/naive-bayes-architecture.svg
   :alt: Three-card infographic for Naive Bayes showing Bayes' theorem formula, conditional independence product assumption, pipeline architecture, and query probability comparison.
   :align: center
   :width: 100%
   :class: topic-infographic

   Naive Bayes computes fast probabilistic classifications by multiplying independent feature likelihoods.

Bayes' Theorem and Conditional Independence
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Given a class variable :math:`C` and dependent feature vector :math:`\mathbf{x} = (x_1, \dots, x_n)`:

.. math::

   P(C \mid \mathbf{x}) = \frac{P(\mathbf{x} \mid C) P(C)}{P(\mathbf{x})}

Under the **naive conditional independence assumption**, the joint likelihood
decomposes into a product of individual marginal likelihoods:

.. math::

   P(\mathbf{x} \mid C) = \prod_{i=1}^n P(x_i \mid C)

The classification decision selects the class with the maximum posterior
probability (**Maximum A Posteriori / MAP rule**):

.. math::

   \hat{C} = \arg\max_C \left[ P(C) \prod_{i=1}^n P(x_i \mid C) \right]

Because the denominator :math:`P(\mathbf{x})` is constant across all candidate
classes, it does not alter the argmax ranking and is omitted.

Laplace Smoothing
~~~~~~~~~~~~~~~~~

If a feature value never appears with a class in the training set, its estimated
likelihood becomes :math:`0`, which collapses the entire likelihood product to
zero. **Laplace (Additive) Smoothing** resolves this by adding a pseudo-count
:math:`\alpha`:

.. math::

   P(x_i = v \mid C) = \frac{\text{count}(x_i = v, C) + \alpha}{\sum \text{count}(x_k, C) + \alpha K_i}

where :math:`K_i` is the number of distinct values for feature :math:`i`, and
:math:`\alpha = 1.0` is the standard Laplace smoothing factor.

Geometrical Interpretation
~~~~~~~~~~~~~~~~~~~~~~~~~~

Geometrically, Naive Bayes models class-conditional probability density
distributions in multi-dimensional space:

* Under **Gaussian Naive Bayes**, each class is represented as an axis-aligned multidimensional Gaussian ellipsoid with zero off-diagonal covariance (because independence implies zero covariance between features).
* The decision boundary is the multi-dimensional manifold where posterior probabilities between candidate classes are identical (:math:`P(C_1 \mid \mathbf{x}) = P(C_2 \mid \mathbf{x})`).
* When feature variances are equal across classes, the decision boundary is linear; when variances differ, the boundary forms quadratic curves.

.. legacy-anchor:: when-to-use-and-model-variants

When to Use and Model Variants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use Naive Bayes when:

* Features are high-dimensional and sparse (e.g., text document terms, TF-IDF vectors).
* Training data is limited and computationally expensive models would overfit.
* Ultra-fast training (:math:`O(N \cdot d)`) and instantaneous inference are needed.
* Features are approximately independent or correlations are weak.

**Practical Examples**:

* **Email Spam Filtering**: Classifying messages into spam or inbox based on keyword tokens.
* **Sentiment Analysis**: Detecting positive or negative sentiment in product reviews.
* **Document Topic Classification**: Categorizing news articles into politics, sports, tech, or business.
* **Medical Triage Screening**: Rapid screening based on discrete symptoms.

Key model variants in scikit-learn include:

* ``MultinomialNB``: for discrete word counts and term frequencies.
* ``BernoulliNB``: for binary word presence/absence indicators.
* ``GaussianNB``: for continuous numeric features modeled via normal distributions.
* ``ComplementNB``: designed for imbalanced text classification datasets.

Code Implementation (Python - Scikit-Learn)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.datasets import fetch_20newsgroups
   from sklearn.feature_extraction.text import TfidfVectorizer
   from sklearn.metrics import accuracy_score
   from sklearn.model_selection import train_test_split
   from sklearn.naive_bayes import MultinomialNB
   from sklearn.pipeline import make_pipeline

   # Sample text dataset
   categories = ["alt.atheism", "soc.religion.christian", "comp.graphics", "sci.med"]
   newsgroups = fetch_20newsgroups(subset="train", categories=categories)

   # Partition into training and test splits
   X_train, X_test, y_train, y_test = train_test_split(
       newsgroups.data, newsgroups.target, test_size=0.25, random_state=42
   )

   # Create TF-IDF + Multinomial Naive Bayes pipeline
   model = make_pipeline(
       TfidfVectorizer(stop_words="english", max_features=5000),
       MultinomialNB(alpha=1.0)
   )
   model.fit(X_train, y_train)

   # Predict and evaluate performance metrics
   y_pred = model.predict(X_test)
   print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.4f}")

Core Assumptions
~~~~~~~~~~~~~~~~

1. **Conditional Feature Independence**: Features are conditionally independent given the class label.
2. **Feature Completeness**: All relevant features are included and equally weighted.
3. **Weak Multicollinearity**: Feature correlations are weak or negligible.
4. **Distribution Conformity**: Continuous features follow a normal distribution (GaussianNB); discrete counts follow a multinomial distribution (MultinomialNB).

Advantages
~~~~~~~~~~

* **Ultra-Fast Training and Scoring**: Requires only a single linear pass (:math:`O(N \cdot d)`) over the training data.
* **Scales to Massive Vocabularies**: Immune to the curse of dimensionality that degrades distance-based classifiers.
* **Performs on Small Datasets**: Highly effective even with limited training examples per class.
* **Calibrated Probabilistic Output**: Produces multi-class posterior probability estimates.

Disadvantages and Limitations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Violated Independence Assumption**: Real-world features are rarely independent, biasing probability magnitudes.
* **Correlated Features Skew Calibration**: Highly correlated features artificially multiply likelihoods, over-confidently skewing probabilities.
* **Zero-Frequency Problem**: Unseen test feature values require additive smoothing (:math:`\alpha = 1.0`).
* **Less Expressive on Complex Tabular Data**: Tree ensembles and neural networks easily outperform it when non-linear feature interactions dominate.

Scikit-Learn Hyperparameters Reference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Key Scikit-Learn Hyperparameters for Naive Bayes Models
   :header-rows: 1
   :widths: 22 18 15 45

   * - Parameter
     - Type
     - Default
     - Description and Tuning Effect
   * - ``var_smoothing``
     - float
     - ``1e-9``
     - (GaussianNB) Portion of largest feature variance added to variances for calculation stability.
   * - ``alpha``
     - float
     - ``1.0``
     - (MultinomialNB/BernoulliNB) Additive Laplace (:math:`\alpha=1.0`) or Lidstone (:math:`\alpha < 1.0`) smoothing parameter.
   * - ``fit_prior``
     - bool
     - ``True``
     - Whether to learn class prior probabilities :math:`P(C)` from training data. If ``False``, uniform priors are used.
   * - ``class_prior``
     - array-like
     - ``None``
     - Prior probabilities of the classes. If specified, priors are not adjusted according to the data.

Real-World Applications
~~~~~~~~~~~~~~~~~~~~~~~

* **Email Spam Detection**: Real-time incoming email filtering in production mailservers.
* **Sentiment Analysis**: Rapid sentiment scoring on customer reviews, feedback forms, and social media.
* **Document and Article Tagging**: Automated topic tagging for digital news publications and libraries.
* **Language Identification**: Detecting human language based on character n-gram frequency distributions.

.. _perceptron:

Perceptron
----------

The Perceptron is the foundational supervised learning algorithm for **binary
classification**, introduced by Frank Rosenblatt in 1957. As the simplest form of
an artificial neuron, the Perceptron computes a linear combination of input features
and applies a hard threshold activation function to predict discrete class labels
:math:`\hat{y} \in \{-1, +1\}`.

.. figure:: ../assets/core-ml-perceptron.svg
   :alt: Perceptron infographic showing linear separating hyperplane, normal weight vector, positive and negative class points, and misclassified error updates.
   :align: center
   :width: 100%
   :class: topic-infographic

   The Perceptron iteratively adjusts its linear separating hyperplane upon classification errors until convergence.

Mathematical Formulation
~~~~~~~~~~~~~~~~~~~~~~~~

The Perceptron computes a weighted sum of inputs plus an intercept bias:

.. math::

   z = \mathbf{w}^T \mathbf{x} + w_0 = \sum_{j=1}^p w_j x_j + w_0

Predictions are generated via the unit step (sign) activation function:

.. math::

   f(\mathbf{x}) = \operatorname{sign}(z) = \begin{cases} +1 & \text{if } \mathbf{w}^T \mathbf{x} + w_0 \ge 0 \\ -1 & \text{if } \mathbf{w}^T \mathbf{x} + w_0 < 0 \end{cases}

Perceptron Learning Rule
^^^^^^^^^^^^^^^^^^^^^^^^

The Perceptron uses an **error-driven online update rule**. Parameters remain
unchanged when a training example is correctly classified (:math:`y_i = \hat{y}_i`).
When a sample :math:`\mathbf{x}_i` is misclassified (:math:`y_i \ne \hat{y}_i`), weights
and bias are updated by adding or subtracting the scaled input vector:

.. math::

   \mathbf{w} \leftarrow \mathbf{w} + \eta (y_i - \hat{y}_i) \mathbf{x}_i \qquad w_0 \leftarrow w_0 + \eta (y_i - \hat{y}_i)

where :math:`\eta > 0` is the learning rate hyperparameter. Start with zero
weights and bias, visit each example in turn, and repeat until a full pass
makes no mistakes or a preset epoch limit is reached.

Novikoff's Convergence Theorem
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If a dataset is **linearly separable** by a hyperplane with geometric margin :math:`\gamma > 0`,
and all feature vectors are bounded by radius :math:`R = \max_i \|\mathbf{x}_i\|_2`,
the Perceptron algorithm is guaranteed to converge to a separating hyperplane in at
most :math:`k` mistake updates:

.. math::

   k \le \left( \frac{R}{\gamma} \right)^2

Notably, this mistake bound is independent of the number of training instances :math:`N`
or feature dimensions :math:`p`.

Geometrical Interpretation
~~~~~~~~~~~~~~~~~~~~~~~~~~

Geometrically, the equation :math:`\mathbf{w}^T \mathbf{x} + w_0 = 0` defines a
:math:`(p-1)`-dimensional hyperplane that partitions the feature space into two
half-spaces:

* The weight vector :math:`\mathbf{w}` is strictly **orthogonal (perpendicular)**
  to the decision surface and points into the positive decision region (:math:`\hat{y} = +1`).
* The bias term :math:`w_0` determines the orthogonal offset distance of the
  hyperplane from the coordinate origin.
* When a positive point (:math:`y_i = +1`) is incorrectly classified as negative
  (:math:`\hat{y}_i = -1`), adding :math:`\eta \mathbf{x}_i` rotates the normal
  vector :math:`\mathbf{w}` toward :math:`\mathbf{x}_i`, moving the hyperplane
  closer to properly enclosing that observation.

When to Use and The XOR Limitation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For binary inputs, the AND rule uses :math:`\mathbf{w}=(1,1)` and
:math:`w_0=-1.5`. The point :math:`(1,1)` scores :math:`0.5` and receives
label :math:`+1`. The points :math:`(1,0)` and :math:`(0,1)` score
:math:`-0.5`, and :math:`(0,0)` scores :math:`-1.5`. All three receive label
:math:`-1`. The line :math:`x_1+x_2=1.5` separates the classes. For XOR, the
positive points lie on opposite corners, so no single line separates them
from the other two corners.

* **Linearly Separable Problems**: Efficient baseline for high-dimensional, linearly
  separable sparse classification.
* **Online Streaming Data**: Updates weights sequentially one observation at a time
  without storing the dataset in memory.
* **The XOR Limitation**: In 1969, Marvin Minsky and Seymour Papert proved that a
  single-layer Perceptron cannot compute non-linear logical functions like Exclusive OR (XOR).
  This limitation demonstrates why non-linear activation functions and multiple
  interconnected hidden layers are required (see :ref:`neural-networks`).

Code Implementation (Python - Scikit-Learn)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from sklearn.linear_model import Perceptron
   from sklearn.preprocessing import StandardScaler
   from sklearn.pipeline import make_pipeline
   from sklearn.model_selection import train_test_split
   from sklearn.metrics import classification_report

   # Partition dataset into train and test splits
   X_train, X_test, y_train, y_test = train_test_split(
       X, y, test_size=0.25, random_state=42
   )

   # Standardize features and train Perceptron estimator
   pipeline = make_pipeline(
       StandardScaler(),
       Perceptron(max_iter=1000, tol=1e-3, eta0=1.0, random_state=42)
   )
   pipeline.fit(X_train, y_train)

   # Evaluate classification accuracy
   y_pred = pipeline.predict(X_test)
   print(classification_report(y_test, y_pred))

Core Assumptions
~~~~~~~~~~~~~~~~

1. **Linear Separability**: Requires classes to be cleanly separable by a linear hyperplane to guarantee convergence.
2. **Feature Scale Uniformity**: Inputs should be standardized to prevent dominant-scale features from skewing update directions.
3. **Binary Classification**: Fundamentally designed for binary :math:`\{-1, +1\}` tasks (extended to multi-class via One-vs-Rest).

Advantages
~~~~~~~~~~

* **Instant Training Convergence on Separable Data**: Fast convergence bounded by Novikoff's theorem.
* **Streaming and Online Learning**: Supports true out-of-core online learning via ``partial_fit``.
* **Minimal Computational Overhead**: Extremely lightweight :math:`O(p)` inference latency requiring only a single dot product.

Disadvantages and Limitations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Non-Convergence on Non-Separable Data**: If data is not linearly separable, weights oscillate endlessly without stopping unless bounded by ``max_iter``.
* **No Calibrated Probabilities**: Produces binary step predictions :math:`\pm 1`, unlike Logistic Regression which yields calibrated confidence probabilities.
* **Non-Unique Hyperplane**: The final separating plane depends on the arbitrary presentation order of training examples.

Scikit-Learn Hyperparameters Reference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Key Scikit-Learn Hyperparameters for Perceptron
   :header-rows: 1
   :widths: 20 18 15 47

   * - Parameter
     - Type
     - Default
     - Description and Tuning Effect
   * - ``penalty``
     - str
     - ``None``
     - Regularization penalty to apply (``'l1'``, ``'l2'``, or ``'elasticnet'``).
   * - ``alpha``
     - float
     - ``0.0001``
     - Constant that multiplies the regularization term if ``penalty`` is set.
   * - ``max_iter``
     - int
     - ``1000``
     - Maximum number of passes over the training data (epochs).
   * - ``tol``
     - float
     - ``1e-3``
     - Stopping criterion threshold; training halts when loss does not improve by ``tol``.
   * - ``eta0``
     - float
     - ``1.0``
     - Constant learning rate by which weight updates are multiplied.
   * - ``random_state``
     - int
     - ``None``
     - Seed used to shuffle the data when ``shuffle=True``.

Real-World Applications
~~~~~~~~~~~~~~~~~~~~~~~

* **Online Click-Through Baseline**: Lightweight baseline for high-throughput streaming pipelines.
* **Large-Scale Sparse Text Filtering**: Rapid linear classification on sparse bag-of-words vectors.
* **Hardware-Constrained Embedded Devices**: Extreme low-power inference where dot-product arithmetic is implemented directly in silicon.
* **Atomic Neural Building Block**: Serves as the conceptual and structural unit for modern deep Multilayer Perceptrons.

.. _neural-networks:

Neural Networks and Multilayer Perceptrons
------------------------------------------

A Neural Network (or Multilayer Perceptron, MLP) is a machine learning model
structured as interconnected layers of artificial neurons. By combining linear
combinations with non-linear activation functions across hidden layers, neural
networks can learn complex, hierarchical feature representations.

The input holds the features, each hidden layer computes an intermediate
representation, and the output layer produces task-specific values such as
logits or a numeric prediction. A shallow MLP has few hidden layers. A deep
neural network composes many successive transformations. There is no universal
layer-count cutoff for depth. Additional depth can represent more structured
relationships, with costs in training, serving, and tuning. Compare the model
with a shallow baseline on the same validation split.

.. figure:: ../assets/neural-network-architecture.svg
   :alt: Three-card infographic for Neural Networks showing artificial neuron weighted sum, activation functions, forward and backward pass pipeline, and network topology with non-linear decision boundary.
   :align: center
   :width: 100%
   :class: topic-infographic

   Neural networks combine linear transformations with non-linear activations to learn arbitrary decision surfaces.

.. _neural-activation-functions:

Neuron Forward Pass and Activation Functions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For neuron :math:`j` in layer :math:`l`:

1. **Weighted Linear Sum**:

   .. math::

      z_j^{(l)} = \sum_{i} w_{ij}^{(l)} a_i^{(l-1)} + b_j^{(l)}

2. **Non-linear Activation**:

   .. math::

      a_j^{(l)} = \phi\left(z_j^{(l)}\right)

Common activation functions :math:`\phi` introduce non-linearity so stacked
layers can approximate curved decision boundaries rather than collapsing into a
single linear projection:

.. figure:: ../assets/neural-activation-functions.svg
   :alt: Four-panel comparison of Sigmoid, Tanh, ReLU, and Softmax activation functions showing mathematical shapes, formulas, output ranges, and gradient trade-offs.
   :align: center
   :width: 100%
   :class: topic-infographic

   Comparison of core neural network activation functions: output bounds, functional curves, and architectural roles.

.. list-table:: Neural network activation functions reference
   :header-rows: 1
   :widths: 15 28 15 42

   * - Activation
     - Formula
     - Output Range
     - Gradient Behavior & Typical Role
   * - **Sigmoid**
     - :math:`\sigma(z) = \frac{1}{1 + e^{-z}}`
     - :math:`(0, 1)`
     - Binary classification output heads; saturates at large :math:`|z|`, causing vanishing gradients in deep hidden stacks.
   * - **Tanh**
     - :math:`\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}}`
     - :math:`(-1, +1)`
     - Zero-centered; common for candidate states in LSTM and GRU cells. It saturates at large :math:`|z|`.
   * - **ReLU**
     - :math:`f(z) = \max(0, z)`
     - :math:`[0, +\infty)`
     - Common hidden-layer activation with slope 1 for :math:`z > 0`. Units that stay in the negative region can stop learning because the slope there is zero.
   * - **Leaky ReLU**
     - :math:`f(z) = \max(z, \alpha z)` for :math:`0 < \alpha < 1`
     - :math:`(-\infty, +\infty)`
     - Keeps a small positive slope :math:`\alpha` on negative inputs. Inspect activation and gradient distributions if many ReLU units become inactive.
   * - **Softmax**
     - :math:`\sigma(z)_i = \frac{e^{z_i}}{\sum_j e^{z_j}}`
     - :math:`(0, 1),\; \sum = 1`
     - Multi-class classification heads and LLM vocabulary output distributions.

Softmax acts on a vector of logits. Each output depends on every logit.
For layer-wise tensor shapes and a worked prediction, see
:ref:`ai-neural-forward-pass`.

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
rates, momentum, and decoupled weight decay regularization. For grid-structured
data such as images where spatial locality and weight sharing are required, see
:ref:`ai-convolutional-neural-networks`.

Follow a gradient through a single neuron in :ref:`ai-neural-backpropagation`,
then compare update rules in :ref:`ml-gradient-optimizers`.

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
