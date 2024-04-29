## Locate the Nginx Log Directory:
`/var/log/nginx/`
## Viewing Access Logs
```bash
cat /var/log/nginx/access.log
```

------------------------------------------------------------------------------------------------------------


```bash
server {
        server_name pedp.dphe.online;

        access_log /opt/dphe-pedp/logs/access.log;
        error_log /opt/dphe-pedp/logs/error.log;

        charset utf-8;
        client_max_body_size 160M;

        location /static {
                alias /opt/dphe-pedp/static;
        }

        location /media {
                alias /opt/dphe-pedp/media;
		try_files $uri @fallback;

        }
	location @fallback {
		rewrite ^/media/(.*)$ /media/224237900000000d01s/$1 break;
       		proxy_pass http://media.tiger-park.com;
        	proxy_set_header Host media.tiger-park.com;
       		proxy_set_header X-Real-IP $remote_addr;
        	proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        	proxy_set_header X-Forwarded-Proto $scheme;
        	# Additional configuration for the fallback path if needed
    	}
```


```bash
upstream pd_pms {
        server unix:/opt/POWER_DIVISION_PMS/uwsgi/uwsgi.sock;
}

server {
        listen 80;
        server_name powerdivision.tiger-park.com;

        access_log /opt/POWER_DIVISION_PMS/logs/access.log;
        error_log /opt/POWER_DIVISION_PMS/logs/error.log;

        charset utf-8;
        client_max_body_size 60M;

        location /static {
                alias /opt/POWER_DIVISION_PMS/static;
        }

        location /media {
                alias /opt/POWER_DIVISION_PMS/media;
        }

        location / {
                uwsgi_pass pd_pms;
                include uwsgi_params;
                uwsgi_read_timeout 300s;
                uwsgi_send_timeout 300s;
        }
}
```

## Amplify
```shell
wget https://github.com/nginxinc/nginx-amplify-agent/raw/master/packages/install.sh
```

```shell
API_KEY='f8d8415030c2360519b13aceadaf89ad' sh ./install.sh
```


Remove Amplify
yum remove nginx-amplify-agent
