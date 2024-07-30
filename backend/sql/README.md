# SQL

## Keys
### Primary Key
### Foreign Key


## Create table with three columns
```sql
CREATE TABLE t (
  id INT PRIMARY KEY,
  name VARCHAR NOT NULL,
  price INT DEFAULT 0
);
```
## Search Commnad
```sql
SELECT *
FROM `employee`
WHERE CONCAT(`id`,`emp_name`,`salary`)
LIKE '%Z%';
```
