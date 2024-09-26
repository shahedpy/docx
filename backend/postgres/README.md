# Postgres

## Enter
```
sudo -u postgres psql
```
## Exit
```
\q
```
## Login
```
sudo -i -u postgres
```
## Change postgres password
```
ALTER USER postgres PASSWORD 'somepassword';
```
## Logout
```
exit
```
## Create Database
```
CREATE DATABASE <db_name>;
```
## Database List
```
\l
```
## Create Role
```
CREATE ROLE <role_name> WITH ENCRYPTED PASSWORD '<password>';
```
## Grant
```
GRANT ALL PRIVILEGES ON DATABASE "<database_name>" to <username>;
```
## Change Password
```
\password
```
## Login Permission
```
ALTER ROLE "<role_name>" WITH LOGIN;
```
## Different Permisson on db to user
```
psql <db_name> -c "GRANT ALL ON ALL TABLES IN SCHEMA public to <user>;"
```
```
psql <db_name> -c "GRANT ALL ON ALL SEQUENCES IN SCHEMA public to <user>;"
```
```
psql <db_name> -c "GRANT ALL ON ALL FUNCTIONS IN SCHEMA public to <user>;"
```

## Access server's postgres database
```bash
sudo -u postgres psql
```
```bash
psql -U postgres -h localhost
```

## Change postgres password
```bash
ALTER USER postgres WITH PASSWORD 'new_password';
```

## Create database
```bash
CREATE DATABASE [database-name];
```

## Delete database
```bash
DROP DATABASE [database-name];
```

## Quit database
```bash
\q
```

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
