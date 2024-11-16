# Cron Job
---
**Table of Contents:**

1. [Introduction to Cron Jobs](#1-introduction-to-cron-jobs)
2. [Setting Up a Cron Job](#2-setting-up-a-cron-job)
3. [Syntax and Format](#3-syntax-and-format)
4. [Common Commands and Examples](#4-common-commands-and-examples)
5. [Troubleshooting](#5-troubleshooting)
6. [Best Practices](#6-best-practices)

---

## 1. Introduction to Cron Jobs:
Cron is a time-based job scheduler in Unix-like operating systems. Cron jobs are used to schedule tasks to run periodically at fixed intervals, dates, or times. These tasks can include anything from system maintenance to running scripts or commands.

## 2. Setting Up a Cron Job:
### Check current datetime
```bash
date
```

### To change timezone you can follow the commands:
Use the following command to list available timezones and locate the one for Dhaka:
```shell
timedatectl list-timezones | grep Dhaka
```
Once you've found the correct timezone (usually `Asia/Dhaka`), set it using the `timedatectl` command. Replace `Asia/Dhaka` with your desired timezone if different.
```shell
sudo timedatectl set-timezone Asia/Dhaka
```
Verify that the timezone has been set correctly by running:
```shell
timedatectl
```

## To check running cronjob run the following command:
```shell
crontab -l
```

Cron jobs are managed through the crontab command. To edit the cron table for the current user, you can use:
```bash
crontab -e
```
To open in nano use:
```bash
EDITOR=nano crontab -e
```
This will open the default text editor with the user's crontab file. Each line in the crontab file represents a cron job.

## 3. Syntax and Format:
A cron job follows a specific syntax:
```bash
# +------------- Minute (0 - 59)
# | +----------- Hour (0 - 23)
# | | +--------- Day of the month (1 - 31)
# | | | +------- Month (1 - 12)
# | | | | +----- Day of the week (0 - 7) (Sunday is 0 or 7)
# | | | | |
# - - - - -
# * * * * * command_to_run
# 0 8 * * * /opt/backup_scripts/db_backup_script.sh
```
Each asterisk (*) represents a wildcard, meaning every possible value for that field.

#### 4. Common Commands and Examples:
- To run a script every day at 2:30 AM:
```bash
30 2 * * * /path/to/script.sh
```

- To run a command every Monday at 9:00 PM:
```bash
0 21 * * 1 /path/to/command
```

- To run a command every 15 minutes:
```bash
*/15 * * * * /path/to/command
```

## 5. Troubleshooting:
- Check the cron log files for any errors or messages:
```bash
grep CRON /var/log/syslog
```
- Ensure that the user running the cron job has the necessary permissions to execute the command or script.

- Check the status of cron service
```bash
sudo systemctl status crond
```
- Start cron service if not running
```bash
sudo systemctl start crond
```


## 6. Best Practices:
- Provide absolute paths for commands and scripts.
- Use redirection (e.g., 2>&1) to capture output and errors.
- Test cron jobs thoroughly before relying on them for critical tasks.
- Regularly review and update cron jobs as necessary.
