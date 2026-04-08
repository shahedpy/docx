# Tips & Tricks

## Examples

1. Connect a server(192.168.1.95 - nginx) and forward to another server(192.168.1.161 - uwsgi)

> uwsgi (.161)
```bash
[uwsgi]

chdir           = /opt/MY-RAJSHAHI
module          = config.wsgi
home            = /opt/MY-RAJSHAHI/venv
master          = true
processes       = 10

#socket          = /opt/MY-RAJSHAHI/uwsgi/uwsgi.sock
#chmod-socket    = 666

socket          = 0.0.0.0:8002
protocol        = uwsgi

vacuum          = true
```

> nginx (.161)
```shell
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

open `8080`, `8002` port from `.161` server

> nginx (.95)
```shell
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
