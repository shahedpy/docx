.. _excel-for-data-analysis:

Use Excel for Data Analysis
===========================

Overview
--------

Excel is a spreadsheet application for organizing tabular data, calculating
results, and creating reports. It is useful for interactive analysis of
workbooks and modest-sized datasets. Keep source data in a clear table and
check formulas, filters, and assumptions before sharing a result.

Spreadsheet Terms
-----------------

* A **row** runs horizontally and is identified by a number.
* A **column** runs vertically and is identified by a letter.
* A **cell** is one row-column intersection. ``B3`` identifies column B, row 3.
* A **range** is a group of cells, such as ``B2:B10``.
* A **worksheet** is one sheet inside a workbook; a **workbook** is the Excel
  file that can contain one or more worksheets.

Common Interface Areas
~~~~~~~~~~~~~~~~~~~~~~

Names and placement can vary slightly across desktop, web, and mobile versions.
The main areas are:

* **Ribbon**: tabs and commands for working with the workbook.
* **Name Box**: shows the active cell or range and can navigate to another
  address.
* **Formula Bar**: displays or edits the active cell's value or formula.
* **Worksheet grid**: the cells arranged in rows and columns.
* **Sheet tabs**: switch between worksheets in the workbook.
* **Status bar**: displays workbook state and may show quick summaries for a
  selected range.

Organize the Source Table
-------------------------

For sorting, filtering, formulas, and PivotTables, keep one record per row and
one field per column. Use a single header row with unique, nonblank names.
Avoid merged cells and blank rows within the data. Excel tables can make a
source range easier to filter and extend as records are added.

Before changing source data, keep an original copy or work in a separate
worksheet. Removing duplicates or replacing values can discard information;
first decide what makes two records duplicates and inspect the affected rows.

Common Operations
-----------------

You can enter data in a cell, edit it, copy and paste values or formulas, undo
an edit, search and replace text, and save the workbook. For data preparation,
common tasks include:

* **Sort** records by one or more fields, such as date or sales amount.
* **Filter** to show rows matching selected conditions; clear filters before
  drawing conclusions from the full dataset.
* **Remove duplicates** using the columns that define a duplicate record.
* **Format as a table** to make headers and filter controls easier to use.
* **Use conditional formatting** to highlight values that meet a rule. It
  changes how cells look, not the underlying values.
* **Use data validation** to guide or restrict manual entry, such as offering a
  list of valid department names. Treat it as an input aid, not as a substitute
  for checking imported or pasted data.

Formulas and Functions
----------------------

An Excel formula begins with ``=``. Functions are named formulas that accept
arguments. These examples assume the first data row is row 2.

.. list-table:: Frequently used functions
   :header-rows: 1
   :widths: 20 35 45

   * - Function
     - Purpose
     - Example
   * - ``SUM``
     - Add numeric values.
     - ``=SUM(B2:B10)``
   * - ``AVERAGE``
     - Calculate the arithmetic mean of numeric values.
     - ``=AVERAGE(B2:B10)``
   * - ``COUNT``
     - Count cells containing numbers.
     - ``=COUNT(B2:B10)``
   * - ``COUNTA``
     - Count non-empty cells.
     - ``=COUNTA(A2:A10)``
   * - ``MIN`` / ``MAX``
     - Find the smallest or largest value.
     - ``=MAX(B2:B10)``
   * - ``IF``
     - Return one value when a condition is true and another when it is false.
     - ``=IF(B2>=50,"Pass","Review")``
   * - ``COUNTIF``
     - Count cells that match a condition.
     - ``=COUNTIF(C2:C10,"Sales")``

Charts and Summaries
--------------------

Choose a view that answers the question:

* Use a **column or bar chart** to compare categories.
* Use a **line chart** to show change over an ordered time axis.
* Use a **scatter chart** to examine the relationship between two numeric
  variables.
* Use a **histogram** to inspect the distribution of numeric values.

A **PivotTable** summarizes rows by fields such as product, month, or
department. To create one, select a cell in the source table, choose
**Insert > PivotTable**, select where it should appear, and place grouping
fields in Rows or Columns, numeric measures in Values, and optional
restrictions in Filters. Check whether a value field is being summed, counted,
or otherwise aggregated. Refresh the PivotTable after its source data changes.

Verification
------------

Before sharing a workbook:

* Confirm the source range includes every intended row and column.
* Check formulas against a small hand-calculated example or an independent
  total.
* Clear filters when reporting whole-dataset totals, or state the filter used.
* Label units, dates, and categories; identify missing or excluded records.
* Save the original data separately when edits could remove or transform it.

Related Topics
--------------

* :doc:`Data Analysis Fundamentals <data_analysis_fundamentals>`
* :doc:`Python for Data Analysis <python_for_data_analysis>`
* :doc:`SQL Fundamentals <../sql/index>`

Further Reading
---------------

* `Create a PivotTable to analyze worksheet data <https://support.microsoft.com/en-us/excel/get-started/create-a-pivottable-to-analyze-worksheet-data>`__
* `Create a drop-down list <https://support.microsoft.com/en-us/excel/get-started/create-a-drop-down-list>`__
* `Use conditional formatting to highlight information <https://support.microsoft.com/en-us/excel/use-conditional-formatting-to-highlight-information-in-excel>`__
* `Using functions and nested functions in Excel formulas <https://support.microsoft.com/en-us/excel/using-functions-and-nested-functions-in-excel-formulas>`__
