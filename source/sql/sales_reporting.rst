Sales and Reporting Query Patterns
===================================

These examples use PostgreSQL syntax for date handling, window functions,
JSON aggregation, and string aggregation. They assume the named order, sales,
customer, product, and employee-history columns exist in the relevant tables.

.. _sales-reporting-where-having:

Filter Rows Before Grouping
---------------------------

Apply the distinction described in :ref:`WHERE vs. HAVING
<sql-where-vs-having>` to a sales report. For example, find cities with at
least five sales rows whose amount exceeds 500:

.. code-block:: sql

   SELECT
     city,
     COUNT(*) AS qualifying_sales
   FROM sales
   WHERE amount > 500
   GROUP BY city
   HAVING COUNT(*) >= 5
   ORDER BY qualifying_sales DESC, city;

``WHERE`` removes rows with an amount of 500 or less before they contribute to
each city's count. ``HAVING`` then keeps only city groups with at least five
remaining rows. A condition such as ``WHERE COUNT(*) >= 5`` cannot be evaluated
at the row-filtering stage; put aggregate conditions in ``HAVING``. The full
logical clause order is described in :ref:`SQL Query Execution Order
<sql-query-execution-order>`.

Customer, Order, and Product Queries
------------------------------------

The ``NOT EXISTS`` anti-join shown earlier also finds customers with no sales
and products that have never been sold. Match the customer or product key in
the inner query; avoid ``NOT IN`` when the subquery may return ``NULL``.

Find each customer's first and most recent purchase date with conditional
aggregation:

.. code-block:: sql

   SELECT
     customer_id,
     MIN(purchase_date) AS first_purchase,
     MAX(purchase_date) AS last_purchase
   FROM sales
   GROUP BY customer_id;

For the five most recent orders per customer, assign a row number inside each
customer partition. The order ID breaks ties when timestamps match:

.. code-block:: sql

   WITH ranked_orders AS (
     SELECT
       o.*,
       ROW_NUMBER() OVER (
         PARTITION BY customer_id
         ORDER BY order_date DESC, order_id DESC
       ) AS order_number
     FROM orders AS o
   )
   SELECT order_id, customer_id, order_date
   FROM ranked_orders
   WHERE order_number <= 5
   ORDER BY customer_id, order_number;

Filter for ``order_number = 2`` to return the second most recent order per
customer. Customers with fewer than two orders will not appear unless the
ranked result is left-joined back to ``customers``.

Relational division finds customers who purchased every category. This form
compares the distinct categories purchased with the category dimension:

.. code-block:: sql

   SELECT s.customer_id
   FROM sales AS s
   GROUP BY s.customer_id
   HAVING COUNT(DISTINCT s.category_id) = (
     SELECT COUNT(*) FROM categories
   );

This assumes ``categories.id`` is unique and every relevant category appears
in that table. If only active categories count, filter the category table in
the subquery using the business rule for active status.

Find customers with multiple purchases on the same calendar day by grouping
on the date rather than a timestamp:

.. code-block:: sql

   SELECT
     customer_id,
     purchase_date::date AS purchase_day,
     COUNT(*) AS purchase_count
   FROM sales
   GROUP BY customer_id, purchase_date::date
   HAVING COUNT(*) > 1
   ORDER BY customer_id, purchase_day;

Find missing dates between each customer's first and last recorded purchase.
``generate_series`` creates candidate dates, which are then checked against
the actual purchase dates:

.. code-block:: sql

   WITH purchase_days AS (
     SELECT DISTINCT customer_id, purchase_date::date AS purchase_day
     FROM sales
   ),
   customer_bounds AS (
     SELECT customer_id, MIN(purchase_day) AS first_day,
            MAX(purchase_day) AS last_day
     FROM purchase_days
     GROUP BY customer_id
   ),
   calendar_days AS (
     SELECT b.customer_id, d.day::date AS missing_day
     FROM customer_bounds AS b
     CROSS JOIN LATERAL generate_series(
       b.first_day::timestamp,
       b.last_day::timestamp,
       INTERVAL '1 day'
     ) AS d(day)
   )
   SELECT c.customer_id, c.missing_day
   FROM calendar_days AS c
   WHERE NOT EXISTS (
     SELECT 1
     FROM purchase_days AS p
     WHERE p.customer_id = c.customer_id
       AND p.purchase_day = c.missing_day
   )
   ORDER BY c.customer_id, c.missing_day;

The result only covers the interval between the first and last purchase; use
an explicit reporting calendar when dates before or after that interval matter.

Monthly Sales and Consecutive-Day Analysis
------------------------------------------

Aggregate sales by person and month before ranking. Partition by month so the
ranking restarts for each reporting period:

.. code-block:: sql

   WITH monthly_sales AS (
     SELECT
       salesperson_id,
       DATE_TRUNC('month', sale_date)::date AS sale_month,
       SUM(amount) AS total_sales
     FROM sales
     GROUP BY salesperson_id, DATE_TRUNC('month', sale_date)::date
   )
   SELECT
     salesperson_id,
     sale_month,
     total_sales,
     RANK() OVER (
       PARTITION BY sale_month ORDER BY total_sales DESC
     ) AS monthly_rank
   FROM monthly_sales
   ORDER BY sale_month, monthly_rank, salesperson_id;

For a cumulative sales total and cumulative share within each product, first
aggregate to one row per product and day, then apply window sums:

.. code-block:: sql

   WITH daily_product_sales AS (
     SELECT product_id, sale_date::date AS sale_day, SUM(amount) AS daily_sales
     FROM sales
     GROUP BY product_id, sale_date::date
   )
   SELECT
     product_id,
     sale_day,
     daily_sales,
     SUM(daily_sales) OVER product_order AS running_sales,
     100.0 * SUM(daily_sales) OVER product_order
       / NULLIF(SUM(daily_sales) OVER (
           PARTITION BY product_id
         ), 0) AS cumulative_percent
   FROM daily_product_sales
   WINDOW product_order AS (
     PARTITION BY product_id
     ORDER BY sale_day
     ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
   )
   ORDER BY product_id, sale_day;

Use ``LAG`` to compare a product's current sale with its previous sale:

.. code-block:: sql

   SELECT
     product_id,
     sale_date,
     amount,
     amount - LAG(amount) OVER (
       PARTITION BY product_id ORDER BY sale_date, sale_id
     ) AS difference_from_previous_sale
   FROM sales;

To identify consecutive days whose total sales exceed a threshold, aggregate
to one row per day first. Group qualifying days by the difference between the
date and its row number:

.. code-block:: sql

   WITH daily_sales AS (
     SELECT sale_date::date AS sale_day, SUM(amount) AS daily_total
     FROM sales
     GROUP BY sale_date::date
   ),
   qualifying_days AS (
     SELECT sale_day, daily_total
     FROM daily_sales
     WHERE daily_total > 1000
   ),
   grouped_days AS (
     SELECT
       sale_day,
       daily_total,
       sale_day - ROW_NUMBER() OVER (ORDER BY sale_day)::int AS day_group
     FROM qualifying_days
   )
   SELECT
     MIN(sale_day) AS start_day,
     MAX(sale_day) AS end_day,
     COUNT(*) AS consecutive_days
   FROM grouped_days
   GROUP BY day_group
   ORDER BY start_day;

Replace the threshold with a parameter or business value. Grouping daily totals
prevents multiple transactions on one date from being mistaken for consecutive
days.

Grouped Reports, Pivots, and Date Calculations
----------------------------------------------

Count employees by job title or find employees without a department with a
grouped query or ``WHERE department_id IS NULL``. To include departments that
have no employees, start from ``departments`` and left-join employees; count a
non-null employee key so empty departments produce zero:

.. code-block:: sql

   SELECT
     d.department_id,
     d.department_name,
     COUNT(e.id) AS employee_count
   FROM departments AS d
   LEFT JOIN employees AS e ON e.department_id = d.department_id
   GROUP BY d.department_id, d.department_name
   ORDER BY d.department_id;

Conditional aggregation can produce a fixed-column report without a dynamic
pivot. This PostgreSQL form counts employees by gender and department:

.. code-block:: sql

   SELECT
     department_id,
     COUNT(*) FILTER (WHERE gender = 'M') AS male_count,
     COUNT(*) FILTER (WHERE gender = 'F') AS female_count
   FROM employees
   GROUP BY department_id;

For a dynamic set of pivot columns, use the database's dynamic SQL facilities
or pivot the result in the application. For JSON or delimited name lists in
PostgreSQL, order the input inside the aggregate so the result is stable:

.. code-block:: sql

   SELECT
     department_id,
     JSON_AGG(name ORDER BY name) AS employee_names_json,
     STRING_AGG(name, ', ' ORDER BY name) AS employee_names
   FROM employees
   GROUP BY department_id;

For ``DATE`` columns, subtracting one date from another returns the number of
days between them in PostgreSQL:

.. code-block:: sql

   SELECT project_id, end_date - start_date AS duration_days
   FROM projects;

For timestamp columns, subtraction returns an interval; use an engine-specific
date-difference function only when a numeric unit such as whole days is needed.

For average order value by month and product category, calculate each order's
value within each category before averaging. This assumes ``order_items`` has
``order_id``, ``category_id``, ``quantity``, and ``unit_price`` columns:

.. code-block:: sql

   WITH order_category_values AS (
     SELECT
       DATE_TRUNC('month', o.order_date)::date AS order_month,
       oi.category_id,
       o.order_id,
       SUM(oi.quantity * oi.unit_price) AS category_order_value
     FROM orders AS o
     JOIN order_items AS oi ON oi.order_id = o.order_id
     GROUP BY
       DATE_TRUNC('month', o.order_date)::date,
       oi.category_id,
       o.order_id
   )
   SELECT order_month, category_id,
          AVG(category_order_value) AS average_order_value
   FROM order_category_values
   GROUP BY order_month, category_id
   ORDER BY order_month, category_id;

If a source table stores one row per order and one category per order, group
that table directly instead of joining order items.
