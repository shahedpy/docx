# Server Access, Setup and Management Guide (CentOS Stream 9)
This document serves as a reference guide for server access and basic server management tasks.

## Access Server Using `pem` file
```bash
chmod 400 file_name.pem
ssh -i path-to-your-key.pem ec2-user@your-server-ip
```

## Swap Memory
```bash
swapon --show
sudo fallocate -l 4G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
sudo nano /etc/sysctl.conf
vm.swappiness=10
sudo sysctl -p
swapon --show
```

## Check network configurations
```bash
sudo ss -tulpn
```

## Server Setup Process
```bash
sudo dnf -y upgrade && dnf update
sudo dnf -y install epel-release
sudo dnf -y groupinstall "Development Tools"
sudo dnf install -y nano wget git nginx gcc
```
### Enable and start `nginx` service
```bash
sudo systemctl enable --now nginx
```
### Add local `ssh` to server's `authourized_keys` file
```bash
sudo nano .ssh/authorized_keys
```
### Install devel
```bash
sudo dnf -y install zlib-devel bzip2-devel openssl-devel ncurses-devel sqlite-devel readline-devel \
tk-devel libpcap-devel xz-devel expat-devel libffi-devel python3-devel cairo cairo-devel pango pango-devel \
gdk-pixbuf2 proj-devel
```
```bash
export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH
```
### Install Proj
```bash
$ cd /tmp
$ wget https://download.osgeo.org/proj/proj-6.1.1.tar.gz
$ tar xf proj-6.1.1.tar.gz 
$ cd proj-6.1.1
$ ./configure --prefix=/export/apps/proj/6.1.1
$ make -j4
$ sudo mkdir -p /export/apps/proj/6.1.1
$ sudo chown aorth /export/apps/proj/6.1.1
$ make install
$ sudo chown -R root:root /export/apps/proj/6.1.1
```

### Install GDAL
```bash
$ cd /tmp
$ wget https://download.osgeo.org/gdal/2.4.2/gdal-2.4.2.tar.gz
$ tar xf gdal-2.4.2.tar.gz
$ cd gdal-2.4.2
$ sudo yum install libzstd-devel sqlite-devel libwebp-devel hdf5-devel
$ ./configure --prefix=/export/apps/gdal/2.4.2 --with-proj=/export/apps/proj/6.1.1
$ make -j4
$ sudo mkdir -p /export/apps/gdal/2.4.2
$ sudo chown -R aorth /export/apps/gdal/2.4.2
$ make install
$ sudo chown -R root:root /export/apps/gdal/2.4.2
```

**GDAL Installation/Version Check**
```bash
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
wget https://www.python.org/ftp/python/3.8.15/Python-3.8.15.tgz
tar xzf Python-3.8.15.tgz
cd Python-3.8.15
./configure --enable-optimizations
make
sudo make altinstall
python3.8 --version
```
### Change owner of opt directory
```bash
sudo chown username:nginx /opt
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
### Reboot the system
```bash
sudo reboot
```
