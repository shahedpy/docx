# Containerization

## Table of Contents
- [Overview](#overview)
- [Docker](#docker)
  - [Installation](#installation)
  - [Basic Commands](#basic-commands)
  - [Configuration Files](#configuration-files)
  - [Docker Compose Commands](#docker-compose-commands)
  - [Examples](#examples)
- [Best Practices](#best-practices)
- [Troubleshooting](#troubleshooting)

## Overview

Containers are lightweight, portable, and isolated software environments that allow developers to run and package applications with their dependencies, consistently across different platforms. They help to streamline application development, deployment, and management processes while ensuring that applications run consistently, regardless of the underlying infrastructure.

## Docker

Docker is an open-source platform that automates the deployment, scaling, and management of applications by isolating them into lightweight, portable containers. Containers are standalone executable units that encapsulate all necessary dependencies, libraries, and configuration files required for an application to run consistently across various environments.

### Installation

#### Install Docker & Docker Compose on CentOS

```bash
# Update packages
sudo yum update -y
sudo dnf install -y dnf-plugins-core

# Install required tools
sudo yum install -y yum-utils device-mapper-persistent-data lvm2

# Add Docker repository
sudo yum-config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo

# Install Docker
sudo yum install -y docker-ce docker-ce-cli containerd.io

# Start & enable Docker service
sudo systemctl start docker
sudo systemctl enable docker

# Verify installation
docker --version
sudo systemctl status docker
```

### Basic Commands

#### Container Management
```bash
# List running containers
docker ps

# List all containers (including stopped)
docker ps -a

# Pull an image from Docker Hub
docker pull <image-name>

# Run a container
docker run <image-name>

# Run container in detached mode
docker run -d <image-name>

# Run container with port mapping
docker run -p <host-port>:<container-port> <image-name>

# Stop a running container
docker stop <container-id>

# Remove a container
docker rm <container-id>
```

#### Image Management
```bash
# List Docker images
docker image list
# or
docker images

# Build an image from Dockerfile
docker build -t <image-name> .

# Remove an image
docker rmi <image-id>

# Remove unused images
docker image prune
```

### Configuration Files

#### `Dockerfile`

Example Dockerfile for a Python/Django application:

```dockerfile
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

# Expose port
EXPOSE 8000

# Run server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

#### `docker-compose.yml`

Example Docker Compose configuration:

```yaml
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
    environment:
      - DEBUG=1
    depends_on:
      - db

  db:
    image: postgres:13
    volumes:
      - postgres_data:/var/lib/postgresql/data/
    environment:
      - POSTGRES_DB=myapp
      - POSTGRES_USER=myuser
      - POSTGRES_PASSWORD=mypassword

volumes:
  postgres_data:
```

### Docker Compose Commands

```bash
# Build services
docker compose build

# Build without cache
docker compose build --no-cache

# Start services in detached mode
docker compose up -d

# Start specific service
docker compose up <service-name>

# Stop services
docker compose down

# View logs
docker compose logs

# Follow logs for specific service
docker compose logs -f <service-name>

# Run commands in service container
docker compose run <service-name> <command>

# Example: Run Django migrations
docker compose run web python manage.py migrate

# Execute command in running container
docker compose exec <service-name> <command>

# Example: Run Django migrations in running container
docker compose exec web python manage.py migrate
```

### Examples

#### Basic Container Examples

```bash
# Pull and run hello-world container
docker pull hello-world
docker run hello-world

# Run Tomcat server with port mapping
docker pull tomcat
docker run -it --rm -d -p 8888:8080 --name tomcat-server tomcat

# Run Nginx server with port mapping
docker pull nginx
docker run -it --rm -d -p 8888:80 --name nginx-server nginx
```

#### Development Workflow Example

```bash
# 1. Stop existing containers
docker compose down

# 2. Build the application
docker compose build

# 3. Run database migrations
docker compose run web python manage.py migrate

# 4. Start all services
docker compose up -d

# 5. Check logs
docker compose logs -f web
```

## Best Practices

### Dockerfile Best Practices
- Use official base images when possible
- Minimize the number of layers by combining RUN commands
- Use multi-stage builds for smaller production images
- Don't run containers as root user
- Use `.dockerignore` to exclude unnecessary files
- Set appropriate environment variables
- Use COPY instead of ADD when possible

### Docker Compose Best Practices
- Use version control for `docker-compose.yml` files
- Use environment files for configuration
- Define proper dependencies between services
- Use named volumes for persistent data
- Set resource limits for services
- Use health checks for critical services

### Security Best Practices
- Regularly update base images
- Scan images for vulnerabilities
- Use minimal base images (alpine, slim variants)
- Don't store secrets in images
- Use Docker secrets for sensitive data
- Run containers with non-root users

## Troubleshooting

### Common Issues

#### Permission Denied Errors
```bash
# Add user to docker group
sudo usermod -aG docker $USER
# Log out and back in for changes to take effect
```

#### Container Won't Start
```bash
# Check container logs
docker logs <container-id>

# Check container status
docker ps -a
```

#### Port Already in Use
```bash
# Find process using port
sudo lsof -i :<port-number>

# Stop the process or use different port
```

#### Disk Space Issues
```bash
# Clean up unused containers, networks, images
docker system prune

# Remove all stopped containers
docker container prune

# Remove unused images
docker image prune
```




https://youtube.com/shorts/HOsXUS1238s?si=n3wqDuf2T7ZC8TJ4