# PSQL

## List of database
```psql
\l
```

## Use database
```psql
\c database_name
```

## List of table in database
```psql
\dt
```

## All tables in database
```sql
SELECT table_name FROM information_schema.tables WHERE table_schema='public'
```

```
sudo -u postgres psql
CREATE USER newuser WITH PASSWORD 'password';
CREATE DATABASE newdatabase;
GRANT ALL PRIVILEGES ON DATABASE newdatabase TO newuser;
\q
```







| SL | Description     | Action                  |
|----|-----------------|-------------------------|
| 01 | Remove postgres | [View](remove_postgres/README.md) |
