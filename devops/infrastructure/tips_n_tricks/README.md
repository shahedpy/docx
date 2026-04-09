# Tips & Tricks

## Reverse Proxy Setup: Nginx (.95) -> uWSGI + Nginx Static Host (.161)

This example shows how to route public traffic from one server to an app server in a private network.

### Topology

- Entry server: `192.168.1.95` (Nginx, public domain)
- App server: `192.168.1.161` (uWSGI + Nginx for static/media)
- Domain: `myrajshahi.gov.bd`

### Network Requirements

Open these ports on `192.168.1.161`:

- `8002` for uWSGI
- `8080` for static/media Nginx

Check listening ports on `.161`:

```bash
sudo ss -lntp | grep -E ':8002|:8080'
```

Check connectivity from `.95` to `.161`:

```bash
nc -zv 192.168.1.161 8002
nc -zv 192.168.1.161 8080
```

Open ports with firewalld (RHEL/CentOS/Rocky):

```bash
sudo firewall-cmd --permanent --add-port=8002/tcp
sudo firewall-cmd --permanent --add-port=8080/tcp
sudo firewall-cmd --reload
sudo firewall-cmd --list-ports
```

### 1. uWSGI config on `.161`

```ini
[uwsgi]
chdir      = /opt/MY-RAJSHAHI
module     = config.wsgi
home       = /opt/MY-RAJSHAHI/venv
master     = true
processes  = 10

# Alternative unix socket setup:
# socket       = /opt/MY-RAJSHAHI/uwsgi/uwsgi.sock
# chmod-socket = 666

socket     = 0.0.0.0:8002
protocol   = uwsgi
vacuum     = true
```

### 2. Static/media Nginx config on `.161`

```nginx
server {
    listen 8080;
    server_name _;

    location /my-rajshahi-media/ {
        alias /opt/MY-RAJSHAHI/media/;
    }

    location /my-rajshahi-static/ {
        alias /opt/MY-RAJSHAHI/staticfiles/;
    }
}
```

### 3. Public Nginx reverse proxy on `.95`

```nginx
server {
    server_name myrajshahi.gov.bd;

    location / {
        include uwsgi_params;
        uwsgi_pass 192.168.1.161:8002;
    }

    location /static/ {
        proxy_pass http://192.168.1.161:8080/my-rajshahi-static/;
    }

    location /media/ {
        proxy_pass http://192.168.1.161:8080/my-rajshahi-media/;
    }
}
```

### Quick Verification

After reloading Nginx/uWSGI:

- Open `http://myrajshahi.gov.bd/` and confirm app response
- Open a known static file URL under `/static/`
- Open a known media file URL under `/media/`
