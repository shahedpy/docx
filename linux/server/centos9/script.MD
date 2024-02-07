```bash
sudo dnf upgrade -y
sudo dnf update
sudo dnf install epel-release nginx git nano wget -y
sudo systemctl enable nginx
sudo systemctl start nginx
sudo yum groupinstall "Development Tools" -y
sudo yum install zlib-devel bzip2-devel openssl-devel ncurses-devel \
sqlite-devel readline-devel tk-devel gdbm-devel db4-devel libpcap-devel xz-devel \
expat-devel libffi-devel
```

# Make local pc access to server using `ssh`
```bash
sudo nano .ssh/authorized_keys
```
## Provice `ssh` key of local server
