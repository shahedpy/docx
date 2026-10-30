.. _machine-learning-fundamentals:

Machine Learning Fundamentals
==============================

Overview
--------

A machine-learning project starts with a question and a dataset. The model is
one part of the work: data definitions, preparation, evaluation, and the way a
prediction will be used all affect whether the result is useful.

Core Terms
----------

* **Example or sample**: one observation, such as one order or one house.
* **Feature**: an input variable used by a model, often written as ``X``.
* **Target or label**: the known outcome to predict in supervised learning,
  often written as ``y``.
* **Training data**: examples used to fit model parameters.
* **Inference**: applying a fitted model to new examples.
* **Generalization**: how well a model performs on relevant, previously unseen
  examples.

Not every ML task has a target label. Clustering and dimensionality reduction,
for example, work from input features alone.

Typical Workflow
----------------

#. **Define the task.** Specify the decision, target, prediction time, intended
   users, and cost of mistakes. Decide whether the task is classification,
   regression, or exploratory analysis.
#. **Collect and inspect data.** Check how examples were sampled, what each row
   represents, feature meanings, target quality, missingness, and coverage.
#. **Prepare features.** Correct types and categories, handle missing values,
   encode categorical values, and transform or select features when justified.
#. **Separate data.** Set aside evaluation examples before fitting
   preprocessing or selecting features. Choose splits that respect time,
   groups, and the sampling process.
#. **Fit a baseline and candidate models.** Compare simple, interpretable
   approaches with more complex methods using an appropriate metric.
#. **Tune and evaluate.** Use training data and cross-validation for model
   choices; use a final held-out test set for an unbiased estimate after those
   choices are complete.
#. **Use and monitor the result.** Check performance and data quality over
   time, and revisit the model when data or the decision context changes.

The workflow is iterative. Exploration can reveal a data problem or a better
question, but information from the final test set must not guide model or
feature choices. See :doc:`Model Development and Selection
<model_development>` for split strategies and leakage controls.

Learning Paradigms
------------------

.. list-table:: Supervised and unsupervised learning
   :header-rows: 1
   :widths: 20 32 30 18

   * - Aspect
     - Supervised
     - Unsupervised
     - Reinforcement
   * - Training signal
     - Input features and known targets
     - Input features without target labels
     - Rewards or penalties after actions
   * - Common tasks
     - Classification and regression
     - Clustering, association rules, and data representation
     - Sequential decisions
   * - Typical question
     - What outcome is likely for this example?
     - What structure or recurring patterns are present?
     - Which action should the agent take next?

Supervised Learning
~~~~~~~~~~~~~~~~~~~

In supervised learning, a model uses labeled examples to estimate a mapping
from features to a target. **Classification** predicts a category, such as
spam or not spam. **Regression** predicts a numeric value, such as a price.
See :doc:`Supervised Learning <supervised_learning>` for algorithms and task
examples.

Unsupervised Learning
~~~~~~~~~~~~~~~~~~~~~

In unsupervised learning, the data has no supplied target for the task. Methods
can group similar examples, find item associations, or create a lower
dimensional representation. The discovered structure needs interpretation and
validation; an algorithm cannot determine whether a grouping is useful to a
business or scientific question. See :doc:`Unsupervised Learning
<unsupervised_learning>`.

Reinforcement Learning
~~~~~~~~~~~~~~~~~~~~~~

In reinforcement learning, an agent observes a state, takes an action, and
receives feedback from an environment. A reward signal guides a policy toward
long-term objectives. This differs from ordinary supervised learning: the
training signal is not simply a correct label for every input, and actions may
change the state later examples depend on. This guide notes the distinction
without covering reinforcement-learning algorithms.

Related Topics
--------------

* :doc:`Data Analysis Fundamentals <../data_analysis_fundamentals>`
* :doc:`Analyze Data with Python and pandas <../python_for_data_analysis>`
* :doc:`Evaluate Predictive Models <../model_evaluation>`
