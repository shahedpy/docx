#!/bin/bash

# DB Configurations
DB_HOST="localhost"
DB_USER="postgres"
DB_PASS="Milton123#"
DB_PORT="5432"
DB_NAME="dphe_pmis_db"
BACKUP_DIRECTORY="/opt/backup_scripts/backups"
BACKUP_FILE_NAME="dphe_pmis_db_$(date +%Y_%m_%d_%H_%M)"

# Log Configurations
LOG_DIRECTORY='/opt/backup_scripts/logs'
LOG_FILE="$LOG_DIRECTORY/db_backup_$(date +%Y_%m_%d).log"

# S3 Configurations
BUCKET='dphe'
FILE="pmis/databases/$BACKUP_FILE_NAME.psql"

# Create the BACKUP and LOG directory if do not exist
mkdir -p "$BACKUP_DIRECTORY" "$LOG_DIRECTORY"

# Function to log a message with a timestamp
log(){
  echo "$(date +"%Y-%m-%d %H:%M:%S") - $1" >> "$LOG_FILE"
}

log "------------------------------"
log "Database backup process started"

# Database dumping
PGPASSWORD="$DB_PASS" pg_dump -h "$DB_HOST" -U "$DB_USER" -p "$DB_PORT" -d "$DB_NAME" > "$BACKUP_DIRECTORY/$BACKUP_FILE_NAME.psql" 2>> "$LOG_FILE"
if [ $? -eq 0 ]; then
  log "Database dumped to local"
else
  log "Error occurred during dump the database"
fi

# Upload the backup file to S3
log "Uploading backup file to S3"
/usr/local/bin/aws s3 cp "$BACKUP_DIRECTORY/$BACKUP_FILE_NAME.psql" "s3://$BUCKET/$FILE" 2>> "$LOG_FILE"
if [ $? -eq 0 ]; then
  log "Backup file uploaded to AWS S3"
else
  log "Error occurred while uploading backup file to AWS S3"
fi

# Remove the local backup file
log "Removing local backup file"
rm $BACKUP_DIRECTORY/$BACKUP_FILE_NAME.psql


log "Database backup process completed"
log "------------------------------"

# Periodically cleaning up outdated backups

