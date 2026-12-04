.. _machine-learning-model-development:

Model Development, Validation, and Selection
=============================================

Overview
--------

Model development compares candidate methods while limiting optimistic
estimates and data leakage. Keep training, model-selection, and final
evaluation roles clear, and select a model using evidence that reflects how it
will be used.

Split Data for the Question
---------------------------

.. figure:: ../assets/train-test-split-workflow.svg
   :alt: Train-test split workflow isolating parameter learning from held-out validation
   :width: 100%
   :align: center
   :class: topic-infographic

   Dataset partitioning workflow: isolating 80% training data from 20% held-out test data to eliminate data leakage and ensure objective generalization performance.

.. list-table:: Roles of data partitions
   :header-rows: 1
   :widths: 22 38 40

   * - Partition
     - Role
     - Use it for
   * - **Training**
     - Fit model parameters and learn transformations
     - Train candidate models and preprocessing steps
   * - **Validation**
     - Compare candidates and guide model choices
     - Hyperparameter tuning, feature choices, and threshold selection
   * - **Test**
     - Estimate final performance on held-out examples
     - A final evaluation after choices are complete

For smaller datasets, cross-validation can provide repeated train/validation
splits without a separate validation partition. Keep a final test set when
possible. Do not repeatedly inspect test results and use them to choose a model;
that makes the test set part of the tuning process.

Random splits are not right for every dataset. Use time-ordered evaluation for
future prediction from historical data, and group-aware splits when records
from the same person, device, household, or source must not cross partitions.
For imbalanced classification, stratified splits can preserve approximate
class proportions when the data and task allow it.

Cross-Validation
----------------

.. figure:: ../assets/k-fold-cross-validation.svg
   :alt: Diagram of 5-fold cross-validation rotating the validation fold across five iterations inside the 80% training pool while keeping the 20% test set locked for final evaluation.
   :align: center
   :width: 100%
   :class: topic-infographic

   K-fold cross-validation rotates each fold as validation inside the training pool while keeping preprocessing inside each fold and the test set locked.

In ``k``-fold cross-validation, data is divided into ``k`` parts. The model is
fit ``k`` times, each time holding out one part for validation and fitting on
the others. Scores across folds show how results vary across these partitions.
Stratified folds help preserve class proportions for classification; group and
time-aware splitters are needed when examples are dependent or ordered.

Cross-validation is a model-selection tool, not a substitute for a final
evaluation on future or otherwise independent data. Repeatedly trying many
choices against the same folds can overfit the selection process. See the
`scikit-learn cross-validation guide
<https://scikit-learn.org/stable/modules/cross_validation.html>`__ for splitter
options and limitations.

Prevent Data Leakage
--------------------

Data leakage occurs when information unavailable at prediction time influences
training or evaluation. It can make validation scores look much better than
performance on genuinely new examples.

* Split data before fitting imputers, scalers, feature selectors, or
  dimensionality-reduction steps.
* Put preprocessing and the estimator in one pipeline so each transformation
  is learned on the training portion of each fold.
* Do not use future information to predict the past; check timestamped and
  target-derived features carefully.
* Keep related examples in the same partition when their records could reveal
  one another's information.
* Do not use the final test set to select features, algorithms, or thresholds.

Feature Preparation and Engineering
-----------------------------------

Feature engineering turns source fields into model inputs. The appropriate
steps depend on the data and model:

* Impute missing values using a documented rule; preserve a missingness
  indicator when the fact that a value is missing can be informative.
* Encode categorical fields using a method compatible with the model and
  category semantics.
* Scale numeric fields for distance-based methods, SVMs, and regularized linear
  models when appropriate. Tree splits are generally less sensitive to scale.
* Create useful features from dates, text, measurements, or domain rules, and
  check that each feature would be available at prediction time.
* Select or reduce features only within the training process to avoid leakage.

The preprocessing choices are part of the model. Validate them with the same
care as estimator parameters and preserve the complete fitted pipeline for
reproducible inference.

Overfitting, Underfitting, and the Bias-Variance Balance
-------------------------------------------------------------

.. figure:: ../assets/overfitting-and-model-complexity.svg
   :alt: Model complexity curve comparing underfitting, balanced fit, and overfitting
   :width: 100%
   :align: center
   :class: topic-infographic

   Model complexity diagnostics: underfitting (high bias), balanced sweet spot, and overfitting (high variance) showing typical training vs test error patterns.

**Underfitting** occurs when the model cannot capture enough of the relevant
pattern; training and validation errors are both high. **Overfitting** occurs
when training performance is much better than validation performance, often
because the model has captured noise or split-specific detail. A useful model
performs well on relevant new data, not only on its training examples.

.. list-table:: Compare training and validation behavior
   :header-rows: 1
   :widths: 25 30 30 15

   * - Pattern
     - Training result
     - Validation result
     - Likely issue
   * - Both weak
     - Poor
     - Poor
     - Underfitting, data quality, or a feature/target mismatch
   * - Large gap
     - Strong
     - Much weaker
     - Overfitting, leakage, or a split mismatch
   * - Both strong and similar
     - Strong
     - Strong
     - Promising generalization; confirm on held-out data

Learning curves compare performance as training data grows. Validation curves
compare performance as a model setting changes. These plots can help diagnose
data scarcity or model complexity, but they should be interpreted with
appropriate metrics and data splits.

Regularization
--------------

Regularization constrains what a model can learn to improve generalization.
Penalty-based methods add a term to the training objective to discourage
large or unnecessary weights:

.. math::

   \mathcal{L}_{\text{total}}(\theta) = \mathcal{L}_{\text{data}}(\theta) + \lambda \, \mathcal{L}_{\text{reg}}(\theta)

where :math:`\lambda \ge 0` controls the trade-off between fitting training
examples and keeping model capacity constrained. Its effect depends on the
estimator and data.

.. list-table:: Common regularization techniques
   :header-rows: 1
   :widths: 20 40 40

   * - Technique
     - Effect
     - Common use
   * - **L1 (Lasso)**
     - Penalizes :math:`\sum |w_j|`; can drive weak coefficients to zero
     - Sparse linear models when automatic feature selection is useful
   * - **L2 (Ridge)**
     - Penalizes :math:`\sum w_j^2`; shrinks coefficients smoothly toward zero
     - Reduce coefficient variance, especially with correlated features
   * - **Elastic Net**
     - Combines :math:`\lambda_1\sum_j |w_j|` and :math:`\lambda_2\sum_j w_j^2`
     - Balance sparsity and shrinkage in wide tabular models
   * - **Dropout (Deep Learning)**
     - Randomly zeroes hidden activations during training passes
     - Prevent co-adaptation of neurons in deep neural networks (see :doc:`../../ai/ai_engineering_concepts/deep_learning_pipeline`)

Tune the regularization strength using validation data or cross-validation.
Excessive regularization can cause underfitting.

.. _ml-neural-regularization:

Regularization and Normalization in Neural Networks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Dropout** samples an independent binary mask :math:`m` with keep
probability :math:`1-p`. Inverted dropout uses
:math:`h_{\text{train}}=h\odot m/(1-p)` for :math:`0\le p<1`, preserving
each activation's expected value. In evaluation the layer is the identity.
Average several training runs when comparing dropout rates and keep reporting
conditions consistent.

**Early stopping** selects a checkpoint using a held-out validation metric.
Save the best checkpoint, stop after a chosen number of evaluations without
improvement, and restore those best weights. **Data augmentation** generates
plausible training variations that preserve the target, such as crop and
lighting changes for defect classification where the defect remains visible.
Fit or apply augmentation to training data and keep validation representative
of the intended workload.

.. figure:: ../assets/early-stopping-loss-curves.svg
   :alt: Training loss continues to fall after validation loss reaches its minimum. A dashed line marks the checkpoint to restore before the validation loss rises.
   :align: center
   :width: 100%
   :class: topic-infographic

   When validation loss governs model selection, restore the checkpoint at its minimum.

**Batch normalization** changes layer activations using statistics computed
over a mini-batch. For one feature, let :math:`\mu_B` and :math:`\sigma_B^2`
be its batch mean and variance. The layer normalizes and applies a learned
scale :math:`\gamma` and offset :math:`\beta`:

.. math::

   \hat{x}_i = \frac{x_i-\mu_B}{\sqrt{\sigma_B^2+\epsilon}}, \qquad
   y_i = \gamma\hat{x}_i + \beta.

It can improve optimization and its batch noise can have a regularizing
effect. In standard PyTorch batch normalization, evaluation uses running
statistics collected during training. Small or unrepresentative training
batches can make those statistics unreliable. Call ``model.eval()`` at
validation and serving time to apply evaluation behavior for both batch
normalization and dropout. See the `PyTorch batch normalization reference
<https://docs.pytorch.org/docs/stable/generated/torch.nn.BatchNorm2d.html>`__.

Hyperparameter Tuning and Model Selection
-----------------------------------------

**Parameters** are learned from training examples. **Hyperparameters** control
the learning procedure, such as tree depth, the number of trees, or a
regularization strength. Compare a small, defensible search space with a
preselected metric and split strategy.

* **Grid search** tries every specified combination. It is straightforward but
  grows quickly as settings are added.
* **Randomized search** samples combinations and can cover broad ranges with a
  fixed evaluation budget.
* **Successive halving** evaluates many candidates with fewer resources, then
  allocates more resources to the better candidates.

Use cross-validation for model choices and fit preprocessing within each fold.
Choose the final model by considering predictive quality, error costs,
interpretability, latency, memory, maintenance, and data constraints. The
highest single score is not necessarily the best operational choice.

Imbalanced Classification
--------------------------

When one class is rare, a model can achieve high accuracy by mostly predicting
the majority class. Inspect per-class precision and recall, a confusion
matrix, and metrics such as F1 or balanced accuracy; choose among them based on
the cost of false positives and false negatives. See
:doc:`Evaluate Predictive Models <../model_evaluation>`.

Possible responses include class weights, resampling the training data, or
adjusting a decision threshold. Apply resampling only inside the training
portion of each validation fold. Keep validation and test data representative
of the real class distribution unless the evaluation question explicitly
requires a different design.

Related Topics
--------------

* :doc:`Data and Model Training <data_and_model_training>`
* :doc:`Supervised Learning <supervised_learning>`
* :doc:`Unsupervised Learning <unsupervised_learning>`
* :doc:`Computational Time Complexity <time_complexity>`
* :doc:`Evaluate Predictive Models <../model_evaluation>`
* :doc:`Analyze Data with Python and pandas <../python_for_data_analysis>`

Further Reading
---------------

* `scikit-learn model selection and evaluation <https://scikit-learn.org/stable/model_selection.html>`__
* `scikit-learn common pitfalls and recommended practices <https://scikit-learn.org/stable/common_pitfalls.html>`__
* `scikit-learn preprocessing data <https://scikit-learn.org/stable/modules/preprocessing.html>`__
