.. _data-visualization:

Visualize Data with Python
==========================

Overview
--------

Data visualization presents information in a form that makes comparisons,
patterns, and uncertainty easier to inspect. Choose a chart for the data and
question, label it so it can be understood on its own, and avoid implying more
than the data supports.

Choose a Chart
--------------

.. list-table:: Common chart types
   :header-rows: 1
   :widths: 22 38 40

   * - Chart
     - Use it to
     - Example question
   * - **Line plot**
     - Show change across ordered values, often time.
     - How did monthly sales change during the year?
   * - **Bar or column chart**
     - Compare values across categories.
     - Which product had the highest sales?
   * - **Histogram**
     - Inspect the distribution of a numeric variable by grouping values into
       bins.
     - How are assessment scores distributed?
   * - **Scatter plot**
     - Examine the relationship between two numeric variables.
     - Do study hours and marks vary together?
   * - **Box plot**
     - Compare the median, spread, and possible outliers across groups.
     - How do marks vary by class?

Pie charts can show a small number of parts that add to a meaningful whole, but
bar charts are often easier to compare when values are similar or there are
many categories.

Create a Plot with Matplotlib
-----------------------------

Matplotlib organizes plots in ``Figure`` and ``Axes`` objects. The object-based
interface is convenient for reusable examples and figures with multiple axes.

.. code-block:: python

   import matplotlib.pyplot as plt

   months = ["Jan", "Feb", "Mar", "Apr"]
   sales = [120, 150, 135, 180]

   fig, ax = plt.subplots()
   ax.plot(months, sales, marker="o")
   ax.set_title("Monthly Sales")
   ax.set_xlabel("Month")
   ax.set_ylabel("Sales (units)")
   ax.grid(True, axis="y", alpha=0.3)
   fig.tight_layout()
   plt.show()

Other basic methods include ``ax.bar(categories, values)`` for category
comparisons, ``ax.hist(values)`` for distributions, and
``ax.scatter(x_values, y_values)`` for relationships. Seaborn provides a
higher-level interface for statistical graphics and works with pandas
DataFrames.

Make the Result Clear
---------------------

* Give the chart a descriptive title and label axes with units.
* Choose scales and ranges that preserve the comparison; disclose a truncated
  axis when one is necessary.
* Show an appropriate baseline for bar charts and avoid decorative effects
  that distort perceived differences.
* Use readable colors and markers, and do not rely on color alone to distinguish
  important categories.
* Include the date range, population, or filters when they affect interpretation.
* Check missing values, outliers, and sample size before summarizing a pattern.

Related Topics
--------------

* :doc:`Data Analysis Fundamentals <data_analysis_fundamentals>`
* :doc:`Analyze Data with Python and pandas <python_for_data_analysis>`

Further Reading
---------------

* `Matplotlib quick start guide <https://matplotlib.org/stable/users/explain/quick_start.html>`__
* `Matplotlib plot types <https://matplotlib.org/stable/plot_types/>`__
* `Seaborn documentation <https://seaborn.pydata.org/tutorial.html>`__
