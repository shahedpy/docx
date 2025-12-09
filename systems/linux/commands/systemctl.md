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

## View cgroup resource usage for services

`systemd-cgtop` shows CPU/memory and I/O usage for active cgroups (services) in real-time. It's useful to get a quick picture of resource usage by unit-managed processes.

```bash
systemd-cgtop
```

You can also filter the output using grep to find a specific service:

```bash
systemd-cgtop | grep [service-name]
```

## Show the main PID of a service

To find the main process ID for a systemd service (useful for per-PID monitoring):

```bash
systemctl show -p MainPID [service-name]
```

If you want to monitor the exact PID in `top` or similar tools, use the PID returned above. For example:

```bash
top -p 12345
```

## List All Running Services

```bash
systemctl --type=service --state=running
```

## List All Services

```bash
systemctl --type=service
```
