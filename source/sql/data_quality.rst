SQL Data Quality and Comparison Patterns
=========================================

These examples find repeated business keys, internal sequence gaps, and
mismatches between corresponding rows. The recursive factorial query is
included as a bounded CTE exercise. The table comparison and numeric cast use
PostgreSQL syntax.

Data Quality and Table Comparison
---------------------------------

Find repeated combinations by grouping on every column that defines a
duplicate business record:

.. code-block:: sql

   SELECT column_a, column_b, COUNT(*) AS occurrence_count
   FROM table_name
   GROUP BY column_a, column_b
   HAVING COUNT(*) > 1;

To report missing ranges between existing numeric IDs, compare each ID with
the next one. This avoids generating one output row per missing integer:

.. code-block:: sql

   WITH ordered_ids AS (
     SELECT id, LEAD(id) OVER (ORDER BY id) AS next_id
     FROM employees
   )
   SELECT id + 1 AS first_missing_id, next_id - 1 AS last_missing_id
   FROM ordered_ids
   WHERE next_id > id + 1
   ORDER BY first_missing_id;

This reports only internal gaps. It does not infer a missing range before the
minimum ID or after the maximum ID because those boundaries must come from the
application's requirements.

Compare corresponding rows from two tables with a full outer join. List every
column to compare and use ``IS DISTINCT FROM`` so ``NULL`` values compare
predictably in PostgreSQL:

.. code-block:: sql

   SELECT
     t1.id AS table1_id,
     t2.id AS table2_id,
     t1.name AS table1_name,
     t2.name AS table2_name,
     t1.status AS table1_status,
     t2.status AS table2_status
   FROM table1 AS t1
   FULL OUTER JOIN table2 AS t2 ON t2.id = t1.id
   WHERE t1.id IS NULL
      OR t2.id IS NULL
      OR t1.name IS DISTINCT FROM t2.name
      OR t1.status IS DISTINCT FROM t2.status;

Use a non-null key for the unmatched-row checks. A full-table comparison must
enumerate all relevant columns; SQL does not provide a portable wildcard that
compares every column by name.

Recursive CTEs can also compute a bounded sequence such as a factorial. This
example calculates ``5!`` and uses a numeric accumulator to reduce integer
overflow risk:

.. code-block:: sql

   WITH RECURSIVE factorial(n, result) AS (
     SELECT 0, 1::numeric
     UNION ALL
     SELECT n + 1, result * (n + 1)
     FROM factorial
     WHERE n < 5
   )
   SELECT result
   FROM factorial
   WHERE n = 5;

This is mainly a recursive-query exercise; application code or a purpose-built
numeric function is usually clearer for general factorial calculations.
