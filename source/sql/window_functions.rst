.. _sql-window-functions:

====================
SQL Window Functions
====================

**SQL window functions** (also known as analytic functions) perform calculations
across a set of table rows that are related to the current row, known as a
**window frame**.

Unlike standard aggregate functions using ``GROUP BY``, window functions do not
collapse multiple rows into a single summary output row. Every row in the source
table retains its individual identity, attributes, and row granularity, while
receiving an additional computed column containing ranking positions, moving
aggregates, cumulative sums, or values fetched from neighboring rows.

.. figure:: assets/sql-window-functions-topic-map.svg
   :alt: Architectural comparison between GROUP BY row collapse and window function row preservation, syntax anatomy of OVER, PARTITION BY, ORDER BY, and frame clauses, and the three core functional families: ranking, value navigation, and window aggregates.
   :align: center
   :width: 100%
   :class: topic-infographic

   Window functions compute metrics across partitioned row frames while preserving 100% of individual row identities.

Overview
--------

Relational reporting often requires answering questions that involve comparisons
across records:

* Which employees earn more than their department's average?
* What is the running cumulative revenue as sales occur throughout the month?
* What is the percentage growth compared to the preceding calendar month?
* Who are the top 3 highest-paid individuals in each division, accounting for ties?

Without window functions, solving these analytical problems requires writing
complex self-joins, nested subqueries, or temporary staging tables. Window
functions solve these patterns declaratively and efficiently in a single pass over
the partitioned and ordered data.

Core Architecture
-----------------

Window Functions vs. GROUP BY
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Understanding when to choose a window function over a traditional ``GROUP BY``
aggregation is fundamental to writing efficient SQL queries:

.. list-table:: Architectural comparison: Window Functions vs. GROUP BY
   :header-rows: 1
   :widths: 22 39 39

   * - Characteristic
     - Standard ``GROUP BY`` Aggregation
     - SQL Window Function (``OVER()``)
   * - **Output Cardinality**
     - Collapses rows: output contains exactly one row per distinct grouping key.
     - Preserves rows: output cardinality equals the input row count (6 rows in → 6 rows out).
   * - **Row Identity**
     - Non-aggregated column values (e.g., individual employee IDs or names) are lost unless included in the group key.
     - Every column of each individual record remains accessible in the ``SELECT`` list.
   * - **Row-to-Row Access**
     - Cannot reference prior or subsequent rows without self-joins or correlated subqueries.
     - Native offset navigation (``LAG``, ``LEAD``) provides direct access to neighboring rows.
   * - **Cumulative Metrics**
     - Cannot calculate running totals or rolling averages in a single pass.
     - Computes cumulative sums and rolling moving windows natively via window frames.
   * - **Query Processing Phase**
     - Evaluated before ``HAVING``, ``SELECT``, and ``ORDER BY``.
     - Evaluated during the ``SELECT`` and ``ORDER BY`` phase, after ``WHERE``, ``GROUP BY``, and ``HAVING``.

Syntax Anatomy of the OVER Clause
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A window function call consists of an aggregate or analytic function followed by
the ``OVER`` clause:

.. code-block:: sql

   SELECT
     department,
     name,
     salary,
     FUNCTION(...) OVER (
       PARTITION BY department
       ORDER BY salary DESC
       ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
     ) AS window_metric
   FROM employees;

The ``OVER`` clause defines the window boundaries using three optional clauses:

1. **PARTITION BY (Window Subsets)**:
   Divides the result set into independent partitions (groups). The window
   function evaluates separately within each partition, resetting calculations
   when moving across partition boundaries. If ``PARTITION BY`` is omitted,
   the entire query result set forms a single partition.
2. **ORDER BY (Logical Sequence)**:
   Determines the evaluation order of rows within each partition. Ordering is
   mandatory for ranking functions and order-sensitive aggregate calculations
   such as cumulative running sums.
3. **Window Frame Clause (ROWS / RANGE)**:
   Defines the subset of rows within the current partition that are included
   in the calculation for the current row.

Window Frame Boundaries
~~~~~~~~~~~~~~~~~~~~~~~

When an ``ORDER BY`` is present inside the ``OVER`` clause without an explicit
frame specification, the SQL standard sets the default window frame to:

.. code-block:: sql

   RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW

Window frames can be specified using ``ROWS`` (physical row counts) or
``RANGE`` (logical value ranges):

- **UNBOUNDED PRECEDING**: Starts at the very first row of the partition.
- **n PRECEDING**: Includes ``n`` physical rows before the current row.
- **CURRENT ROW**: Anchored at the row currently being evaluated.
- **n FOLLOWING**: Includes ``n`` physical rows after the current row.
- **UNBOUNDED FOLLOWING**: Extends to the very last row of the partition.

Common frame specifications include:

.. code-block:: sql

   -- 1. Cumulative running total (from start to current row)
   ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW

   -- 2. Entire partition frame (from very first to very last row)
   ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING

   -- 3. Centered 3-row moving window (1 before, current, 1 after)
   ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING

   -- 4. Trailing 3-row moving window (2 before, current)
   ROWS BETWEEN 2 PRECEDING AND CURRENT ROW

Ranking Functions
-----------------

SQL provides four primary ranking functions that assign rank numbers or bucket
identifiers to ordered rows. They differ in how they handle ties (identical values
in the ``ORDER BY`` columns) and whether they leave gaps in the numerical sequence.

.. figure:: assets/sql-window-ranking-functions.svg
   :alt: Visual comparison of ROW_NUMBER, RANK, DENSE_RANK, and NTILE showing tie handling, gap creation, consecutive numbering, and quartile bucket distribution.
   :align: center
   :width: 100%
   :class: topic-infographic

   Tie-breaking behavior and gap mechanics across SQL ranking window functions.

Ranking Functions Comparison
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Consider an ``employees`` table with tied salaries:

.. list-table:: Concrete ranking comparison on tied values
   :header-rows: 1
   :widths: 16 16 20 24 24

   * - Employee
     - Salary
     - ``ROW_NUMBER()``
     - ``RANK()``
     - ``DENSE_RANK()``
   * - **Alice**
     - $100,000
     - ``1``
     - ``1``
     - ``1``
   * - **Bob**
     - $90,000
     - ``2``
     - ``2`` *(Tie)*
     - ``2`` *(Tie)*
   * - **Carol**
     - $90,000
     - ``3``
     - ``2`` *(Tie)*
     - ``2`` *(Tie)*
   * - **David**
     - $80,000
     - ``4``
     - ``4`` *(Gap: 3 skipped!)*
     - ``3`` *(No gap: consecutive)*
   * - **Eve**
     - $70,000
     - ``5``
     - ``5``
     - ``4``

ROW_NUMBER()
~~~~~~~~~~~~

``ROW_NUMBER()`` assigns a unique sequential integer (1, 2, 3, ...) to each row
within its partition. It **never produces ties**, even if two rows share identical
ordering values.

When ordering values tie, the assignment between tied rows is non-deterministic
unless secondary columns are added to the ``ORDER BY`` clause to guarantee a
stable sort:

.. code-block:: sql

   SELECT
     name,
     department,
     salary,
     ROW_NUMBER() OVER (
       PARTITION BY department
       ORDER BY salary DESC, id ASC  -- Deterministic tie-breaker
     ) AS row_num
   FROM employees;

**Key Use Cases**:

- **Result Pagination**: Assigning stable numerical indices for cursor-based or offset pagination.
- **Deduplication**: Filtering with ``WHERE row_num = 1`` to retain only the most recent or primary record per entity.
- **Top 1 Per Group**: Extracting exactly one record per partition.

RANK()
~~~~~~

``RANK()`` assigns the same rank number to tied rows. When a tie occurs, the
next rank number is skipped by the number of tied rows, leaving **gaps** in the
numbering sequence:

.. code-block:: sql

   SELECT
     name,
     salary,
     RANK() OVER (ORDER BY salary DESC) AS salary_rank
   FROM employees;

In the example above, Bob and Carol both earn $90,000 and share rank ``2``. Because
two employees occupy rank 2, rank ``3`` is skipped, and David receives rank ``4``.

**Key Use Cases**:

- **Olympic and Sports Leaderboards**: Awarding medals where ties share positions and subsequent standings reflect the count of preceding finishers (e.g., Gold = 1, Silver = 2, Silver = 2, Bronze = 4).
- **Competitions and Grading**: Academic standing where tied scores legitimately skip subsequent places.

DENSE_RANK()
~~~~~~~~~~~~

``DENSE_RANK()`` assigns the same rank to tied rows, but does **not skip** any
numbers. The next distinct ordering value receives the immediate next consecutive
integer, leaving **no gaps**:

.. code-block:: sql

   SELECT
     name,
     salary,
     DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_salary_rank
   FROM employees;

In the example above, Bob and Carol share rank ``2``. David receives rank ``3``,
and Eve receives rank ``4``.

**Key Use Cases**:

- **Nth-Highest Salary Queries**: Finding the 2nd, 3rd, or Nth distinct highest salary in an organization regardless of how many employees earn identical amounts.
- **Continuous Tier Allocation**: Grouping entities into strict consecutive tiers.

NTILE(n)
~~~~~~~~

``NTILE(n)`` divides an ordered partition into ``n`` approximately equal-sized
buckets (quartiles, deciles, percentiles) and assigns a bucket number from ``1``
to ``n`` to each row.

If the total number of rows is not evenly divisible by ``n``, the remaining extra
rows are distributed one by one to the earliest buckets:

.. code-block:: sql

   SELECT
     name,
     salary,
     NTILE(4) OVER (ORDER BY salary DESC) AS quartile
   FROM employees;

For 8 employees ordered by salary, ``NTILE(4)`` produces 4 quartiles of exactly
2 employees each (Q1: rows 1–2, Q2: rows 3–4, Q3: rows 5–6, Q4: rows 7–8).

**Key Use Cases**:

- **Customer Segmentation**: Segmenting customers into deciles (10 buckets) based on lifetime value (LTV).
- **Performance Cohorts**: Dividing sales teams into performance quartiles (top 25%, upper-mid 25%, lower-mid 25%, bottom 25%).

Value Navigation Offsets
------------------------

Value navigation functions allow queries to look backward or forward across rows
relative to the current row, or to anchor directly to the boundary values of a
partition frame.

.. figure:: assets/sql-window-value-functions.svg
   :alt: Visual diagram of offset navigation with LAG and LEAD, boundary tracking with FIRST_VALUE, and the critical window framing trap where LAST_VALUE requires an explicit frame.
   :align: center
   :width: 100%
   :class: topic-infographic

   Offset navigation and the default frame trap in SQL value window functions.

LAG()
~~~~~

``LAG(expression [, offset [, default]])`` accesses data from a preceding row at
a given offset within the current partition without requiring an expensive
self-join.

If ``offset`` is omitted, it defaults to ``1``. If no preceding row exists (e.g.,
at the first row of a partition), it returns ``NULL`` (or the optional ``default``
value):

.. code-block:: sql

   SELECT
     name,
     salary,
     LAG(salary, 1, 0) OVER (ORDER BY salary ASC) AS prev_salary
   FROM employees;

**Key Use Case: Month-over-Month (MoM) Growth Calculation**:

.. code-block:: sql

   WITH monthly_revenue AS (
     SELECT
       DATE_FORMAT(order_date, '%Y-%m-01') AS month_start,
       SUM(total_amount) AS revenue
     FROM orders
     GROUP BY DATE_FORMAT(order_date, '%Y-%m-01')
   ),
   revenue_lag AS (
     SELECT
       month_start,
       revenue,
       LAG(revenue, 1) OVER (ORDER BY month_start) AS previous_month_revenue
     FROM monthly_revenue
   )
   SELECT
     month_start,
     revenue,
     previous_month_revenue,
     ROUND(
       100.0 * (revenue - previous_month_revenue) / NULLIF(previous_month_revenue, 0),
       2
     ) AS mom_growth_pct
   FROM revenue_lag
   ORDER BY month_start;

LEAD()
~~~~~~

``LEAD(expression [, offset [, default]])`` accesses data from a subsequent row
at a given offset within the current partition.

If no following row exists (e.g., at the last row of a partition), it returns
``NULL`` (or the optional ``default`` value):

.. code-block:: sql

   SELECT
     name,
     salary,
     LEAD(salary, 1) OVER (ORDER BY salary ASC) AS next_salary
   FROM employees;

**Key Use Case: Session Inactivity and Next Event Timestamp**:

.. code-block:: sql

   SELECT
     user_id,
     event_name,
     event_time,
     LEAD(event_time, 1) OVER (
       PARTITION BY user_id
       ORDER BY event_time ASC
     ) AS next_event_time,
     TIMESTAMPDIFF(
       SECOND,
       event_time,
       LEAD(event_time, 1) OVER (PARTITION BY user_id ORDER BY event_time ASC)
     ) AS idle_seconds_until_next_event
   FROM user_activity_logs;

FIRST_VALUE()
~~~~~~~~~~~~~

``FIRST_VALUE(expression)`` returns the value evaluated at the first row of the
window frame:

.. code-block:: sql

   SELECT
     department,
     name,
     salary,
     FIRST_VALUE(name) OVER (
       PARTITION BY department
       ORDER BY salary DESC
     ) AS department_top_earner
   FROM employees;

In every row of a department, ``FIRST_VALUE(name)`` returns the name of the highest
earner in that department, allowing immediate comparison ratios.

LAST_VALUE() and the Default Frame Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. warning::

   **The LAST_VALUE() Default Frame Trap**:

   Calling ``LAST_VALUE()`` without an explicit frame clause is one of the most
   common bugs in SQL.

   Because the default frame when ``ORDER BY`` is specified is:

   .. code-block:: sql

      RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW

   the frame stops at the **current row**! Consequently, ``LAST_VALUE()`` evaluates
   only rows up to the current row, returning the current row's value rather than
   the partition's true final value.

To make ``LAST_VALUE()`` inspect the entire partition and return the true last row,
you **must explicitly specify** the window frame:

.. code-block:: sql

   SELECT
     department,
     name,
     salary,
     LAST_VALUE(name) OVER (
       PARTITION BY department
       ORDER BY salary DESC
       ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
     ) AS department_lowest_earner
   FROM employees;

With this explicit frame, the lowest earner's name (e.g., Carol in Sales) is
correctly repeated across every row in the department.

Aggregate Window Functions
--------------------------

Standard aggregate functions (``SUM``, ``AVG``, ``COUNT``, ``MIN``, ``MAX``) can
operate as window functions by appending an ``OVER`` clause.

.. figure:: assets/sql-window-aggregate-functions.svg
   :alt: Cumulative running totals with SUM() OVER, global and departmental baselines with AVG() OVER, and moving window frame specifications.
   :align: center
   :width: 100%
   :class: topic-infographic

   Cumulative running sums, baseline comparisons, and rolling window specifications.

SUM() OVER: Cumulative Running Totals
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When ``SUM()`` includes an ``ORDER BY`` clause inside ``OVER()``, it computes a
**running cumulative total** row by row:

.. code-block:: sql

   SELECT
     id,
     name,
     salary,
     SUM(salary) OVER (
       ORDER BY salary ASC
       ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
     ) AS running_total
   FROM employees;

.. list-table:: Progressive accumulation output
   :header-rows: 1
   :widths: 20 20 25 35

   * - Employee
     - Salary
     - Running Total
     - Calculation
   * - **Alice**
     - $20,000
     - **$20,000**
     - $20,000
   * - **Ben**
     - $30,000
     - **$50,000**
     - $20,000 + $30,000
   * - **Cara**
     - $40,000
     - **$90,000**
     - $50,000 + $40,000
   * - **David**
     - $50,000
     - **$140,000**
     - $90,000 + $50,000
   * - **Eva**
     - $60,000
     - **$200,000**
     - $140,000 + $60,000

AVG() OVER: Global vs. Partition Baselines
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Using ``AVG()`` as a window function allows comparing an individual employee's
salary against table-wide or department-wide baselines without collapsing the
dataset:

.. code-block:: sql

   SELECT
     name,
     department,
     salary,
     -- 1. Grand overall average across the entire table
     AVG(salary) OVER () AS overall_avg,
     -- 2. Department average baseline
     AVG(salary) OVER (PARTITION BY department) AS dept_avg,
     -- 3. Individual variance from department mean
     salary - AVG(salary) OVER (PARTITION BY department) AS diff_from_dept_avg
   FROM employees;

- **Empty OVER ()**: An empty ``OVER ()`` treats the entire table as one window,
  displaying the overall average (e.g., $60,000) on every single record.
- **OVER (PARTITION BY department)**: Computes the mean within each department
  (e.g., $70,000 for Sales, $50,000 for Engineering) and appends it to each
  member's record.

Moving Averages and Rolling Windows
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

By modifying the frame clause, window aggregates compute rolling averages that
smooth out transient spikes:

.. code-block:: sql

   SELECT
     order_date,
     daily_sales,
     -- Trailing 7-day moving average (includes current day and 6 previous days)
     AVG(daily_sales) OVER (
       ORDER BY order_date
       ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
     ) AS rolling_7day_avg,
     -- Centered 3-day moving average (1 day before, current, 1 day after)
     AVG(daily_sales) OVER (
       ORDER BY order_date
       ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING
     ) AS centered_3day_avg
   FROM daily_sales_summary;

Execution Lifecycle, Filtering, and Tuning
------------------------------------------

Logical Query Processing Order
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To write valid queries with window functions, consider the logical order of query
execution in SQL:

1. ``FROM`` and ``JOIN`` (dataset assembly and table joins)
2. ``WHERE`` (row-level filtering)
3. ``GROUP BY`` (row aggregation)
4. ``HAVING`` (aggregate group filtering)
5. **Window Functions** (evaluated across surviving rows)
6. ``SELECT`` (expression evaluation and column aliases)
7. ``DISTINCT`` (duplicate elimination)
8. ``ORDER BY`` (final presentation sorting)
9. ``LIMIT`` / ``OFFSET`` (result slicing)

Why Window Functions Cannot Appear in WHERE
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Because the ``WHERE`` clause executes at **Step 2** while window functions are
evaluated at **Step 5**, you **cannot filter on a window function directly** in
the same query level:

.. code-block:: sql

   -- INVALID: This query will fail with a syntax or semantic error!
   SELECT name, department, salary,
          ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC) AS rn
   FROM employees
   WHERE rn <= 3;  -- ERROR: Column 'rn' or window functions not allowed in WHERE!

To filter based on window function results, wrap the calculation in a **Common
Table Expression (CTE)** or subquery:

.. code-block:: sql

   -- VALID: Using a CTE to filter on window outputs
   WITH ranked_employees AS (
     SELECT
       name,
       department,
       salary,
       DENSE_RANK() OVER (
         PARTITION BY department
         ORDER BY salary DESC
       ) AS salary_rank
     FROM employees
   )
   SELECT department, name, salary, salary_rank
   FROM ranked_employees
   WHERE salary_rank <= 3
   ORDER BY department, salary_rank;

Indexing Strategies for Window Functions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Window functions often require sorting or hashing rows into partitions. Without
appropriate database indexes, queries processing millions of records will
perform expensive in-memory or on-disk sorts (``Sort`` / ``WindowAgg`` nodes in
``EXPLAIN`` output).

To optimize performance, create a **composite index** that matches the ``OVER``
clause:

.. code-block:: sql

   -- Optimized for: OVER (PARTITION BY department ORDER BY salary DESC)
   CREATE INDEX idx_emp_dept_salary ON employees (department, salary DESC);

With this composite index:

- The database engine navigates directly to each department partition using the
  index prefix.
- Rows within each department are already pre-sorted in the requested order,
  eliminating the execution plan's sort phase entirely.

Cookbook and Recipes
--------------------

Recipe 1: Nth-Highest Salary (Handling Ties Cleanly)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To find the 2nd (or Nth) highest salary across an organization:

.. code-block:: sql

   WITH salary_rankings AS (
     SELECT
       id,
       name,
       salary,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
     FROM employees
   )
   SELECT id, name, salary
   FROM salary_rankings
   WHERE rnk = 2;

Using ``DENSE_RANK()`` guarantees that if multiple employees share the top salary
of $100k, employees earning the next highest distinct amount ($90k) are correctly
identified as rank 2.

Recipe 2: Employees Earning Above Department Average
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Find all employees whose salary exceeds their department's mean salary:

.. code-block:: sql

   WITH employee_dept_stats AS (
     SELECT
       id,
       name,
       department,
       salary,
       AVG(salary) OVER (PARTITION BY department) AS dept_avg_salary
     FROM employees
   )
   SELECT
     id,
     name,
     department,
     salary,
     ROUND(dept_avg_salary, 2) AS dept_avg_salary,
     ROUND(salary - dept_avg_salary, 2) AS salary_surplus
   FROM employee_dept_stats
   WHERE salary > dept_avg_salary
   ORDER BY department, salary_surplus DESC;

Recipe 3: Gaps and Islands (Detecting Consecutive Streaks)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The classic "Gaps and Islands" problem detects continuous streaks of dates (such
as consecutive login days). Subtracting a sequential ``ROW_NUMBER()`` from the
event date produces a constant grouping date for consecutive records:

.. code-block:: sql

   WITH daily_logins AS (
     SELECT DISTINCT user_id, login_date
     FROM user_sessions
   ),
   numbered_logins AS (
     SELECT
       user_id,
       login_date,
       ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date) AS seq
     FROM daily_logins
   ),
   streak_groups AS (
     SELECT
       user_id,
       login_date,
       -- login_date - seq days yields a constant date for contiguous streaks
       DATE_SUB(login_date, INTERVAL seq DAY) AS streak_group_id
     FROM numbered_logins
   )
   SELECT
     user_id,
     MIN(login_date) AS streak_start_date,
     MAX(login_date) AS streak_end_date,
     COUNT(*) AS consecutive_login_days
   FROM streak_groups
   GROUP BY user_id, streak_group_id
   HAVING COUNT(*) >= 3
   ORDER BY user_id, streak_start_date;

Verification
------------

When implementing window queries in production:

1. **Verify Determinism**: If values in the ``ORDER BY`` clause can tie, always
   add a unique column (such as the primary key ``id``) as a final tie-breaker
   to ensure reproducible output across query executions.
2. **Inspect Window Frames**: When using ``LAST_VALUE`` or rolling sums, verify
   that the window frame clause explicitly states ``ROWS BETWEEN ...`` to avoid
   unexpected default frame truncation at ``CURRENT ROW``.
3. **Analyze Execution Plans**: Run ``EXPLAIN ANALYZE`` to confirm whether the
   engine utilizes index scans rather than executing costly disk-spilling sorts.
4. **Test Edge Cases**: Validate queries against edge cases including single-row
   partitions, empty partitions, completely tied values, and ``NULL`` values in
   the ordering column.

Related Topics
--------------

- :doc:`index`: Core SQL fundamentals, data types, keys, and normalization.
- :doc:`employee_queries`: Advanced employee and hierarchical reporting queries.
- :doc:`sales_reporting`: Real-world sales analytics and reporting patterns.
- :doc:`transactions_and_concurrency`: Transaction lifecycle, isolation levels, and concurrency control.
