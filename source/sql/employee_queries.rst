Employee and Manager Query Patterns
====================================

These examples assume an ``employees`` table with ``id``, ``name``,
``salary``, ``manager_id``, and ``department_id`` columns. Some reports also
use ``job_title``, ``gender``, or ``hire_date``. The history examples assume
the additional tables named in each query. PostgreSQL-specific syntax is
identified where it matters; the array-based hierarchy and cycle examples
use PostgreSQL arrays.

Employee and Manager Comparisons
--------------------------------

Join the employee table to itself to compare each employee's salary with the
manager's salary. The predicate below returns employees earning the same as or
more than their manager and labels the comparison:

.. code-block:: sql

   SELECT
     e.id AS employee_id,
     e.name AS employee_name,
     e.salary AS employee_salary,
     m.name AS manager_name,
     m.salary AS manager_salary,
     CASE
       WHEN e.salary = m.salary THEN 'same salary'
       ELSE 'earns more'
     END AS salary_comparison
   FROM employees AS e
   JOIN employees AS m ON m.id = e.manager_id
   WHERE e.salary >= m.salary;

To find employee pairs in the same department, use a self-join and compare
primary keys so each pair appears once:

.. code-block:: sql

   SELECT
     e1.department_id,
     e1.id AS employee_1_id,
     e1.name AS employee_1_name,
     e2.id AS employee_2_id,
     e2.name AS employee_2_name
   FROM employees AS e1
   JOIN employees AS e2
     ON e2.department_id = e1.department_id
    AND e2.id > e1.id;

Traverse an organization from its top-level employees to report each person's
depth and root-to-employee name path:

.. code-block:: sql

   WITH RECURSIVE reporting_chain AS (
     SELECT
       id,
       name,
       manager_id,
       1 AS depth,
       ARRAY[name] AS name_path
     FROM employees
     WHERE manager_id IS NULL

     UNION ALL

     SELECT
       e.id,
       e.name,
       e.manager_id,
       rc.depth + 1,
       rc.name_path || e.name
     FROM employees AS e
     JOIN reporting_chain AS rc ON e.manager_id = rc.id
   )
   SELECT id, name, manager_id, depth, name_path
   FROM reporting_chain
   ORDER BY depth, id;

To list all direct and indirect reports of one manager, seed the recursive CTE
with that manager's direct reports, then follow each report's ``id``:

.. code-block:: sql

   WITH RECURSIVE reports AS (
     SELECT id, name, manager_id
     FROM employees
     WHERE manager_id = 42

     UNION ALL

     SELECT e.id, e.name, e.manager_id
     FROM employees AS e
     JOIN reports AS r ON e.manager_id = r.id
   )
   SELECT id, name, manager_id
   FROM reports
   ORDER BY id;

This traversal assumes the manager relationships form an acyclic hierarchy.
To find cycles, track the visited IDs and stop extending a path once an ID
repeats:

.. code-block:: sql

   WITH RECURSIVE manager_paths AS (
     SELECT
       id AS start_id,
       id AS current_id,
       manager_id,
       ARRAY[id] AS visited_ids,
       false AS cycle_found
     FROM employees

     UNION ALL

     SELECT
       p.start_id,
       manager.id,
       manager.manager_id,
       p.visited_ids || manager.id,
       manager.id = ANY(p.visited_ids)
     FROM manager_paths AS p
     JOIN employees AS manager ON manager.id = p.manager_id
     WHERE p.manager_id IS NOT NULL
       AND NOT p.cycle_found
   )
   SELECT DISTINCT start_id AS employee_id
   FROM manager_paths
   WHERE cycle_found;

Employees with no direct reports are leaves in the current reporting
hierarchy. Use an anti-join so each employee appears at most once:

.. code-block:: sql

   SELECT e.id, e.name
   FROM employees AS e
   WHERE NOT EXISTS (
     SELECT 1
     FROM employees AS report
     WHERE report.manager_id = e.id
   );

Salary Distributions and Rankings
---------------------------------

Calculate a running payroll total within each department. ``id`` gives this
example a stable row order; replace it with the intended business ordering
column when the running total should follow a different sequence:

.. code-block:: sql

   SELECT
     id,
     name,
     department_id,
     salary,
     SUM(salary) OVER (
       PARTITION BY department_id
       ORDER BY id
       ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
     ) AS running_department_payroll
   FROM employees
   ORDER BY department_id, id;

Use ``RANK`` when equal salaries should share a rank and the next rank should
have a gap. A stable outer sort makes the output repeatable without breaking
salary ties:

.. code-block:: sql

   SELECT
     id,
     name,
     department_id,
     salary,
     RANK() OVER (
       PARTITION BY department_id
       ORDER BY salary DESC
     ) AS salary_rank
   FROM employees
   ORDER BY department_id, salary_rank, id;

``CUME_DIST`` and ``PERCENT_RANK`` describe a row's position within its
department. The functions assign equal values the same result when their
window ordering contains only salary:

.. code-block:: sql

   SELECT
     id,
     name,
     department_id,
     salary,
     CUME_DIST() OVER (
       PARTITION BY department_id ORDER BY salary DESC
     ) AS salary_cume_dist,
     PERCENT_RANK() OVER (
       PARTITION BY department_id ORDER BY salary DESC
     ) AS salary_percent_rank
   FROM employees;

Use ``CUME_DIST`` to select the leading tenth of each department's salary
distribution while keeping salary ties together:

.. code-block:: sql

   WITH ranked_employees AS (
     SELECT
       e.*,
       CUME_DIST() OVER (
         PARTITION BY department_id ORDER BY salary DESC
       ) AS salary_cume_dist
     FROM employees AS e
   )
   SELECT id, name, department_id, salary
   FROM ranked_employees
   WHERE salary_cume_dist <= 0.10
   ORDER BY department_id, salary DESC, id;

This returns rows whose cumulative distribution is at most 10%; ties can make
the returned share differ from exactly one employee in ten. ``NTILE(10)`` is
another option when ten approximately equal row buckets are required, but it
can split tied salaries across buckets. A department with fewer than ten rows
may have no row at or below a 10% cumulative distribution; use ``NTILE`` if
the requirement is to assign a top bucket even in small departments.

Compute the exact median by selecting the middle one or two sorted values.
This window-function form preserves the numeric salary type and returns
``NULL`` when there are no non-null salaries:

.. code-block:: sql

   WITH ordered_salaries AS (
     SELECT
       salary,
       ROW_NUMBER() OVER (ORDER BY salary) AS salary_position,
       COUNT(*) OVER () AS salary_count
     FROM employees
     WHERE salary IS NOT NULL
   )
   SELECT AVG(salary) AS median_salary
   FROM ordered_salaries
   WHERE salary_position IN (
     (salary_count + 1) / 2,
     (salary_count + 2) / 2
   );

For the highest or lowest department average, compare each department's
average with the overall maximum or minimum so departments tied at that value
are retained:

.. code-block:: sql

   WITH department_averages AS (
     SELECT department_id, AVG(salary) AS average_salary
     FROM employees
     GROUP BY department_id
   )
   SELECT department_id, average_salary
   FROM department_averages
   WHERE average_salary = (SELECT MAX(average_salary)
                           FROM department_averages);

Replace ``MAX`` with ``MIN`` to return the department or departments with the
lowest average salary.

Compare employees with both company-wide and department-level thresholds:

.. code-block:: sql

   SELECT e.id, e.name, e.department_id, e.salary
   FROM employees AS e
   WHERE e.salary > (SELECT AVG(salary) FROM employees)
     AND e.salary < (
       SELECT MAX(peer.salary)
       FROM employees AS peer
       WHERE peer.department_id = e.department_id
     );

To return employees above their department average but below the company
average, compare against the department average in a correlated subquery and
the company average in an uncorrelated subquery:

.. code-block:: sql

   SELECT e.id, e.name, e.department_id, e.salary
   FROM employees AS e
   WHERE e.salary > (
     SELECT AVG(peer.salary)
     FROM employees AS peer
     WHERE peer.department_id = e.department_id
   )
     AND e.salary < (SELECT AVG(salary) FROM employees);

The department-average comparison excludes employees whose
``department_id`` is ``NULL`` because ``NULL = NULL`` is not true. If
unassigned employees should form a group, use the engine's null-safe equality
operator or handle that group explicitly.

Employee Directory and History Reports
--------------------------------------

Find employees whose names start and end with the same letter. Lowercasing
both characters makes the comparison case-insensitive in PostgreSQL:

.. code-block:: sql

   SELECT id, name
   FROM employees
   WHERE LOWER(LEFT(name, 1)) = LOWER(RIGHT(name, 1));

To find employees hired in the last six months, compare the hire date with a
date relative to today. The upper bound excludes future-dated hires:

.. code-block:: sql

   SELECT id, name, hire_date
   FROM employees
   WHERE hire_date >= CURRENT_DATE - INTERVAL '6 months'
     AND hire_date <= CURRENT_DATE
   ORDER BY hire_date DESC, id;

Count employees by job title:

.. code-block:: sql

   SELECT job_title, COUNT(*) AS employee_count
   FROM employees
   GROUP BY job_title
   ORDER BY employee_count DESC, job_title;

Find employees who have no department assigned with an explicit ``NULL``
predicate:

.. code-block:: sql

   SELECT id, name
   FROM employees
   WHERE department_id IS NULL;

Count hires per year and calculate the cumulative number of hires:

.. code-block:: sql

   WITH yearly_hires AS (
     SELECT EXTRACT(YEAR FROM hire_date)::int AS hire_year,
            COUNT(*) AS hire_count
     FROM employees
     GROUP BY EXTRACT(YEAR FROM hire_date)::int
   )
   SELECT
     hire_year,
     hire_count,
     SUM(hire_count) OVER (
       ORDER BY hire_year
       ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
     ) AS cumulative_hires
   FROM yearly_hires
   ORDER BY hire_year;

Calculate average tenure in years as of today. The divisor uses the average
Gregorian year length; choose a calendar-year definition if that is the
required business metric:

.. code-block:: sql

   SELECT
     department_id,
     AVG((CURRENT_DATE - hire_date)::numeric / 365.2425) AS average_tenure_years
   FROM employees
   GROUP BY department_id;

Find employees with no recorded salary raise during the past year with
``NOT EXISTS``. This includes employees who have no salary-history row at all:

.. code-block:: sql

   SELECT e.id, e.name
   FROM employees AS e
   WHERE NOT EXISTS (
     SELECT 1
     FROM salary_history AS sh
     WHERE sh.employee_id = e.id
       AND sh.raise_date >= CURRENT_DATE - INTERVAL '1 year'
       AND sh.raise_date <= CURRENT_DATE
   );

Change the interval to ``'2 years'`` to find employees with no salary change in
that period. To find employees who worked in multiple departments, count
distinct department IDs in the department history table:

.. code-block:: sql

   SELECT employee_id
   FROM employee_department_history
   GROUP BY employee_id
   HAVING COUNT(DISTINCT department_id) > 1;
