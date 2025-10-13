# Common Ports for Developer and System Administrators

## 1. Basic Networking/System Ports

- 22 : SSH (remote login, Ansible, Git over SSH)
- 80 : HTTP (web traffic)
- 443 : HTTPS (secure web traffic, APIs, GitHub/Gitlab over HTTPS)
- 25/587 : SMTP (emails, alert)

## 2. DevOps Tools & CI/CD

- 8080 : Jenkins (default UI port)
- 50000 : Jenkins agent communication
- 3000 : Grafana dashboard
- 9090 : Prometheus server
- 9093 : Alertmanager
- 5601 : Kibana (ELK Stack)
- 9200/9300 : Elasticsearch (REST API/cluster communication)
- 9092 : Apache Kafka
- 9100 : Node Exporter

## 3. Containers & Orchestration

- 2375/2376 : Docker API (unsecured/secured)
- 10250 : Kubelet API (Kubernetes worker communication)
- 6443 : Kubernetes API Server (control plane access)
- 10257/10259 : Kubernetes Controller Manager / Scheduler
- 30000-32767 : Kubernetes NodePort services

## 4. Databases (common in projects)

- 3306 : MySQL/MariaDB
- 5432 : PostgreSQL
- 27017 : MongoDB
- 6379 : Redis
- 1433 : MS SQL Server
