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
feature choices. See :doc:`Data and Model Training <data_and_model_training>`
for the complete 8-stage lifecycle and leakage-safe pipelines, or consult
:doc:`Model Development and Selection <model_development>` for split strategies
and regularized loss objectives.

Learning Paradigms
------------------

.. figure:: ../assets/ml-paradigms-and-learning-loop.svg
   :alt: Infographic contrasting Traditional Programming (data plus explicit rules producing outputs) with Machine Learning (data plus labeled outputs producing a learned model), followed by visual flows for Supervised, Unsupervised, Semi-Supervised, and Reinforcement Learning.
   :align: center
   :width: 100%
   :class: topic-infographic

   Traditional rule authoring versus inductive machine learning, alongside the four core learning paradigms and feedback loops.

Traditional Programming vs. Machine Learning
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In **traditional programming**, engineers write explicit deterministic rules
(conditionals, formulas, state machines) and apply them to input data to produce
outputs. In **machine learning**, engineers supply historical inputs and
expected outcomes (or reward signals), and an optimization algorithm induces the
decision rules (**model parameters**) directly from data. Traditional code is
preferred whenever exact invariants hold; machine learning is preferred when
rules are too high-dimensional, noisy, or constantly shifting to author by hand.

.. list-table:: Core machine learning paradigms
   :header-rows: 1
   :widths: 18 27 28 27

   * - Aspect
     - Supervised
     - Unsupervised
     - Semi-Supervised & Reinforcement
   * - Training signal
     - Input features and known targets ``(X, y)``
     - Input features without target labels ``(X)``
     - **Semi-Supervised:** small labeled + large unlabeled; **RL:** environment rewards
   * - Common tasks
     - Classification and regression
     - Clustering, anomaly detection, and dimensionality reduction
     - **Semi-Supervised:** low-label vision/text; **RL:** sequential control & routing
   * - Typical question
     - What outcome is likely for this example?
     - What structure or recurring patterns are present?
     - How can unlabeled data or feedback refine predictions or policies?

Supervised Learning
~~~~~~~~~~~~~~~~~~~

In supervised learning, a model uses labeled examples to estimate a mapping
from features to a target. **Classification** predicts a category, such as
spam or not spam. **Regression** predicts a numeric value, such as a price.
See :doc:`Supervised Learning <supervised_learning>` for algorithms and task
examples, or see :ref:`core-machine-learning-algorithms` for an overview of
foundational algorithms.

Unsupervised Learning
~~~~~~~~~~~~~~~~~~~~~

In unsupervised learning, the data has no supplied target for the task. Methods
can group similar examples, find item associations, or create a lower
dimensional representation. The discovered structure needs interpretation and
validation; an algorithm cannot determine whether a grouping is useful to a
business or scientific question. See :doc:`Unsupervised Learning
<unsupervised_learning>`, or consult the :ref:`core-machine-learning-algorithms`
cheat sheet for K-Means clustering.

Semi-Supervised Learning
~~~~~~~~~~~~~~~~~~~~~~~~

**Semi-supervised learning** bridges supervised and unsupervised workflows by
training on a **small labeled dataset** alongside a **large unlabeled dataset**.
It is especially effective when raw records are cheap to collect (for example,
millions of clinical scans, support tickets, or web documents) while expert
annotation is slow or expensive. Techniques such as pseudo-labeling, consistency
regularization, and pretrained self-supervised embeddings leverage the structure
of unlabeled examples to sharpen decision boundaries beyond what scarce labels
alone could support.

Reinforcement Learning
~~~~~~~~~~~~~~~~~~~~~~

In reinforcement learning, an agent observes a state :math:`s_t`, takes an action
:math:`a_t`, and receives feedback (next state :math:`s_{t+1}` and scalar reward
:math:`r_t`) from an environment. A reward signal guides a policy toward
long-term cumulative objectives. This differs from ordinary supervised learning:
the training signal is not simply a correct label for every input, and actions
change the states that future examples depend on. This guide notes the
distinction without covering reinforcement-learning algorithms.

.. _gradient-descent:

Gradient Descent Optimization
-----------------------------

Most machine-learning models do not arrive at their parameters in a single step.
Instead, they use **gradient descent**, an iterative optimization algorithm that
finds parameter values minimizing an objective loss function :math:`L(\theta)`.

Conceptual Intuition
~~~~~~~~~~~~~~~~~~~~

Imagine standing on a hillside in heavy fog seeking the lowest point in the
valley. Because the landscape cannot be viewed all at once, the slope beneath
your feet indicates the direction of steepest ascent. Stepping in the exact
opposite direction—the direction of the negative gradient—leads downhill toward
the minimum.

.. figure:: ../assets/gradient-descent-optimization.svg
   :alt: Gradient descent optimization infographic showing the convex loss curve L(theta), the parameter update rule, learning rate dynamics comparing too large, optimal, and too small step sizes, and vectorized Python implementation.
   :align: center
   :width: 100%
   :class: topic-infographic

   Gradient descent iteratively updates parameters in the direction of the negative loss gradient to reach the minimum cost.

The Update Rule
~~~~~~~~~~~~~~~

At each iteration :math:`t`, gradient descent updates the parameter vector
:math:`\theta` using the gradient of the loss function :math:`\nabla L(\theta)`
and a positive step-size hyperparameter :math:`\alpha` known as the **learning
rate**:

.. math::

   \theta_{t+1} = \theta_t - \alpha \cdot \nabla L(\theta_t)

where:

* :math:`\theta_t` represents the model parameter values at step :math:`t`.
* :math:`\nabla L(\theta_t) = \left[ \frac{\partial L}{\partial \theta_1}, \frac{\partial L}{\partial \theta_2}, \dots, \frac{\partial L}{\partial \theta_d} \right]^T`
  is the gradient vector containing partial derivatives of the loss with respect
  to each parameter.
* :math:`\alpha` is the learning rate controlling the step magnitude.

Learning Rate Dynamics
~~~~~~~~~~~~~~~~~~~~~~

The learning rate :math:`\alpha` is one of the most critical hyperparameters in
model training:

* **Too large (:math:`\alpha \gg \text{optimal}`)**: Each step overshoots the
  valley floor. The parameters oscillate wildly across the canyon walls and may
  diverge entirely, causing loss values to grow to infinity (``NaN``).
* **Just right (:math:`\alpha \approx \text{optimal}`)**: The parameter values
  make steady progress down the slope, taking larger steps when the gradient is
  steep and naturally decelerating as the surface flattens near the minimum.
* **Too small (:math:`\alpha \ll \text{optimal}`)**: Steps are minuscule. The
  model requires thousands of unnecessary iterations, consumes excessive
  compute, and risks stalling on gentle plateaus before reaching the target.

Gradient Descent Variants
~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Gradient descent computation strategies
   :header-rows: 1
   :widths: 22 28 26 24

   * - Variant
     - Sample size per step
     - Advantages
     - Trade-offs
   * - **Batch Gradient Descent**
     - All :math:`N` samples
     - Deterministic, smooth gradient path; stable convergence
     - Memory-intensive on large datasets; slow per-step compute
   * - **Stochastic Gradient Descent (SGD)**
     - Single random sample (:math:`n=1`)
     - Fast updates; can escape shallow local minima; supports streaming data
     - Noisy, fluctuating trajectories; does not settle cleanly without a decaying learning rate schedule
   * - **Mini-Batch Gradient Descent**
     - Small batches (e.g., 32, 64, 128 samples)
     - Combines vectorization efficiency with stochastic regularization; GPU-friendly
     - Batch size becomes an additional hyperparameter to validate

Vectorized Implementation Example
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The following script implements batch gradient descent from scratch using NumPy
for a single-parameter linear regression model minimizing Mean Squared Error
(MSE):

.. code-block:: python

   import numpy as np

   # Generate synthetic data: y = 2.5 * X + noise
   np.random.seed(42)
   X = 2 * np.random.rand(100, 1)
   y = 2.5 * X + 1.2 + 0.1 * np.random.randn(100, 1)

   # Add bias column (intercept)
   X_b = np.c_[np.ones((100, 1)), X]

   # Hyperparameters
   alpha = 0.1          # learning rate
   n_iterations = 1000  # number of epochs
   n_samples = len(X_b)

   # Initialize parameters randomly
   theta = np.random.randn(2, 1)

   # Optimization loop
   for iteration in range(n_iterations):
       # 1. Compute predictions and residual errors
       predictions = X_b.dot(theta)
       errors = predictions - y

       # 2. Compute analytical gradient of MSE: (2/m) * X^T * errors
       gradients = (2 / n_samples) * X_b.T.dot(errors)

       # 3. Update parameter vector along the negative gradient
       theta = theta - alpha * gradients

   print(f"Optimal parameters (intercept, slope):\n{theta.ravel()}")

.. _ml-gradient-optimizers:

Momentum and Adaptive Optimizers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The batch size determines which examples contribute to the current gradient
:math:`g_t`. The optimizer determines how that gradient and any stored state
produce an update. For instance, frameworks commonly call the optimizer
``SGD`` even when it receives gradients from mini-batches.

**Momentum** smooths the update direction using previous gradients. In the
exponential-average convention, with :math:`v_0=0` and :math:`0\le\beta<1`:

.. math::

   v_t = \beta v_{t-1} + (1-\beta)g_t, \qquad
   \theta_t = \theta_{t-1} - \eta v_t

**RMSProp** scales each coordinate by its recent gradient magnitude. The
uncentered variant tracks an average of squared gradients :math:`s_t`:

.. math::

   s_t = \beta s_{t-1} + (1-\beta)g_t^2, \qquad
   \theta_t = \theta_{t-1} - \eta\frac{g_t}{\sqrt{s_t}+\epsilon}

**Adam** uses a moving average of signed gradients :math:`m_t` and another
of squared gradients :math:`v_t`. The hats correct the initialization bias
from starting both averages at zero:

.. math::

   \begin{aligned}
   m_t &= \beta_1 m_{t-1} + (1-\beta_1)g_t, &
   v_t &= \beta_2 v_{t-1} + (1-\beta_2)g_t^2 \\
   \hat{m}_t &= m_t/(1-\beta_1^t), &
   \hat{v}_t &= v_t/(1-\beta_2^t) \\
   \theta_t &= \theta_{t-1} - \eta\hat{m}_t/(\sqrt{\hat{v}_t}+\epsilon).
   \end{aligned}

The square, square root, and division operate elementwise. The small positive
:math:`\epsilon` keeps the denominator away from zero. **AdamW** applies
weight decay separately from the adaptive gradient step. For the original
update and bias correction, see `Kingma and Ba's Adam paper
<https://arxiv.org/abs/1412.6980>`__.

Compare optimizers on the same split, using a tuned learning rate for each and
tracking validation performance, time, and memory. Momentum adds one state
value per parameter, while Adam adds two. If loss oscillates or becomes
non-finite, inspect the learning rate, input scale, and gradient norms before
changing algorithms. If loss falls very slowly, check gradient flow and test
a larger learning rate or a schedule.

.. _ml-nine-concepts-worked-example:

Nine concepts in a single prediction project
--------------------------------------------

A subscription team trains a model to predict cancellation in the next 30
days. It can walk through nine concepts using the same dataset and decision.

1. **Training, validation, and test data.** Learn model parameters on older
   data, tune choices on a later validation period, and keep a final period
   for a held-out estimate. Keep overlapping label windows and any repeated
   customer records from contaminating the intended evaluation.
2. **Data leakage.** Build features from data available at the prediction
   time. A cancellation confirmation email generated after that time is
   leakage, even if a historical export joins it to the correct customer.
   Fit data transformations on training data.
3. **Overfitting.** A large improvement on training data with weak validation
   results suggests the model may memorize quirks such as old marketing
   campaign codes. Inspect that gap across multiple time splits.
4. **Bias and variance.** A simple rule may miss real combinations of
   signals. A model that changes substantially across training samples may
   be too sensitive to the data. Compare simpler and more flexible models
   with the same splits.
5. **Class imbalance.** If 2% cancel, always predicting renewal yields 98%
   accuracy while identifying nobody who cancels. Compare to that baseline
   and use metrics for the cancellation class.
6. **Precision and recall.** Precision asks how many flagged customers
   actually cancel. Recall asks how many customers who cancel were flagged.
   Pick a threshold using the outreach capacity and the costs of missed and
   unnecessary contacts.
7. **Calibration.** Among comparable customers assigned a probability near
   0.2, about one in five should cancel for that score to be well calibrated.
   Check this on held-out predictions and show sample counts for small groups.
8. **Feature importance and causation.** A support ticket count can help
   predict cancellation because an unresolved product problem drives both.
   A feature importance score alone cannot establish the effect of an
   intervention.
9. **Drift.** A pricing change may alter customer behavior. Track changes in
   inputs and predictions. Once outcome labels mature, check performance and
   calibration by cohort before deciding whether to retrain or adjust thresholds.

See :doc:`data_and_model_training` for split and preprocessing choices and
:doc:`../model_evaluation` for evaluation metrics and error analysis.

Related Topics
--------------

* :doc:`Data and Model Training <data_and_model_training>` for the 8-stage
  lifecycle, feature taxonomy, leakage-safe pipelines, and production engineering practices.
* :doc:`Supervised Learning <supervised_learning>` for regression and
  classification algorithms.
* :doc:`Unsupervised Learning <unsupervised_learning>` for clustering and
  dimensionality reduction.
* :doc:`Model Development and Selection <model_development>` for train-test
  splits, overfitting diagnostics, and regularized loss objectives.
* :doc:`Evaluate Predictive Models <../model_evaluation>` for loss metrics and
  confusion matrices.
* :doc:`AI Paradigms and Architecture Layers <../../ai/ai_paradigms>` for how
  classical machine learning connects to deep learning, foundation models, and
  autonomous agents.
