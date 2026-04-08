# Tips & Tricks

## Examples

1. Connect a server(192.168.1.95) and forward to another server(192.168.1.161)

> uwsgi (.95)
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

>  (.161)
```shell

```
