# Server Setup Steps (CentOS 7)

----------------------------------------------------------------------------------------------------------------------------------------------------
**Step 29:** Watch information about network connections, routing tables, interface statistics, masquerade connections, and other network-related information.
```bash
sudo netstat -tulpn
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
**Step 49:** Run the codes  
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
**Step 50:** Reboot the system
```bash
sudo reboot
```
