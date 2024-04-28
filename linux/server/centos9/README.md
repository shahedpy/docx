# Server Access, Setup and Management Guide (CentOS Stream 9)
This document serves as a reference guide for server access and basic server management tasks.


<details>
    <summary>Access the server</summary>

    chmod 400 file_name.pem
    ssh -i path-to-your-key.pem ec2-user@your-server-ip
</details>

## Set the time
```bash
date
timedatectl list-timezones | grep Dhaka
sudo timedatectl set-timezone Asia/Dhaka
timedatectl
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

## Server Setup Process
```bash
sudo dnf -y upgrade && dnf update && dnf groupinstall "Development Tools"
sudo dnf -y epel-release install nano wget git nginx gcc cmake
sudo systemctl enable --now nginx
```
<details>
    <summary>CentOS 7</summary>
    
    sudo yum -y upgrade && yum update && yum groupinstall "Development Tools"
    sudo yum -y epel-release install nano wget git nginx gcc cmake
    sudo systemctl enable --now nginx
</details>

### Add local `ssh` to server's `authourized_keys` file
```bash
sudo nano .ssh/authorized_keys
```
### Install devel
```bash
sudo dnf -y install zlib-devel bzip2-devel openssl-devel ncurses-devel sqlite-devel readline-devel \
tk-devel libpcap-devel xz-devel expat-devel libffi-devel python3-devel cairo cairo-devel pango pango-devel \
gdk-pixbuf2 proj-devel libzstd-devel libwebp-devel hdf5-devel
```
<details>
    <summary>CentOS 7</summary>

    sudo yum install zlib-devel bzip2-devel openssl-devel ncurses-devel \
    sqlite-devel readline-devel tk-devel gdbm-devel db4-devel libpcap-devel xz-devel \
    expat-devel libffi-devel
</details>

```bash
export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH
```
### Install Proj
```bash
cd /tmp
wget https://download.osgeo.org/proj/proj-6.1.1.tar.gz
tar xf proj-6.1.1.tar.gz 
cd proj-6.1.1
./configure --prefix=/export/apps/proj/6.1.1
make -j4
sudo mkdir -p /export/apps/proj/6.1.1
sudo chown aorth /export/apps/proj/6.1.1
make install
sudo chown -R root:root /export/apps/proj/6.1.1
```

### Install GDAL
- https://gist.github.com/am2222/7dcef4b265bfc3b55fa9f5289c0eeb32

```bash
cd /tmp
wget https://download.osgeo.org/gdal/3.8.5/gdal-3.8.5.tar.gz
tar xf gdal-3.8.5.tar.gz
cd gdal-3.8.5
mkdir build
cd build
cmake .. -DCMAKE_INSTALL_PREFIX=/export/apps/gdal/3.8.5 -DPROJ_INCLUDE_DIR=/export/apps/proj/6.1.1/include -DPROJ_LIBRARY=/export/apps/proj/6.1.1/lib/libproj.so
make
sudo make install
sudo find / -name gdal-config 2>/dev/null # Optional

export PATH=/export/apps/gdal/3.8.5/bin:$PATH
source ~/.bashrc
gdal-config --version
```

### Install `postgres 15`
- Follow this link: https://www.postgresql.org/download/linux/redhat/

### Change `postgres` password
```bash
sudo -u postgres psql
ALTER USER postgres WITH PASSWORD '<new-password>';
```

### Install `PostGIS`
- https://postgis.net/documentation/getting_started/install_red_hat/

### Install `python 3.8`
```bash
cd /tmp/ && 
wget https://www.python.org/ftp/python/3.8.15/Python-3.8.15.tgz && 
tar xzf Python-3.8.15.tgz && 
cd Python-3.8.15 && 
./configure --enable-optimizations && 
make && 
sudo make altinstall && 
python3.8 --version
```
### Change owner of opt directory
```bash
sudo chown ec2-user:nginx /opt
```
### Change permission of opt directory
```bash
sudo chmod -R 777 /opt
```
### Create a folder in `ssh` directory
```bash
mkdir [project_name]
```
### Step 16: Generate server `ssh` keys
```bash
ssh-keygen -t rsa -b 4096 -f ~/.ssh/id_rsa_[project_name]
```
### Run `ssh` agent for user account
```bash
eval "$(ssh-agent -s)"
```
### Add your key to the `ssh` agent
```bash
ssh-add ~/.ssh/[project_name]/id_rsa
```
### Add Agent to Config File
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
### Put server's `ssh` key to project's repository in github  
### Change `/opt` directory permission
```bash
sudo chown -R nginx:nginx /path/to/opt
sudo chmod -R g+rwx /path/to/opt
```
### Add user to group nginx
```bash
sudo usermod -aG nginx [username]
```
### Change permission
```bash
sudo chmod 777 /opt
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

**Step 44:** Modify selinux config [replace enforcing to permissive]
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
sudo systemctl enable --now snapd.socket
sudo snap install --classic certbot
sudo ln -s /snap/bin/certbot /usr/bin/certbot
sudo certbot --nginx
```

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
