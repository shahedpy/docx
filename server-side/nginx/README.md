# NGINX
An open source web server for all your needs

Install Nginx in CentOS 9
```bash
sudo dnf install nginx -y
```

Remove Nginx in CentOS 9
```bash
sudo dnf remove nginx -y
```

Check NGINX version
```bash
nginx -v
```

Verify Nginx Configuration
```bash
sudo nginx -t
```

Check current configuration
```bash
sudo nginx -T
```

Nginx Configuration
```nginx
server {
  listen 80;
  server_name _;

  location / {
    
  }
}
```

![NGINX FLOW](nginx_flow.png)
