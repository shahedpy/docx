[< Back](../README.md) | Server Setup Steps (Centos 7)
-----------------------------------------------------------------------------
#### Step 1: Download `pem` file  
#### Step 2: Modify `pem` file
```bash
chmod 400 file_name.pem
```
#### Step 3: Login to server using `pem` file
```bash
ssh -i path-to-your-key.pem centos@your-server-ip
```
#### Setp 4: Update `Package manager`
```bash
sudo yum update -y
```
#### Step 5: Enable `epel-release`
```bash
sudo yum install epel-release -y
```
#### Step 6: Install `nano`
```bash
sudo yum install nano -y
```
```bash
nano --version
```
#### Step 7: Add local `ssh` to server's `authourized_keys` file
```bash
sudo nano .ssh/authorized_keys
```
#### Step 8: Install `git`
```bash
sudo yum -y install git
```
```bash
git --version
```
#### Step 9: Install `nginx`
```bash
sudo yum install nginx
```
```bash
sudo systemctl enable nginx
```
```bash
sudo systemctl start nginx
```
```bash
sudo systemctl status nginx
```
#### Step 10: Install `wget`
```bash
sudo yum install wget
```
#### Step 11: Install `python 3.8`
```bash
sudo yum install epel-release
```
```bash
sudo yum groupinstall "Development Tools"
```
```bash
sudo yum install zlib-devel bzip2-devel openssl-devel ncurses-devel \
sqlite-devel readline-devel tk-devel gdbm-devel db4-devel libpcap-devel xz-devel \
expat-devel
```
```bash
sudo yum install libffi-devel
```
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
**Step 12:** Install `postgres`
```bash
sudo yum install -y https://download.postgresql.org/pub/repos/yum/reporpms/EL-7-x86_64/pgdg-redhat-repo-latest.noarch.rpm
sudo yum install -y postgresql15-server
sudo /usr/pgsql-15/bin/postgresql-15-setup initdb
sudo systemctl enable postgresql-15
sudo systemctl start postgresql-15
```
**Step 13:** Change `postgres` password
```bash
sudo -u postgres psql
```
```bash
ALTER USER postgres WITH PASSWORD '<new-password>';
```
#### Create Database
```bash
CREATE DATABASE db_name;
```
#### Step 14: Install development tools
```bash
sudo yum groupinstall 'development tools'
```
**Step 15:** Install devel
```bash
sudo yum install bzip2-devel libffi-devel python3-devel
```
```bash
sudo yum install cairo cairo-devel pango pango-devel gdk-pixbuf2
```
```bash
export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH
```
**Step 16:** Generate server `ssh` keys  
**Step 17:** Put server's `ssh` key to project's repository in github  
**Step 18:** Change `/opt` directory permission  
**Step 19:** Clone the project's `release` branch in `/opt` directory  
**Step 20:** Rename the repository
```bash
mv old_name new_name
```
**Step 21:** Create virtual environment  
**Step 22:** Install requirements  
**Step 23:** Create database  
**Step 24:** Import database  
**Step 25:** Copy `local_settings` file
```bash
cp examples/local_settings.example CONFIG/local_settings.py
```
**Step 26:** Create `logs` directory
```bash
mkdir logs
```
**Step 27:** Test local server
```bash
python manage.py runserver
```
----------------------------------------------------------------------------------------------------------------------------------------------------
**Step 28:** Watch information about network connections, routing tables, interface statistics, masquerade connections, and other network-related information.
```bash
sudo netstat -tulpn
```
**`-t`:** This option specifies that the command should display information about TCP (Transmission Control Protocol) connections.  
**`-u`:** This option specifies that the command should display information about UDP (User Datagram Protocol) connections.  
**`-l`:** This option instructs netstat to only display listening sockets, which are the ones that are actively waiting for connections.  
**`-p`:** This option displays the process ID and name of the program to which each socket belongs.  
**`-n`:** This option disables the resolution of hostnames, and displays numerical addresses instead.  
**Step 29:** Install `uwsgi`
```bash
pip install uwsgi
```
**Step 30:** Create `uwsgi` directory 
```bash
mkdir uwsgi
```
**Step 31:** Copy uwsgi.example file
```bash
cp examples/uwsgi.example uwsgi/uwsgi.ini
```
**Step 32:** Configure `uwsgi/uwsgi.ini` file
```bash
nano uwsgi/uwsgi.ini
```
**Step 33:** Run `uwsgi` command
```bash
uwsgi --ini uwsgi/uwsgi.ini
```
**Step 34:** Copy `service.example` file
```bash
sudo cp examples/service.example /etc/systemd/system/[project_name].service
```
**Step 35:** Configure service file
```bash
sudo nano /etc/systemd/system/[project_name].service
```
**Step 36:** Reload daemon
```bash
sudo systemctl daemon-reload
```
**Step 37:** Restart the service 
```bash
sudo systemctl restart [project_name].service
```
**Step 38:** Check status of the service
```bash
sudo systemctl status [project_name].service
```
**Step 39:** Copy `nginx.example` file
```bash
sudo cp examples/nginx.example /etc/nginx/conf.d/[project_name].conf
```
**Step 40:** Configure `conf` file
```bash
sudo nano /etc/nginx/conf.d/[project_name].conf
```
**Step 41:** Test `nginx`
```bash
sudo nginx -t
```
**Step 42:** Add `ip/domain` to local_settings.py file
```bash
nano CONFIG/local_settings.py
```
**Step 43:** Modify selinux config [replace enforcing to permissive]
```bash
sudo nano /etc/selinux/config
```
**Step 44:** Reboot the system
```bash
sudo reboot
```
-------------------------------------------------------------------------------------------
## Domain mapping & SSL Ceritificate (https)
**Step 45:** Map domain in domain provider [MANAGEMENT]  
**Step 46:** Configure domain in allowed host in `local_settings.py`  
**Step 47:** Configure domain in conf file  
**Step 48:** Run the codes  
```bash
sudo yum install snapd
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
**Step 49:** Reboot the system
```bash
sudo reboot
```
