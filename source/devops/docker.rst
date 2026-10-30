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

Download an image from Docker Hub. The ``latest`` tag is used here for a quick
demonstration; use an explicit version tag for repeatable builds or a digest
when you need an immutable image identity:

.. code-block:: bash

    docker pull nginx:latest

Run a container in detached mode and expose its port on the local machine:

.. code-block:: bash

    docker run -d --name web -p 127.0.0.1:8080:80 nginx:latest

The ``127.0.0.1`` prefix limits this published port to the host itself. Without
an explicit host address, Docker publishes the port on all host interfaces by
default.

List running containers:

.. code-block:: bash

    docker ps

List all containers, including stopped ones:

.. code-block:: bash

    docker ps -a

View recent logs or follow new output:

.. code-block:: bash

    docker logs --tail 100 web
    docker logs --follow web

Open a shell inside a running container:

.. code-block:: bash

    docker exec -it web /bin/sh

Inspect the container's configuration, including mounts and network details:

.. code-block:: bash

    docker inspect web

Run a temporary interactive Ubuntu shell with the current directory mounted at
``/workspace``:

.. code-block:: bash

    docker run --rm -it \
        -v "$PWD:/workspace" \
        -w /workspace \
        ubuntu:22.04 bash

The ``docker run`` command creates and starts a container. Stop, start, restart,
and remove it with:

.. code-block:: bash

    docker stop web
    docker start web
    docker restart web
    docker rm web

``docker rm`` removes a stopped container. It does not remove a named volume
attached to that container.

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

Common instructions include:

.. list-table:: Common Dockerfile instructions
   :header-rows: 1
   :widths: 18 82

   * - Instruction
     - Purpose
   * - ``FROM``
     - Select a base image or name a build stage.
   * - ``WORKDIR``
     - Set the working directory for later instructions.
   * - ``COPY``
     - Copy files from the build context or another stage into the image.
   * - ``RUN``
     - Execute a command while building the image.
   * - ``ENV``
     - Set a default environment variable in the image. Do not use it to store secrets.
   * - ``EXPOSE``
     - Document a port the application listens on; it does not publish the port.
   * - ``CMD``
     - Set the default command or arguments used when the container starts.
   * - ``ENTRYPOINT``
     - Set the executable the container starts with; ``CMD`` can provide its default arguments.

Keep the build context small. The final ``.`` in ``docker build`` names the
context sent to the builder. A ``.dockerignore`` file at the context root
excludes files that the build does not need:

.. code-block:: text

    .git/
    .venv/
    __pycache__/
    *.py[cod]
    .env
    .env.*
    !.env.example

Keep credentials and local runtime data out of the build context. See Docker's
`build context and ignore-file documentation <https://docs.docker.com/build/concepts/context/>`__.

Build the image:

.. code-block:: bash

    docker build -t myapp:1.0.0 .

Run the image:

.. code-block:: bash

    docker run --rm myapp:1.0.0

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
source files so a small code change can reuse dependency layers. See Docker's
`build cache guidance <https://docs.docker.com/build/cache/optimize/>`__.

Multi-stage builds use separate ``FROM`` stages for building and running an
application. Copy only the required build output into the final stage so
compilers and other build tools do not ship in the runtime image. This example
assumes a frontend project with a lock file and a build script that writes
static files to ``dist/``:

.. code-block:: dockerfile

    FROM node:24-alpine AS build
    WORKDIR /app
    COPY package*.json ./
    RUN npm ci
    COPY . .
    RUN npm run build

    FROM nginx:alpine
    COPY --from=build /app/dist/ /usr/share/nginx/html/

Adjust the output path and runtime image to match the application. For the
full instruction syntax, see the `Dockerfile reference <https://docs.docker.com/reference/dockerfile/>`__.

Inspect the layers and size of an image:

.. code-block:: bash

    docker image history myapp:1.0.0
    docker image inspect myapp:1.0.0

List local images, add a registry tag, and push an image to a registry.
Replace the example registry and namespace with ones you own:

.. code-block:: bash

    docker image ls
    docker image tag myapp:1.0.0 registry.example.com/team/myapp:1.0.0
    docker login registry.example.com
    docker image push registry.example.com/team/myapp:1.0.0

Authenticate with ``docker login`` before pushing. Registry providers include
Docker Hub and private registries such as Amazon ECR, Azure Container Registry,
and GitHub Container Registry. Tags can be changed to refer to a different
image; deploy by digest when you need an immutable image identity. See Docker's
`image tagging <https://docs.docker.com/reference/cli/docker/image/tag/>`__ and
`image push <https://docs.docker.com/reference/cli/docker/image/push/>`__ references.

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
          - "127.0.0.1:8000:8000"
        depends_on:
          db:
            condition: service_healthy

      db:
        image: postgres:16
        environment:
          POSTGRES_DB: appdb
          POSTGRES_USER: appuser
          POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD}
        volumes:
          - postgres_data:/var/lib/postgresql/data
        healthcheck:
          test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
          interval: 5s
          timeout: 3s
          retries: 10

    volumes:
      postgres_data:

Set ``POSTGRES_PASSWORD`` in your local environment or an uncommitted Compose
``.env`` file before starting this example. The database health check lets
Compose wait for PostgreSQL to accept connections before starting ``web``.
Short-form ``depends_on`` only sets startup order; it does not wait for
readiness. Applications should still retry initial connections with a bounded
timeout because dependencies can become unavailable after startup. Compose
starts both services on a project network, so ``web`` can connect to the
database using the service name ``db``. The port mapping is
bound to the local machine; remove ``127.0.0.1`` only when remote clients need
to reach the service. See Docker's
`Compose startup-order guide <https://docs.docker.com/compose/how-tos/startup-order/>`__.

Start the stack:

.. code-block:: bash

    docker compose up -d

Rebuild changed images, inspect services, follow logs, and open a shell in a
service container with:

.. code-block:: bash

    docker compose up -d --build
    docker compose ps
    docker compose logs --follow web
    docker compose exec web /bin/sh

Stop the stack:

.. code-block:: bash

    docker compose down

``docker compose down`` keeps named volumes. Adding ``--volumes`` removes the
Compose project's named and anonymous volumes, including persisted database
data. Back up required data before using that option.

Persistent Storage and Volume Backups
-------------------------------------

Choose a storage mount based on how the data is used:

.. list-table:: Docker storage mounts
   :header-rows: 1
   :widths: 18 42 40

   * - Mount type
     - Use
     - Data lifetime
   * - Named volume
     - Docker-managed persistent application data, such as a database data directory.
     - Remains after a container is removed; remove it explicitly when no longer needed.
   * - Bind mount
     - Share a specific host file or directory with a container, often for local development.
     - Stored at the host path and accessible to host processes.
   * - ``tmpfs`` mount
     - Temporary data that should stay in memory on a supported Linux host.
     - Discarded when the container stops; not persisted to disk by Docker.

Create and inspect a named volume, then mount it into a container:

.. code-block:: bash

    docker volume create app_data
    docker volume ls
    docker volume inspect app_data
    docker run --rm --mount type=volume,src=app_data,dst=/data ubuntu:22.04 ls -la /data

For development, mount the current host directory into a container. Use a
read-only bind mount when the container only needs to read the files:

.. code-block:: bash

    docker run --rm \
        --mount type=bind,src="$PWD",dst=/workspace,readonly \
        ubuntu:22.04 ls -la /workspace

Back up an existing named volume to a file in ``./backups``. Replace
``app_data`` with the volume used by the application. Stop the workload cleanly
or use its consistent-snapshot procedure before copying the data:

.. code-block:: bash

    mkdir -p "$PWD/backups"
    docker run --rm \
        --mount type=volume,src=app_data,dst=/data,readonly \
        --mount type=bind,src="$PWD/backups",dst=/backup \
        ubuntu:22.04 \
        tar -C /data -czf /backup/app_data.tar.gz .

Restore into a new, empty volume, inspect the restored files, then point the
application at that volume. Verify that the application can read and write the
restored data before directing production traffic to it:

.. code-block:: bash

    docker volume create app_data_restore
    docker run --rm \
        --mount type=volume,src=app_data_restore,dst=/data \
        --mount type=bind,src="$PWD/backups",dst=/backup,readonly \
        ubuntu:22.04 \
        tar -C /data -xzf /backup/app_data.tar.gz
    docker run --rm \
        --mount type=volume,src=app_data_restore,dst=/data,readonly \
        ubuntu:22.04 ls -la /data

For databases, use the database's native backup and restore tools or a
documented consistent-snapshot procedure. A file-level copy of a live database
directory may not be recoverable. Docker's
`storage documentation <https://docs.docker.com/engine/storage/>`__ describes
volume, bind, and ``tmpfs`` mounts.

Container Networks
------------------

Docker provides network drivers for different connection boundaries:

.. list-table:: Common Docker network drivers
   :header-rows: 1
   :widths: 18 82

   * - Driver
     - Use
   * - ``bridge``
     - Connect containers on one Docker host. User-defined bridge networks provide DNS by container name.
   * - ``host``
     - Share the host network directly; this removes network isolation and has platform-specific support.
   * - ``none``
     - Disable external networking for the container.
   * - ``overlay``
     - Connect Docker workloads across hosts, commonly with Swarm.
   * - ``macvlan``
     - Give a container its own MAC address so it can appear directly on a physical network.

Create a user-defined bridge and attach a container to it:

.. code-block:: bash

    docker network create app_net
    docker run -d --name web --network app_net nginx:alpine
    docker network inspect app_net

Containers attached to the same user-defined bridge can resolve each other by
container name. Compose creates a project network automatically and provides
service-name DNS there. Use published ports (``-p``) for clients outside the
container network. See Docker's
`network driver guide <https://docs.docker.com/engine/network/drivers/>`__.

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
* Keep secrets outside the image and source repository. Environment variables
  can be visible through container metadata and process inspection; prefer a
  secret manager or runtime secret mount when available.
* Publish only ports that clients need. Put databases and internal services
  on a private container network rather than publishing their ports to every
  host interface.
* Use read-only filesystems or bounded writable mounts when the application
  supports them, and set CPU and memory limits for shared hosts.

Network isolation is one control in a broader security design. Apply host
firewall and cloud network policies where workloads need additional boundaries.

Useful runtime restrictions include:

.. list-table:: Runtime security options
   :header-rows: 1
   :widths: 30 70

   * - Option
     - Effect
   * - ``--read-only``
     - Make the container's root filesystem read-only; add explicit writable mounts for paths the application needs.
   * - ``--cap-drop=ALL``
     - Drop Linux capabilities, then add back only those the application requires.
   * - ``--memory=512m``
     - Set a memory limit. Choose a value that allows the workload and its startup peak to succeed.
   * - ``--cpus=1``
     - Limit CPU time available to the container.
   * - ``--network app_net``
     - Attach the container only to the named Docker network; this does not replace host or cloud firewall rules.

Where Docker Scout is available, scan a built image before release:

.. code-block:: bash

    docker scout cves myapp:1.0.0

Use scan results to prioritize fixes and rebuild from updated dependencies and
base images. A scan is a point-in-time check, not a guarantee that an image is
secure. See the `Docker Scout vulnerability command reference <https://docs.docker.com/reference/cli/docker/scout/cves/>`__.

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

Best Practices
--------------

* Use maintained base images, keep the build context small, and rebuild images
  after updating dependencies and the base image.
* Use explicit image versions for reproducible builds and deploy by digest when
  the exact image identity must not change.
* Run one main application process per container where practical, as a
  non-root user with only the permissions it needs.
* Store durable data in named volumes and test restores; do not rely on a
  container's writable layer for important data.
* Keep internal services on private networks and publish only ports that
  clients need.
* Keep credentials out of Dockerfiles, build arguments, image layers, and
  source control.

For image scanning, artifact signing, and secure release promotion, see
:doc:`DevSecOps and Software Supply Chain Security <security>`.

For the architecture differences between Docker containers and virtual
machines, see :doc:`Virtualization Fundamentals <virtualization/fundamentals>`.
