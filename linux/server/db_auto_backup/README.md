[< Back](../README.md) | Cronjob
--------------------------------------------------------------------
## DB Auto Backup
### Check Current Date Time
```bash
date
```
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
# CONFIGURATION
DB_HOST="localhost"
DB_PORT="5432"
DB_USER="postgres"
DB_NAME="db_name"



current_datetime=$(date +"%Y%m%d_%H%M%S")
backup_file="/home/shahed/db_backups/ntrca_db_${current_datetime}.psql"
PGPASSFILE=.pgpass pg_dump -h "$DB_HOST" -U "$DB_USER" -p "$DB_PORT" -d "$DB_NAME" -f "$backup_file"
```
**Step 5:** Give execution permission to the file
```bash
chmod +x backup.sh
```
**Step 6:** Modify the crontab (Cron Table)
```bash
crontab -e
```
### Check running Cron Job
```bash
crontab -l
```
### Check Log
```bash
grep CRON /var/log/syslog
```
### To run command on every hour
```bash
@hourly command
```
### To run command on every reboot
```bash
@reboot command
```
### Check Cron service status
```bash
service cron status
```
