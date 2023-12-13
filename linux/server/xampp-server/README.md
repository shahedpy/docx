[< Back](../README.md) | XAMPP Server
----------------------------------------------------------------------------
## How to Install Xampp in Ubuntu (Linux)
Step 1: Download from https://www.apachefriends.org/download.html

Step 2: Open terminal and write this code to change permission
```bash
sudo chmod 755 xampp-linux-x64-8.0.28-0-installer.run
```

Step 3: Run this command to execute
```bash
sudo ./xampp-linux-x64-8.0.28-0-installer.run
```

Step 4: Follow the instruction from screen

Setp 5: Access `htdocs` folder
```bash
cd /opt/lampp/htdocs/
```

Step 6: Make new directory
```bash
sudo mkdir mysite
```

Step 7: Give permission to the folder created
```bash
sudo chown -R $USER:$USER mysite
```
open directory in vs code
```bash
code .
```
Run Control Panel
```bash
sudo /opt/lampp/manager-linux-x64.run
```
Start All Service
```bash
sudo /opt/lampp/lampp start
```
