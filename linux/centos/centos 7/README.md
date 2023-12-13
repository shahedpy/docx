# Remove postgres from centos 7
To completely uninstall PostgreSQL from CentOS 7, you need to remove the PostgreSQL packages and associated data directories. Here are the steps to do this:  

## Step 1: Stop PostgreSQL Service
First, make sure that the PostgreSQL service is stopped:
```bash
sudo systemctl stop postgresql
```

## Step 2: Remove PostgreSQL Packages
Remove the PostgreSQL packages using the following command:
```bash
sudo yum remove postgresql-server postgresql-contrib
```
This will remove the PostgreSQL server and contrib packages.
## Step 3: Remove Data Directories
You may also want to remove the data directories to ensure a clean uninstall. The default data directory is usually located at `/var/lib/pgsql/`. Use the following command to remove it:
```bash
sudo rm -rf /var/lib/pgsql/
```
