# Containerization

Containers are lightweight, portable, and isolated software environments that allow developers to run and package applications with their dependencies, consistently across different platforms. They help to streamline application development, deployment, and management processes while ensuring that applications run consistently, regardless of the underlying infrastructure.

## Docker

Docker is an open-source platform that automates the deployment, scaling, and management of applications by isolating them into lightweight, portable containers. Containers are standalone executable units that encapsulate all necessary dependencies, libraries, and configuration files required for an application to run consistently across various environments.

### Install Docker & Docker Compose on CentOS

```bash
# Update packages
sudo yum update -y

sudo dnf install -y dnf-plugins-core
sudo https://download.docker.com/linux/centos/docker-ce.repo

# Install required tools
sudo yum install -y yum-utils device-mapper-persistent-data lvm2

# Add Docker repo
sudo yum-config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo

# Install Docker
sudo yum install -y docker-ce docker-ce-cli containerd.io

# Start & enable Docker
sudo systemctl start docker
sudo systemctl enable docker

# Check version
docker --version

# Check status
sudo systemctl status docker
```

```bash
sudo yum update -y
sudo dnf install -y dnf-plugins-core
sudo dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
```

### `Dockerfile`

```docker
# Use the official Python image
FROM python:3.12.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . /app/

# Run server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

# Expose port 8000 for Django
EXPOSE 8000

```

### `docker-compose.yml`

```docker
version: '3.9'

services:
  web:
    build:
      context: .
      dockerfile: Dockerfile

    ports:
      - "8000:8000"

    volumes:
      - .:/app
```

```bash
# Stop old containers
docker compose down

docker compose build

docker-compose run web python manage.py migrate

# Build fresh
docker compose build --no-cache

# Start containers in detached mode
docker compose up -d

# Check logs (optional)
docker compose logs -f web

# To seeimage
docker image list
```
