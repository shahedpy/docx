# Webmin
Webmin is a web-based system administration tool for Unix-like systems (including Linux). It provides a graphical user interface that allows administrators to manage system settings, servers, and services without needing to manually edit configuration files or use command-line tools.

## Installation
```
sudo dnf update -y
```
```
sudo dnf install -y perl perl-Net-SSLeay openssl perl-IO-Tty perl-Encode-Detect wget policycoreutils-python-utils
```
```
sudo tee /etc/yum.repos.d/webmin.repo > /dev/null <<EOF
```
```
[Webmin]
name=Webmin Distribution Neutral
baseurl=https://download.webmin.com/download/yum
enabled=1
gpgcheck=1
gpgkey=https://download.webmin.com/jcameron-key.asc
EOF
```
```
sudo dnf install webmin -y
```
```
sudo systemctl enable webmin
sudo systemctl start webmin
```
```
sudo firewall-cmd --permanent --add-port=10000/tcp
sudo firewall-cmd --reload
```
```
https://your-server-ip:10000
```
### Troubleshoot
```
sudo nano /etc/webmin/miniserv.conf
```
Find and modify: `ssl=1` to `ssl=0`  
Then restart Webmin:
```
sudo systemctl restart webmin
```
Now try:
```
http://localhost:10000
```
