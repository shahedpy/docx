- Centos: 9
- Python: 3.8.15
- Postgres: 15
- - User: postgres
- - Pass: Milton123#

```bash
sudo dnf update && sudo dnf upgrade -y &&
sudo dnf install epel-release nginx git nano wget -y &&
sudo systemctl enable nginx && 
sudo systemctl start nginx && 
sudo dnf groupinstall "Development Tools" -y &&
sudo dnf install bzip2-devel libffi-devel python3-devel \
cairo cairo-devel pango pango-devel gdk-pixbuf2 zlib-devel \
bzip2-devel openssl-devel ncurses-devel sqlite-devel readline-devel \
tk-devel gdbm-devel db4-devel libpcap-devel xz-devel expat-devel libffi-devel -y &&
export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH &&
sudo dnf install -y https://download.postgresql.org/pub/repos/yum/reporpms/EL-9-x86_64/pgdg-redhat-repo-latest.noarch.rpm &&
sudo dnf -qy module disable postgresql &&
sudo dnf install -y postgresql15-server &&
sudo /usr/pgsql-15/bin/postgresql-15-setup initdb &&
sudo systemctl enable postgresql-15 &&
sudo systemctl start postgresql-15 &&
sudo -u postgres psql -c "ALTER USER postgres WITH PASSWORD 'Milton123#';"
wget https://www.python.org/ftp/python/3.8.15/Python-3.8.15.tgz && 
tar xzf Python-3.8.15.tgz && 
cd Python-3.8.15 && 
./configure --enable-optimizations && 
make && 
sudo make altinstall
```

## Generate server ssh keys
```bash
mkdir [project_name]
ssh-keygen -t rsa -b 4096 -f ~/.ssh/[project_name]/id_rsa
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/[project_name]/id_rsa
```
## Put the public ssh key to github

## Make local pc access to server using `ssh`
```bash
sudo nano .ssh/authorized_keys
```
## Provice `ssh` key of local server
