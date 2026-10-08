.. _devops-docker:

Docker
======

Docker is a platform that lets developers package applications and their dependencies
into lightweight, portable containers. A container runs the same way on a laptop,
staging server, or production host as long as Docker is available.

This page covers the most common Docker tasks: installing Docker, running and
managing containers, building images, and using Docker Compose for multi-service
applications.

Install Docker
--------------

The following commands use the CentOS repository and DNF 4 syntax. For Fedora,
RHEL, or DNF 5 hosts, use the distribution-specific instructions in the
`Docker Engine installation guide <https://docs.docker.com/engine/install/>`__.

.. code-block:: bash

    sudo dnf install -y dnf-plugins-core
    sudo dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
    sudo dnf install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
    sudo systemctl enable --now docker

If you want to run Docker without typing ``sudo`` every time, add your user to
the ``docker`` group and log out and back in. Membership grants root-level
control of the host; use it only for trusted administrators:

.. code-block:: bash

    sudo usermod -aG docker $USER
    newgrp docker

Verify the Installation
-----------------------

Check that Docker is working:

.. code-block:: bash

    docker --version
    docker info
    docker run hello-world

Docker Engine and Docker Desktop
--------------------------------

Docker Engine is the Linux container engine and command-line workflow used on
many servers. Docker Desktop packages a local development environment with a
graphical interface and supporting components for macOS, Windows, and Linux.
On macOS and Windows, the engine runs in a managed Linux environment; on
Windows, Docker Desktop can also support Windows containers. Linux development
can use Engine directly or Desktop when its interface and tooling are useful.

Install the product for the operating system from Docker's current
`installation documentation <https://docs.docker.com/get-started/get-docker/>`__.
Docker Desktop is optional for running Docker commands. Check its current
licensing terms and organizational requirements before deploying it to a
managed workstation.

Common Container Commands
-------------------------

Download an image from Docker Hub:

.. code-block:: bash

    docker pull nginx:latest

Run a container in detached mode and map a port:

.. code-block:: bash

    docker run -d --name web -p 8080:80 nginx:latest

List running containers:

.. code-block:: bash

    docker ps

List all containers, including stopped ones:

.. code-block:: bash

    docker ps -a

View container logs:

.. code-block:: bash

    docker logs web

Open a shell inside a running container:

.. code-block:: bash

    docker exec -it web /bin/sh

Run a temporary interactive Ubuntu shell with the current directory mounted at
``/workspace``:

.. code-block:: bash

    docker run --rm -it \
        --platform linux/amd64 \
        -v "$PWD:/workspace" \
        -w /workspace \
        ubuntu:22.04 bash

Stop and remove a container:

.. code-block:: bash

    docker stop web
    docker rm web

Build Images with a Dockerfile
------------------------------

.. figure:: assets/docker-topic-map.svg
   :alt: A Dockerfile builds a layered image. Docker starts containers from that image on a host.
         Runtime configuration attaches networks, environment variables, and port mappings. A named
         volume stores durable data separately from the container writable layer; Compose
         coordinates multiple services.
   :align: center
   :width: 100%
   :class: topic-infographic

   An image is an artifact; a container is a running process using it.

Docker images are created from a Dockerfile. A Dockerfile describes the base
image, files to copy, dependencies to install, and the command to run.

Example Dockerfile for a small Python application:

.. code-block:: dockerfile

    FROM python:3.12-slim

    WORKDIR /app

    COPY requirements.txt .
    RUN pip install --no-cache-dir -r requirements.txt

    COPY . .

    CMD ["python", "app.py"]

Build the image:

.. code-block:: bash

    docker build -t myapp:latest .

Run the image:

.. code-block:: bash

    docker run --rm myapp:latest

Image Architecture and Layers
------------------------------

The Docker CLI sends requests to an Engine API. The builder reads the
Dockerfile and build context, resolves a base image, and produces an image
made from reusable filesystem layers plus configuration such as the startup
command. The engine creates a container from an image by adding a writable
layer and runtime settings for namespaces, resource limits, mounts, and
networking. A container is an isolated process environment that shares the
host kernel; it is not a full virtual machine.

Most Dockerfile instructions contribute a build step and cache entry. A
changed instruction invalidates its cache and the later steps that depend on
it. Put relatively stable dependency installation before frequently changing
source files so a small code change can reuse dependency layers. Multi-stage
builds can keep compilers and build tools out of the final runtime image.

Inspect the layers and size of an image:

.. code-block:: bash

    docker image history myapp:latest
    docker image inspect myapp:latest

Layers can be shared between images on the same host or registry, but the
image still needs to contain the files required by the runtime. Do not use a
layer as a way to hide a secret: deleted files and build arguments can still
leave sensitive data in image history or cached layers. Use a build secret
mechanism when a build genuinely requires a credential.

Docker Compose
--------------

Docker Compose is useful when an application needs multiple services, such as a
web app and a database.

Example ``compose.yaml`` file:

.. code-block:: yaml

    services:
      web:
        build: .
        ports:
          - "8000:8000"
        depends_on:
          - db

      db:
        image: postgres:16
        environment:
          POSTGRES_DB: appdb
          POSTGRES_USER: appuser
          POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD}
        volumes:
          - postgres_data:/var/lib/postgresql/data

    volumes:
      postgres_data:

Set ``POSTGRES_PASSWORD`` in your local environment or an uncommitted Compose
``.env`` file before starting this example. ``depends_on`` sets startup order;
it does not wait for database readiness without a configured health condition.
The application should retry initial connections with a bounded timeout.

Start the stack:

.. code-block:: bash

    docker compose up -d

Stop the stack:

.. code-block:: bash

    docker compose down

Volumes and Networks
--------------------

Volumes store data outside the container lifecycle:

.. code-block:: bash

    docker volume create app_data
    docker run -v app_data:/var/lib/app myimage

Docker also creates networks so containers can communicate with each other:

.. code-block:: bash

    docker network ls
    docker network inspect bridge

Container Security
------------------

Treat control of a Docker daemon as privileged host access. Membership in the
``docker`` group usually grants root-equivalent control of the host. Give
daemon access only to trusted administrators, protect the socket, and do not
mount ``/var/run/docker.sock`` into an application container unless the
workload is a trusted management component with a reviewed threat model.

For application containers:

* Use maintained base images, rebuild them regularly, and scan images and
  dependencies before release.
* Run as a non-root user when the image supports it. Add only required Linux
  capabilities and avoid privileged mode.
* Keep secrets outside the image and source repository. Limit environment
  exposure and use a managed secret mechanism where available.
* Publish only ports that clients need. Put databases and internal services
  on a private container network rather than publishing their ports to every
  host interface.
* Use read-only filesystems or bounded writable mounts when the application
  supports them, and set CPU and memory limits for shared hosts.

Compose service names provide DNS on a shared Compose network. This is useful
for application-to-database traffic, but a container network is not a
replacement for host firewall rules or cloud network policy.

Docker Alternatives
-------------------

.. list-table:: Tools that can replace or complement parts of a Docker workflow
   :header-rows: 1
   :widths: 20 38 42

   * - Tool
     - Role
     - How it relates to Docker
   * - Podman
     - Container engine and CLI, commonly used rootless on Linux.
     - Many commands and image formats are familiar, but daemon, networking, and compatibility details differ.
   * - containerd
     - Container runtime used by Kubernetes and other systems.
     - It runs containers but is not a drop-in Docker CLI or desktop environment.
   * - Buildah
     - Tool for building OCI container images.
     - It can build images without using a Docker daemon.
   * - Kubernetes
     - Orchestrates containerized workloads across cluster nodes.
     - It schedules and manages workloads rather than replacing local image building by itself.

Compare the required image format, build workflow, Compose support, rootless
behavior, registry, platform support, and operational ownership before
switching tools. Docker Compose and another engine's compose implementation
may not support identical options.

Useful Maintenance Commands
---------------------------

Remove unused containers, networks, images, and build cache:

.. warning::

    Review the objects reported by Docker before confirming. Pruned objects
    may be required by stopped workloads and are not recoverable through
    Docker.

.. code-block:: bash

    docker system prune

Show image history:

.. code-block:: bash

    docker history myapp:latest

Inspect a container or image in JSON format:

.. code-block:: bash

    docker inspect web

Best Practices
--------------

Keep images small by using minimal base images and cleaning up build artifacts.

Use ``.dockerignore`` to avoid copying unnecessary files into build contexts.

Prefer pinned image tags instead of ``latest`` for reproducible deployments.

Run one main process per container when possible.

Store persistent data in volumes instead of inside the container filesystem.

For image scanning, artifact signing, and secure release promotion, see
:doc:`DevSecOps and Software Supply Chain Security <security>`.
