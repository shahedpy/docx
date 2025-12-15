# Troubleshooting Guide

psql:Downloads/dphe_pedp_db_2025_11_10_11_42.psql:2957213: error: invalid command \unrestrict
```
sed -i '' '/\\unrestrict/d' Downloads/dphe_pedp_db_2025_11_10_11_42.psql
```
---
if not installing requirements
```
pip install 'setuptools<60'
```
---
## Problem
```bash
sudo dnf update
```
- PostgreSQL common RPMs for RHEL / CentOS 9 - x86_64                                                                                                                                416  B/s | 659  B     00:01    
- PostgreSQL common RPMs for RHEL / CentOS 9 - x86_64                                                                                                                                1.6 MB/s | 1.7 kB     00:00    
- PostgreSQL common RPMs for RHEL / CentOS 9 - x86_64                                                                                                                                393  B/s | 659  B     00:01    
- Error: Failed to download metadata for repo 'pgdg-common': repomd.xml GPG signature verification error: Bad GPG signature
## Solution
make a copy of previous repo file
```bash
cd /etc/yum.repos.d/
```
```bash
sudo mv pgdg-redhat-all.repo pgdg-redhat-all.repo.old
```
```bash
sudo rpm -Uvh https://download.postgresql.org/pub/repos/yum/reporpms/EL-9-x86_64/pgdg-redhat-repo-latest.noarch.rpm
```
```bash
sudo dnf upgrade -y && sudo dnf update -y
```
