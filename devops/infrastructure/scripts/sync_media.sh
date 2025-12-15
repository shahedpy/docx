#!/bin/bash
LOCAL_DIR="/opt/DPHE-PMIS/media/"
S3_BUCKET="dphe/pmis/media/"
LOG_DIR="/opt/scripts/logs"
LOG_FILE="$LOG_DIR/dphe_pmis_media_backup_$(date +%Y_%m_%d).log"

mkdir -p "$LOG_DIR"

log() {
    local message="$1"
    local timestamp="$(date +%Y-%m-%d_%H:%M:%S)"

    echo "$timestamp - $message" >> "$LOG_FILE"
    echo "$timestamp - $message"
}

log "dphe pmis media backup started"
/usr/local/bin/aws s3 sync "$LOCAL_DIR" "s3://$S3_BUCKET" 2>&1 | while IFS= read -r line; do
    log "$line"
done
log "dphe pmis media backup completed"
log "-------------------------"
