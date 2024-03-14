## Commonly-Used CentOS Commands

| Command | Action          |
|---------|-----------------|
|ls       | [View](ls.md)   |
|rsync    | [View](rsync.md)|

### Disk Managemnet
|Command|Description                                                                                  |
|-------|---------------------------------------------------------------------------------------------|
| du    | The `du` command provides information on disk space usage for a specific directory or file. |
| df    | The `df` command displays information about disk space usage on all mounted filesystems.    |
| lsblk | The `lsblk` command lists information about block devices, including their mount points.      |

### Directory Movement
| Command | Options | Description                                          |
|----------------|---------|------------------------------------------------------|
| ls             | -a -l <br> The -a option stands for "all" and it shows hidden files and directories. Hidden files and directories in Linux start with a dot (.), and they are not displayed by default. <br> The -l option stands for "long" format, and it provides detailed information about each file or directory, including permissions, number of links, owner, group, size, and modification time.| lists the contents of the directory                    |
| cp             | copies a file                                        |
| mv             | moves a directory                                    |
| cd ..          | moves up one directory                               |
| cd ~           | moves to home directory                              |
| ll             | lists the contents of the directory length-wise      |
| pwd            | present working directory                            |
| find           | search given directory for namestring and display it |

### User Management
| Command                             | Description                     |
|-------------------------------------|---------------------------------|
| alias                               | creates an alias                |
| useradd                             | adds a new user                 |
| sudo                                | admin privileges                |
| who                                 | shows currently logged on users |
| groupadd                            | create new group                |
| uname                               | print system info               |
| awk -F':' '{ print $1}' /etc/passwd | userlist                        |
| passwd username                     | updates user authentication     |
| userdel username                    | delete an user                  |

### File Management
| Command | Description                          |
|----------------|--------------------------------------|
| chmod          | change permissions of a file         |
| chown          | change the ownership of a file       |
| diff           | compare the ownership of a file      |
| diff           | compare two files against each other |
| du             | displays disk usage of a directory   |
| rm             | removes files/directories            |

### System Management
| Command | Description                                                                                 |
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
| kill           | terminate a running process                                                                 |
| ps             | list of currently running processes and their process IDs                                   |
| man            | manual page for particular command/tool                                                     |
| systemcl       | may be used to introspect and control the state of the "systemd" system and service manager |
| tail           | used to output last part of a file, useful on log files                                     |


-------------------------------------------------------------------------------------------------------------------------------------------
| Command | Description                             |
|---------|-----------------------------------------|
| ls      | List directory contents                 |
| cd      | Change directory                        |
| mkdir   | Make a new directory                    |
| rm      | Remove files or directories             |
| mv      | Move or rename files or directories     |
| chmod   | Change files or directories permission  |
| cp      | Copy files or directories               |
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



Networking
------------------------------------------------------------------------------------
| Command | Description                              |
|----------|-----------------------------------------|
| ping     | Test network connectivity between hosts |
| telnet   |                                         |
| ssh      |                                         |
| nslookup |                                         |
| netstat  |                                         |
| hostname |                                         |
| finger   |                                         |
