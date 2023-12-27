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
