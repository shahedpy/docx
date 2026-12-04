.. _model-evaluation:

Evaluate Predictive Models
==========================

Overview
--------

Model evaluation measures how accurately, reliably, and robustly a predictive
model generalizes to unseen observations. In machine learning, fitting an
algorithm to minimize training loss is only the preliminary step; an empirical
evaluation on held-out test data is mandatory to verify that the model has
discovered underlying structural relationships rather than memorizing training
noise.

Predictive tasks fall into two fundamental paradigms:

* **Classification**: Predicting discrete categorical classes or probabilities
  (for example, diagnosing disease, detecting payment fraud, or filtering spam).
* **Regression**: Predicting continuous numeric scalar quantities (for example,
  forecasting server latency, estimating house prices, or projecting quarterly revenue).

Each paradigm demands purpose-built diagnostic metrics. A single aggregate number
can mask critical operational failures, such as majority-class bias or extreme
prediction outliers. Selecting the correct metric requires aligning mathematical
loss penalties with real-world operational costs.

.. figure:: assets/model-evaluation-matrix-and-metrics.svg
   :alt: Model evaluation metrics overview: confusion matrix quadrants, classification metrics, regression formulas, and ROC AUC curve.
   :width: 100%
   :align: center
   :class: topic-infographic

   Core model evaluation diagnostics: the confusion matrix taxonomy, classification metrics, continuous regression penalties (MAE, MSE, RMSE, R²), and discrimination threshold dynamics via ROC AUC.

Prerequisites
-------------

Before evaluating predictive models, ensure you understand:

* Train-test splitting and cross-validation workflows (see :doc:`Model Development Workflow <machine_learning/model_development>`).
* Supervised learning algorithms and optimization (see :doc:`Supervised Learning <machine_learning/supervised_learning>`).
* Python data manipulation libraries (`numpy`, `pandas`, `scikit-learn`, `matplotlib`).

---

Classification Metrics
----------------------

Classification models assign observations to one of two or more discrete
classes. In binary classification, one outcome is designated as the **positive
class** (the condition or event being detected, such as "fraudulent transaction"
or "has disease"), while the other is designated as the **negative class**.

.. figure:: assets/classification-metrics-and-confusion-matrix.svg
   :alt: Classification metrics and confusion matrix infographic showing TN, FP, FN, TP quadrants and formulas for Accuracy, Precision, Recall, and F1 Score with worked numerical examples.
   :width: 100%
   :align: center
   :class: topic-infographic

   The 2×2 confusion matrix taxonomy and derived classification metrics: decomposing predictions into true negatives, false alarms (Type I), missed detections (Type II), and true positives.

The Confusion Matrix Taxonomy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Confusion Matrix** is the foundational contingency table that cross-tabulates
ground truth labels against model predictions. In standard data science convention
(including `scikit-learn`), rows represent **actual ground truth** and columns
represent **model predictions**:

* **True Negative (TN)**: Actual 0 correctly predicted as 0 (correct rejection).
* **False Positive (FP)**: Actual 0 incorrectly predicted as 1. Also known as a
  **Type I error** or "false alarm."
* **False Negative (FN)**: Actual 1 incorrectly predicted as 0. Also known as a
  **Type II error** or "missed detection."
* **True Positive (TP)**: Actual 1 correctly predicted as 1 (successful hit).

The operational cost of FP and FN is rarely symmetric in production systems:

* In **credit card fraud detection**, an FN (missing real fraud) causes direct
  financial loss, whereas an FP (blocking a legitimate customer card) causes customer
  friction.
* In **medical cancer screening**, an FN can lead to untreated disease progression,
  making high sensitivity (recall) paramount.
* In **spam email filtering**, an FP (sending an important job offer to spam) is
  far more disruptive than an FN (a junk message slipping into the inbox),
  demanding high precision.

Classification Accuracy
~~~~~~~~~~~~~~~~~~~~~~~

**Accuracy** measures the overall fraction of predictions that are correct:

.. math::

   \text{Accuracy} = \frac{\text{TP} + \text{TN}}{\text{TP} + \text{TN} + \text{FP} + \text{FN}} = \frac{\text{Correct Predictions}}{\text{Total Observations}}

Geometrically, accuracy sums the diagonal cells of the confusion matrix divided
by the sum of all cells.

.. warning::

   **The Accuracy Paradox**: Accuracy is highly misleading when evaluating
   imbalanced datasets. If 99% of transactions are legitimate and only 1% are
   fraudulent, a naive "dummy" classifier that predicts negative for every single
   transaction achieves 99% accuracy while failing to detect a single instance
   of fraud.

When classes are imbalanced, compute **Balanced Accuracy**, which calculates the
unweighted average recall across all classes:

.. math::

   \text{Balanced Accuracy} = \frac{1}{2} \left( \frac{\text{TP}}{\text{TP} + \text{FN}} + \frac{\text{TN}}{\text{TN} + \text{FP}} \right) = \frac{\text{Sensitivity} + \text{Specificity}}{2}

Precision (Positive Predictive Value)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Precision** answers the question: *Of all observations the model predicted as
positive, how many were actually positive?*

.. math::

   \text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}

Precision focuses strictly on the **Predicted Positive** column of the confusion
matrix. It penalizes False Positives (false alarms).

**Worked Example** (from the whiteboard):

Suppose a model evaluates 100 predicted positive cases:

* True Positives (:math:`\text{TP}`) = 90
* False Positives (:math:`\text{FP}`) = 10

.. math::

   \text{Precision} = \frac{90}{90 + 10} = \frac{90}{100} = 0.90 \quad (90\%)

**When to Optimize Precision**:

* Email spam filtering (avoid classifying legitimate messages as junk).
* Legal discovery and evidence indexing (ensure flagged documents are pertinent).
* Targeted marketing campaigns where contact costs per lead are expensive.

Recall (Sensitivity / True Positive Rate)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Recall** (also called **Sensitivity** or **True Positive Rate**) answers the
question: *Of all actual positive observations that exist in the data, what
fraction did the model catch?*

.. math::

   \text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}

Recall focuses strictly on the **Actual Positive** row of the confusion matrix.
It penalizes False Negatives (misses).

**Worked Example**:

Suppose a test dataset contains 100 true positive cases in ground truth:

* True Positives (:math:`\text{TP}`) = 90
* False Negatives (:math:`\text{FN}`) = 10

.. math::

   \text{Recall} = \frac{90}{90 + 10} = \frac{90}{100} = 0.90 \quad (90\%)

**When to Optimize Recall**:

* Infectious disease diagnostics and cancer screenings (missed cases are fatal).
* Cybersecurity intrusion detection (undetected breaches cause catastrophic damage).
* Autonomous vehicle obstacle and pedestrian avoidance (never fail to detect a hazard).

F1 Score and the Harmonic Balance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Precision and recall exist in constant tension: lowering the decision threshold
catches more actual positives (increasing recall) but flags more false alarms
(decreasing precision).

The **F1 Score** summarizes both metrics into a single balanced scalar using the
**harmonic mean**:

.. math::

   F_1 = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}

**Why Harmonic Mean Instead of Arithmetic Mean?**

An arithmetic mean :math:`\frac{P + R}{2}` allows one metric to compensate for the
complete failure of the other. For instance, a model predicting positive for
every instance might have :math:`\text{Recall} = 1.0` and :math:`\text{Precision} = 0.05`,
yielding an arithmetic average of :math:`0.525`. In contrast, the harmonic mean
punishes extreme imbalances and collapses toward the smaller value:

.. math::

   F_1 = 2 \cdot \frac{1.0 \cdot 0.05}{1.0 + 0.05} = \frac{0.10}{1.05} \approx 0.095

**General :math:`F_\beta` Formulation**:

When business priorities favor one metric over the other, use the generalized
:math:`F_\beta` score:

.. math::

   F_\beta = (1 + \beta^2) \cdot \frac{\text{Precision} \cdot \text{Recall}}{\beta^2 \cdot \text{Precision} + \text{Recall}}

* :math:`\beta = 1.0`: Standard :math:`F_1` (equal weight).
* :math:`\beta = 2.0`: :math:`F_2` weights recall twice as heavily as precision (ideal for medical diagnostics).
* :math:`\beta = 0.5`: :math:`F_{0.5}` weights precision twice as heavily as recall (ideal for spam filters).

ROC Curve and Area Under the Curve (AUC)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Receiver Operating Characteristic (ROC)** curve evaluates classifier
performance across all possible discrimination thresholds :math:`\tau \in [0, 1]`
rather than evaluating a single fixed threshold.

.. figure:: assets/roc-auc-curve-and-discrimination.svg
   :alt: ROC Curve and AUC infographic showing TPR versus FPR coordinate space, discrimination interpretation scale, and threshold dynamics.
   :width: 100%
   :align: center
   :class: topic-infographic

   The ROC Curve and AUC metric: plotting True Positive Rate (Recall) against False Positive Rate (1 - Specificity) across continuous classification probability thresholds.

**Coordinate Mechanics**:

* **Y-Axis**: True Positive Rate (:math:`\text{TPR} = \text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}`).
* **X-Axis**: False Positive Rate (:math:`\text{FPR} = \frac{\text{FP}}{\text{TN} + \text{FP}} = 1 - \text{Specificity}`).

Each point on the curve corresponds to a specific decision threshold :math:`\tau`.
At :math:`\tau = 1.0`, the model predicts no positives (:math:`\text{TPR} = 0, \text{FPR} = 0`).
At :math:`\tau = 0.0`, the model predicts all observations as positive (:math:`\text{TPR} = 1.0, \text{FPR} = 1.0`).

**The AUC Metric**:

The **Area Under the ROC Curve (AUC)** measures the probability that the classifier
will rank a randomly chosen positive observation higher than a randomly chosen
negative observation.

**AUC Interpretation Benchmarks**:

* :math:`\text{AUC} = 1.0`: **Perfect classifier**. The model achieves 100% TPR
  at 0% FPR with zero overlap between class probability distributions.
* :math:`\text{AUC} > 0.8`: **Good to excellent discrimination**. Strong operational separation.
* :math:`\text{AUC} = 0.5`: **No discrimination** (random chance). Equivalent to
  flipping an unbiased coin (the diagonal dashed line).
* :math:`\text{AUC} < 0.5`: **Worse than random**. The model's predictions are
  systematically inverted; flipping predicted classes will produce an AUC of
  :math:`1 - \text{AUC}`.

.. note::

   **ROC-AUC vs. Precision-Recall AUC (PR-AUC)**: When evaluating datasets with
   extreme class imbalance (e.g., 1 positive per 1,000 negatives), the massive
   number of True Negatives keeps the denominator of FPR (:math:`\text{TN} + \text{FP}`)
   very large. As a result, FPR stays misleadingly low, producing an artificially
   optimistic ROC-AUC score. For severe class imbalances, always evaluate the
   **Precision-Recall Curve (PR-AUC)** alongside ROC-AUC.

Classification Code and Diagnostics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The following Python script computes the full battery of classification metrics
on held-out test data using scikit-learn:

.. code-block:: python

   import numpy as np
   from sklearn.metrics import (
       accuracy_score,
       balanced_accuracy_score,
       classification_report,
       confusion_matrix,
       f1_score,
       precision_score,
       recall_score,
       roc_auc_score,
   )

   # Ground truth labels (0 = negative, 1 = positive) and continuous probability scores.
   y_true = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])
   y_scores = np.array([0.10, 0.22, 0.35, 0.65, 0.15, 0.55, 0.78, 0.88, 0.92, 0.40])

   # Standard decision threshold at tau = 0.50
   threshold = 0.50
   y_pred = (y_scores >= threshold).astype(int)

   # 1. Confusion Matrix
   cm = confusion_matrix(y_true, y_pred)
   tn, fp, fn, tp = cm.ravel()

   print("Confusion Matrix:")
   print(f"[[TN={tn}, FP={fp}],")
   print(f" [FN={fn}, TP={tp}]]\n")

   # 2. Discrete Metrics
   print(f"Accuracy:          {accuracy_score(y_true, y_pred):.3f}")
   print(f"Balanced Accuracy: {balanced_accuracy_score(y_true, y_pred):.3f}")
   print(f"Precision:         {precision_score(y_true, y_pred):.3f}")
   print(f"Recall:            {recall_score(y_true, y_pred):.3f}")
   print(f"F1 Score:          {f1_score(y_true, y_pred):.3f}")

   # 3. Continuous Ranking Metric (ROC-AUC)
   auc = roc_auc_score(y_true, y_scores)
   print(f"ROC AUC:           {auc:.3f}")

   # 4. Detailed Classification Report
   print("\nClassification Report:")
   print(classification_report(y_true, y_pred, target_names=["Negative", "Positive"]))

---

Regression Metrics
------------------

Regression models predict continuous numeric values :math:`\hat{y} \in \mathbb{R}`.
Unlike classification, where predictions are either right or wrong, regression
predictions exhibit varying degrees of error.

.. figure:: assets/regression-metrics-and-residuals-analysis.svg
   :alt: Regression error analysis infographic showing residual geometry, residual plot diagnostic patterns, and worked tables for MAE, RMSE, and R-squared.
   :width: 100%
   :align: center
   :class: topic-infographic

   Continuous regression diagnostics: point residual geometry (:math:`e_i = y_i - \hat{y}_i`), residual variance patterns, and comparative error penalties (MAE, RMSE, and R²).

Residuals: The Foundation of Regression Diagnostics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **residual** :math:`e_i` for observation :math:`i` is the signed difference
between the actual observed target value :math:`y_i` and the model's fitted
prediction :math:`\hat{y}_i`:

.. math::

   e_i = y_i - \hat{y}_i

Geometrically, the residual represents the vertical distance from the observed
data point to the regression hyperplane:

* If :math:`e_i > 0`: The model **under-predicted** the true value (:math:`y_i > \hat{y}_i`).
* If :math:`e_i < 0`: The model **over-predicted** the true value (:math:`y_i < \hat{y}_i`).
* If :math:`e_i = 0`: The model's prediction is **exact**.

**Residual Plot Diagnostics**:

Plotting residuals on the y-axis against predicted values :math:`\hat{y}` on the
x-axis is the standard diagnostic technique for verifying linear model assumptions:

1. **Homoscedasticity (Ideal)**: Residuals form an evenly distributed random band
   around zero with constant variance across all predicted values.
2. **Heteroscedasticity (Funnel / Cone Shape)**: The spread of residuals expands
   or contracts as :math:`\hat{y}` increases. This violates the assumption of
   constant error variance and indicates that log-transforming the target variable
   or using weighted least squares is necessary.
3. **Non-linear Pattern (U-Shape or Inverted U)**: Residuals follow a curved path.
   This reveals that the relationship between features and the target is non-linear,
   requiring polynomial terms, splines, or tree-based algorithms.
4. **Outlier Leverage Points**: Isolated points located far from the zero line that
   exert disproportionate pull on model coefficients.

.. _ml-mae:

Mean Absolute Error (MAE)
~~~~~~~~~~~~~~~~~~~~~~~~~

**Mean Absolute Error (MAE)** calculates the average absolute magnitude of the
residuals across all :math:`n` observations:

.. math::

   \text{MAE} = \frac{1}{n} \sum_{i=1}^n |y_i - \hat{y}_i| = \frac{1}{n} \sum_{i=1}^n |e_i|

**Characteristics**:

* **Penalty Type**: Linear (:math:`L_1` norm). Every error is penalized strictly
  in direct proportion to its size.
* **Units**: Expressed in the exact same physical units as the target variable
  (e.g., dollars, meters, seconds).
* **Robustness**: Highly robust to extreme outliers compared to squared errors
  because it does not square large residual distances.
* **Interpretation**: A lower MAE indicates a more accurate model. An MAE of 5.0
  means the model's predictions deviate by 5.0 units on average.

**Step-by-Step Worked Example** (from the whiteboard):

Given three test observations:

.. list-table::
   :widths: 25 25 50
   :header-rows: 1

   * - Actual (:math:`y_i`)
     - Predicted (:math:`\hat{y}_i`)
     - Absolute Residual (:math:`|y_i - \hat{y}_i|`)
   * - 10
     - 12
     - :math:`|10 - 12| = 2`
   * - 15
     - 14
     - :math:`|15 - 14| = 1`
   * - 8
     - 11
     - :math:`|8 - 11| = 3`

.. math::

   \text{MAE} = \frac{|10 - 12| + |15 - 14| + |8 - 11|}{3} = \frac{2 + 1 + 3}{3} = \frac{6}{3} = 2.0

.. _ml-mse:

Mean Squared Error (MSE) and Root Mean Squared Error (RMSE)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Mean Squared Error (MSE)** calculates the average of the squared prediction
deviations:

.. math::

   \text{MSE} = \frac{1}{n} \sum_{i=1}^n (y_i - \hat{y}_i)^2 = \frac{1}{n} \sum_{i=1}^n e_i^2

Because squaring units (e.g., "squared dollars" :math:`\$^2`) makes direct
interpretation difficult, practitioners commonly report the **Root Mean Squared Error (RMSE)**,
which takes the square root of MSE:

.. math::

   \text{RMSE} = \sqrt{\text{MSE}} = \sqrt{\frac{1}{n} \sum_{i=1}^n (y_i - \hat{y}_i)^2}

**Characteristics**:

* **Penalty Type**: Quadratic (:math:`L_2` norm). By squaring each error before
  averaging, RMSE penalizes large deviations much more severely than small ones.
  An error of 10 adds 100 to the sum, whereas ten errors of 1 add only 10.
* **Units**: RMSE restores the metric to the original target units.
* **Sensitivity**: Highly sensitive to large outliers.

**Step-by-Step Worked Example** (from the whiteboard):

Given three test observations:

.. list-table::
   :widths: 25 25 50
   :header-rows: 1

   * - Actual (:math:`y_i`)
     - Predicted (:math:`\hat{y}_i`)
     - Squared Residual (:math:`(y_i - \hat{y}_i)^2`)
   * - 3
     - 2
     - :math:`(3 - 2)^2 = 1^2 = 1`
   * - 5
     - 7
     - :math:`(5 - 7)^2 = (-2)^2 = 4`
   * - 8
     - 6
     - :math:`(8 - 6)^2 = 2^2 = 4`

.. math::

   \text{MSE} = \frac{1 + 4 + 4}{3} = \frac{9}{3} = 3.0

.. math::

   \text{RMSE} = \sqrt{3.0} \approx 1.732

**MAE vs. RMSE Decision Guide**:

Mathematically, :math:`\text{RMSE} \ge \text{MAE}` is always true. When all errors
are of identical magnitude, :math:`\text{RMSE} = \text{MAE}`. As the variance of
error magnitudes increases (i.e., when a few predictions have massive errors),
RMSE pulls further ahead of MAE.

* **Use MAE** when all error magnitudes carry roughly constant operational or
  financial cost, or when data contains uncleaned, noisy outliers.
* **Use RMSE** when rare, large errors are hazardous or disproportionately costly
  (such as structural load calculations, flight path prediction, or financial solvency).
* **Inspect the Ratio :math:`\frac{\text{RMSE}}{\text{MAE}}`**: A ratio substantially
  greater than 1.25 indicates that the model's error distribution has heavy tails
  caused by extreme outliers.

Coefficient of Determination (R²)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Coefficient of Determination (:math:`R^2`)** measures the proportion of
variance in the dependent target variable :math:`y` that is explained by the
model's independent features:

.. math::

   R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}} = 1 - \frac{\sum_{i=1}^n (y_i - \hat{y}_i)^2}{\sum_{i=1}^n (y_i - \bar{y})^2}

where:

* :math:`SS_{\text{res}} = \sum (y_i - \hat{y}_i)^2`: **Residual Sum of Squares**
  (unexplained error variance remaining after model fitting).
* :math:`SS_{\text{tot}} = \sum (y_i - \bar{y})^2`: **Total Sum of Squares**
  (inherent variance of the target variable around its sample mean :math:`\bar{y}`).

**Interpretation Benchmarks**:

* :math:`R^2 = 1.0`: **Perfect prediction**. The model predicts every observation
  with zero error (:math:`SS_{\text{res}} = 0`).
* :math:`R^2 \approx 0.92`: The model explains **92% of the variance** in the
  target variable, while 8% remains unexplained residual noise.
* :math:`R^2 = 0.0`: The model performs **no better than a baseline** that
  constantly predicts the target mean :math:`\bar{y}` for every sample.
* :math:`R^2 < 0.0`: The model performs **worse than predicting the mean**. While
  :math:`R^2` is bounded by 0 on the training set with OLS, evaluating a poorly
  generalized model on held-out test data can produce an arbitrarily negative
  :math:`R^2`.

**Adjusted :math:`R^2` for Multiple Regression**:

Standard :math:`R^2` mechanically increases whenever new predictor variables are
added to a model, even if those variables are completely non-informative.
**Adjusted :math:`R^2`** penalizes model complexity by accounting for sample size
:math:`n` and feature count :math:`p`:

.. math::

   R^2_{\text{adj}} = 1 - \left[ \frac{(1 - R^2)(n - 1)}{n - p - 1} \right]

Regression Code and Diagnostic Plots
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The following Python script evaluates a regression model, computing MAE, MSE,
RMSE, and :math:`R^2`, and generates diagnostic actual-vs-predicted and residual
plots:

.. code-block:: python

   import numpy as np
   import matplotlib.pyplot as plt
   from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

   # Ground truth actual values and model predictions from held-out test data.
   y_true = np.array([10.0, 15.0, 8.0, 22.0, 31.0, 14.0, 19.0, 25.0])
   y_pred = np.array([12.0, 14.0, 11.0, 20.0, 34.0, 13.5, 17.0, 28.0])

   # 1. Compute Loss Metrics
   mae = mean_absolute_error(y_true, y_pred)
   mse = mean_squared_error(y_true, y_pred)
   rmse = np.sqrt(mse)
   r2 = r2_score(y_true, y_pred)

   print(f"Mean Absolute Error (MAE):       {mae:.3f}")
   print(f"Mean Squared Error (MSE):        {mse:.3f}")
   print(f"Root Mean Squared Error (RMSE):  {rmse:.3f}")
   print(f"Coefficient of Determination (R²): {r2:.3f}")
   print(f"RMSE / MAE Ratio:                {(rmse / mae):.3f}")

   # 2. Residual Diagnostic Calculations
   residuals = y_true - y_pred
   print(f"Mean Residual (Bias Check):      {np.mean(residuals):.3f}")

   # 3. Diagnostic Plots
   fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

   # Subplot 1: Actual vs Predicted
   ax1.scatter(y_true, y_pred, color="#2563EB", edgecolors="#1E40AF", s=50, label="Predictions")
   min_val, max_val = min(y_true.min(), y_pred.min()), max(y_true.max(), y_pred.max())
   ax1.plot([min_val, max_val], [min_val, max_val], "--", color="#E11D48", label="Perfect Fit (y = ŷ)")
   ax1.set_title("Actual vs. Predicted", fontsize=11, fontweight="bold")
   ax1.set_xlabel("Actual Values (y)", fontsize=10)
   ax1.set_ylabel("Predicted Values (ŷ)", fontsize=10)
   ax1.grid(True, linestyle="--", alpha=0.5)
   ax1.legend()

   # Subplot 2: Residual Plot (Residuals vs Predicted)
   ax2.scatter(y_pred, residuals, color="#059669", edgecolors="#065F46", s=50)
   ax2.axhline(0, color="#E11D48", linestyle="--", linewidth=1.5, label="Zero Error Line")
   ax2.set_title("Residual Plot (Bias & Heteroscedasticity)", fontsize=11, fontweight="bold")
   ax2.set_xlabel("Predicted Values (ŷ)", fontsize=10)
   ax2.set_ylabel("Residuals (e = y - ŷ)", fontsize=10)
   ax2.grid(True, linestyle="--", alpha=0.5)
   ax2.legend()

   fig.tight_layout()
   plt.show()

---

Evaluation Best Practices and Anti-Patterns
-------------------------------------------

To guarantee that reported model metrics reflect true production capability,
enforce these architectural evaluation standards:

Prevent Data Leakage
~~~~~~~~~~~~~~~~~~~~

Any preprocessing step (mean imputation, min-max scaling, target encoding, or
feature selection) fitted on the entire dataset before splitting leaks test
distribution parameters into the training phase.

* **Fix**: Always encapsulate preprocessing and estimation inside scikit-learn
  `Pipeline` objects so transformations are fitted strictly on training folds.

.. code-block:: python

   from sklearn.pipeline import Pipeline
   from sklearn.preprocessing import StandardScaler
   from sklearn.linear_model import Ridge

   pipeline = Pipeline([
       ("scaler", StandardScaler()),
       ("regressor", Ridge(alpha=1.0)),
   ])
   # Fit only on train; evaluate on test
   pipeline.fit(X_train, y_train)
   predictions = pipeline.predict(X_test)

Resampling and Cross-Validation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A single train-test split can yield noisy metric estimates on small datasets.
Use **K-Fold Cross-Validation** to compute mean and standard deviation of metrics:

* **Stratified K-Fold**: Mandatory for classification to preserve the percentage
  of each target class in every split.
* **TimeSeriesSplit**: Mandatory for sequential or financial time-series data to
  prevent temporal look-ahead leakage.
* **GroupKFold**: Mandatory when multiple observations originate from the same
  entity (e.g., patient, user ID, or device) to test out-of-entity generalization.

Benchmark Against Naive Baselines
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Never report metrics in isolation. Compare model scores against trivial baseline
heuristics using `DummyClassifier` or `DummyRegressor`:

* For classification: A dummy classifier that always predicts the majority class
  or samples according to training prior distributions.
* For regression: A dummy regressor that constantly predicts the training target
  mean or median.

If a complex gradient-boosted tree or neural network fails to decisively beat the
naive baseline on held-out data, the model has failed to learn predictive signal.

Related Topics
--------------

* :doc:`Machine Learning Fundamentals <machine_learning/fundamentals>`: Learning
  paradigms, inductive bias, and the bias-variance trade-off.
* :doc:`Supervised Learning <machine_learning/supervised_learning>`: Algorithmic
  deep dives into Linear Regression, Logistic Regression, Decision Trees, and Random Forests.
* :doc:`Model Development Workflow <machine_learning/model_development>`: Feature
  engineering, validation schemes, and hyperparameter tuning.
* :doc:`Data Analysis Fundamentals <data_analysis_fundamentals>`: Exploratory
  data analysis, descriptive statistics, and data cleaning.
* :doc:`Artificial Intelligence <../ai/index>`: Large language model evaluation,
  RAG citation checks, and semantic similarity scoring.

Further Reading
---------------

* `scikit-learn Model Evaluation User Guide <https://scikit-learn.org/stable/modules/model_evaluation.html>`__
* `scikit-learn Metrics API Reference <https://scikit-learn.org/stable/api/sklearn.metrics.html>`__
