## Linux Commands

| Category           | Command                   | Options | Description|
|--------------------|---------------------------|---------|------------|
|                    | [rsync](rsync.md)         |         | used to synchronize files and directories between two locations |
|                    | [history](history.md)     |         | used to display the command history |
|                    | [tail](tail.md)           |         | used to output last part of a file, useful on log files|
|                    | [systemctl](systemctl.md) |         | used to introspect and control the state of the "systemd" system and service manager|
|                    | free                      | -ght    | used to display free and used memory in the system |
|                    | chown                     |         | used to change the ownership of a file or directory |
|                    | chmod                     |         | used to change the permissions of a file or directory |
|                    | wc                        |         | used to count the number of lines, words, and characters in a file |
| Directory Movement | cp                        |         | Copy files or directories |

## Ubuntu/Debian Commands

| Category | Command                   | Options | Description|
|----------|---------------------------|---------|------------|
|          | [apt](apt.md)             |         | used to handle packages in Debian and Ubuntu systems |

### Disk Management
|Command|Description                                                                                  |
|-------|---------------------------------------------------------------------------------------------|
| du    | The `du` command provides information on disk space usage for a specific directory or file. |
| df    | The `df` command displays information about disk space usage on all mounted filesystems.    |
| lsblk | The `lsblk` command lists information about block devices, including their mount points.    |

### Directory Movement
| Command        | Description                                          | Action        |
|----------------|------------------------------------------------------|---------------|
| ls             | List directory contents                              | [View](ls.md) |             
| mv             | moves a directory                                    ||
| cd ..          | moves up one directory                               ||
| cd ~           | moves to home directory                              ||
| ll             | lists the contents of the directory length-wise      ||
| pwd            | present working directory                            ||
| find           | search given directory for namestring and display it ||

### User Management
| Command                             | Description                     |
|-------------------------------------|---------------------------------|
| alias                               | creates an alias                |
| useradd                             | adds a new user                 |
| adduser                             | adds a new user (interactive)   |
| sudo                                | admin privileges                |
| who                                 | shows currently logged on users |
| whoami                              | shows current logged-in user    |
| id                                  | display user ID and group info  |
| groupadd                            | create new group                |
| uname                               | print system info               |
| awk -F':' '{ print $1}' /etc/passwd | userlist                        |
| passwd username                     | updates user authentication     |
| userdel username                    | delete an user                  |
| deluser username                    | delete an user (interactive)    |

**Add New User**
```bash
sudo useradd [newusername]
```
**Change Password**
```bash
sudo passwd [username]
```
**Switch User**
```bash
su - username
```
**Add user to wheel group (Which grants sudo privileges)**
```bash
sudo usermod -aG wheel [username]
```


### File Management
| Command        | Description                          |
|----------------|--------------------------------------|
| chmod          | change permissions of a file         |
| chown          | change the ownership of a file       |
| diff           | compare the ownership of a file      |
| diff           | compare two files against each other |
| du             | displays disk usage of a directory   |
| rm             | removes files/directories            |
| touch          | create a new file or update timestamp |
| cat            | display file content                 |
| echo           | print text to standard output or file |
| cp             | copy files or directories            |
| mv             | move or rename files                 |
| rmdir          | remove empty directories             |

### System Management
| Command        | Description                                                                                 |
|----------------|---------------------------------------------------------------------------------------------|
| apropos        | search set of database files and display result as standard output                          |
| bcwipe         | repeatedly overwrite special patterns onto to-be-destroyed files                            |
| chkconfig      | update and query run level info for system services                                         |
| dstat          | displays real-time system stats                                                             |
| fdisk          | disk partioning utility                                                                     |
| mount          | mounts a filesystem                                                                         |
| grep           | search named input files for lines containing match to given pattern, then print            |
| hostname       | configure networking interface                                                              |
| hostnamectl    | View the pc configuration                                                                   |
| ifdown         | manually take down an interface                                                             |
| iftop          | shows bandwidth usage of interface                                                          |
| ifup           | brings interface back up                                                                    |
| kill           | terminate a running process by ID                                                           |
| pkill          | terminate a running process by name                                                         |
| ps             | list of currently running processes and their process IDs                                   |
| ps aux         | detailed list of all running processes                                                      |
| top            | display running processes in real-time                                                      |
| man            | manual page for particular command/tool                                                     |


-------------------------------------------------------------------------------------------------------------------------------------------
| Command | Description                             |
|---------|-----------------------------------------|
| cd      | Change directory                        |
| mkdir   | Make a new directory                    |
| rm      | Remove files or directories             |
| mv      | Move or rename files or directories     |
| chmod   | Change files or directories permission  |
| chown   | Change file or directory ownership      |
| grep    | Search for a pattern in files           |
| top     | Display system processes                |
| cat                     | Conatenate and display files            |
| tar                     | Create or extract archive files         |
| ps                      | Display running processes               |
| kill                    | Terminate processes                     |
| pwd                     | Print working directory                 |
| sudo                    | Execute a command as superuser          |
| du                      | Estimate file space usage               |
| history                 | View history                            |
| cat /etc/centos-release | Check Centos Version |



## Networking & Connectivity
| Command | Description                              | Usage |
|---------|------------------------------------------|-------|
| ping    | Test network connectivity between hosts  | `ping -c 4 google.com` |
| telnet  | Connect to remote server                 |       |
| ssh     | Secure Shell - connect to remote system  | `ssh user@host` |
| nslookup| Query DNS records                        |       |
| netstat | Display network statistics and connections | `netstat -tulnp` |
| ip      | Show/configure network interfaces        | `ip a` |
| hostname| Display or set system hostname           |       |
| finger  | Display user information                 |       |
| wget    | Download files from the internet         | `wget http://example.com/file.zip` |


## Generate `ssh` key
```bash
ssh-keygen -t rsa -b 4096 -f ~/.ssh/id_rsa_[project_name]
```

## Read `file`
```bash
cat [file_name]
```

## Access server using `ssh` (Secure Shell)
```bash
ssh centos@your-server-ip
```

## Write `authorized_keys` file
```bash
nano .ssh/authorized_keys
```

## Directory to put project
```bash
/opt/
```

## Install nano in centos server
```bash
sudo yum install nano
```

## `scp` (Secure Copy)
### Copy local file to server
```bash
scp [local-file-location] centos@your-ip:[server-location]
```
### Copy server file to local
```
scp user@remote-ip:/path/to/remote/file.psql /path/to/local/directory
```
### Copy server directory to local
```
scp -r user@remote-ip:/path/to/remote/directory /path/to/local/directory
```

## Copy file one folder to another folder
```bash
cp [source-file-location] [destination-file-location]
```

## Move file one folder to another folder
```bash
mv [source-file-location] [destination-file-location]
```

## Create virtual environment
```bash
python3.8 -m venv venv
```

## Install packages
```bash
pip install -r requirements.txt
```

## Check using ports
```bash
sudo netstat -tulpn
```

## Rename a directory
```bash
mv [old-name] [new-name]
```

## Modify the service file
```bash
sudo nano /etc/systemd/system/[project-name].service
```

## Install nginx
```bash
sudo yum install nginx
```

## Test nginx syntax
```bash
sudo nginx -t
```

## Change directory
```bash
cd [/directory/path]
```
## History
### Check login history
```bash
last
```
### Check reboot history
```bash
last reboot
```
### Check command history
```bash
history
```

------------------------------------------------------------------------------------------------------------
- [How to install python3.8 on centos](https://enterinit.com/install-python-3-8-on-centos-7-centos-8/)
- [How to install postgres on centos](https://www.hostinger.com/tutorials/how-to-install-postgresql-on-centos-7/)

### Check a software installed or not
```
rpm -qa | grep gdal
```

## Practical Tasks & Examples

### 1. File and Directory Operations
```bash
# Create a directory named linux_lab and navigate into it
mkdir linux_lab && cd linux_lab

# Create three files
touch file1.txt file2.txt file3.txt

# Write content to a file (overwrites existing content)
echo "Hello, Linux" > file1.txt

# Append text to a file
echo "This is line 2" >> file1.txt

# Display file content
cat file1.txt

# Copy a file
cp file1.txt backup.txt

# Rename or move a file
mv file1.txt newfile.txt

# Remove a file
rm newfile.txt

# Remove an empty directory
rmdir linux_lab
```

### 2. File Permissions & Ownership
```bash
# Check file permissions
ls -l file1.txt

# Change file permissions (755 = owner full access, others read+execute)
chmod 755 file1.txt

# Change file permissions (600 = owner read+write only)
chmod 600 file1.txt

# Change file ownership
sudo chown student:student file1.txt

# Run command with admin privileges
sudo apt update
```

### 3. Process Management
```bash
# View all running processes
ps aux

# Find a specific process (e.g., Firefox)
ps aux | grep firefox

# Monitor system processes in real-time
top

# Kill a process by ID
kill -9 1234

# Kill a process by name
pkill firefox
```

### 4. User Management
```bash
# Check current logged-in user
whoami

# Display user ID and groups
id

# See all logged-in users
who

# Create a new user
sudo adduser new_user

# Change user password
sudo passwd new_user

# Delete a user
sudo deluser new_user
```

### 5. Networking
```bash
# View network interfaces
ip a

# Test internet connectivity
ping -c 4 google.com

# List open ports and running services
netstat -tulnp

# Download a file from internet
wget http://example.com/file.zip
```

### 6. Working Directory
```bash
# Check current directory
pwd

# List files with details
ls -la

# Change to a specific directory
cd /home/student/Documents

# Go to home directory
cd ~

# Go up one directory
cd ..
```

### Make bootable DISK
```
sudo dd bs=4M if=[iso file path] of=[usb path] status=progress oflag=sync
```

## View folder size:
Use the following command to get the size of a folder and its contents:
```bash
du -sh /path/to/folder
```
-`s`: Summarizes the total size.
-`h`: Shows sizes in a human-readable format (e.g., KB, MB, GB).

## View size of each subfolder:
If you want to see the sizes of the subdirectories within the folder, you can omit the -s option:
```bash
du -h /path/to/folder
```
These commands will give you a clear understanding of the folder sizes.

## check local ip
```bash
ip address
```
