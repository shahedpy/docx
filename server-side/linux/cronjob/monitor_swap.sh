LOG_FILE="/var/log/monitor_swap.log"
THRESHOLD=90

current_swap=$(free -m | awk '/Swap/ {print $3}')
total_swap=$(free -m | awk '/Swap/ {print $2}')
swap_percentage=$((current_swap * 100 / total_swap))

if [ $swap_percentage -gt $THRESHOLD ]; then
    echo "$(date): Swap usage is above $THRESHOLD%. Restarting WSGI service." >> $LOG_FILE
    sudo systemctl restart DPHE_CMS.service
    sleep 5
    sudo systemctl status DPHE_CMS.service >> $LOG_FILE
fi
