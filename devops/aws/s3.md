# Amazon S3 (Simple Storage Service)

Object storage for Store and retrive files

## Table of Contents
- [Overview](#overview)
- [Key Concepts](#key-concepts)
- [AWS CLI Setup for S3](#aws-cli-setup-for-s3)
- [Basic S3 Operations](#basic-s3-operations)
- [Advanced Features](#advanced-features)
- [Security Best Practices](#security-best-practices)
- [Automation Examples](#automation-examples)

## Overview

Amazon S3 provides:
- Unlimited storage with 99.999999999% (11 9's) durability
- Fine-grained access controls
- Versioning capabilities
- Transfer acceleration
- Storage classes for different use cases
- Event notifications

## Key Concepts

- **Buckets**: Containers for objects stored in S3
- **Objects**: Files and metadata stored in S3 (up to 5TB per object)
- **Keys**: Unique identifiers for objects within a bucket
- **Storage Classes**: Standard, Intelligent-Tiering, Standard-IA, One Zone-IA, Glacier, Glacier Deep Archive
- **Lifecycle Policies**: Automated transitions between storage classes
- **Versioning**: Maintaining multiple versions of objects
- **Encryption**: Server-side and client-side options

## AWS CLI Setup for S3

### Installing AWS CLI

```bash
# macOS
brew install awscli

# Debian/Ubuntu
sudo apt-get update
sudo apt-get install awscli -y

# RHEL/CentOS/Fedora
sudo dnf update -y
sudo dnf install awscli -y

# Verify installation
aws --version
```

### Configuring AWS CLI

```bash
# Interactive configuration
aws configure
```

When prompted, enter:
- AWS Access Key ID
- AWS Secret Access Key
- Default region (e.g., us-east-1, ap-southeast-1)
- Default output format (json, text, or table)

### Manual Configuration

**Credentials file**:
```bash
# Edit credentials file
nano ~/.aws/credentials

# Add your credentials
[default]
aws_access_key_id = YOUR_ACCESS_KEY
aws_secret_access_key = YOUR_SECRET_KEY

# You can also create profiles
[project1]
aws_access_key_id = ANOTHER_ACCESS_KEY
aws_secret_access_key = ANOTHER_SECRET_KEY
```

**Config file**:
```bash
# Edit config file
nano ~/.aws/config

# Add your configuration
[default]
region = us-east-1
output = json

[profile project1]
region = eu-west-1
output = text
```

**Common AWS Regions**:
- us-east-1 (N. Virginia)
- us-east-2 (Ohio)
- us-west-1 (N. California)
- us-west-2 (Oregon)
- eu-west-1 (Ireland)
- eu-central-1 (Frankfurt)
- ap-southeast-1 (Singapore)
- ap-southeast-2 (Sydney)

## Basic S3 Operations

### Creating a Bucket

```bash
aws s3 mb s3://my-unique-bucket-name
```

### Listing Buckets

```bash
aws s3 ls
```

### Uploading Objects

```bash
# Upload a single file
aws s3 cp file.txt s3://my-bucket/

# Upload with a different key (path/name)
aws s3 cp file.txt s3://my-bucket/folder/renamed-file.txt

# Upload directory contents recursively
aws s3 cp my-directory/ s3://my-bucket/my-directory/ --recursive
```

### Downloading Objects

```bash
# Download a single file
aws s3 cp s3://my-bucket/file.txt ./

# Download directory contents recursively
aws s3 cp s3://my-bucket/my-directory/ ./my-local-directory/ --recursive
```

### Syncing Directories

```bash
# Sync local to S3 (upload changes)
aws s3 sync my-directory/ s3://my-bucket/my-directory/

# Sync S3 to local (download changes)
aws s3 sync s3://my-bucket/my-directory/ my-directory/

# Sync with deletion (remove files that don't exist in source)
aws s3 sync my-directory/ s3://my-bucket/my-directory/ --delete
```

### Listing Objects

```bash
# List all objects in a bucket
aws s3 ls s3://my-bucket/

# List objects in a "directory"
aws s3 ls s3://my-bucket/my-directory/

# List recursively
aws s3 ls s3://my-bucket/ --recursive
```

### Deleting Objects

```bash
# Delete a single object
aws s3 rm s3://my-bucket/file.txt

# Delete multiple objects with a prefix
aws s3 rm s3://my-bucket/my-directory/ --recursive
```

### Deleting a Bucket

```bash
# Empty and then delete a bucket
aws s3 rb s3://my-bucket --force

# Just delete an empty bucket
aws s3 rb s3://my-bucket
```

## Advanced Features

### Enabling Versioning

```bash
aws s3api put-bucket-versioning --bucket my-bucket --versioning-configuration Status=Enabled
```

### Setting Up Lifecycle Policies

```bash
# Create a lifecycle policy JSON file
cat > lifecycle.json << EOL
{
  "Rules": [
    {
      "ID": "Move to IA after 30 days, Glacier after 90 days",
      "Status": "Enabled",
      "Prefix": "",
      "Transitions": [
        {
          "Days": 30,
          "StorageClass": "STANDARD_IA"
        },
        {
          "Days": 90,
          "StorageClass": "GLACIER"
        }
      ]
    }
  ]
}
EOL

# Apply the policy
aws s3api put-bucket-lifecycle-configuration --bucket my-bucket --lifecycle-configuration file://lifecycle.json
```

### Website Hosting

```bash
# Enable static website hosting
aws s3 website s3://my-bucket/ --index-document index.html --error-document error.html
```

## Security Best Practices

- Use bucket policies and IAM policies for access control
- Enable bucket access logging
- Encrypt data at rest using SSE-S3, SSE-KMS, or SSE-C
- Enable MFA delete for versioning
- Use VPC endpoints for private access
- Regularly audit bucket permissions

## Automation Examples

### S3 Backup Script

Create a script named `s3-backup.sh`:

```bash
#!/bin/bash

# Set variables
SOURCE_DIR="/path/to/source"
S3_BUCKET="s3://my-bucket/backups"
DATE=$(date +%Y-%m-%d)

# Create archive
tar -czf /tmp/backup-$DATE.tar.gz $SOURCE_DIR

# Upload to S3
aws s3 cp /tmp/backup-$DATE.tar.gz $S3_BUCKET/

# Remove local archive
rm /tmp/backup-$DATE.tar.gz

echo "Backup completed: $DATE"
```

Make it executable and set up a cron job:

```bash
# Make executable
chmod +x s3-backup.sh

# Set up daily cron job at 2 AM
(crontab -l 2>/dev/null; echo "0 2 * * * /path/to/s3-backup.sh") | crontab -
```

### Automated Cleanup Script

Create a script named `s3-cleanup.sh`:

```bash
#!/bin/bash

# Set variables
S3_BUCKET="s3://my-bucket/logs"
RETENTION_DAYS=30
CUTOFF_DATE=$(date -d "-$RETENTION_DAYS days" +%Y-%m-%d)

# List files older than retention period
OLD_FILES=$(aws s3 ls $S3_BUCKET --recursive | awk -v date="$CUTOFF_DATE" '$1 < date {print $4}')

# Delete old files
for FILE in $OLD_FILES; do
    aws s3 rm "$S3_BUCKET/$FILE"
    echo "Deleted: $FILE"
done

echo "Cleanup completed"
```

Make it executable and set up a weekly cron job:

```bash
# Make executable
chmod +x s3-cleanup.sh

# Set up weekly cron job at 3 AM on Sundays
(crontab -l 2>/dev/null; echo "0 3 * * 0 /path/to/s3-cleanup.sh") | crontab -
```
0 2 * * * /path/to/backup.sh

Replace `/path/to/backup.sh` with the actual path to your backup script.

**7. Save and Exit:** After adding the cron job, save and exit the crontab file. The cron daemon will automatically pick up the changes and execute your backup script at the specified times. 
 
 With these steps, your CentOS 9 system will automatically back up your specified files or directories to an AWS S3 bucket according to the schedule defined in the cron job.

## Move all the files from one directory to another directory
```bash
aws s3 mv s3://[source/directory/] s3://[new/directory/] --recursive
```
## Verify Configuration:
Once configured, you can verify your configuration by running:
```bash
aws sts get-caller-identity
```
This command should return information about the AWS account you're authenticated with.

## Read the configurations
```bash
cat ~/.aws/credentials
```
```bash
cat ~/.aws/config
```
Available Commands
- ls
- website                                 
- cp
- mv                                      
- rm
- sync                                    
- mb
- rb                                      
- presign

## Recursively Download
```bash
aws s3 cp s3://roadsandhighways/one_rhd/databases/ ~/Desktop/bak/ --recursive --exclude "*" --include "one_rhd_db_2025_03_*.psql"
```
## Recursively Delete
```bash
aws s3 rm s3://dphe/smart_billing/databases/ --recursive --exclude "*" --include "2024_*"

aws s3 rm s3://roadsandhighways/one_rhd/databases/ --recursive --exclude "*" --include "one_rhd_db_2025_03_*.psql"
```

## Get bucket lifecycle configuration
```bash
aws s3api get-bucket-lifecycle-configuration --bucket dphe
```
