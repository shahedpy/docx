# Server Setup
This document serves as a reference guide for server access and basic server management tasks.

## Access the server
```
chmod 400 file_name.pem
ssh -i path-to-your-key.pem ec2-user@your-server-ip
```

## Set the time
```bash
date
timedatectl list-timezones | grep Dhaka
sudo timedatectl set-timezone Asia/Dhaka
timedatectl
```

## Install essential softwares
```bash
sudo dnf -y upgrade &&
sudo dnf -y update &&
sudo dnf -y groupinstall "Development Tools" && 
sudo dnf -y install epel-release nano wget git nginx gcc cmake && 
sudo systemctl enable --now nginx
```
<details>
    <summary>CentOS 7</summary>
    
    sudo yum -y upgrade &&
    sudo yum -y update &&
    sudo yum -y groupinstall "Development Tools" && 
    sudo yum -y install epel-release nano wget git nginx gcc cmake
    sudo systemctl enable --now nginx
</details>

```
sudo dnf config-manager --set-enabled powertools
sudo dnf config-manager --set-enabled crb
```

## Swap Memory
```bash
swapon --show
sudo fallocate -l 4G /swapfile
 (If not work avobe use this) sudo dd if=/dev/zero of=/swapfile bs=1M count=4096
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
sudo nano /etc/sysctl.conf
vm.swappiness=10
sudo sysctl -p
swapon --show
```
<details>
    <summary>Remove Swap</summary>

    swapon --show
    sudo swapoff /swapfile
    sudo rm /swapfile
</details>

## Check network configurations
```bash
sudo ss -tulpn
```

## Install devels
```bash
sudo dnf -y install bzip2-devel cairo cairo-devel cryptopp-devel \
expat-devel gdal gdal-devel libffi-devel libpcap-devel libcurl-devel \
libxml2-devel ncurses-devel openssl-devel proj proj-devel python3-devel \
pango pango-devel readline-devel sqlite sqlite-devel tk-devel \
xz-devel xerces-c-devel zlib-devel
```


<details>
    <summary>Install separately</summary>

    sudo dnf -y install bzip2-devel
    sudo dnf -y install cairo
    sudo dnf -y install cairo-devel
    sudo dnf -y install cryptopp-devel
    sudo dnf -y install expat-devel
    sudo dnf -y install gdal
    sudo dnf -y install gdal-devel
    sudo dnf -y install libffi-devel
    sudo dnf -y install libpcap-devel
    sudo dnf -y install libcurl-devel
    sudo dnf -y install libxml2-devel
    sudo dnf -y install ncurses-devel
    sudo dnf -y install openssl-devel
    sudo dnf -y install proj
    sudo dnf -y install proj-devel
    sudo dnf -y install python3-devel
    sudo dnf -y install pango
    sudo dnf -y install pango-devel
    sudo dnf -y install readline-devel
    sudo dnf -y install sqlite
    sudo dnf -y install sqlite-devel
    sudo dnf -y install tk-devel
    sudo dnf -y install xz-devel
    sudo dnf -y install xerces-c-devel
    sudo dnf -y install zlib-devel
</details>


```bash
export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH
```
<details>
    <summary>Install CMake from source</summary>

    cd /tmp
    wget https://github.com/Kitware/CMake/releases/download/v3.27.9/cmake-3.27.9.tar.gz
    tar -xzf cmake-3.27.9.tar.gz
    cd cmake-3.27.9
    ./bootstrap --prefix=/export/apps/cmake/3.27.9
    make -j$(nproc)
    sudo make install

    export PATH=/export/apps/cmake/3.27.9/bin:$PATH
</details>

### Install Proj
```bash
cd /tmp && 
wget https://download.osgeo.org/proj/proj-6.1.1.tar.gz && 
tar xf proj-6.1.1.tar.gz && cd proj-6.1.1 && 
./configure --prefix=/export/apps/proj/6.1.1 && 
make -j4 && 
sudo mkdir -p /export/apps/proj/6.1.1 && 
sudo chown ec2-user /export/apps/proj/6.1.1 && 
sudo make install && 
sudo chown -R root:root /export/apps/proj/6.1.1
```

### Install GDAL
- https://gist.github.com/am2222/7dcef4b265bfc3b55fa9f5289c0eeb32

```bash
cd /tmp &&
wget https://download.osgeo.org/gdal/3.8.5/gdal-3.8.5.tar.gz &&
tar xf gdal-3.8.5.tar.gz && cd gdal-3.8.5 && mkdir build && cd build

cmake .. -DCMAKE_INSTALL_PREFIX=/export/apps/gdal/3.8.5 -DPROJ_INCLUDE_DIR=/export/apps/proj/6.1.1/include -DPROJ_LIBRARY=/export/apps/proj/6.1.1/lib/libproj.so
make
sudo make install
sudo find / -name gdal-config 2>/dev/null # Optional

export PATH=/export/apps/gdal/3.8.5/bin:$PATH
source ~/.bashrc
gdal-config --version
```

### Install `postgres 15`
Check architecture
```
uname -m
```
- Follow this link: https://www.postgresql.org/download/linux/redhat/
```
sudo dnf install -y https://download.postgresql.org/pub/repos/yum/reporpms/EL-9-x86_64/pgdg-redhat-repo-latest.noarch.rpm && 
sudo dnf -qy module disable postgresql &&
sudo dnf install -y postgresql15-server &&
sudo /usr/pgsql-15/bin/postgresql-15-setup initdb &&
sudo systemctl enable postgresql-15 &&
sudo systemctl start postgresql-15
```


### Install `PostGIS`
- https://postgis.net/documentation/getting_started/install_red_hat/
```
sudo dnf -y install epel-release
sudo dnf -y config-manager --set-enabled PowerTools
sudo dnf config-manager --enable crb
sudo crb enable
sudo dnf -y install postgis34_15
sudo systemctl restart postgresql-15
```

### Change `postgres` password
```bash
sudo -u postgres psql
ALTER USER postgres WITH PASSWORD '<new-password>';



---------------------------
sudo -u postgres psql
CREATE USER tigerpark WITH PASSWORD 'your_password';
ALTER USER tigerpark WITH SUPERUSER CREATEDB CREATEROLE;
CREATE DATABASE [db_name];
ALTER DATABASE [db_name] OWNER TO tigerpark;
```

### Install `python 3.8`
```bash
cd /tmp/ && wget https://www.python.org/ftp/python/3.8.15/Python-3.8.15.tgz &&
tar xzf Python-3.8.15.tgz && cd Python-3.8.15 && ./configure --enable-optimizations &&
make && sudo make altinstall && python3.8 --version
```

### Change owner and permission of `opt` directory
```bash
sudo chown -R ec2-user:nginx /opt && sudo chmod -R 777 /opt && sudo chmod g+s /opt
# sudo chmod g+rw /opt
```

### Create `backups` and `scripts` folders
```
mkdir /opt/backups && mkdir /opt/scripts
```


### Add local `ssh` to server's `authourized_keys` file
```bash
sudo nano .ssh/authorized_keys
```

### Generate server `ssh` keys
#### RSA (Rivest–Shamir–Adleman)
```bash
ssh-keygen -t rsa -b 4096 -f ~/.ssh/id_rsa_[project_name]
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_rsa_[project_name]
sudo nano ~/.ssh/config
```
#### ED25519
```bash
ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519_[project_name]
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519_[project_name]
sudo nano ~/.ssh/config
```


```bash
Host github.com
    IdentityFile ~/.ssh/id_rsa_pmis
    # IdentityFile ~/.ssh/id_rsa_

Host *
    AddKeysToAgent yes
```
-----------------------------
```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_rsa_project1
ssh-add ~/.ssh/id_rsa_project2
```
```bash
# Project 1
Host github-project1
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_rsa_project1

# Project 2
Host github-project2
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_rsa_project2
```

## Setup Project
### Clone the project's `release` branch in `/opt` directory, rename the directory, install `venv` and install requirements in venv
```bash
cd /opt/
git clone -b <branchname> <remote-repo-url>
mv <old_name> <new_name>
python3.8 -m venv venv
pip install -r requirements.txt
```
### Create and Import database

### Copy `local_settings` file
```bash
cp examples/local_settings.example CONFIG/local_settings.py
```
### Modify local_settings.py file
- Make debug `False`
- Add allowed host
- Configure database

### Create `logs` directory
```bash
mkdir logs
```
### Test local server
```bash
python manage.py runserver
```
### Collect Static
```bash
python manage.py collectstatic
```
-------------------------------------------------------------------------------------------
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

## Modify selinux config [replace enforcing to permissive]
```bash
sudo nano /etc/selinux/config
```
## Reboot the system
```bash
sudo reboot
```

## Domain mapping
- Map domain in domain provider [MANAGEMENT]
- Configure domain in allowed host in `local_settings.py` and `nginx`

## SSL Ceritificate (https)
```bash
sudo dnf install snapd -y
sudo systemctl enable --now snapd.socket
sudo ln -s /var/lib/snapd/snap /snap
sudo snap install core
sudo snap install --classic certbot
sudo ln -s /snap/bin/certbot /usr/bin/certbot
sudo certbot --nginx
```
-----------------------------------------------------------
Install bangla fonts




<details>
    <summary>Reboot the system</summary>

    sudo reboot
</details>






<details>
    <summary>Monitor the memory</summary>

    free -g
    free -h
    sudo dnf install htop -y
    htop
</details>




-----------------------------------------------------------
## Mount without uuid
```
sudo mount -o nouuid  /dev/nvme3n1p2 /mnt/storage3
```

```
tail -f /path/to/access.log
```
