[< Back](../README.md) | Linux Server Commands
----------------------------------------------------------------------------------------------------------------------------------------
## Server Access and Management Guide
This document serves as a reference guide for server access and basic server management tasks.

## Accessing the Server using a .pem (Private Key) File
To log in to an AWS server using a PEM (Private Key) file and the Ubuntu terminal, you can use the ssh (Secure Shell) command. Here are the steps to follow:
> Make sure the PEM file has the appropriate permissions. In most cases, you should restrict access to the PEM file to ensure security. Run the following command to change the permissions:
```bash
chmod 400 your-key.pem
```
> Now, use the `ssh` command to connect to your AWS server. The basic syntax for the `ssh` command is:
```bash
ssh -i path-to-your-key.pem centos@your-server-ip
```

## View all files and folders with permissions
```bash
ls -al
```

## Generate `ssh` key
```bash
ssh-keygen -t rsa -b 4096
```

## Read `file`
```bash
cat [file_name]
```

## Access server using `ssh` (Secure Shell) from ubuntu terminal
```bash
ssh centos@your-server-ip
```

## Put local `ssh` key to server [path]
```bash
.ssh/authorized_keys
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

## Access server's postgres database
```bash
psql -U postgres -h localhost
```

## Change postgres password
```bash
ALTER USER postgres WITH PASSWORD 'new_password';
```

## View all databasee
```bash
\l
```

## Create database
```bash
CREATE DATABASE [database-name];
```

## Delete database
```bash
DROP DATABASE [database-name];
```

## Quit database
```bash
\q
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

## Install uwsgi
```bash
pip install uwsgi
```

## Read uwsgi file
```bash
nano [project-name]/examples/uwsgi.example
```

## Rename a directory
```bash
mv [old-name] [new-name]
```

## Copy uwsgi.example
```bash
cp examples/uwsgi.example uwsgi/uwsgi.ini
```

## Create uwsgi connection
```bash
uwsgi --ini uwsgi/uwsgi.ini
```

## Copy service.example file to system's service
```bash
sudo cp -r service.example /etc/systemd/system/[project-name].service
```

## Modify the service file
```bash
sudo nano /etc/systemd/system/[project-name].service
```

## Enable the service file
```bash
sudo systemctl enable [project-name].service
```

## Reload the system service
```bash
sudo systemctl daemon-reload
```

## Restart the service
```bash
sudo systemctl restart [project-name].service
```

## Check status of service
```bash
sudo systemctl status [project-name].service
```

## Install nginx
```bash
sudo yum install nginx
```

## Check status of nginx
```bash
sudo systemctl status nginx
```

## Restart nginx
```bash
sudo systemctl restart nginx
```

## Test nginx syntax
```bash
sudo nginx -t
```

## Change directory
```bash
cd [/directory/path]
```

## Check login history
```bash
last
```

## Check command history
```bash
history
```

## Sync command
To copy a Linux server's entire directory to a local machine, we can use the `rsync` command. `rsync` is a powerful tool for efficiently transferring and synchronizing files between two locations.
```bash
rsync -avz username@remote_server_ip:/path/to/source/directory /path/to/destination/local/directory
```
Explanation of the options used:
- `-a`: Archive mode, which preserves permissions, ownership, timestamps, and recursive copying.  
- `-v`: Verbose mode, shows the files being copied.  
- `-z`: Compresses the data during transfer, reducing the amount of data sent over the network.  

Replace the following placeholders in the command:  
username: Your username on the remote server.  
remote_server_ip: The IP address or hostname of the remote server.  
/path/to/source/directory: The path of the directory on the remote server that you want to copy.  
/path/to/destination/local/directory: The path on your local machine where you want to store the copied files.  


-----------------------------------
- Deploy Running Project
- SSL Certificate (https)
- Multiple Project Run
- Auto Backup > S3
- email sending


| SL | Name     | Action                          |
|----|----------|---------------------------------|
| 01 | cronjob  | [View](cronjob/README.md)       |

---------------------------------------------


## Commonly-Used CentOS Commands
### Directory Movement
| CentOS Command | Description                                          |
|----------------|------------------------------------------------------|
| ls             | lists the contents of the directory                  |
| cp             | copies a file                                        |
| mv             | moves a directory                                    |
| cd ..          | moves up one directory                               |
| cd ~           | moves to home directory                              |
| ll             | lists the contents of the directory length-wise      |
| pwd            | present working directory                            |
| find           | search given directory for namestring and display it |

### User Management
| CentOS Command | Description                     |
|----------------|---------------------------------|
| alias          | creates an alias                |
| passwrd        | updates user authentication     |
| useradd        | adds a new user                 |
| sudo           | admin privileges                |
| who            | shows currently logged on users |
| groupadd       | create new group                |
| uname          | print system info               |

### File Management
| CentOS Command | Description                          |
|----------------|--------------------------------------|
| chmod          | change permissions of a file         |
| chown          | change the ownership of a file       |
| diff           | compare the ownership of a file      |
| diff           | compare two files against each other |
| du             | displays disk usage of a directory   |
| rm             | removes files/directories            |

### System Management
| CentOS Command | Description                                                                                 |
|----------------|---------------------------------------------------------------------------------------------|
| apropos        | search set of database files and display result as standard output                          |
| bcwipe         | repeatedly overwrite special patterns onto to-be-destroyed files                            |
| chkconfig      | update and query run level info for system services                                         |
| dstat          | displays real-time system stats                                                             |
| fdisk          | disk partioning utility                                                                     |
| mount          | mounts a filesystem                                                                         |
| grep           | search named input files for lines containing match to given pattern, then print            |
| hostname       | configure networking interface                                                              |
| ifdown         | manually take down an interface                                                             |
| iftop          | shows bandwidth usage of interface                                                          |
| ifup           | brings interface back up                                                                    |
| kill           | terminate a running process                                                                 |
| ps             | list of currently running processes and their process IDs                                   |
| man            | manual page for particular command/tool                                                     |
| systemcl       | may be used to introspect and control the state of the "systemd" system and service manager |
| tail           | used to output last part of a file, useful on log files                                     |

------------------------------------------------------------------------------------------------------------
- [How to install python3.8 on centos](https://enterinit.com/install-python-3-8-on-centos-7-centos-8/)
- [How to install postgres on centos](https://www.hostinger.com/tutorials/how-to-install-postgresql-on-centos-7/)
- [How to install nginx on centos](https://www.digitalocean.com/community/tutorials/how-to-install-nginx-on-centos-7)
