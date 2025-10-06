# systemctl

## Enable a Service

```bash
sudo systemctl enable [service-name]
```

## Disable a Service

```bash
sudo systemctl disable [service-name]
```

## Start a Service

```bash
sudo systemctl start [service-name]
```

## Restart a Service

```bash
sudo systemctl restart [service-name]
```

## Stop a Service

```bash
sudo systemctl stop [service-name]
```

## Reload System Services

```bash
sudo systemctl daemon-reload
```

## Check Status of a Service

```bash
sudo systemctl status [service-name]
```

## List All Running Services

```bash
systemctl --type=service --state=running
```

## List All Services

```bash
systemctl --type=service
```
