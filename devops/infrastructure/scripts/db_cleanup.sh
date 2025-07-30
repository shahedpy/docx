#!/bin/bash

# Set the necessary variables
S3_BUCKET="pm-fellowship"
S3_PREFIX="databases/"
LOG_FOLDER="logs"
LOG_FILE="$LOG_FOLDER/backup_$(date +%d_%m_%Y)_delete.log"
DAYS_THRESHOLD=4

# Create the log folder if it doesn't exist
mkdir -p "$LOG_FOLDER"

# Function to log messages
log() {
  echo "$(date +"%Y-%m-%d %H:%M:%S") - $1" >> "$LOG_FILE"
}

# Get the current date
current_date=$(date +%s)

# List files in S3 bucket with the specified prefix
files=$(/usr/local/bin/aws s3 ls "s3://$S3_BUCKET/$S3_PREFIX" --recursive)

# Loop through each file and delete if older than threshold
while read -r file; do
  # Extract the file date
  file_date=$(date -d "$(echo $file | awk '{print $1, $2}')" +%s)

  # Calculate the number of days difference
  days_diff=$(( (current_date - file_date) / 86400 ))

  # Check if the file is older than the threshold
  if [[ $days_diff -gt $DAYS_THRESHOLD ]]; then
    # Delete the file
    /usr/local/bin/aws s3 rm "s3://$S3_BUCKET/$(echo $file | awk '{print $4}')"

    # Log the deletion
    log "Deleted file: $file"
  fi
done <<< "$files"

# Log the script completion
log "Script execution completed."
