# DB Auto Backup
**Step 1:** Create a folder to keep shell script  
**Step 2:** Create a `.pgpass` file to keep database password secure
```
localhost:5432:DB_NAME:DB_USER:DB_PASS
```
**Step 3:** Modify the access of the file
```bash
chmod 600 .pgpass
```
**Step 4:** Write shell script in `.sh` file
```bash
PGPASSFILE=.pgpass pg_dump -h localhost -U DB_USER -p 5432 -d DB_NAME -f /home/shahed/db_backups/FILE_NAME.psql
```
