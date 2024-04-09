# Server Access, Setup and Management Guide (CentOS Stream 9)
This document serves as a reference guide for server access and basic server management tasks.

## Access Server Using `pem` file
**Modify `pem` file**
```bash
chmod 400 file_name.pem
```
**Login to server using `pem` file**
```bash
ssh -i path-to-your-key.pem ec2-user@your-server-ip
```

## Swap Memory
Before adding more swap, it's a good idea to check the current swap usage on your system. You can use the following command:
```bash
swapon --show
```
```bash
free -h
```
If you don't have a swap file already, you can create one. In this example, we'll create a 4GB swap file:
```bash
sudo fallocate -l 4G /swapfile
```
If the `fallocate` command is not available, you can use `dd`:
```bash
sudo dd if=/dev/zero of=/swapfile bs=1M count=4096
```
Ensure that only the root user can read and write to the swap file:
```bash
sudo chmod 600 /swapfile
```
Mark the file as swap space:
```bash
sudo mkswap /swapfile
```
Activate the swap file:
```bash
sudo swapon /swapfile
```
To make the swap file persistent across reboots, add the following line to the `/etc/fstab` file:
```bash
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```
You may want to adjust the swappiness value to control the tendency of the kernel to move processes out of physical memory and onto the swap space. Edit the `/etc/sysctl.conf` file or add a new file in the `/etc/sysctl.d/` directory:
```bash
sudo nano /etc/sysctl.conf
```
Add or modify the following line to set the swappiness value (for example, a value of 10):
```bash
vm.swappiness=10
```
Apply the changes:
```bash
sudo sysctl -p
```

## Server Setup Process
#### Upgrade & Update `Package manager`
```bash
sudo dnf -y upgrade && dnf update
```
#### Enable `epel-release`
```bash
sudo dnf -y install epel-release
```
#### Install `Development Tools`
```bash
sudo dnf -y groupinstall "Development Tools"
```

#### Install `nano`, `wget`, `git`, `nginx` & `gcc`
```bash
sudo dnf install -y nano wget git nginx gcc
```
#### Enable and start `nginx` service
```bash
sudo systemctl enable --now nginx
```
#### Add local `ssh` to server's `authourized_keys` file
```bash
sudo nano .ssh/authorized_keys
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
https://gist.github.com/alanorth/9681766ed4c737adfb48a4ef549a8503
https://gdal.org/download.html
```bash
wget https://github.com/OSGeo/gdal/releases/download/v3.4.3/gdal-3.4.3.tar.gz
tar -xzf gdal-3.4.3.tar.gz
cd gdal-3.4.3
./configure
make
sudo make install
```
**GDAL Installation/Version Check**
```bash
gdal-config --version
```
Follow this link for install PostGIS: https://postgis.net/documentation/getting_started/install_red_hat/

### Install `postgres 15`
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
#### Change `postgres` password
```bash
sudo -u postgres psql
```
```bash
ALTER USER postgres WITH PASSWORD '<new-password>';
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
## Setup Project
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
#### Create and Import database

#### Copy `local_settings` file
```bash
cp examples/local_settings.example CONFIG/local_settings.py
```
#### Modify local_settings.py file
- Make debug `False`
- Add allowed host
- Configure database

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

## Configure `uwsgi`
```bash
pip install uwsgi
mkdir uwsgi
cp examples/uwsgi.example uwsgi/uwsgi.ini
nano uwsgi/uwsgi.ini
uwsgi --ini uwsgi/uwsgi.ini
```

## Configure `service`
```bash
sudo cp examples/service.example /etc/systemd/system/[project_name].service
sudo nano /etc/systemd/system/[project_name].service
sudo systemctl enable --now [project_name].service
sudo systemctl status [project_name].service
sudo systemctl daemon-reload
```

## Configure `nginx`
```bash
sudo cp examples/nginx.example /etc/nginx/conf.d/[project_name].conf
sudo nano /etc/nginx/conf.d/[project_name].conf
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
**Step 48:** Configure domain in `nginx`
#### Run the codes
```bash
sudo dnf install snapd -y
sudo systemctl enable --now snapd.socket
sudo ln -s /var/lib/snapd/snap /snap
sudo snap install core
sudo systemctl enable --now snapd.socket
sudo snap install --classic certbot
sudo ln -s /snap/bin/certbot /usr/bin/certbot
sudo certbot --nginx
```
#### Reboot the system
```bash
sudo reboot
```
