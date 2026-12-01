.. _statistics-fundamentals:

Statistics Fundamentals for Data Analysis
==========================================

Statistics gives an analysis a language for uncertainty. It helps you describe
observed data, estimate quantities that are not directly observable, compare
alternatives, and distinguish an association from evidence of a causal effect.
The goal is not to produce a number without context; it is to make a decision
whose uncertainty and assumptions are visible.

Use this page as a foundation for :doc:`model evaluation <model_evaluation>`,
machine learning, experimentation, and operational reporting.

Probability and Random Variables
--------------------------------

Probability assigns a value from 0 to 1 to an event. A **random variable** is a
quantity whose value depends on an uncertain process:

* A **discrete** variable takes countable values, such as the number of failed
  requests in a minute.
* A **continuous** variable can take any value in a range, such as latency or
  customer spend.

Choose the distribution from the process that generated the observations. A
distribution is a useful model of uncertainty, not a claim that every real
dataset is perfectly shaped like the curve.

.. figure:: assets/probability-distributions-overview.svg
   :alt: Four compact panels compare Bernoulli, binomial, normal, and Poisson distributions by the kind of event or measurement they model.
   :align: center
   :width: 100%
   :class: topic-infographic

   Match the distribution to the data-generating process before estimating its
   parameters.

Common Distributions
~~~~~~~~~~~~~~~~~~~~

.. list-table:: Common probability models
   :header-rows: 1
   :widths: 22 38 40

   * - Model
     - Use it for
     - Example
   * - Bernoulli
     - One trial with two outcomes.
     - A payment succeeds or fails.
   * - Binomial
     - The number of successes in a fixed number of independent trials.
     - Successful checkouts among 100 attempts.
   * - Normal
     - A continuous measurement that is approximately symmetric around a mean.
     - Measurement noise or a stable process metric.
   * - Poisson
     - Counts of events in a fixed time, space, or volume.
     - Support tickets received per hour.

Sampling and Estimation
-----------------------

A **population** is the complete group of interest. A **sample** is the subset
that is measured. A good sample preserves the important structure of the
population; a large but biased sample can still produce a misleading estimate.

Common sampling choices include:

* **Simple random sampling:** every eligible item has a known, equal chance of
  selection.
* **Stratified sampling:** split the population into meaningful groups, then
  sample within each group so important groups are represented.
* **Systematic sampling:** choose every :math:`k`-th item after a random start;
  check that the source ordering does not introduce a hidden cycle.

The sample mean :math:`\bar{x}` estimates the population mean :math:`\mu`.
The **standard error** describes how much that estimate would vary across
repeated samples. For a sample standard deviation :math:`s` and sample size
``n``:

.. math::

   SE(\bar{x}) = \frac{s}{\sqrt{n}}

A confidence interval communicates a range of plausible values under a chosen
model and confidence procedure. It is not the probability that a fixed
population parameter moves around after the interval has been calculated.

.. figure:: assets/sampling-confidence-interval.svg
   :alt: A population is reduced to a representative sample, which produces a sample mean, standard error, and confidence interval shown on a number line.
   :align: center
   :width: 100%
   :class: topic-infographic

   Report both the estimate and its uncertainty; the interval is part of the
   result.

Hypothesis Testing and Decision Errors
---------------------------------------

Hypothesis testing compares observed evidence with a predeclared null model.
Write the claims before inspecting the result:

* :math:`H_0` is the default explanation, such as "the two variants have the
  same average conversion rate."
* :math:`H_1` is the effect or difference that the analysis is designed to
  detect.
* :math:`\alpha` is the decision threshold for a false-positive risk under the
  null model, commonly 0.05 in an exploratory example.
* The **p-value** is the probability of observing a result at least this
  extreme if :math:`H_0` were true. It is not the probability that :math:`H_0`
  is true.

The usual decision rule is:

* If ``p <= alpha``, reject :math:`H_0` under the selected procedure.
* If ``p > alpha``, fail to reject :math:`H_0`; this is not proof that the
  alternatives are identical.

Two error types matter operationally. A **Type I error** is a false positive:
the analysis reports an effect that is not real under the decision model. A
**Type II error** is a false negative: the analysis misses an effect that is
present. Sample size, measurement noise, effect size, and the threshold all
affect the balance.

.. figure:: assets/hypothesis-testing-decision-path.svg
   :alt: A hypothesis-testing flow defines null and alternative claims, collects a sample, compares a p-value with alpha, and distinguishes Type I and Type II decision errors.
   :align: center
   :width: 100%
   :class: topic-infographic

   A p-value supports a decision under a model; it does not replace effect size,
   uncertainty, or domain judgment.

Regression, Correlation, and Causation
--------------------------------------

Regression models an outcome using one or more inputs. In a simple linear model:

.. math::

   \hat{y} = \beta_0 + \beta_1 x

The slope describes the model's expected change in :math:`y` per unit of
:math:`x`, conditional on the model and data. Inspect residuals, compare with a
simple baseline, and validate on data that was not used to fit the coefficients.

Correlation summarizes how two variables move together. A strong correlation
can be useful for prediction, but it does not establish that changing one
variable will change the other. A third variable, selection bias, reverse
causality, or a shared time trend can create an association without the claimed
mechanism. Establish causal claims with a suitable experiment or a defensible
quasi-experimental design.

.. figure:: assets/regression-correlation-causation.svg
   :alt: A comparison visual shows a fitted regression line, correlation as an association score, and a causal diagram where a confounder affects both variables.
   :align: center
   :width: 100%
   :class: topic-infographic

   Use regression for a stated prediction task, correlation for association, and
   experimental design when the decision depends on causation.

Practical Analysis Workflow
----------------------------

1. Define the population, unit of analysis, outcome, and decision that the
   analysis will inform.
2. Inspect missing values, duplicates, measurement units, time boundaries, and
   sampling or selection bias.
3. Choose a model and assumptions that fit the process; record why the choice
   is appropriate.
4. Separate exploratory work from the final confirmatory analysis. Keep a
   validation or hold-out set when tuning a predictive model.
5. Report the estimate, uncertainty, effect size, sample definition, and
   limitations. Include a simple baseline or comparison where possible.
6. Recheck the conclusion on important subgroups and monitor whether the data
   generating process changes after deployment.

Related Topics
--------------

* :doc:`Data Analysis Fundamentals <data_analysis_fundamentals>` — data shapes,
  workflow, and analysis tools.
* :doc:`Model Evaluation <model_evaluation>` — classification and regression
  metrics, residuals, leakage, and validation.
* :doc:`Machine Learning Fundamentals <machine_learning/fundamentals>` —
  supervised, unsupervised, and model-training concepts.
* :doc:`Data Visualization <data_visualization>` — choose charts that make
  distributions, comparisons, and uncertainty legible.
