#!/bin/bash

# Current Datetime
current_datetime=$(date +"%Y_%m_%d_%H_%M")

# Database Configuration
DB_HOST="localhost"
DB_PORT="5432"
DB_USER="postgres"
DB_PASSWORD="Milton123#"
DB_NAME="dphe_pedp_db"

# S3 Configuration
S3_BUCKET="dphe"
S3_KEY="pedp4/databases/pedp4_db_${current_datetime}.psql"

# Directory Configuration
BACKUP_FOLDER="/opt/auto_database_backups/backups"
LOG_FOLDER="/opt/scripts/logs"
LOG_FILE="$LOG_FOLDER/pedp4_db_backup_$(date +%Y_%m_%d).log"

# Create the backup folder and log folder if they don't exist
mkdir -p "$BACKUP_FOLDER" "$LOG_FOLDER"

# Function to log messages
log() {
  echo "$(date +"%Y-%m-%d %H:%M:%S") - $1" >> "$LOG_FILE"
}

# Create the database dump
log "Starting database backup..."
PGPASSWORD="$DB_PASSWORD" pg_dump -U "$DB_USER" -h "$DB_HOST" -p "$DB_PORT" -d "$DB_NAME" > "$BACKUP_FOLDER/pedp4_db_${current_datetime}.psql" 2>> "$LOG_FILE"

if [ $? -eq 0 ]; then
  log "Database backup completed successfully."
else
  log "Error occurred during database backup."
fi

# Upload the backup file to S3
log "Uploading backup file to S3..."
/usr/local/bin/aws s3 cp "$BACKUP_FOLDER/pedp4_db_${current_datetime}.psql" "s3://$S3_BUCKET/$S3_KEY" 2>> "$LOG_FILE"

if [ $? -eq 0 ]; then
  log "Backup file uploaded to S3 successfully."
else
  log "Error occurred while uploading backup file to S3."
fi

# Remove the local backup file
log "Removing local backup file..."
rm $BACKUP_FOLDER/pedp4_db_${current_datetime}.psql

log "Backup process completed."
