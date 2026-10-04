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
