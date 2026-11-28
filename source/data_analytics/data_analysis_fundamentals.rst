.. _data-analysis-fundamentals:

Data Analysis Fundamentals
==========================

Overview
--------

Data analysis is the practice of collecting, checking, organizing, and studying
data to answer a question and support a decision. It includes more than making
charts: useful analysis starts with a clear question, accounts for how the data
was produced, and communicates what the evidence can and cannot show.

.. legacy-anchor:: why-analyze-data

Data Analysis Goals
-------------------

Analysis can help people:

* Compare results and track changes over time.
* Find patterns, unusual values, and possible problems.
* Understand customers, operations, or service performance.
* Evaluate whether an action achieved its intended result.
* Make decisions with evidence and record the assumptions behind them.

Data Shapes
-----------

Data is often described by how much structure it has. Real systems may combine
these forms; for example, a photo can have structured fields for its date and
location while the image itself has no fixed tabular layout.

.. list-table:: Common data shapes
   :header-rows: 1
   :widths: 20 40 40

   * - Shape
     - Description
     - Examples
   * - **Structured**
     - Records follow a defined schema, commonly rows with named columns and
       consistent types.
     - Relational database tables, well-formed CSV files, and employee records.
   * - **Semi-structured**
     - Records have internal labels or hierarchy, but fields may vary between
       records and do not require one fixed table layout.
     - JSON documents, XML, and many application logs.
   * - **Unstructured**
     - The main content has no consistent row-and-column schema. Metadata may
       still describe or index the content.
     - Free-form text, images, audio, and video.

An Analysis Workflow
--------------------

Use an iterative workflow. A finding may expose a data-quality issue or a new
question, so teams often revisit earlier steps.

#. **Define the question.** State the decision or uncertainty the analysis
   should address. Choose measures that can answer it.
#. **Collect and understand the data.** Record the source, time period, units,
   definitions, and any known gaps or sampling limits.
#. **Check and prepare the data.** Look for missing values, inconsistent
   categories, duplicate records, invalid values, and type mismatches. Keep a
   copy of source data when cleaning it.
#. **Explore and analyze.** Summarize distributions, compare relevant groups,
   and examine relationships. Use a method suited to the question and data.
#. **Communicate the result.** Present the finding with units, context, and
   appropriate tables or charts. Separate observed results from assumptions.
#. **Decide and review.** Use the evidence to inform an action, then check what
   happened and whether the original question needs further analysis.

Tools and Their Roles
---------------------

Tools often work together. A typical workflow might query records with SQL,
prepare a reproducible analysis in Python, and publish a dashboard for
stakeholders.

.. list-table:: Common data analysis tools
   :header-rows: 1
   :widths: 20 40 40

   * - Tool
     - Useful for
     - Related guide
   * - **Spreadsheets**
     - Inspecting modest-sized tables, calculations, quick summaries, and
       collaborative reporting.
     - :doc:`Excel for Data Analysis <excel_for_data_analysis>`
   * - **SQL**
     - Selecting, joining, filtering, and aggregating data held in relational
       databases.
     - :doc:`SQL Fundamentals <../sql/index>`
   * - **Python**
     - Repeatable data cleaning, analysis, automation, and integration with
       other systems. Libraries such as pandas and NumPy support tabular and
       numerical work.
     - :doc:`Python for Data Analysis <python_for_data_analysis>`
   * - **R**
     - Statistical computing, exploratory analysis, and statistical graphics.
     - See the `R project documentation <https://www.r-project.org/other-docs.html>`__.
   * - **Power BI and other BI tools**
     - Building interactive reports and dashboards. Power Query supports
       repeatable data preparation, while DAX defines calculations in a model.
     - See Microsoft's `Power BI reports overview
       <https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-reports-overview>`__,
       `Power Query overview
       <https://learn.microsoft.com/power-query/power-query-what-is-power-query>`__,
       and `DAX basics
       <https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-quickstart-learn-dax-basics>`__.

Choose a tool based on data size, repeatability, access controls, the analysis
needed, and who will use the result. A spreadsheet can be effective for a small
one-off task; repeated or shared workflows usually benefit from documented,
reproducible transformations and a controlled source of truth.

Worked Example: Monthly Sales
-----------------------------

Suppose a team wants to understand why monthly sales changed. It can define the
measure (for example, net sales by month), confirm the currency and date range,
check for refunds and missing dates, compare products and regions, and show the
trend with a chart. Before acting, the team should consider other explanations,
such as seasonality, price changes, or an incomplete reporting period. A
correlation or trend alone does not establish what caused the change.

Related Topics
--------------

* :doc:`Excel for Data Analysis <excel_for_data_analysis>`
* :doc:`Python for Data Analysis <python_for_data_analysis>`
* :doc:`Data Visualization <data_visualization>`
* :doc:`The Modern Data Analytics Stack <index>`
* :ref:`api-data-ingestion`
