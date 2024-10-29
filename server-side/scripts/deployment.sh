
#!/bin/bash

# Project Configuration
PROJECT_DIR="/opt/dphe-pedp"

# Log Configurations
LOG_DIRECTORY='/opt/scripts/logs'
LOG_FILE="$LOG_DIRECTORY/pedp4_deploy_$(date +%Y_%m_%d).log"

if [ ! -d "$LOG_DIRECTORY" ]; then
    mkdir -p "$LOG_DIRECTORY"
fi

log(){
  echo "$(date +"%Y-%m-%d %H:%M:%S") - $1" | tee -a "$LOG_FILE"
}


log "--------------------"

log "Taking a database backup before deployment"
/opt/scripts/pedp4_db_backup.sh

log "DEPLOYMENT PROCESS STARTED"
cd $PROJECT_DIR
git pull
log "Pulled latest code from github"

source venv/bin/activate
log "Virtual environment activated"

python manage.py migrate
log "Migrations applied"

python manage.py collectstatic --no-input
log "Static collected"

sudo systemctl restart dphe_pedp
log "Service restarted"

log "DEPLOYED SUCCESSFULLY"
log "--------------------"
