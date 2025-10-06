# systemctl

## Enable the service file

```bash
sudo systemctl enable [project-name].service
```

## Restart nginx

```bash
sudo systemctl restart nginx
```

## Restart the service

```bash
sudo systemctl restart [project-name].service
```

## List all running services
```bash
systemctl --type=service --state=running
```

## Reload the system service
```bash
sudo systemctl daemon-reload
```

## Check status of nginx
```bash
sudo systemctl status nginx
```

## Check status of service

```bash
sudo systemctl status [project-name].service
```