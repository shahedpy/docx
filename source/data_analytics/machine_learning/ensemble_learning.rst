.. _ensemble-learning:

Ensemble Learning
=================

Overview
--------

Ensemble learning combines predictions from multiple models to produce one
prediction. The models may be trained independently, added in sequence, or
combined by a separate model. Ensembles are most useful when their components
make meaningfully different errors; repeating the same mistake across many
models does not create a reliable consensus.

.. figure:: ../assets/ensemble-learning-strategies.svg
   :alt: Comparison of bagging, boosting, and stacking: independent models vote or average, sequential learners correct the current loss, and a meta-model combines out-of-fold predictions.
   :align: center
   :width: 100%
   :class: topic-infographic

   Bagging, boosting, and stacking combine model predictions through different
   training relationships.

Three Combination Strategies
----------------------------

Bagging
~~~~~~~

**Bootstrap aggregating (bagging)** fits each base model independently on a
bootstrap sample: a dataset of the same size as the original, drawn with
replacement. The outputs are then averaged for regression or voted for
classification. Independent fits can run in parallel. Bagging mainly reduces
variance when base learners are sensitive to changes in their training data.

Random Forest extends bagging by also sampling a subset of candidate features
at each split. See :ref:`random-forests` for its tree-level mechanics,
out-of-bag estimates, and practical controls.

Boosting
~~~~~~~~

**Boosting** builds an additive model in stages. Each learner is fitted in the
context of the current ensemble, often by focusing on residuals or the negative
gradient of a chosen loss. Its contribution is scaled before the next stage is
added. This ordered process can reduce bias and capture complex patterns, but
the stages are dependent and are harder to parallelize. A learning rate,
tree depth, and stopping rule help control overfitting.

Gradient Boosting is a common implementation for structured data. See
:ref:`gradient-boosting` for pseudo-residuals, shrinkage, and differentiable
losses.

Stacking
~~~~~~~~

**Stacking** trains a meta-model to combine predictions from different base
models. To train that meta-model safely, generate each training example's base
predictions from a fold that did not include that example. These out-of-fold
predictions approximate the information available at inference time. Training
the meta-model on predictions made by base models that already saw the same
targets leaks information and can make validation results look unrealistically
strong.

.. list-table:: How the strategies differ
   :header-rows: 1
   :widths: 18 27 27 28

   * - Strategy
     - Relationship between learners
     - Common benefit
     - Main cost or risk
   * - **Bagging**
     - Independent fits on resampled data
     - Reduces variance; easy to parallelize
     - More models to store and serve
   * - **Boosting**
     - Each stage responds to the current ensemble's loss
     - Builds strong predictors from modest learners
     - Sequential training and sensitive tuning
   * - **Stacking**
     - A meta-model learns from out-of-fold base predictions
     - Combines different model families
     - More complex validation and serving pipeline

Practical Selection
-------------------

Start with a single, well-understood baseline and establish a leakage-safe
validation process. Consider an ensemble when the improvement is repeatable on
held-out data and the added compute, latency, artifact size, and operational
complexity fit the application.

* Choose **bagging** when a high-variance learner, such as a deep decision tree,
  changes substantially across training samples.
* Choose **boosting** when staged loss reduction is useful and there is enough
  time to tune the learning rate, number of stages, and tree complexity.
* Choose **stacking** when different model families make complementary errors
  and the serving system can maintain the full prediction pipeline.

Measure the ensemble against both a simple baseline and its component models.
Use splits that reflect deployment conditions, such as chronological splits
for time-dependent data, and review the metric that matches the cost of errors.
See :doc:`Model Development and Selection <model_development>` and
:doc:`Evaluate Predictive Models <../model_evaluation>` for validation and
metric guidance.

Related Topics
--------------

* :doc:`Supervised Learning <supervised_learning>` for common classification
  and regression model families.
* :ref:`random-forests` for a bagged tree ensemble.
* :ref:`gradient-boosting` for stagewise additive trees.
* :doc:`Collaborative Filtering <collaborative_filtering>` for a recommendation
  method built from user-item interaction patterns.
