.. _python-for-data-analysis:

Analyze Data with Python and pandas
===================================

Overview
--------

Python is useful when analysis needs repeatable data preparation, calculations,
or integration with other tools. The pandas library provides ``Series`` and
``DataFrame`` objects for labeled, tabular data. This guide covers a basic
workflow; see :doc:`Python Programming <../programming/python>` for language
fundamentals and package environments.

Install and Load Data
---------------------

Install the libraries used in the examples in an isolated Python environment.
Matplotlib and Seaborn are used in :doc:`Data Visualization <data_visualization>`.

.. code-block:: bash

   python -m pip install pandas matplotlib seaborn

Read a CSV file with ``read_csv``. Use a path to a file you own or have
permission to use.

.. code-block:: python

   import pandas as pd

   df = pd.read_csv("data/students.csv")

Inspect Before Cleaning
-----------------------

Check the table's shape, column names, types, sample rows, and summary
statistics before deciding how to clean it.

.. code-block:: python

   print(df.head())
   print(df.shape)
   df.info()
   print(df.describe(include="all"))
   print(df.isna().sum())

``DataFrame.info()`` prints information and returns ``None``.

Clean Deliberately
------------------

Cleaning choices depend on what each row represents and how each field is
defined. Record important transformations and keep the raw input available for
comparison.

.. code-block:: python

   # This example assumes the source columns are named StudyHours and Marks.
   df = df.rename(columns={"StudyHours": "study_hours", "Marks": "marks"})

   # Remove exact duplicate rows. Use subset=... when only selected fields
   # define a duplicate record.
   df = df.drop_duplicates()

   # Convert a numeric field; unparseable entries become missing and need review.
   df["marks"] = pd.to_numeric(df["marks"], errors="coerce")

   # Inspect missing values before choosing to fill or exclude them.
   missing_by_column = df.isna().sum()
   print(missing_by_column)

   # Example only: fill missing marks with the median when that imputation is
   # justified for the analysis.
   df["marks"] = df["marks"].fillna(df["marks"].median())

Do not fill every missing value with zero or remove every incomplete row by
default. A missing value can mean unknown, not applicable, or not recorded; the
chosen treatment affects the result. Convert data types only after checking
whether values can be represented safely.

Explore the Dataset
-------------------

Exploratory data analysis (EDA) uses summaries and visualizations to understand
the data, identify quality issues, and refine questions before drawing
conclusions.

* **Univariate analysis** studies one variable at a time, such as the
  distribution of student assessment scores.
* **Bivariate analysis** examines two variables, such as study hours and marks.
* **Multivariate analysis** examines patterns across several variables.

Useful summaries include counts, minimum and maximum values, averages,
medians, and spread. Compare groups only when the grouping and sample sizes are
meaningful.

.. code-block:: python

   # Assumes the dataset has numeric marks and a gender category.
   print(df["marks"].describe())
   print(df.groupby("gender", dropna=False)["marks"].mean())
   print(df.corr(numeric_only=True))

Plotting one variable, a pair of variables, and correlations gives different
views of the same dataset. These examples assume that the table has
``marks``, ``study_hours``, and ``gender`` columns:

.. code-block:: python

   import matplotlib.pyplot as plt
   import seaborn as sns

   sns.histplot(data=df, x="marks", kde=True)
   plt.show()

   sns.scatterplot(data=df, x="study_hours", y="marks", hue="gender")
   plt.show()

   correlation = df.corr(numeric_only=True)
   sns.heatmap(correlation, annot=True, cmap="vlag", center=0)
   plt.show()

Use :doc:`Data Visualization <data_visualization>` to select charts for
distributions, comparisons, and relationships. A relationship between two
variables does not by itself show that one caused the other.

Worked Workflow: Study Hours and Marks
--------------------------------------

For a small project asking whether study hours are associated with marks:

#. Define the question, population, time period, and meaning of each field.
#. Load the source file and inspect its columns, dimensions, and missing values.
#. Resolve invalid or duplicate records using documented rules; avoid treating
   missing study hours as zero unless the source definition supports that choice.
#. Summarize marks and study hours, then visualize each distribution and their
   relationship.
#. Report the pattern, sample size, data limitations, and reasonable next
   steps. Do not claim that study time caused an outcome from an observational
   relationship alone.

Related Topics
--------------

* :doc:`Data Analysis Fundamentals <data_analysis_fundamentals>`
* :doc:`Data Visualization <data_visualization>`
* :doc:`Evaluate Predictive Models <model_evaluation>`
* :doc:`Python Programming <../programming/python>`
* :doc:`The Modern Data Analytics Stack <index>`

Further Reading
---------------

* `pandas user guide <https://pandas.pydata.org/docs/user_guide/index.html>`__
* `Working with missing data in pandas <https://pandas.pydata.org/docs/user_guide/missing_data.html>`__
* `Essential basic functionality in pandas <https://pandas.pydata.org/docs/user_guide/basics.html>`__
