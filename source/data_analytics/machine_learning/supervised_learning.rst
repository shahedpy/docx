.. _supervised-learning:

Supervised Learning: Classification, Regression, and Algorithms
===============================================================

Overview
--------

Supervised learning fits a model to examples containing both input features
(``X``) and a known target (``y``). The fitted model then predicts targets for
new inputs. The target type determines the task: categories call for
classification, while numeric quantities call for regression.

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
evaluation workflow.

.. list-table:: Common supervised model families
   :header-rows: 1
   :widths: 21 25 28 26

   * - Model family
     - Typical task
     - Useful properties
     - Considerations
   * - **Linear regression**
     - Regression
     - Simple baseline; coefficients can be inspected
     - A linear form may not capture nonlinear relationships; review residuals
   * - **Logistic regression**
     - Classification
     - Efficient baseline; estimates class probabilities
     - A linear decision boundary may be too restrictive; scale features when
       regularization is used
   * - **Decision tree**
     - Classification or regression
     - Captures nonlinear splits and interactions; small trees can be inspected
     - Deep trees can overfit and can be unstable to data changes
   * - **Random forest**
     - Classification or regression
     - Averages many trees trained with sample and feature variation
     - Larger ensembles cost more memory and are less directly interpretable
   * - **Gradient boosting**
     - Classification or regression
     - Builds an additive ensemble in stages, reducing a chosen loss
     - Learning rate, tree depth, and number of stages need validation
   * - **Support vector machine (SVM)**
     - Classification or regression
     - Margin-based methods; kernels can represent nonlinear boundaries
     - Feature scaling matters; kernel SVM training can be expensive on large
       datasets
   * - **K-nearest neighbors (KNN)**
     - Classification or regression
     - Predicts from nearby training examples; useful as a local baseline
     - Sensitive to feature scales and distance choice; prediction can be costly
   * - **Naive Bayes**
     - Classification
     - Fast probabilistic baseline, often useful for text features
     - Makes conditional-independence assumptions that may not fit the data
   * - **Neural network**
     - Classification or regression
     - Can learn complex nonlinear representations
     - Often needs more data, compute, and tuning than a simple baseline

An ensemble combines predictions from multiple estimators. Random forests use
bagging: trees are fit with sampling variation and their outputs are combined.
Boosting fits estimators sequentially, with later stages responding to the
current ensemble's errors. Stacking combines different model predictions with
a separate model trained on out-of-fold predictions. Ensembles can help, but
they also add complexity and do not guarantee better generalization. See
:doc:`Model Development and Selection <model_development>`.

Example Uses
------------

* **Classification:** spam filtering, defect detection, image categories, or
  risk review queues.
* **Regression:** demand, travel time, energy use, or property value estimates.
* **Decision support:** probability estimates can help prioritize review, but
  the decision threshold should reflect costs, capacity, and applicable
  requirements.

Related Topics
--------------

* :doc:`Machine Learning Fundamentals <fundamentals>`
* :doc:`Model Development and Selection <model_development>`
* :doc:`Evaluate Predictive Models <../model_evaluation>`

Further Reading
---------------

* `scikit-learn supervised learning guide <https://scikit-learn.org/stable/supervised_learning.html>`__
* `scikit-learn linear models <https://scikit-learn.org/stable/modules/linear_model.html>`__
* `scikit-learn ensemble methods <https://scikit-learn.org/stable/modules/ensemble.html>`__
