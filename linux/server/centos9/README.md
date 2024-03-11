[< Back](../README.md) | Server Setup Steps (CentOS 9)
-----------------------------------------------------------------------------
## Server Access and Management Guide
This document serves as a reference guide for server access and basic server management tasks.

#### Download `pem` file
#### Modify `pem` file
```bash
chmod 400 file_name.pem
```
#### Login to server using `pem` file
```bash
ssh -i path-to-your-key.pem ec2-user@your-server-ip
```
<!--
#### Add User
```bash
sudo useradd newusername
```
#### Chnage Password
```bash
sudo passwd username
```
#### Add user to wheel group (Which grants sudo privileges)
```bash
sudo usermod -aG wheel username
```
#### Switch User
```bash
su - username
```
-->
#### Upgrade & Update `Package manager`
```bash
sudo dnf upgrade -y && dnf update
```
#### Enable `epel-release`
```bash
sudo dnf -y install epel-release
```
#### Install `Development Tools`
```bash
sudo dnf -y groupinstall "Development Tools"
```
#### Install `nano`
```bash
sudo dnf -y install nano
```
#### Add local `ssh` to server's `authourized_keys` file
```bash
sudo nano .ssh/authorized_keys
```
#### Install `nginx`
```bash
sudo dnf install nginx -y
```
```bash
sudo systemctl enable nginx
```
```bash
sudo systemctl start nginx
```
#### Install `git`
```bash
sudo dnf install git -y
```
#### Install `wget`
```bash
sudo dnf install wget -y
```
#### Install devel
```bash
sudo dnf -y install zlib-devel bzip2-devel openssl-devel ncurses-devel sqlite-devel readline-devel \
tk-devel libpcap-devel xz-devel expat-devel libffi-devel python3-devel cairo cairo-devel pango pango-devel \
gdk-pixbuf2 proj-devel
```
```bash
export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH
```
#### Install GDAL
https://gdal.org/download.html
```bash
wget https://github.com/OSGeo/gdal/releases/download/v3.4.3/gdal-3.4.3.tar.gz
```
```bash
tar -xzf gdal-3.4.3.tar.gz
```
```bash
cd gdal-3.4.3
```
```bash
./configure
```
```bash
make
```
```bash
sudo make install
```

#### Install `python 3.8`
```bash
wget https://www.python.org/ftp/python/3.8.15/Python-3.8.15.tgz
```
```bash
tar xzf Python-3.8.15.tgz
```
```bash
cd Python-3.8.15
```
```bash
./configure --enable-optimizations
```
```bash
make
```
```bash
sudo make altinstall
```
```bash
python3.8 --version
```
#### Install `postgres 15`
Follow this link: https://www.postgresql.org/download/linux/redhat/
```bash
sudo dnf install -y https://download.postgresql.org/pub/repos/yum/reporpms/EL-9-x86_64/pgdg-redhat-repo-latest.noarch.rpm
```
```bash
sudo dnf -qy module disable postgresql
```
```bash
sudo dnf install -y postgresql15-server
```
```bash
sudo /usr/pgsql-15/bin/postgresql-15-setup initdb
```
```bash
sudo systemctl enable postgresql-15
```
```bash
sudo systemctl start postgresql-15
```

Follow this link for install PostGIS: https://postgis.net/documentation/getting_started/install_red_hat/
#### GDAL Installation/Version Check
```
gdal-config --version
```
#### Change `postgres` password
```bash
sudo -u postgres psql
```
```bash
ALTER USER postgres WITH PASSWORD '<new-password>';
```
#### Change owner of opt directory
```bash
sudo chown username:nginx /opt
```
#### Change permission of opt directory
```bash
sudo chmod -R 777 /opt
```
#### Create a folder in `ssh` directory
```bash
mkdir [project_name]
```
#### Step 16: Generate server `ssh` keys
```bash
ssh-keygen -t rsa -b 4096 -f ~/.ssh/id_rsa_[project_name]
```
#### Run `ssh` agent for user account
```bash
eval "$(ssh-agent -s)"
```
#### Add your key to the `ssh` agent
```bash
ssh-add ~/.ssh/[project_name]/id_rsa
```
#### Add Agent to Config File
```bash
sudo nano ~/.ssh/config
```
```bash
Host github.com
    IdentityFile ~/.ssh/id_rsa_pmis
    # IdentityFile ~/.ssh/id_rsa_

Host *
    AddKeysToAgent yes
```
#### Put server's `ssh` key to project's repository in github  
#### Change `/opt` directory permission
```bash
sudo chown -R nginx:nginx /path/to/opt
sudo chmod -R g+rwx /path/to/opt
```
#### Add user to group nginx
```bash
sudo usermod -aG nginx [username]
```
### Change permission
```bash
sudo chmod 777 /opt
```
#### Clone the project's `release` branch in `/opt` directory
```bash
git clone -b <branchname> <remote-repo-url>
```
#### Rename the repository
```bash
mv old_name new_name
```
#### Create virtual environment
```bash
python3.8 -m venv venv
```
#### Install requirements
```bash
pip install -r requirements.txt
```
#### Create database
#### Import database
#### Copy `local_settings` file
```bash
cp examples/local_settings.example CONFIG/local_settings.py
```
#### Modify local_settings.py file
- Make debug `False`
- Add allowed host
- set database credentials
#### Create `logs` directory
```bash
mkdir logs
```
#### Test local server
```bash
python manage.py runserver
```
#### Collect Static
```bash
python manage.py collectstatic
```
----------------------------------------------------------------------------------------------------------------------------------------------------
**Step 29:** Watch information about network connections, routing tables, interface statistics, masquerade connections, and other network-related information.
```bash
sudo ss -tulpn
```
**`-t`:** This option specifies that the command should display information about TCP (Transmission Control Protocol) connections.  
**`-u`:** This option specifies that the command should display information about UDP (User Datagram Protocol) connections.  
**`-l`:** This option instructs netstat to only display listening sockets, which are the ones that are actively waiting for connections.  
**`-p`:** This option displays the process ID and name of the program to which each socket belongs.  
**`-n`:** This option disables the resolution of hostnames, and displays numerical addresses instead.  
**Step 30:** Install `uwsgi`
```bash
pip install uwsgi
```
**Step 31:** Create `uwsgi` directory 
```bash
mkdir uwsgi
```
**Step 32:** Copy uwsgi.example file
```bash
cp examples/uwsgi.example uwsgi/uwsgi.ini
```
**Step 33:** Configure `uwsgi/uwsgi.ini` file
```bash
nano uwsgi/uwsgi.ini
```
**Step 34:** Run `uwsgi` command
```bash
uwsgi --ini uwsgi/uwsgi.ini
```
**Step 35:** Copy `service.example` file
```bash
sudo cp examples/service.example /etc/systemd/system/[project_name].service
```
**Step 36:** Configure service file
```bash
sudo nano /etc/systemd/system/[project_name].service
```
**Step 37:** Reload daemon
```bash
sudo systemctl daemon-reload
```
**Step 38:** Restart the service 
```bash
sudo systemctl restart [project_name].service
```
**Step 39:** Check status of the service
```bash
sudo systemctl status [project_name].service
```
**Step 40:** Copy `nginx.example` file
```bash
sudo cp examples/nginx.example /etc/nginx/conf.d/[project_name].conf
```
**Step 41:** Configure `conf` file
```bash
sudo nano /etc/nginx/conf.d/[project_name].conf
```
**Step 42:** Test `nginx`
```bash
sudo nginx -t
```
**Step 43:** Add `ip/domain` to local_settings.py file
```bash
nano CONFIG/local_settings.py
```
**Step 44:** Modify selinux config [replace enforcing to permissive]
```bash
sudo nano /etc/selinux/config
```
**Step 45:** Reboot the system
```bash
sudo reboot
```
-------------------------------------------------------------------------------------------
## Domain mapping & SSL Ceritificate (https)
**Step 46:** Map domain in domain provider [MANAGEMENT]  
**Step 47:** Configure domain in allowed host in `local_settings.py`  
**Step 48:** Configure domain in conf file  
#### Run the codes
```bash
sudo dnf install snapd -y
```
```bash
sudo systemctl enable --now snapd.socket
```
```bash
sudo ln -s /var/lib/snapd/snap /snap
```
```bash
sudo snap install core
```
```bash
sudo systemctl enable --now snapd.socket
```
```bash
sudo snap install --classic certbot
```
```bash
sudo ln -s /snap/bin/certbot /usr/bin/certbot
```
```bash
sudo certbot --nginx
```
#### Reboot the system
```bash
sudo reboot
```
----------------------------------------------------------
#### To check memory status
```bash
free -h
```
