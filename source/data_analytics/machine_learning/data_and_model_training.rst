.. _data-and-model-training:

=================================================================
Data and Model Training: Lifecycle, Pipelines, and Best Practices
=================================================================

.. container:: infographic-desktop-layout

   .. figure:: ../assets/ml-decision-boundary-and-training-pipeline.svg
      :alt: Non-linear statistical decision boundary in 2D feature space separating two classes alongside the core 5-stage machine learning engineering pipeline from data to deployment.
      :align: center
      :width: 100%
      :class: topic-infographic

      Statistical decision boundary learned across feature space and the core 5-stage machine learning lifecycle.

Overview
--------

A machine-learning system is not just a mathematical model. It is an end-to-end
**operational pipeline** that begins with a business problem and terminates in
a continuously monitored production service. In real-world enterprise systems,
the vast majority of project failures originate from the **data engineering**
and **operational serving** stages, rather than the choice of algorithmic
architecture.

The foundational principle of modern machine-learning engineering is
**Data-Centric AI**: once a sensible, well-understood model family is selected,
improving data quality—curating cleaner labels, collecting representative
edge-case samples, eliminating information leakage, and engineering informative
features—consistently delivers larger, faster, and cheaper gains than endless
hyperparameter tuning. The classic operational rule remains absolute:
**"garbage in, garbage out"**.

.. contents:: Table of Contents
   :local:
   :depth: 2

---

.. _the-ml-lifecycle:

The End-to-End Machine Learning Lifecycle
-----------------------------------------

Machine-learning engineering differs fundamentally from traditional software
development. While traditional code executes deterministic logic against
input states, machine-learning systems induce decision boundaries from empirical
data distributions. Because real-world data distributions constantly evolve,
machine-learning systems are inherently cyclical.

.. figure:: ../assets/ml-lifecycle-stages-and-feedback-loops.svg
   :alt: The 8-stage machine learning lifecycle showing data stages, modelling stages, operations stages, and closed-loop retraining feedback.
   :align: center
   :width: 100%
   :class: topic-infographic

   The 8-stage ML lifecycle: four data stages, two modelling stages, and two operations stages linked by telemetry feedback.

The lifecycle comprises eight distinct stages organized across three operational
phases:

1. **Data Stages (Stages 1–4)**: Where over 80% of production errors, biases,
   and performance bottlenecks originate.
2. **Modelling Stages (Stages 5–6)**: Where model capacity, loss functions, and
   hyperparameter search spaces are tuned against held-out validation folds.
3. **Operations Stages (Stages 7–8)**: Where serialization, low-latency serving,
   drift detection, and automated retraining loops are maintained.

.. list-table:: The 8 Stages of the Machine Learning Lifecycle
   :header-rows: 1
   :widths: 18 28 26 28

   * - Stage
     - Key Operational Question
     - Typical Deliverable / Output
     - Common Failure Mode
   * - **1. Define Problem**
     - What business decision will the model support? How is success quantified?
     - Target variable specification, evaluation metric, SLA latency/cost constraints
     - Optimizing a mathematical proxy metric that does not correlate with business value
   * - **2. Collect Data**
     - What data exists, and is it representative of real production traffic?
     - Raw dataset extracts, upstream data source lineage, schema contracts
     - Severe sampling bias, class imbalance, or unrepresentative historical cohorts
   * - **3. Clean & Label**
     - Is the ground truth correct, and are the training labels trustworthy?
     - Cleaned dataset, deduplicated records, documented labeling guidelines
     - Label noise, annotator disagreement, unhandled missingness, silent duplicates
   * - **4. Features & Split**
     - Which signals aid prediction? How do we partition data fairly?
     - Domain features, encodings, strictly isolated train/validation/test splits
     - Catastrophic data leakage (fitting scalers/imputers before splitting)
   * - **5. Train Model**
     - Which model family, loss objective, and regularization penalty to use?
     - Fitted parameter weights :math:`\theta`, convergence loss curves
     - Underfitting (insufficient capacity) or overfitting (memorizing training noise)
   * - **6. Evaluate & Tune**
     - How accurately does the model generalize to unseen data and sub-cohorts?
     - Tuned hyperparameters, ROC/PR curves, slice-based error diagnostics
     - Data peeking / tuning hyperparameters on the held-out test set
   * - **7. Deploy Model**
     - How do we serve predictions reliably at target throughput and latency?
     - Containerized inference service, serialized pipeline artifact, REST/gRPC API
     - Train-serving skew (mismatched feature code between training and serving)
   * - **8. Monitor & Retrain**
     - Has the input distribution shifted, or has concept relationship degraded?
     - Drift telemetry (PSI/KS tests), performance alarms, retraining triggers
     - Silent accuracy decay from unmonitored covariate shift or concept drift

Closed-Loop Retraining Feedback
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Monitoring is not the end of the lifecycle—it is the catalyst for the next
iteration. Telemetry from Stage 8 triggers two vital operational loops:

* **Automated Retraining**: When Population Stability Index (PSI) or Kolmogorov-Smirnov
  (KS) statistics breach drift thresholds, scheduled jobs retrain the existing
  pipeline architecture on fresh data distributions.
* **Targeted Data Collection**: Error analysis isolates low-confidence prediction
  slices and false positives, prompting engineers to curate new labeled edge cases
  at Stage 2.

---

.. _types-of-learning-problems:

Taxonomy of Machine Learning Problems
-------------------------------------

Before engineering features or choosing an algorithm, the analytical task must be
mapped to the correct mathematical paradigm.

.. list-table:: Core Learning Problem Paradigms
   :header-rows: 1
   :widths: 22 24 24 30

   * - Paradigm
     - Input Training Signal
     - Core Learning Goal
     - Industry Examples
   * - **Supervised: Classification**
     - Inputs :math:`X` with discrete categorical labels :math:`y \in \{0, 1, \dots, C\}`
     - Predict a discrete class assignment or calibrated probability
     - Email spam filtering, payment fraud detection, medical diagnostic imaging
   * - **Supervised: Regression**
     - Inputs :math:`X` with continuous numeric targets :math:`y \in \mathbb{R}`
     - Predict a continuous scalar quantity
     - Cloud server latency forecasting, real estate pricing, supply chain demand
   * - **Unsupervised Learning**
     - Inputs :math:`X` only; no ground truth target labels provided
     - Discover latent structures, groupings, or compressed representations
     - Customer behavioral clustering (K-Means), anomaly detection, PCA projection
   * - **Self-Supervised Learning**
     - Inputs :math:`X` where supervisory labels are generated from the data itself
     - Learn generalized latent representations via proxy pretext tasks
     - Next-token language modeling (LLMs), masked autoencoders for vision (ViT)
   * - **Reinforcement Learning**
     - Dynamic interaction between an agent and an environment
     - Maximize cumulative scalar reward signal over sequential actions
     - Autonomous robotics, game playing (AlphaGo), algorithmic order execution

---

.. _understanding-data:

Anatomy of a Dataset and Feature Engineering
--------------------------------------------

In supervised machine learning, observations are structured into a tabular matrix
(or collection of tensors). Understanding the structural role of each column is
vital to preventing silent modeling bugs.

.. figure:: ../assets/dataset-anatomy-and-feature-types.svg
   :alt: Anatomy of a tabular dataset showing sample rows, feature matrix X, target label y, and excluded identifiers, alongside feature preprocessing taxonomy.
   :align: center
   :width: 100%
   :class: topic-infographic

   Deconstructing tabular dataset anatomy into features, target labels, and excluded identifiers alongside the feature taxonomy.

Dataset Anatomy
~~~~~~~~~~~~~~~

Consider a typical customer churn dataset used to predict subscription
cancellation:

.. list-table:: Customer Churn Tabular Dataset
   :header-rows: 1
   :widths: 16 12 16 20 18 18

   * - customer_id
     - age
     - city
     - monthly_spend
     - tenure_months
     - churned (label)
   * - ``1001``
     - 34
     - Pune
     - 1,250
     - 18
     - ``0`` (Retained)
   * - ``1002``
     - 52
     - Delhi
     - 430
     - 4
     - ``1`` (Churned)
   * - ``1003``
     - 27
     - Mumbai
     - 2,100
     - 30
     - ``0`` (Retained)
   * - ``1004``
     - 45
     - *(missing)*
     - 980
     - 9
     - ``1`` (Churned)

Three foundational concepts govern this data representation:

1. **Feature Matrix :math:`X` and Target Vector :math:`y`**: The predictive
   attributes (``age``, ``city``, ``monthly_spend``, ``tenure_months``) form the
   feature matrix :math:`X \in \mathbb{R}^{N \times d}`. The target variable
   (``churned``) forms the vector :math:`y \in \{0, 1\}^N`. The model learns a
   parameterized mapping :math:`f(X) \approx y`.
2. **Identifiers are NOT Features**: Unique primary keys (such as
   ``customer_id``, session tokens, or UUIDs) carry zero generalized pattern.
   Including identifiers in training causes severe memorization, allowing models
   to achieve misleadingly high training accuracy while failing completely on
   new entities.
3. **Explicit Schema Contracts**: The schema defines each column's name, data
   type, allowed range, and nullability rules. Enforcing schema validation at the
   ingestion boundary prevents silent data corruption (such as negative ages or
   malformed currency strings) from degrading downstream estimators.

Feature Preprocessing Taxonomy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Different data types require specialized mathematical transformations before
they can be consumed by machine-learning estimators:

.. list-table:: Feature Taxonomy and Standard Transformation Strategies
   :header-rows: 1
   :widths: 20 25 25 30

   * - Feature Kind
     - Mathematical Description
     - Domain Examples
     - Standard Preprocessing Strategy
   * - **Numerical Continuous**
     - Real-valued quantities in an interval :math:`x \in [a, b]`
     - Customer spend, server latency, ambient temperature
     - Standardize (``StandardScaler``) or scale robustly (``RobustScaler``); clip extreme IQR outliers
   * - **Numerical Discrete**
     - Non-negative integer counts :math:`x \in \mathbb{N}_0`
     - Click counts, retry attempts, items purchased
     - Apply :math:`\log(1 + x)` (``log1p``) to compress long-tailed distributions; quantile binning
   * - **Categorical Nominal**
     - Unordered discrete category levels
     - City of residence, device type, HTTP method
     - One-hot encoding (for low cardinality); smoothed out-of-fold target encoding or hashing (for high cardinality)
   * - **Categorical Ordinal**
     - Discrete categories with intrinsic hierarchical order
     - Account tier (Basic < Pro < Enterprise), education level
     - Ordinal integer encoding preserving monotonic rank (:math:`0 < 1 < 2`)
   * - **Binary & Flags**
     - Mutually exclusive two-state variables
     - ``is_member``, ``has_credit_card``, ``email_verified``
     - Map directly to boolean binary indicators :math:`\{0, 1\}`
   * - **Unstructured: Text**
     - Sequential tokens and natural language strings
     - Product reviews, support tickets, commit messages
     - Subword tokenization, TF-IDF n-grams, or dense pretrained transformer embeddings
   * - **Unstructured: Vision & Audio**
     - 2D/3D pixel matrices or 1D audio waveforms
     - Satellite imagery, voice commands, diagnostic scans
     - Normalize channels to :math:`[0, 1]`, data augmentations (flip, crop), convolutional or ViT backbones
   * - **Time Series**
     - Chronologically ordered observations
     - Stock prices, IoT sensor telemetry, daily active users
     - Lagged features (:math:`t-1, t-7`), rolling window aggregates (mean, std), strictly chronological splits
   * - **Relational / Graphs**
     - Nodes and topological edge connections
     - Social networks, financial transaction graphs, molecules
     - Graph convolutional networks (GCNs), node centrality metrics, neighborhood embeddings

---

.. _data-quality-cleaning:

Data Quality, Cleaning, and Imputation
--------------------------------------

Raw enterprise datasets are messy: they contain missing values, sensor errors,
extreme outliers, and corrupted labels. Addressing these flaws systematically
is prerequisite to model fitting.

Missing Data Mechanisms
~~~~~~~~~~~~~~~~~~~~~~~

Missing values fall into three distinct statistical categories:

* **Missing Completely at Random (MCAR)**: The probability of missingness is
  entirely independent of both observed and unobserved data (e.g., a sensor
  battery dropped out at random). MCAR data can be imputed or dropped without
  introducing statistical bias.
* **Missing at Random (MAR)**: Missingness depends systematically on other
  *observed* features, but not on the missing value itself (e.g., younger users
  are less likely to report household income, but within a given age group,
  income missingness is random). MAR can be handled safely using conditional
  imputation (such as iterative multivariate imputation or KNN).
* **Missing Not at Random (MNAR)**: Missingness depends directly on the unobserved
  value itself (e.g., high-income earners refuse to disclose their salary).
  Dropping or naively imputing MNAR data introduces severe estimation bias. In
  addition to imputation, practitioners must add an explicit boolean indicator
  column (using ``MissingIndicator``) so the estimator can learn the informative
  nature of the absence.

.. list-table:: Imputation Strategy Comparison
   :header-rows: 1
   :widths: 24 38 38

   * - Strategy
     - Best Used For
     - Operational Trade-offs
   * - **Median / Mean**
     - Quick baseline for numerical columns with low missingness (<5%)
     - Distorts variance; reduces covariance between features
   * - **Mode / Constant**
     - Categorical features (e.g., imputing ``"missing"`` or most frequent)
     - Can artificially inflate majority class frequencies
   * - **KNN / Iterative Imputer**
     - Complex tabular datasets with correlated numerical features
     - Computationally expensive at inference time; must be fitted on train folds only
   * - **Missing Indicator Flag**
     - Informative missingness (MNAR)
     - Doubles column count for sparse features, but preserves missingness signal

Outlier Detection and Treatment
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An outlier is an observation that deviates markedly from the overall distribution.
Before removing an outlier, determine whether it represents **data corruption**
(such as an age entered as 999) or a **genuine rare event** (such as a Black
Friday transaction spike):

1. **IQR Fences**: Define boundaries using the Interquartile Range
   (:math:`\text{IQR} = Q_3 - Q_1`). Values falling outside
   :math:`[Q_1 - 1.5 \times \text{IQR}, Q_3 + 1.5 \times \text{IQR}]` are flagged.
2. **Z-Scores**: For approximately normal distributions, points with
   :math:`|z| = |\frac{x - \mu}{\sigma}| > 3.0` are candidates for review.
3. **Isolation Forests**: An unsupervised tree-based ensemble that isolates
   multivariate anomalies by measuring the depth required to separate a point.

**Operational Rule**: Never delete outliers blindly. For genuine extremes,
apply **Winsorization** (clipping values to the 1st and 99th percentiles) or
use robust estimators and transformations (such as :math:`\log(x)` or
``RobustScaler``).

Feature Scaling Dynamics
~~~~~~~~~~~~~~~~~~~~~~~~

Feature scaling standardizes the range of independent variables:

* **StandardScaler**: Transforms features to zero mean and unit variance:
  :math:`z = \frac{x - \mu}{\sigma}`.
* **MinMaxScaler**: Scales features to a fixed interval :math:`[0, 1]`:
  :math:`x_{\text{scaled}} = \frac{x - x_{\min}}{x_{\max} - x_{\min}}`.
* **RobustScaler**: Uses median and IQR, making it resilient to extreme outliers.

.. note::

   **Which models require feature scaling?**

   * **Distance-based algorithms** (kNN, K-Means, SVM) strictly require scaling
     because Euclidean distance is dominated by features with large numeric scales.
   * **Gradient-based models** (Logistic Regression, Linear Regression with L1/L2
     regularization, Neural Networks) converge far faster and apply regularized
     weight penalties equitably when all features share equal scale.
   * **Tree-based models** (Decision Trees, Random Forests, XGBoost, LightGBM)
     are completely scale-invariant; their split rules evaluate monotonic order
     rather than absolute distances.

---

.. _splitting-and-avoiding-leakage:

Splitting Data and Eliminating Data Leakage
-------------------------------------------

The single most common mistake in machine learning is **data leakage**: when
information from outside the training dataset (or from the future) influences
feature engineering, model fitting, or hyperparameter selection. Leakage produces
triumphantly optimistic validation scores that collapse upon production deployment.

The Three Partition Roles
~~~~~~~~~~~~~~~~~~~~~~~~~

To ensure objective generalization, datasets must be split into three strictly
isolated partitions:

1. **Training Set (60–80%)**: Used solely to fit model parameters (weights
   :math:`\theta`) and learn transformation statistics (medians, means, encoders).
2. **Validation Set (10–20%)**: Used to compare candidate model families, tune
   hyperparameters, select feature subsets, and choose decision thresholds.
3. **Test Set (10–20%)**: Kept in a vault. Evaluated **exactly once** after all
   modeling choices are finalized to produce an unbiased generalization estimate.
   The test set must never influence any modeling decision.

Selecting the Correct Split Topology
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A simple random split is dangerous when records violate the independent and
identically distributed (i.i.d.) assumption:

* **Stratified Split**: Preserves the exact percentage of samples for each target
  class. Mandatory for imbalanced classification tasks (such as fraud detection
  with 0.1% positive rate).
* **Group-Aware Split (``GroupKFold``)**: Used when multiple rows belong to the
  same entity (such as patient medical scans or user interaction logs). All rows
  for a given entity must reside in either the train or test set, preventing
  the model from memorizing patient-specific anatomy.
* **Time-Based Chronological Split**: Mandatory for time-series and forecasting.
  Always split chronologically: train on past data, validate on the intermediate
  period, and test on the most recent temporal window. Never use future records
  to predict past events.

The Four Deadly Sins of Data Leakage
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Target Leakage**: Including a feature that directly encodes the target
   variable or would only become available *after* the prediction event has occurred
   (for example, using ``refund_amount`` to predict whether an order is fraudulent).
2. **Preprocessing Leakage**: Fitting an imputer, scaler, PCA transformer, or
   one-hot encoder across the entire dataset *before* performing the train-test split.
3. **Duplicate / Overlap Leakage**: Failing to deduplicate data, causing identical
   or near-identical samples to appear in both the training and validation folds.
4. **Temporal Look-Ahead**: Computing moving averages, customer lifetime spend,
   or aggregations that incorporate future records into historical feature rows.

---

.. _leakage-safe-pipelines:

Putting It Together: A Leakage-Safe Pipeline in Practice
--------------------------------------------------------

The definitive pattern for robust machine-learning engineering is encapsulating
all preprocessing steps and the model estimator inside a unified
``sklearn.pipeline.Pipeline`` using ``ColumnTransformer``.

.. figure:: ../assets/leakage-safe-pipeline-architecture.svg
   :alt: Architecture of a leakage-safe scikit-learn pipeline showing ColumnTransformer branch routing, cross-validation isolation, and the 6-step production script skeleton.
   :align: center
   :width: 100%
   :class: topic-infographic

   Encapsulating multi-branch preprocessing and classification inside cross-validation to eliminate data leakage and train-serving skew.

Why the Pipeline Pattern is Mandatory
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When cross-validation evaluates a pipeline, it automatically refits every imputer,
scaler, and encoder **strictly on the training fold of each split**. The validation
fold is transformed using the fitted statistics of that training fold alone.
Zero information crosses the partition boundary.

Furthermore, the fitted ``Pipeline`` object is serialized (via ``joblib`` or ONNX)
as a **single atomic artifact**. During production serving, raw payload requests
pass through the exact same transformations as training data, guaranteeing
**zero train-serving skew**.

Reproducible Implementation
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The following production script demonstrates multi-type preprocessing, missing
value imputation, standard scaling, one-hot encoding, and 5-fold stratified
cross-validation without a single line of leakage:

.. code-block:: python

   import numpy as np
   import pandas as pd
   from sklearn.compose import ColumnTransformer
   from sklearn.impute import SimpleImputer
   from sklearn.linear_model import LogisticRegression
   from sklearn.model_selection import StratifiedKFold, cross_val_score
   from sklearn.pipeline import Pipeline
   from sklearn.preprocessing import OneHotEncoder, StandardScaler

   # 1. Synthesize realistic customer dataset with missing values
   rng = np.random.default_rng(0)
   n_samples = 600

   df = pd.DataFrame({
       "age": rng.integers(18, 70, n_samples).astype(float),
       "income": rng.lognormal(10.5, 0.5, n_samples),
       "city": rng.choice(["Pune", "Delhi", "Mumbai", "Goa"], n_samples),
       "plan": rng.choice(["basic", "pro"], n_samples),
   })

   # Inject realistic missing values (MCAR pattern)
   df.loc[rng.choice(n_samples, 60, replace=False), "age"] = np.nan
   df.loc[rng.choice(n_samples, 40, replace=False), "city"] = np.nan

   # Generate ground truth target from latent logistic relationship
   logit = (
       0.03 * (df["age"].fillna(40) - 40)
       + 0.8 * (df["plan"] == "basic")
       + 0.5 * (df["city"] == "Delhi")
       - 1.2
   )
   y = (rng.random(n_samples) < 1 / (1 + np.exp(-logit))).astype(int)

   # 2. Define semantic feature subsets
   numeric_features = ["age", "income"]
   categorical_features = ["city", "plan"]

   # 3. Assemble modular ColumnTransformer
   preprocessor = ColumnTransformer(
       transformers=[
           (
               "num",
               Pipeline([
                   ("impute", SimpleImputer(strategy="median")),
                   ("scale", StandardScaler()),
               ]),
               numeric_features,
           ),
           (
               "cat",
               Pipeline([
                   ("impute", SimpleImputer(strategy="most_frequent")),
                   ("onehot", OneHotEncoder(handle_unknown="ignore")),
               ]),
               categorical_features,
           ),
       ]
   )

   # 4. Bind preprocessor and classifier into a single deployable Pipeline
   pipeline = Pipeline(
       steps=[
           ("prep", preprocessor),
           ("model", LogisticRegression(max_iter=1000)),
       ]
   )

   # 5. Execute 5-Fold Stratified Cross-Validation (Strict Zero Leakage)
   cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
   roc_auc_scores = cross_val_score(pipeline, df, y, cv=cv, scoring="roc_auc")

   # Inspect diagnostics
   print("Missing values per column:", df.isna().sum().to_dict())
   print("ROC-AUC per fold:", roc_auc_scores.round(3))
   print("Mean ROC-AUC:", round(roc_auc_scores.mean(), 3))

   # Fit pipeline to inspect transformed dimensionality
   pipeline.fit(df, y)
   n_transformed_features = pipeline.named_steps["prep"].transform(df).shape[1]
   print("Features after preprocessing:", n_transformed_features)

.. code-block:: text

   Missing values per column: {'age': 60, 'income': 0, 'city': 40, 'plan': 0}
   ROC-AUC per fold: [0.757 0.679 0.708 0.719 0.738]
   Mean ROC-AUC: 0.72
   Features after preprocessing: 8

The four raw dataframe columns are transformed into **eight model inputs**:
two scaled continuous numbers (``age``, ``income``), four city dummy columns
(``Delhi``, ``Goa``, ``Mumbai``, ``Pune``), and two plan dummy columns
(``basic``, ``pro``).

Production-Ready Training Script Skeleton
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every production machine-learning repository should follow this standardized
6-step training skeleton:

1. **Load Versioned Data & Validate Schema**: Ingest data from a versioned store
   (e.g., DVC—see :doc:`Data Versioning for AI Systems <../../ai/data_versioning>`—Delta Lake,
   or Snowflake) and run strict schema assertion checks.
2. **Isolated Partitioning**: Partition data into train and test sets using the
   appropriate split topology (stratified, group, or temporal). Lock away the
   test set.
3. **Assemble Unified Pipeline**: Bind all ``ColumnTransformer`` preprocessing
   routines and the candidate estimator into a single ``Pipeline``.
4. **Cross-Validate & Tune**: Search hyperparameter space (via RandomizedSearchCV
   or Bayesian Optimization) strictly within training folds.
5. **Evaluate on Test Set Once**: Evaluate the champion pipeline on the held-out
   test set exactly once; perform disaggregated error analysis across demographic
   and operational slices.
6. **Log Metadata & Register Artifact**: Log parameters, metrics, git commit hash,
   and data hash to an experiment tracker (e.g., MLflow, Weights & Biases); register
   the pickled pipeline in the model registry.

---

.. _ml-core-concepts-reference:

ML Engineering Core Concepts and Technical Reference
----------------------------------------------------

The following topics cover foundational concepts essential for AI
and Machine Learning engineering and production systems:

.. admonition:: Lifecycle Architecture: End-to-End Machine Learning Lifecycle
   :class: note

   The ML lifecycle is a closed loop of eight continuous stages:
   1. *Problem Definition* (target metric, cost constraints, latency SLAs);
   2. *Data Collection* (representative sourcing, lineage, schema validation);
   3. *Cleaning and Labeling* (handling nulls, deduplication, label noise curation);
   4. *Feature Engineering and Splitting* (transformations, zero-leakage splits);
   5. *Model Training* (loss formulation, capacity optimization);
   6. *Evaluation and Tuning* (hyperparameter tuning, held-out test evaluation, slice diagnostics);
   7. *Deployment* (serialization, containerized inference, zero train-serving skew);
   8. *Monitoring and Retraining* (drift telemetry, PSI/KS tests, automated feedback loops).
   It is fundamentally cyclical: production monitoring continuously feeds data
   back into problem refinement and dataset expansion.

.. admonition:: Data Centricity: Data Quality vs. Model Complexity
   :class: note

   A machine-learning algorithm cannot learn patterns that do not
   exist in the data, and its prediction accuracy is fundamentally bounded by the
   quality and consistency of its training labels. In enterprise engineering,
   once a reasonable baseline model family is selected (such as gradient boosted
   trees or a transformer), fixing mislabeled examples, eliminating data leakage,
   resolving missingness, and engineering discriminative domain features yields
   vastly higher and more cost-effective performance gains than weeks spent
   tweaking hyperparameters.

.. admonition:: Missing Data: Taxonomy and Handling Strategies (MCAR, MAR, MNAR)
   :class: note

   * **MCAR (Missing Completely at Random)**: Missingness is independent of all
     variables. Can be imputed with median/mode or dropped if sample volume is
     large.
   * **MAR (Missing at Random)**: Missingness depends systematically on other
     observed features. Handled using conditional or iterative multivariate
     imputation (KNN, MICE).
   * **MNAR (Missing Not at Random)**: Missingness depends on the unobserved value
     itself. Must be imputed while simultaneously appending an explicit binary
     missingness indicator column (``MissingIndicator``) so the model learns the
     predictive signal of omission.
   * *Critical Rule*: All imputers must be fitted strictly on the training fold.

.. admonition:: Outlier Treatment: Outlier Detection and Handling Strategies
   :class: note

   Detect outliers using IQR fences (:math:`\pm 1.5 \times \text{IQR}`),
   Z-scores (:math:`|z| > 3`), domain business bounds, or Isolation Forests.
   Before acting, determine if the outlier is data corruption (e.g., negative age)
   or a valid rare event (e.g., flash crash). True errors should be corrected or
   removed; valid extremes should never be deleted blindly. Instead, apply
   Winsorization (clipping to percentiles), log transformations, or switch to
   tree-based estimators that are naturally robust to extreme values.

.. admonition:: Feature Scaling: Feature Scaling Mechanisms and Model Requirements
   :class: note

   Feature scaling ensures that features with large numerical ranges
   do not dominate features with small numerical ranges in optimization or distance
   calculations.

   * **Required**: Distance-based algorithms (kNN, K-Means, SVM) and gradient-based
     algorithms (Linear/Logistic Regression with L1/L2 penalties, Neural Networks).
   * **Not Required**: Tree-based algorithms (Decision Trees, Random Forests,
     XGBoost, LightGBM) evaluate individual feature thresholds independently and
     are completely invariant to monotonic scaling.
   * *Critical Rule*: Scaling statistics (mean :math:`\mu`, standard deviation
     :math:`\sigma`) must be computed on the training set only and applied to
     validation/test sets.

.. admonition:: Categorical Encoding: Categorical Encoding Strategies (One-Hot, Ordinal, Target)
   :class: note

   * **One-Hot Encoding**: Best for nominal (unordered) categories with low to
     moderate cardinality (<50 unique values). Avoid on high-cardinality features
     to prevent sparse matrix memory explosion.
   * **Ordinal Encoding**: Reserved strictly for categories with true intrinsic
     order (e.g., Education: High School < Bachelor < Master < PhD). Assigns
     sequential integers preserving monotonicity.
   * **Target Encoding**: Excellent for high-cardinality nominal features (e.g.,
     ZIP code, product ID). Replaces categories with the mean target value. To
     prevent catastrophic target leakage, target encoding must be calculated
     out-of-fold and smoothed with global prior weights.

.. admonition:: Data Leakage: Data Leakage Prevention and Pipeline Encapsulation
   :class: note

   Data leakage occurs when information unavailable at prediction
   time influences training or evaluation, producing deceptively optimistic scores.
   Common forms include target leakage (proxy features), preprocessing leakage
   (fitting scalers before splitting), group contamination (patient overlap across
   splits), and temporal look-ahead (using future data in historical training).

   *Solution*: Encapsulate all preprocessing transformations and the estimator
   inside an atomic ``sklearn.pipeline.Pipeline`` with ``ColumnTransformer``,
   enforcing that split boundaries occur *before* any transformation logic executes.

.. admonition:: Dataset Partitioning: Partitioning Strategy for Train, Validation, and Test Sets
   :class: note

   * **Training Set**: Fits parameter weights :math:`\theta`.
   * **Validation Set**: Evaluates candidate models, tunes hyperparameters, and
     guides feature selection.
   * **Test Set**: Delivers one final, unbiased estimate of generalization
     performance on genuinely unseen data.

   If the test set is repeatedly inspected to make modeling or tuning decisions,
   it effectively becomes part of the validation tuning process, introducing
   optimistic bias and invalidating its ability to reflect real-world performance.

---

.. _project-checklist-and-mistakes:

Project Checklist and Common Pitfalls
-------------------------------------

Enterprise Machine Learning Checklist
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Production Machine Learning Project Checklist
   :header-rows: 1
   :widths: 18 82

   * - Lifecycle Phase
     - Verification Criteria
   * - **Problem**
     - Is the target variable clearly defined? Does the optimization metric and decision threshold align with real business costs?
   * - **Data**
     - Are samples representative of production traffic? Are labels trustworthy? Is data versioned, lineage-tracked, and privacy-reviewed?
   * - **Cleaning**
     - Have missing values, duplicates, outliers, units, and timestamps been handled? Has schema validation been asserted?
   * - **Splitting**
     - Was data partitioned *before* any fitting? Is the split stratified, group-aware, or chronological as demanded by the problem? Is the test set locked?
   * - **Features**
     - Will every input feature be available at runtime inference? Are all scalers, imputers, and encoders fitted on training folds only?
   * - **Baseline**
     - Has a trivial baseline (e.g., majority class, mean prediction) and a simple linear baseline been established before testing complex architectures?
   * - **Training**
     - Have learning curves been analyzed? Is overfitting controlled via regularization or early stopping? Are random seeds, configs, and artifacts logged?
   * - **Evaluation**
     - Are metrics evaluated across disaggregated demographic and operational slices? Have confidence intervals and confusion matrices been generated?
   * - **Deployment**
     - Is the preprocessing pipeline serialized atomically with the model to prevent train-serving skew? Is a shadow/canary rollout plan ready?
   * - **Monitoring**
     - Are feature drift (PSI/KS), prediction drift, latency SLAs, and silent performance decay monitored with automated alerting and retraining triggers?

Common Fatal Mistakes in Machine Learning Projects
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Jumping to Complex Models First**: Implementing deep neural networks or
   heavy ensembles before inspecting raw data quality, verifying label accuracy,
   and constructing a simple baseline.
2. **Preprocessing Before Splitting**: Fitting imputers, scalers, or feature
   selectors on the entire combined dataset before creating validation partitions.
3. **Peeking at the Test Set**: Tuning hyperparameters on the held-out test set
   or reporting the maximum score of dozens of test iterations as an unbiased
   generalization figure.
4. **Accuracy on Imbalanced Data**: Relying on accuracy for imbalanced tasks
   (where a 99% majority classifier achieves 99% accuracy while finding 0% of
   frauds), or resampling validation/test sets to distort realistic class priors.
5. **Ignoring Temporal Order**: Using random cross-validation splits for time-series,
   forecasting, or event-driven logs, introducing temporal look-ahead leakage.
6. **Including Leaked Features**: Incorporating features that directly encode
   the target or could only exist after the prediction event has transpired.
7. **Deploying Without Telemetry**: Releasing an endpoint without tracking feature
   distributions, allowing silent concept drift to degrade business outcomes.
8. **Changing Multiple Variables Concurrently**: Modifying architectures, data
   splits, and features simultaneously without logging experiment metadata,
   making causal debugging impossible.

---

.. _glossary-of-terms:

Comprehensive Machine Learning Glossary
---------------------------------------

.. glossary::

   Feature / Label
     A **feature** (:math:`X`) is an independent input variable observed by the
     model. A **label** (:math:`y`) is the dependent ground-truth outcome the
     model learns to predict.

   Parameter / Hyperparameter
     A **parameter** (e.g., regression weights :math:`\beta`, neural network
     weights :math:`W`) is learned automatically from data during training. A
     **hyperparameter** (e.g., learning rate :math:`\alpha`, tree depth,
     regularization strength :math:`\lambda`) is configured by the engineer prior
     to training to govern the learning process.

   Loss Function
     A mathematical function measuring prediction error between estimated values
     :math:`\hat{y}` and true targets :math:`y` that optimization algorithms
     seek to minimize.

   Epoch / Batch / Iteration
     An **epoch** is one complete forward and backward pass over the entire training
     dataset. A **batch** is a subset of training examples processed together. An
     **iteration** is a single parameter weight update.

   Overfitting / Underfitting
     **Overfitting** occurs when a model captures random noise in the training
     data, achieving high training accuracy but poor generalization. **Underfitting**
     occurs when a model lacks capacity to capture the underlying relationship,
     yielding poor performance on both training and test data.

   Regularization
     A mathematical constraint or penalty added to the loss function (e.g., L1
     Lasso, L2 Ridge) to discourage excessively large weights, reducing model
     variance and controlling overfitting.

   Cross-Validation
     A resampling technique partitioning training data into :math:`k` subsets,
     iteratively holding out one fold for validation while training on the
     remaining :math:`k-1` folds to estimate generalization stability.

   Data Leakage
     The contamination of training data with information from outside the training
     partition or from future time horizons, producing deceptively optimistic
     evaluations.

   Stratification
     A partitioning method ensuring that each train, validation, and test fold
     maintains the identical proportion of target classes as the parent dataset.

   Pipeline
     A sequential, modular chain of data preprocessing transformers and a final
     estimator bound into a single object, ensuring strict data isolation during
     cross-validation and inference.

   Decision Threshold
     The probability cut-off (default 0.5 in binary classification) used to
     convert continuous probability scores :math:`P(y=1|X)` into discrete class
     predictions.

   Model Calibration
     The degree of agreement between predicted probability estimates and observed
     empirical event frequencies (e.g., of all samples assigned probability 0.8,
     exactly 80% should belong to the positive class).

   Ensemble Method
     A technique that combines predictions from multiple individual models (e.g.,
     Bagging in Random Forests, Boosting in XGBoost) to achieve superior predictive
     accuracy and lower variance than any single constituent model.

   Data Drift / Concept Drift
     **Data drift** (covariate shift) is a change in the input feature distribution
     :math:`P(X)` over time. **Concept drift** is a change in the underlying
     relationship between inputs and targets :math:`P(y|X)`.

   Feature Store
     A centralized data management platform that curates, versions, and serves
     consistent feature logic for both offline batch training and low-latency
     online real-time inference.

   Train-Serving Skew
     A performance discrepancy caused by differences in data processing logic,
     library versions, or feature definitions between the offline training
     pipeline and the online inference serving infrastructure.

   PSI / KS Test
     Statistical tests used to detect distribution shifts. The **Population
     Stability Index (PSI)** quantifies overall population changes; the
     **Kolmogorov-Smirnov (KS) test** assesses whether two empirical distributions
     differ significantly.

   A/B Testing
     A controlled online experimental methodology where live production traffic
     is split between a baseline model (Champion) and a candidate model (Challenger)
     to measure real business impact.

---

.. _study-plan:

Four-Week Machine Learning Study Plan
-------------------------------------

.. list-table:: 4-Week Applied Machine Learning Curriculum
   :header-rows: 1
   :widths: 14 38 48

   * - Week
     - Conceptual Focus
     - Hands-On Engineering Practice
   * - **Week 1**
     - **Data Foundations & EDA**
       * Anatomy of datasets, feature taxonomy
       * Missingness mechanisms (MCAR, MAR, MNAR)
       * Outlier detection & distribution transforms
     - Download a messy public tabular dataset (e.g., Titanic, Housing). Build
       an exploratory Jupyter notebook. Implement schema contracts, IQR outlier
       clipping, and an initial preprocessing pipeline.
   * - **Week 2**
     - **Splitting, Leakage, & Baselines**
       * Stratified, group, and temporal splits
       * The 4 forms of data leakage
       * Logistic regression & linear baselines
     - Reproduce a data leakage experiment showing how scaling before splitting
       inflates validation scores. Build a leakage-free ``ColumnTransformer``
       and evaluate stratified 5-fold cross-validation.
   * - **Week 3**
     - **Bias-Variance & Optimization**
       * Bias-variance tradeoff & learning curves
       * L1/L2 regularization dynamics
       * Hyperparameter tuning (Random/Bayesian)
     - Plot training vs validation learning curves as sample size increases.
       Implement ``RandomizedSearchCV`` inside a pipeline. Plot ROC-AUC and PR
       curves; select an optimal cost-weighted decision threshold.
   * - **Week 4**
     - **Scale, Serving, & MLOps**
       * Ensembles (Random Forest, XGBoost)
       * Pipeline serialization & serving APIs
       * Concept drift detection & monitoring
     - Serialize a champion pipeline with ``joblib``. Wrap the artifact in a
       FastAPI inference microservice. Simulate covariate drift and compute
       PSI statistics to trigger automated retraining alerts.

---

Applied Case Study: End-to-End Recommendation System
----------------------------------------------------

To see how data preparation, modeling, and serving connect in production,
consider a **movie or product recommendation system** built over user-item
interaction logs (views, ratings, skips, and watch duration):

.. figure:: ../assets/ml-recommendation-pipeline.svg
   :alt: Five-stage end-to-end recommendation system pipeline from Interaction Logs and Feature Pipeline through Matrix Factorization ranker training, FastAPI/Vector DB Inference API, and Client Surface with clicks and ratings telemetry feeding back for retraining.
   :align: center
   :width: 100%
   :class: topic-infographic

   End-to-end recommendation architecture: connecting chronological interaction logs, feature pipelines, collaborative filtering rankers, low-latency inference APIs, and live telemetry feedback.

1. **Dataset & Chronological Split:** Collect historical ``(user_id, item_id,
   rating, timestamp)`` interaction events. Split strictly by timestamp so future
   clicks never leak into historical user representations.
2. **Data Prep & Feature Engineering:** Normalize sparse user/item IDs, encode
   metadata (genres, release year, price tier), and filter noisy bot traffic or
   cold-start items into side-feature buckets.
3. **Model Training & Ranking:** Train a :doc:`Collaborative Filtering
   <collaborative_filtering>` model such as matrix factorization (or two-tower
   neural embeddings) to project users and items
   into a shared latent space, evaluating offline ranking quality with
   **NDCG@k** and **Recall@k**.
4. **Low-Latency Serving API:** Store item embeddings in a vector index for
   fast candidate retrieval, score the top-K candidates in a **FastAPI**
   service, and return ranked recommendations within strict latency budgets.
5. **Client Telemetry & Retraining:** Capture real clicks, skips, and A/B test
   click-through rate (CTR) back into the interaction store to mitigate cold-start
   decay and preference drift.

Related Topics
--------------

* :doc:`Machine Learning Fundamentals <fundamentals>`: Core learning paradigms
  and gradient descent optimization mechanics.
* :doc:`Supervised Learning Deep Dive <supervised_learning>`: Comprehensive
  guide to linear models, decision trees, support vector machines, and ensembles.
* :doc:`Model Development and Selection <model_development>`: Train-test
  splits, overfitting diagnostics, and regularized loss objectives.
* :doc:`Evaluate Predictive Models <../model_evaluation>`: Classification
  confusion matrices, ROC-AUC discrimination, and continuous regression loss metrics.
* :doc:`Computational Time Complexity <time_complexity>`: Algorithmic Big-O
  bounds for training and inference across machine learning algorithms.
* :doc:`Machine Learning for DevOps <../../devops/machine_learning_for_devops>`:
  Production infrastructure, GPU cluster sizing, and 24/7 inference serving.
* :doc:`Artificial Intelligence Learning Path <../../ai/index>`: Foundation
  models, embeddings, vector databases, and autonomous agent loops.
