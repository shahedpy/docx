.. _machine-learning:

Machine Learning
================

Overview
--------

Machine learning (ML) uses data and algorithms to build models that perform a
task, such as predicting an outcome or finding groups in a dataset. A model
learns patterns from examples; its usefulness depends on the question, the
quality and representativeness of its data, and evaluation on data it did not
fit.

This guide introduces the main learning paradigms, common supervised and
unsupervised methods, and a careful model-development workflow. It focuses on
classical predictive and exploratory ML rather than deep learning or language
models.

Learning Path
-------------

.. toctree::
   :maxdepth: 1
   :caption: Machine Learning Topics

   fundamentals
   supervised_learning
   unsupervised_learning
   model_development

Choose a Learning Paradigm
--------------------------

.. list-table:: Common machine learning tasks
   :header-rows: 1
   :widths: 18 28 27 27

   * - Paradigm
     - Available examples
     - Typical goal
     - Example
   * - **Supervised learning**
     - Inputs with known target labels
     - Predict a category or numeric value for new inputs
     - Detect spam; estimate delivery time
   * - **Unsupervised learning**
     - Inputs without target labels
     - Describe structure, groups, or associations in the data
     - Segment customers; find items often bought together
   * - **Reinforcement learning**
     - An agent's actions and feedback from an environment
     - Learn a policy that improves cumulative reward
     - Control a simulated system

The choice follows the problem and available evidence. Unsupervised clusters
are not automatically meaningful categories, and an association does not show
that one event causes another.

Prerequisites
-------------

* :doc:`Data Analysis Fundamentals <../data_analysis_fundamentals>` for
  questions, data shapes, and analysis workflow.
* :doc:`Analyze Data with Python and pandas <../python_for_data_analysis>` for
  inspecting and preparing tabular data.

Related Topics
--------------

* :doc:`Evaluate Predictive Models <../model_evaluation>` for metric
  definitions and interpretation.
* :doc:`The Modern Data Analytics Stack <../index>` for data pipelines and
  analytics architecture.
* :doc:`Machine Learning and MLOps Fundamentals for DevOps <../../devops/machine_learning_for_devops>`
  for GPU memory sizing, batch training checkpointing, and production inference services.

Further Reading
---------------

* `scikit-learn getting started guide <https://scikit-learn.org/stable/getting_started.html>`__
* `scikit-learn user guide <https://scikit-learn.org/stable/user_guide.html>`__
