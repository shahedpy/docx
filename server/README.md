# Server Access and Management Guide
This document serves as a reference guide for server access and basic server management tasks.
## Accessing the Server using a .pem (Private Key) File
To log in to an AWS server using a PEM (Private Key) file and the Ubuntu terminal, you can use the ssh (Secure Shell) command. Here are the steps to follow:
> Make sure the PEM file has the appropriate permissions. In most cases, you should restrict access to the PEM file to ensure security. Run the following command to change the permissions:
```
chmod 400 your-key.pem
```
> Now, use the `ssh` command to connect to your AWS server. The basic syntax for the `ssh` command is:
```
ssh -i path-to-your-key.pem centos@your-server-ip
```
## Generate `ssh` key
```
ssh-keygen -t rsa -b 4096
```
## Read `file`
```
cat [file_name]
```
## Access server using `ssh` (Secure Shell) from ubuntu terminal
```
ssh centos@your-server-ip
```
## Put local `ssh` key to server [path]
```
.ssh/authorized_keys
```
## Write `authorized_keys` file
```
nano .ssh/authorized_keys
```
## Directory to put project
```
/opt/
```
## Install nano in centos server
```
sudo yum install nano
```
-----------------------------------
- SSL Certificate (https)
- Multiple Project Run
- Auto Backup > S3
- email sending

