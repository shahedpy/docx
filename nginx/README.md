# NGINX
An open source web server for all your needs

Install Nginx in CentOS 9:
```bash
sudo dnf install nginx -y
```

Remove Nginx in CentOS 9:
```bash
sudo dnf remove nginx -y
```

Verify Nginx Configuration:
```bash
sudo nginx -t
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
