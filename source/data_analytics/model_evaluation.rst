.. _model-evaluation:

Evaluate Predictive Models
==========================

Overview
--------

Model evaluation measures how closely a predictive model's outputs match known
outcomes. Choose metrics that reflect the task and the cost of different
errors. Compute final metrics on held-out data that was not used to fit or tune
the model; otherwise, the result can overstate how well it generalizes.

.. figure:: assets/model-evaluation-matrix-and-metrics.svg
   :alt: Model evaluation metrics, confusion matrix, regression formulas, and ROC AUC curve
   :width: 100%
   :align: center
   :class: topic-infographic

   Core model evaluation diagnostics: the confusion matrix taxonomy, classification metrics, continuous regression penalties (MAE, MSE, RMSE, R²), and discrimination threshold dynamics via ROC AUC.

Regression Metrics
------------------

Regression predicts a numeric value. Common metrics include:

* **Mean Absolute Error (MAE)**: average absolute difference between predicted
  and actual values. It uses the target's units; lower is better.
* **Mean Squared Error (MSE)**: average squared difference. It gives larger
  errors more influence and has squared target units; lower is better.
* **Root Mean Squared Error (RMSE)**: square root of MSE. It uses the target's
  units and gives larger errors more influence; lower is better.
* **R-squared (R²)**: compares prediction error with the variation around the
  target's mean. A score of 1 is perfect, 0 matches the mean-prediction
  baseline, and a negative score is possible when the model is worse than that
  baseline on the evaluated data.

.. code-block:: python

   from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

   # Example actual and predicted values from held-out test data.
   y_true = [3, -0.5, 2, 7]
   y_pred = [2.5, 0, 2, 8]

   mae = mean_absolute_error(y_true, y_pred)
   mse = mean_squared_error(y_true, y_pred)
   r2 = r2_score(y_true, y_pred)

   print(f"MAE: {mae:.3f}")
   print(f"MSE: {mse:.3f}")
   print(f"R-squared: {r2:.3f}")

To inspect predictions visually, plot predicted values against actual values.
Points closer to the diagonal indicate smaller errors; the plot complements
the metrics and does not replace them.

.. code-block:: python

   import matplotlib.pyplot as plt

   lower = min(y_true + y_pred)
   upper = max(y_true + y_pred)

   fig, ax = plt.subplots()
   ax.scatter(y_true, y_pred, label="Predictions")
   ax.plot([lower, upper], [lower, upper], "--", label="Perfect predictions")
   ax.set_title("Actual vs. Predicted Values")
   ax.set_xlabel("Actual")
   ax.set_ylabel("Predicted")
   ax.legend()
   fig.tight_layout()
   plt.show()

Classification Metrics
----------------------

Classification predicts a category. For binary classification, treat one
class as the positive class when interpreting precision and recall.

* **Confusion matrix**: counts actual and predicted class combinations. In
  scikit-learn's default layout, rows are actual classes and columns are
  predicted classes.
* **Accuracy**: fraction of all predictions that are correct. It can look high
  when one class is much more common than the others.
* **Balanced accuracy**: average recall across classes. It gives each class
  equal weight and can reveal majority-class bias that ordinary accuracy hides.
* **Precision**: among items predicted positive, the fraction that are
  positive.
* **Recall**: among actual positive items, the fraction predicted positive.
* **F1 score**: harmonic mean of precision and recall. It is useful when both
  matter, but hides their individual values and does not include true negatives.
* **ROC AUC**: measures how well prediction scores rank positive examples
  above negative examples across thresholds. It does not select an operating
  threshold or measure probability calibration; for rare positive classes,
  inspect precision-recall behavior as well.

.. code-block:: python

   from sklearn.metrics import (
       accuracy_score,
       balanced_accuracy_score,
       confusion_matrix,
       f1_score,
       precision_score,
       recall_score,
   )

   # Example labels from a held-out test set.
   y_true = [0, 0, 0, 1, 1, 1]
   y_pred = [0, 0, 1, 1, 1, 0]

   print("Confusion matrix:\n", confusion_matrix(y_true, y_pred))
   print("Accuracy:", accuracy_score(y_true, y_pred))
   print("Balanced accuracy:", balanced_accuracy_score(y_true, y_pred))
   print("Precision:", precision_score(y_true, y_pred, zero_division=0))
   print("Recall:", recall_score(y_true, y_pred, zero_division=0))
   print("F1:", f1_score(y_true, y_pred, zero_division=0))

For ROC AUC, pass a model's continuous scores or positive-class probabilities,
not only its predicted class labels:

.. code-block:: python

   from sklearn.metrics import roc_auc_score

   # y_score contains positive-class scores from a fitted classifier.
   y_score = [0.08, 0.24, 0.61, 0.42, 0.89, 0.76]
   print("ROC AUC:", roc_auc_score(y_true, y_score))

For multiclass or multilabel tasks, choose and document an averaging method such
as macro or weighted averaging. Different choices answer different questions.
Also consider the decision threshold and the consequences of false positives
and false negatives; no single metric captures every operational trade-off.

Interpret Results Carefully
---------------------------

Compare metrics against a simple baseline and use the same held-out examples
when comparing candidate models. Investigate class balance, data leakage,
missing cases, and subgroup performance. Report the metric definitions, data
split, and any averaging or threshold choices so results can be reproduced.

Related Topics
--------------

* :doc:`Data Analysis Fundamentals <data_analysis_fundamentals>`
* :doc:`Analyze Data with Python and pandas <python_for_data_analysis>`
* :doc:`Machine Learning <machine_learning/index>` for task types, algorithms,
  and model-development workflow.
* :doc:`Artificial Intelligence <../ai/index>` for language-model evaluation
  and application-level testing.

Further Reading
---------------

* `scikit-learn model evaluation guide <https://scikit-learn.org/stable/modules/model_evaluation.html>`__
* `scikit-learn metrics API <https://scikit-learn.org/stable/api/sklearn.metrics.html>`__
