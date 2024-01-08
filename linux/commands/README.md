## Commonly-Used CentOS Commands
### Directory Movement
| CentOS Command | options | Description                                          |
|----------------|---------|------------------------------------------------------|
| ls             | -a -l The -a option stands for "all" and it shows hidden files and directories. Hidden files and directories in Linux start with a dot (.), and they are not displayed by default. <br> The -l option stands for "long" format, and it provides detailed information about each file or directory, including permissions, number of links, owner, group, size, and modification time.| lists the contents of the directory                    |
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


-------------------------------------------------------------------------------------------------------------------------------------------

| SL | Command | Description                             |
|----|---------|-----------------------------------------|
| 1  | ls      | List directory contents                 |
| 2  | cd      | Change directory                        |
| 3  | mkdir   | Make a new directory                    |
| 4  | rm      | Remove files or directories             |
| 5  | mv      | Move or rename files or directories     |
| 6  | chmod   | Change files or directories permission  |
| 7  | cp      | Copy files or directories               |
| 8  | chown   | Change file or directory ownership      |
| 9  | grep    | Search for a pattern in files           |
| 10 | top     | Display system processes                |
| 11 | cat     | Conatenate and display files            |
| 12 | tar     | Create or extract archive files         |
| 13 | ps      | Display running processes               |
| 14 | kill    | Terminate processes                     |
| 15 | pwd     | Print working directory                 |
| 16 | sudo    | Execute a command as superuser          |
| 17 | ping    | Test network connectivity between hosts |
| 18 | du      | Estimate file space usage               |
| 19 | history | View history                            |
