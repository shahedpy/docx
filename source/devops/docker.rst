.. _devops-docker:

===============================================
Docker: Containerization and Delivery Handbook
===============================================

.. figure:: assets/docker-vm-vs-container-architecture.svg
   :alt: Architectural comparison between Virtual Machines and Docker Containers showing hypervisor emulation versus shared Linux kernel isolation.
   :align: center
   :width: 100%
   :class: topic-infographic

   Virtual Machines emulate entire hardware stacks with full guest operating systems; Docker containers virtualize at the OS kernel layer using Linux namespaces and control groups (cgroups) for near-instant boot latency and minimal footprint.

Overview
========

Docker is an open-source platform that enables developers to build, package,
ship, and run applications in lightweight, portable, and hermetically isolated
environments called **containers**. A container packages application source
code together with its runtime, system libraries, configuration files, and
dependencies, guaranteeing identical behavior across local workstations,
CI/CD test runners, staging nodes, and enterprise production clusters.

Core Advantages of Containerization
-----------------------------------

* **Lightweight and Fast:** Containers share the host operating system's Linux
  kernel. Unlike virtual machines, there is no hypervisor CPU emulation or guest
  OS boot cycle, enabling processes to start in hundreds of milliseconds with
  minimal memory overhead.
* **Environment Parity ("Runs on My Machine" Eliminated):** The entire execution
  environment is codified. Differences between developer laptops (macOS,
  Windows) and production Linux servers are neutralized.
* **Resource Efficiency and High Density:** Because containers do not replicate
  kernel memory or virtual hardware drivers, dozens or hundreds of container
  instances can run concurrently on a single physical host.
* **Microservices and Cloud Native Ready:** Applications can be decoupled into
  loosely coupled, independently deployable services that communicate across
  internal networks.
* **Rapid CI/CD Pipelines:** Immutable container images can be built once,
  scanned, signed, tested, and promoted across environments without rebuild
  inconsistencies.

Key Terminology
---------------

.. list-table:: Fundamental Docker Concepts
   :header-rows: 1
   :widths: 22 78

   * - Concept
     - Architectural Definition
   * - **Docker Image**
     - A read-only, immutable template built from layered filesystems that defines
       the exact operating system root, runtime binaries, dependencies, and code
       needed to execute an application.
   * - **Docker Container**
     - A runnable, isolated instance of a Docker image. It consists of the
       underlying read-only image layers topped with a transient, writable
       Copy-on-Write (CoW) layer and isolated kernel namespaces.
   * - **Dockerfile**
     - A declarative, text-based manifest containing sequential instructions
       (``FROM``, ``COPY``, ``RUN``, ``CMD``) used to automate image creation.
   * - **Docker Registry**
     - A centralized or distributed storage and distribution service for Docker
       images (e.g., Docker Hub, Amazon ECR, Google Artifact Registry, Harbor).
   * - **Docker Engine**
     - The underlying client-server runtime system installed on the host,
       composed of the Docker CLI, the ``dockerd`` daemon, ``containerd``, and
       the low-level OCI runtime ``runc``.
   * - **Docker Compose**
     - A declarative CLI tool used to define, coordinate, and orchestrate
       multi-container applications, shared networks, and persistent storage
       via a single ``compose.yaml`` manifest.

.. note::

   **Real-World Analogy:**
   Think of a **Virtual Machine** as a detached single-family house: it has its
   own independent foundation, plumbing, heating system, walls, and infrastructure
   (its own guest kernel and OS drivers). A **Docker Container** is like an apartment
   in a modern high-rise: each unit is securely locked, isolated, and private,
   yet all apartments share the same municipal foundation, structural framing,
   and water mains (the shared host Linux kernel).

Virtual Machines vs. Docker Containers
--------------------------------------

.. list-table:: Architectural Tradeoffs: VMs vs. Containers
   :header-rows: 1
   :widths: 18 41 41

   * - Aspect
     - Virtual Machines (VMs)
     - Docker Containers
   * - **Virtualization Layer**
     - Hardware-level via Type 1 or Type 2 Hypervisor (ESXi, KVM, Proxmox).
     - Operating-system-level via Linux kernel namespaces and cgroups.
   * - **Operating System**
     - Complete Guest OS per VM (separate kernel, systemd, drivers).
     - Shares the host operating system kernel directly.
   * - **Storage Footprint**
     - Gigabytes to tens of gigabytes per instance (2 GB – 20 GB).
     - Megabytes to hundreds of megabytes (10 MB – 250 MB).
   * - **Startup Latency**
     - Minutes to boot BIOS, kernel, and system services (30s – 3m).
     - Sub-second (50ms – 500ms); process fork execution.
   * - **Performance Overhead**
     - Moderate overhead due to hypervisor CPU and I/O translation.
     - Near-native bare-metal execution speed with direct syscalls.
   * - **Primary Use Case**
     - Running heterogeneous OSs (e.g., Windows on Linux) or strict hardware-level multi-tenancy.
     - Packaging application microservices, CI/CD runners, and cloud-native workloads.

---

.. _devops-docker-architecture:

Docker Architecture and Engine Internals
========================================

.. figure:: assets/docker-engine-architecture-and-internals.svg
   :alt: Detailed architectural flow of Docker Engine from CLI client through dockerd, containerd, and runc to kernel primitives and container lifecycle states.
   :align: center
   :width: 100%
   :class: topic-infographic

   Docker Engine employs a decoupled client-server architecture: the CLI communicates via Unix Domain Socket or REST API to ``dockerd``, which coordinates image storage and invokes ``containerd`` and ``runc`` to instantiate Linux namespaces and cgroups.

Client-Server Architecture
--------------------------

Docker operates as a distributed client-server application:

1. **Docker Client (CLI):** The command-line interface (``docker run``,
   ``docker build``, ``docker compose``) or programmatic SDK (Python, Go). It
   does not execute containers directly; instead, it formats user commands into
   HTTP REST API payloads.
2. **REST API & Unix Socket:** The client sends requests to the daemon via the
   local Unix Domain Socket located at ``/var/run/docker.sock`` (or over an
   encrypted TLS TCP socket on port ``2376`` for remote hosts).
3. **Docker Daemon (``dockerd``):** The persistent background service that
   listens for API requests, verifies image authenticity, coordinates network
   interfaces, and manages volume storage drivers.
4. **``containerd`` Runtime:** An OCI-compliant core container supervisor that
   manages the complete container lifecycle: pulling and pushing images from
   registries, managing local overlay2 storage snapshots, and executing container
   processes.
5. **``runc`` (OCI Runtime):** A lightweight CLI tool written in Go that acts as
   the low-level reference implementation of the Open Container Initiative (OCI)
   runtime specification. ``runc`` interfaces directly with the Linux kernel to
   instantiate namespaces, apply cgroups limits, pivot the root filesystem, and
   exec the container's PID 1 entrypoint process.

Core Linux Kernel Building Blocks
---------------------------------

Containers are not magical virtual machines; they are standard Linux processes
isolated by two foundational kernel subsystems:

.. list-table:: Linux Namespaces (Process & Resource Isolation)
   :header-rows: 1
   :widths: 18 82

   * - Namespace
     - Isolation Boundary
   * - **PID (Process ID)**
     - Isolates the process ID space. The primary application process inside the
       container sees itself as PID 1, completely shielded from host processes.
   * - **NET (Network)**
     - Virtualizes network controllers, IP routing tables, port bindings, and
       firewall filtering rules. Each container receives its own private ``eth0``
       virtual ethernet interface.
   * - **MNT (Mount)**
     - Isolates filesystem mount points. The container sees only its own root
       filesystem (``/``) provided by image layers and mounted volumes, unable to
       access unmapped host directories.
   * - **UTS (Hostname)**
     - Allows each container to define its own unique hostname and NIS domain
       name independently of the host machine.
   * - **IPC (Inter-Process)**
     - Prevents processes inside a container from accessing POSIX message queues
       or shared memory segments of the host or other containers.
   * - **USER (User IDs)**
     - Maps user and group IDs. An application running as root (UID 0) inside the
       container can be mapped to an unprivileged user (e.g., UID 10001) on the
       host system.

.. list-table:: Linux Control Groups (cgroups v1 / v2 Resource Governance)
   :header-rows: 1
   :widths: 18 82

   * - Resource Controller
     - Enforcement Mechanism
   * - **CPU Controller**
     - Meters and constrains CPU shares and millicore quotas (e.g., ``--cpus=1.5``),
       preventing CPU starvation across multi-tenant workloads.
   * - **Memory Controller**
     - Enforces hard and soft memory allocation caps (e.g., ``--memory=512m``).
       If an application exceeds its limit, the kernel Out-Of-Memory (OOM) killer
       terminates the container process with exit code ``137``.
   * - **blkio Controller**
     - Throttles read and write I/O operations per second (IOPS) and disk bandwidth
       limits for block storage devices.
   * - **pids Controller**
     - Enforces maximum process limits (e.g., ``--pids-limit=100``) to eliminate
       accidental or malicious fork bombs.

Container Lifecycle State Machine
---------------------------------

An individual container progresses through five distinct operational states:

1. **Created:** The container configuration, network endpoint, and writable
   layer have been instantiated on disk, but the primary process has not yet
   spawned (``docker create``).
2. **Running:** The PID 1 process is actively executing inside its isolated
   namespaces and consuming resources governed by cgroups (``docker run`` or
   ``docker start``).
3. **Paused:** The kernel cgroups freezer subsystem suspends all process threads
   in place; execution halts without terminating memory allocations or state
   (``docker pause`` and ``docker unpause``).
4. **Stopped:** The application process has terminated, either cleanly (exit
   code ``0``) or via failure signals (``SIGTERM`` followed by ``SIGKILL``).
   Filesystem modifications remain preserved in the writable layer (``docker stop``).
5. **Removed:** The container metadata, allocated networks, and writable
   overlay2 layer are permanently purged from the host storage (``docker rm``).

---

.. _devops-docker-installation:

Installation and Host Setup
===========================

Ubuntu / Debian Installation
----------------------------

On modern Ubuntu or Debian hosts, install the official upstream Docker Engine
packages rather than outdated distribution forks:

.. code-block:: bash

    # 1. Update package index and install cryptographic prerequisites
    sudo apt-get update
    sudo apt-get install -y ca-certificates curl gnupg

    # 2. Add Docker's official GPG keyring
    sudo install -m 0755 -d /etc/apt/keyrings
    sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
    sudo chmod a+r /etc/apt/keyrings/docker.asc

    # 3. Add the Docker APT repository to system sources
    echo \
      "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu \
      $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
      sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

    # 4. Install Docker Engine, containerd, and Docker Compose plugin
    sudo apt-get update
    sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

CentOS / RHEL / Fedora Installation
-----------------------------------

For Enterprise Linux hosts (CentOS Stream, RHEL, Rocky Linux, AlmaLinux):

.. code-block:: bash

    # Install package utilities and register official repository
    sudo dnf install -y dnf-plugins-core
    sudo dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo

    # Install Docker packages
    sudo dnf install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

    # Enable and start systemd service
    sudo systemctl enable --now docker

Post-Installation: Non-Root User Configuration
----------------------------------------------

By default, the Docker daemon binds to a Unix socket owned by ``root``, requiring
``sudo`` for all CLI interactions. To enable unprivileged developers to manage
containers, add their account to the ``docker`` system group:

.. code-block:: bash

    # Add current user to docker group
    sudo usermod -aG docker $USER

    # Activate group membership in current shell
    newgrp docker

.. warning::

   **Security Implications:** Membership in the ``docker`` group grants
   root-equivalent privileges on the host system. Any user capable of issuing
   ``docker run -v /:/host ubuntu`` can manipulate the host root filesystem,
   edit system authentication files, and escalate privileges. Grant group
   access only to trusted system administrators. For non-root production hosts,
   evaluate **Rootless Docker**.

Verification Commands
---------------------

Confirm that the daemon is active and responsive:

.. code-block:: bash

    # Verify binary versions
    docker --version
    docker compose version

    # Inspect host daemon telemetry and storage driver
    docker info

    # Execute canonical end-to-end verification container
    docker run --rm hello-world

---

.. _devops-docker-commands:

Essential Container Operations
==============================

The following workflow demonstrates the daily container lifecycle:

.. code-block:: bash

    # 1. Pull an official image from Docker Hub
    docker pull nginx:alpine

    # 2. Run a container in detached mode with host port mapping and a custom name
    docker run -d --name web -p 8080:80 --restart unless-stopped nginx:alpine

    # 3. List active running containers
    docker ps

    # 4. List all containers, including stopped and failed instances
    docker ps -a

    # 5. Tail real-time streaming application logs
    docker logs -f --tail 100 web

    # 6. Inspect container metadata, IP assignment, and volume mounts
    docker inspect web

    # 7. Execute an interactive shell inside the running container
    docker exec -it web /bin/sh

    # 8. Monitor real-time resource utilization (CPU, memory RSS, network I/O)
    docker stats --no-stream

    # 9. Stop, restart, and cleanly remove the container
    docker stop web
    docker start web
    docker rm -f web

.. list-table:: Core Docker CLI Cheat Sheet
   :header-rows: 1
   :widths: 28 42 30

   * - Command
     - Purpose
     - Typical Example
   * - ``docker run [options] <img >``
     - Create and start a container in one step
     - ``docker run -d -p 80:80 nginx``
   * - ``docker ps [-a]``
     - List running [or all] containers
     - ``docker ps -a``
   * - ``docker logs [-f] <id|name>``
     - View standard output and error streams
     - ``docker logs --tail 50 -f web``
   * - ``docker exec -it <id> <cmd>``
     - Run a command inside an active container
     - ``docker exec -it web /bin/sh``
   * - ``docker stop / start <id>``
     - Stop or resume container processes
     - ``docker stop web``
   * - ``docker rm [-f] <id>``
     - Remove stopped [or force running] container
     - ``docker rm web``
   * - ``docker rmi <img >``
     - Delete a local image from disk cache
     - ``docker rmi nginx:alpine``
   * - ``docker system prune [-a]``
     - Purge stopped containers, dangling images, nets
     - ``docker system prune -a --volumes``

---

.. _devops-docker-images:

Docker Images and Layered Architecture
======================================

.. figure:: assets/docker-image-layers-and-lifecycle.svg
   :alt: Diagram illustrating Docker image layered architecture stacked via UnionFS with a top Copy-on-Write layer alongside the Build, Tag, Push, Pull, and Run lifecycle.
   :align: center
   :width: 100%
   :class: topic-infographic

   Docker images consist of stacked, immutable, content-addressable filesystem layers unified via ``overlay2``; containers instantiate a thin, transient Read/Write layer on top using Copy-on-Write (CoW) semantics.

Union File System (UnionFS) and Layering
----------------------------------------

A Docker image is not a single monolithic archive. Instead, it is constructed
from a series of read-only layers stacked on top of each other using the Linux
``overlay2`` storage driver:

* **LowerDir (Read-Only Image Layers):** Each instruction in a Dockerfile
  (``FROM``, ``RUN``, ``COPY``) produces a distinct, immutable filesystem diff
  identified by a unique SHA-256 hash. These layers are shared across multiple
  images on the same host, drastically reducing disk consumption.
* **UpperDir (Container Writable Layer):** When a container is launched via
  ``docker run``, Docker Engine allocates a thin, transient read/write layer on
  top of the stack.
* **Copy-on-Write (CoW) Semantics:** When an application modifies an existing
  file originating from a lower read-only layer, Docker copies the file upward
  into the container's writable layer before executing the write. The original
  image layer remains unaltered.

Image Lifecycle Pipeline
------------------------

1. **Build:** ``docker build`` parses the Dockerfile, checks local layer caches,
   and compiles an immutable image snapshot.
2. **Tag:** ``docker tag`` attaches semantic repository names and version strings
   (e.g., ``registry.example.com/team/api:1.4.0``) to the image ID.
3. **Push:** ``docker push`` uploads unique image layers to a centralized registry.
   Layers already present on the registry are skipped automatically.
4. **Pull:** ``docker pull`` fetches missing layers from the registry onto a target
   server.
5. **Run:** ``docker run`` unpacks the layered filesystem and launches the isolated
   application process.

Image Tagging and Semantic Versioning
-------------------------------------

An image tag provides a human-readable pointer to an immutable image ID:

.. code-block:: text

    registry.example.com/organization/repository:tag
    \__________________/ \__________/ \________/ \_/
             |                 |           |      |
      Registry Host        Namespace    Image Name Tag (Version)

* **Avoid ``:latest`` in Production:** The ``:latest`` tag is a default mutable
  pointer that automatically updates whenever a new build is pushed without an
  explicit tag. Relying on ``:latest`` causes non-deterministic deployments and
  rollback failures.
* **Use Semantic Versioning:** Tag builds with explicit versions
  (e.g., ``myapp:1.2.0``) and Git commit hashes (e.g., ``myapp:git-4a8bc3d``).
* **Deploy by Content Digest:** For guaranteed immutability in production
  clusters, reference images by their cryptographic SHA256 digest:

.. code-block:: bash

    docker pull nginx@sha256:4c0fdaa8b634171926c2bd0400027f674318a3ddb050f44358649f56fb510cc5

---

.. _devops-dockerfile:

Dockerfile Authoring and Instruction Mechanics
==============================================

.. figure:: assets/docker-dockerfile-instruction-flow.svg
   :alt: Step-by-step Dockerfile instruction execution flow, cache invalidation sequence, and RUN vs CMD vs ENTRYPOINT decision matrix.
   :align: center
   :width: 100%
   :class: topic-infographic

   Dockerfile instructions execute sequentially; ordering commands from least-frequently changing dependencies to frequently changing source code preserves the build cache, while combining ENTRYPOINT and CMD provides robust container interfaces.

Instruction Reference and Build Cache Optimization
--------------------------------------------------

During ``docker build``, the engine evaluates instructions in order. If an
instruction and its inputs (files copied or command strings) match a previously
cached layer, Docker reuses the existing layer (``CACHE HIT``). However, the
moment a change is detected, that instruction and **all subsequent instructions**
are invalidated and must re-execute.

.. list-table:: Essential Dockerfile Instructions
   :header-rows: 1
   :widths: 18 82

   * - Instruction
     - Purpose and Operational Guidance
   * - ``FROM``
     - Declares the base image (e.g., ``node:20-alpine``). Must be the first instruction.
   * - ``WORKDIR``
     - Sets the active working directory for subsequent instructions. Creates the path if missing.
   * - ``COPY``
     - Copies files from the build context into the image. Prefer over ``ADD``.
   * - ``ADD``
     - Like ``COPY``, but automatically unpacks local ``.tar.gz`` archives and fetches remote URLs. Use sparingly.
   * - ``RUN``
     - Executes commands at **build time** to install packages or compile code; produces a new cached layer.
   * - ``ENV``
     - Defines environment variables persistent in both build steps and runtime containers.
   * - ``EXPOSE``
     - Informs readers and tools which port the container application listens on; does not publish the port.
   * - ``USER``
     - Specifies the non-root user account (UID) used to run subsequent instructions and the final runtime process.
   * - ``CMD``
     - Specifies the default command or arguments at **container start time**; easily overridden via CLI.
   * - ``ENTRYPOINT``
     - Configures the container to run as a dedicated executable binary; arguments cannot be easily overridden.

RUN vs. CMD vs. ENTRYPOINT Decision Matrix
------------------------------------------

.. list-table:: RUN vs. CMD vs. ENTRYPOINT Comparison
   :header-rows: 1
   :widths: 16 28 28 28

   * - Aspect
     - ``RUN``
     - ``CMD``
     - ``ENTRYPOINT``
   * - **Execution Phase**
     - Build time (during ``docker build``).
     - Container runtime (during ``docker run``).
     - Container runtime (during ``docker run``).
   * - **Purpose**
     - Installs software packages, builds binaries, creates users.
     - Provides default command or default arguments.
     - Declares the fixed executable binary of the container.
   * - **Layer Impact**
     - Commits a new read-only image layer to disk.
     - Adds runtime configuration metadata (zero disk footprint).
     - Adds runtime configuration metadata (zero disk footprint).
   * - **Override Ability**
     - Cannot be overridden (already executed at build).
     - Easily overridden by appending CLI args: ``docker run myapp sh``.
     - Not easily overridden (requires ``--entrypoint`` flag).

.. tip::

   **The Canonical Exec Pattern:**
   Always use the **exec form** (JSON array: ``["executable", "param1"]``) rather
   than shell form (``executable param1``). Shell form prepends ``/bin/sh -c``,
   preventing operating system signals like ``SIGTERM`` from reaching your
   application, causing ungraceful 10-second shutdown timeouts.

   Combine ``ENTRYPOINT`` and ``CMD`` for flexible containers:

   .. code-block:: dockerfile

       ENTRYPOINT ["node"]
       CMD ["server.js"]

   Running ``docker run myapp`` executes ``node server.js``, while running
   ``docker run myapp test.js`` executes ``node test.js``.

Context Management with ``.dockerignore``
-----------------------------------------

When you run ``docker build .``, the CLI sends the entire directory contents
(the "build context") across the Unix socket to the daemon. An unfiltered build
context uploads gigabytes of unnecessary data, slows builds, and leaks secrets.

Always include a strict ``.dockerignore`` file at the repository root:

.. code-block:: text

    # Version control and local environments
    .git/
    .gitignore
    .env
    .env.*
    !.env.example

    # Dependencies and build caches
    node_modules/
    __pycache__/
    *.py[cod]
    .venv/
    target/
    dist/

    # Logs, diagnostics, and documentation
    *.log
    .DS_Store
    README.md
    docs/

---

.. _devops-docker-multistage:

Multi-Stage Builds and Image Optimization
=========================================

.. figure:: assets/docker-multistage-build-optimization.svg
   :alt: Architectural comparison between single-stage builds bundling heavy compilers and multi-stage builds copying only lean artifacts into minimal runtime images.
   :align: center
   :width: 100%
   :class: topic-infographic

   Multi-stage builds decouple the heavy compilation toolchain (Maven, Node SDK, Go compiler) from the final shipping image, reducing image sizes by 70% to 90% and eliminating build-time CVE vulnerabilities from production.

Single-Stage vs. Multi-Stage Contrast
-------------------------------------

* **Single-Stage Build (Anti-Pattern):** Compiling a Java Spring Boot application
  in a single image requires JDK compilers, Maven or Gradle tools, Git, source
  code, and caches. The resulting production image weighs over **850 MB** and
  ships hundreds of unnecessary binaries that expand the vulnerability attack
  surface.
* **Multi-Stage Build (Best Practice):** Uses separate ``FROM`` stages. Stage 1
  compiles the application into a standalone JAR or binary artifact. Stage 2
  instantiates a clean, minimal Alpine or Distroless JRE image and copies **only
  the compiled artifact** via ``COPY --from=build``. The resulting image drops
  to **~180 MB** and contains zero compiler tools.

Practical Multi-Stage Dockerfile Examples
-----------------------------------------

Java Spring Boot Application:

.. code-block:: dockerfile

    # Stage 1: Build & Package
    FROM maven:3.9-eclipse-temurin-17 AS builder
    WORKDIR /app
    COPY pom.xml .
    # Fetch dependencies in a dedicated cached layer
    RUN mvn dependency:go-offline -B
    COPY src ./src
    RUN mvn clean package -DskipTests

    # Stage 2: Minimal Production Runtime
    FROM eclipse-temurin:17-jre-alpine
    WORKDIR /app
    # Create non-root user
    RUN addgroup -S appgroup && adduser -S appuser -G appgroup
    USER appuser
    # Copy ONLY the compiled jar from builder stage
    COPY --from=builder /app/target/*.jar app.jar
    EXPOSE 8080
    ENTRYPOINT ["java", "-jar", "app.jar"]

Go Static Binary (Scratch Base):

.. code-block:: dockerfile

    # Stage 1: Compile statically linked binary
    FROM golang:1.22-alpine AS builder
    WORKDIR /src
    COPY go.mod go.sum ./
    RUN go mod download
    COPY . .
    RUN CGO_ENABLED=0 GOOS=linux go build -ldflags="-s -w" -o /bin/server .

    # Stage 2: Ultra-lean scratch image (< 20 MB)
    FROM scratch
    COPY --from=builder /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/
    COPY --from=builder /bin/server /bin/server
    EXPOSE 8080
    ENTRYPOINT ["/bin/server"]

Node.js Frontend to Static Nginx:

.. code-block:: dockerfile

    # Stage 1: Build React/Vue assets
    FROM node:20-alpine AS builder
    WORKDIR /app
    COPY package*.json ./
    RUN npm ci
    COPY . .
    RUN npm run build

    # Stage 2: Serve via high-performance Nginx
    FROM nginx:alpine
    COPY --from=builder /app/dist /usr/share/nginx/html
    COPY nginx.conf /etc/nginx/conf.d/default.conf
    EXPOSE 80
    CMD ["nginx", "-g", "daemon off;"]

Enterprise Image Optimization Rules
-----------------------------------

1. **Use Minimal Base Images:** Default to ``alpine``, ``slim``, or Google's
   ``distroless`` images instead of full OS distros like ``ubuntu:latest``.
2. **Combine Related ``RUN`` Instructions:** Each ``RUN`` creates an immutable
   layer. Combine commands with ``&&`` and clean package caches within the same
   layer to prevent caching unneeded tarballs:

   .. code-block:: dockerfile

       RUN apt-get update && apt-get install -y --no-install-recommends \
           curl \
           ca-certificates \
        && apt-get clean \
        && rm -rf /var/lib/apt/lists/*

3. **Install Production-Only Dependencies:** For Node.js, run
   ``npm ci --omit=dev``; for Python, run ``pip install --no-cache-dir``.
4. **Order by Change Frequency:** Place system package updates and manifest
   copies at the top; copy application source code near the bottom.

---

.. _devops-docker-storage:

Persistent Storage and Volume Backups
=====================================

.. figure:: assets/docker-storage-volumes-bind-mounts.svg
   :alt: Visual diagram contrasting Named Volumes, Bind Mounts, and tmpfs mounts with ephemeral storage and showing containerized backup tar workflows.
   :align: center
   :width: 100%
   :class: topic-infographic

   Docker provides three storage paradigms: Named Volumes (managed by Docker for persistent databases), Bind Mounts (mapping host directories for development), and tmpfs (in-memory RAM storage for sensitive ephemeral data).

Storage Paradigms Compared
--------------------------

.. list-table:: Docker Storage Options
   :header-rows: 1
   :widths: 18 30 26 26

   * - Mount Type
     - Host Location
     - Lifecycle & Durability
     - Primary Use Cases
   * - **Named Volume**
     - Managed by Docker in ``/var/lib/docker/volumes/``.
     - Completely independent of containers. Data persists permanently until explicit deletion.
     - Production databases (PostgreSQL, MySQL), message queues, stateful application data.
   * - **Bind Mount**
     - Any path on the host system (e.g., ``/home/user/app``).
     - Controlled by host OS filesystem permissions. Accessible directly by host tools.
     - Local development hot-reloading (mounting code), static configuration files.
   * - **``tmpfs`` Mount**
     - Host system RAM and swap; never written to physical disk.
     - Strictly ephemeral; permanently wiped whenever the container terminates.
     - Sensitive tokens, decryption keys, high-throughput session state, temporary caches.

CLI Mount Syntax: Modern ``--mount`` vs. Legacy ``-v``
------------------------------------------------------

Prefer the modern, explicit ``--mount`` syntax:

.. code-block:: bash

    # 1. Mount a persistent Named Volume into PostgreSQL
    docker volume create pg_data
    docker run -d --name db \
      --mount type=volume,src=pg_data,dst=/var/lib/postgresql/data \
      -e POSTGRES_PASSWORD=secret \
      postgres:16-alpine

    # 2. Bind-mount current directory into Node container with read-only flag
    docker run -d --name dev_app \
      --mount type=bind,src="$PWD",dst=/app,readonly \
      -p 3000:3000 \
      node:20-alpine

    # 3. Mount an in-memory tmpfs buffer for temporary cache files
    docker run -d --name secure_worker \
      --mount type=tmpfs,dst=/tmp/cache,tmpfs-size=64m \
      worker:1.0

Volume Operations and Backup Workflows
--------------------------------------

Manage Docker volumes directly:

.. code-block:: bash

    # List and inspect volumes
    docker volume ls
    docker volume inspect pg_data

    # Remove unused dangling volumes
    docker volume prune

Containerized Volume Backup and Restore
---------------------------------------

Because Named Volumes reside in Docker-managed host paths, back them up cleanly
using a transient container without installing host plugins:

.. code-block:: bash

    # BACKUP: Stream volume contents into a compressed tarball in current directory
    docker run --rm \
      --mount type=volume,src=pg_data,dst=/data,readonly \
      --mount type=bind,src="$PWD",dst=/backup \
      ubuntu:22.04 \
      tar czf /backup/pg_data_backup.tar.gz -C /data .

    # RESTORE: Extract tar archive into a newly created target volume
    docker volume create pg_data_restored
    docker run --rm \
      --mount type=volume,src=pg_data_restored,dst=/data \
      --mount type=bind,src="$PWD",dst=/backup,readonly \
      ubuntu:22.04 \
      tar xzf /backup/pg_data_backup.tar.gz -C /data

.. caution::

   **Database Backup Consistency:** A raw filesystem copy of a live database
   data directory can result in inconsistent or corrupt tables. For production
   PostgreSQL or MySQL, use native snapshotting tools like ``pg_dump`` or
   ``mysqldump`` before performing volume backups.

---

.. _devops-docker-networking:

Container Networks and Service Discovery
========================================

.. figure:: assets/docker-networking-drivers-topology.svg
   :alt: Network topology diagram showing Bridge, Host, None, and Overlay network drivers alongside port mapping mechanics.
   :align: center
   :width: 100%
   :class: topic-infographic

   Docker network drivers configure virtual ethernet pairs, bridge interfaces, and iptables rules; user-defined bridge networks provide automatic container-name DNS resolution.

Network Drivers Overview
------------------------

.. list-table:: Docker Network Drivers
   :header-rows: 1
   :widths: 16 42 42

   * - Driver
     - Architectural Mechanism
     - Typical Operational Use Case
   * - **``bridge``**
     - Default driver on Linux. Allocates a software bridge (``docker0`` or custom) and virtual ethernet (``veth``) pairs.
     - Single-host communication; isolated multi-tier stacks (frontend + backend + db).
   * - **``host``**
     - Bypasses network namespace isolation; container attaches directly to the host's physical network interface.
     - High-performance, low-latency applications where NAT translation overhead cannot be tolerated.
   * - **``none``**
     - Closes all external network interfaces; attaches only the loopback device (``127.0.0.1``).
     - Air-gapped batch jobs, sensitive encryption routines, isolated computational tasks.
   * - **``overlay``**
     - Uses VXLAN encapsulation to establish a virtual mesh network spanning multiple physical Docker hosts.
     - Multi-node clustering, Docker Swarm services, and distributed microservices.
   * - **``macvlan``**
     - Assigns a unique physical MAC address to the container, making it appear as a physical device on the LAN.
     - Legacy enterprise applications requiring direct physical network routing and monitoring.

User-Defined Bridges and DNS Resolution
---------------------------------------

While Docker includes a default bridge network (named ``bridge``), **never use it
for production multi-container stacks**. Containers on the default bridge can
communicate only via unstable IP addresses.

In contrast, **user-defined custom bridge networks** provide built-in DNS
resolution: containers reach each other by container name or network alias:

.. code-block:: bash

    # 1. Create an isolated custom bridge network
    docker network create app_net

    # 2. Attach database container to the network
    docker run -d --name db --network app_net postgres:16-alpine

    # 3. Attach backend application to the same network
    docker run -d --name backend --network app_net -p 8080:8080 myapi:1.0

    # Inside 'backend', PostgreSQL is reachable via standard DNS hostname 'db':
    # connection string: postgres://user:pass@db:5432/appdb

Port Mapping Mechanics (``-p``)
-------------------------------

When you pass ``-p 8080:80``, Docker:

1. Modifies Linux kernel ``iptables`` ``PREROUTING`` NAT rules on the host.
2. Spawns an internal ``docker-proxy`` process to forward packets from host port
   ``8080`` across the virtual bridge interface into the container's private
   port ``80``.
3. To prevent exposing ports to public networks accidentally, bind explicitly to
   localhost: ``-p 127.0.0.1:8080:80``.

---

.. _devops-docker-compose:

Docker Compose Multi-Service Stacks
===================================

.. figure:: assets/docker-compose-multi-service-architecture.svg
   :alt: Multi-service Docker Compose architecture diagram showing YAML stack configuration, healthcheck gating, isolated project networking, and persistent storage.
   :align: center
   :width: 100%
   :class: topic-infographic

   Docker Compose orchestrates multi-container applications from a single declarative manifest; healthcheck synchronization prevents dependent web services from crashing before database initialization finishes.

Multi-Service Architecture Specification
----------------------------------------

Docker Compose coordinates services, networks, volumes, and secrets through a
declarative manifest named ``compose.yaml``:

.. code-block:: yaml

    services:
      web:
        build:
          context: .
          dockerfile: Dockerfile
        ports:
          - "127.0.0.1:8000:8000"
        environment:
          - DATABASE_URL=postgres://appuser:${DB_PASSWORD}@db:5432/appdb
          - REDIS_URL=redis://cache:6379/0
        depends_on:
          db:
            condition: service_healthy
          cache:
            condition: service_started
        restart: unless-stopped

      db:
        image: postgres:16-alpine
        environment:
          POSTGRES_DB: appdb
          POSTGRES_USER: appuser
          POSTGRES_PASSWORD: ${DB_PASSWORD:?Set DB_PASSWORD in .env}
        volumes:
          - pg_data:/var/lib/postgresql/data
        healthcheck:
          test: ["CMD-SHELL", "pg_isready -U appuser -d appdb"]
          interval: 5s
          timeout: 3s
          retries: 5
        restart: unless-stopped

      cache:
        image: redis:7-alpine
        restart: unless-stopped

    volumes:
      pg_data:

Service Readiness vs. Startup Ordering
--------------------------------------

A frequent multi-container failure occurs when the ``web`` service launches,
attempts to connect to PostgreSQL, and crashes immediately because PostgreSQL is
still initializing database files.

Standard ``depends_on: [db]`` only guarantees that the database container
process has started; it **does not wait for database readiness**. Always
configure a ``healthcheck`` on backend datastores and declare:

.. code-block:: yaml

    depends_on:
      db:
        condition: service_healthy

Compose Command Workflow
------------------------

.. code-block:: bash

    # Launch complete multi-service stack in background
    docker compose up -d

    # Rebuild modified application images before launching
    docker compose up -d --build

    # View live aggregated logs from all services
    docker compose logs -f web

    # Inspect healthcheck status and active services
    docker compose ps

    # Execute a diagnostic shell inside a service container
    docker compose exec db sh

    # Stop and tear down the stack (volumes preserved)
    docker compose down

    # Tear down stack AND permanently destroy persistent volumes
    docker compose down --volumes

---

.. _devops-docker-security:

Container Security and Hardening
================================

.. figure:: assets/docker-security-defense-in-depth.svg
   :alt: Concentric defense-in-depth security model for containers spanning image hardening, vulnerability scanning, non-root user execution, and Linux kernel restrictions.
   :align: center
   :width: 100%
   :class: topic-infographic

   Defense-in-depth container security combines supply-chain image scanning with runtime execution controls: non-root users, capability dropping, read-only filesystems, and resource constraints.

Threat Model and Common Security Risks
--------------------------------------

Because all containers share the host Linux kernel, container security is
governed by containment isolation:

* **Running as Root (UID 0):** By default, containers execute as ``root``. If an
  attacker exploits an application vulnerability or kernel bug, they possess
  root privileges on the host kernel.
* **Vulnerable Dependencies (CVEs):** Outdated base images ship unpatched
  system libraries susceptible to known remote code execution (RCE) exploits.
* **Leaked Credentials:** Hardcoding API tokens or private keys in Dockerfiles
  permanently records sensitive data in publicly accessible image layer history.
* **Container Breakouts:** Excessive Linux capabilities (such as ``CAP_SYS_ADMIN``)
  enable attackers to escape container namespaces and compromise the host node.

Non-Root User Implementation
----------------------------

Always create a dedicated, unprivileged user and group inside your Dockerfile:

.. code-block:: dockerfile

    FROM node:20-alpine
    WORKDIR /app

    # Create explicit unprivileged user and group
    RUN addgroup -S appgroup && adduser -S appuser -G appgroup

    COPY package*.json ./
    RUN npm ci --omit=dev

    # Transfer file ownership
    COPY --chown=appuser:appgroup . .

    # Switch execution context away from root
    USER appuser

    EXPOSE 8080
    CMD ["node", "server.js"]

Automated Vulnerability Scanning
--------------------------------

Scan images for Common Vulnerabilities and Exposures (CVEs) before promoting them
to registries:

.. code-block:: bash

    # 1. Scan with Docker Scout
    docker scout cves myapp:1.0.0
    docker scout quickview myapp:1.0.0

    # 2. Scan with Trivy (Fail CI build on Critical or High CVEs)
    trivy image --severity HIGH,CRITICAL --exit-code 1 myapp:1.0.0

Production Runtime Hardening Checklist
--------------------------------------

When deploying containers in production environments, enforce least-privilege
runtime flags:

.. code-block:: bash

    docker run -d \
      --name api_secure \
      --user 10001:10001 \
      --read-only \
      --tmpfs /tmp:rw,noexec,nosuid,size=64m \
      --cap-drop=ALL \
      --cap-add=NET_BIND_SERVICE \
      --security-opt=no-new-privileges:true \
      --memory=512m \
      --cpus=1.0 \
      --pids-limit=100 \
      -p 127.0.0.1:8080:8080 \
      myapp:1.0.0

* ``--read-only``: Makes root filesystem immutable; attackers cannot write malware.
* ``--cap-drop=ALL``: Drops all 40+ Linux kernel capabilities.
* ``--cap-add=NET_BIND_SERVICE``: Re-grants only the permission to bind privileged ports (<1024).
* ``--security-opt=no-new-privileges:true``: Blocks privilege escalation via setuid binaries.
* ``--memory=512m --cpus=1.0``: Imposes strict cgroups resource ceilings.

---

.. _devops-docker-registries:

Docker Registries and Enterprise Deployment
===========================================

.. figure:: assets/docker-registry-and-deployment-flow.svg
   :alt: Supply chain pipeline from local Docker build and tagging to public, private, and cloud registries, and multi-target production deployments.
   :align: center
   :width: 100%
   :class: topic-infographic

   Docker registries distribute versioned artifacts across environments; an automated CI/CD pipeline tests, scans, signs, and deploys images to single hosts, Compose stacks, or Kubernetes clusters.

Registry Types
--------------

* **Public Registries:** Docker Hub, Quay.io, GitHub Container Registry (GHCR).
  Ideal for public open-source libraries and verified base images.
* **Managed Cloud Registries:** Amazon Elastic Container Registry (ECR), Google
  Artifact Registry, Azure Container Registry (ACR). Features native cloud IAM
  role integration, geo-replication, and automated vulnerability scanning.
* **Self-Hosted Enterprise Registries:** VMware Harbor, JFrog Artifactory.
  Provides strict on-premises compliance, role-based access control (RBAC), and
  integrated security scanners behind private enterprise firewalls.

Authentication, Tagging, and Distribution Workflow
--------------------------------------------------

.. code-block:: bash

    # 1. Authenticate with registry
    docker login registry.example.com

    # 2. Build and tag with explicit version
    docker build -t registry.example.com/team/api:1.4.0 .

    # 3. Push immutable layers to remote registry
    docker push registry.example.com/team/api:1.4.0

    # 4. Pull and deploy on production target
    docker pull registry.example.com/team/api:1.4.0

Enterprise Deployment Targets
-----------------------------

1. **Single-Host Engine (Linux VPS / systemd):** Suitable for simple, non-clustered
   internal tools. Containers are managed as systemd services via tools like Podman
   or Docker restart policies.
2. **Docker Compose on Staging:** Multi-service application testing in preview
   environments.
3. **Container Orchestration (Kubernetes / EKS / GKE):** Automated rolling updates,
   horizontal pod autoscaling (HPA), ingress routing, and multi-node self-healing.
4. **Serverless Container Platforms (AWS ECS Fargate / Cloud Run):** Fully managed
   compute without server cluster provisioning or operating system maintenance.

---

.. _devops-docker-troubleshooting:

Systematic Debugging and Troubleshooting
========================================

.. figure:: assets/docker-troubleshooting-and-debugging-workflow.svg
   :alt: Flowchart and matrix showing the 5-step incident triage methodology and rapid resolution commands for common Docker errors.
   :align: center
   :width: 100%
   :class: topic-infographic

   A disciplined 5-step diagnostic workflow (Status → Logs → Inspect → Stats → Exec) rapidly isolates root causes, distinguishing application crashes from configuration and kernel bottlenecks.

The 5-Step Incident Triage Methodology
--------------------------------------

1. **Step 1: Check Status (``docker ps -a``)**
   Inspect container exit codes:

   * ``Exit 0``: Clean shutdown; check if application completed work and exited normally.
   * ``Exit 1``: Application runtime exception; check application logs.
   * ``Exit 137``: Terminated by ``SIGKILL`` or kernel **Out-Of-Memory (OOM) Killer**;
     container exceeded cgroups memory quota.
   * ``Exit 139``: Segmentation fault; binary incompatibility or corrupted native module.

2. **Step 2: Inspect Logs (``docker logs --tail 100 -f <container>``)**
   Examine stdout and stderr for fatal exceptions, unhandled promise rejections,
   missing environment variables, or database connection refusals.

3. **Step 3: Deep Configuration Inspection (``docker inspect <container>``)**
   Verify IP addresses, mounted volumes, read-only permissions, environment
   variable injection, and healthcheck test states.

4. **Step 4: Live Telemetry (``docker stats`` & ``docker top``)**
   Monitor real-time CPU throttling, memory leaks, and active process trees inside
   the container.

5. **Step 5: Interactive Shell & Remediation (``docker exec -it <container> sh``)**
   Spawn a shell inside the container to test DNS resolution (``ping``, ``nslookup``),
   verify database network ports (``nc -zv db 5432``), and validate file permissions.

Incident Triage Matrix: Common Docker Failures
----------------------------------------------

.. list-table:: Common Docker Failures and Root-Cause Solutions
   :header-rows: 1
   :widths: 22 38 40

   * - Error Symptom
     - Underlying Root Cause
     - Recommended Remediation
   * - ``bind: address already in use`` (EADDRINUSE)
     - Host port (e.g., ``8080``) is already bound by another container or host process.
     - Find conflicting process via ``ss -tulpn | grep 8080`` or change host port mapping (e.g., ``-p 8081:80``).
   * - Container exits immediately after startup
     - Application process finished or spawned as a background daemon, terminating PID 1.
     - Ensure the primary process runs in the **foreground** (e.g., ``nginx -g "daemon off;"``).
   * - ``permission denied while trying to connect to Docker daemon socket``
     - Current user lacks read/write permissions for ``/var/run/docker.sock``.
     - Add user to docker group: ``sudo usermod -aG docker $USER && newgrp docker``.
   * - ``no space left on device``
     - Disk exhaustion due to accumulated dangling images, dead containers, and build cache.
     - Clean host storage safely: ``docker system prune -a --volumes``.
   * - Build fails during package installation
     - Build context network timeout or stale cached mirror lists.
     - Invalidate cache and pull fresh base layers: ``docker build --no-cache --pull .``.

Next-Gen Builder: BuildKit and ``docker buildx``
------------------------------------------------

Docker's legacy builder is replaced by **BuildKit**, enabled by default in
modern Docker versions:

* **Parallel Execution:** Compiles independent multi-stage build stages concurrently.
* **Cache Mounts:** Preserves package manager caches across builds without baking
  them into image layers (``RUN --mount=type=cache,target=/root/.cache/pip ...``).
* **Multi-Platform Cross-Compilation:** Build multi-architecture images (x86_64,
  ARM64/Apple Silicon) with a single command:

.. code-block:: bash

    docker buildx build --platform linux/amd64,linux/arm64 -t myapp:latest --push .

Docker Swarm vs. Kubernetes
---------------------------

.. list-table:: Docker Swarm vs. Kubernetes
   :header-rows: 1
   :widths: 20 40 40

   * - Evaluation Criterion
     - Docker Swarm
     - Kubernetes (K8s)
   * - **Architectural Complexity**
     - Minimal. Built directly into Docker Engine; initialized with ``docker swarm init``.
     - High. Requires control plane nodes, etcd, API server, controllers, and CNI plugins.
   * - **Ecosystem & Community**
     - Niche; best for small teams seeking simplicity.
     - Industry standard for cloud-native orchestration with massive ecosystem support.
   * - **Autoscaling & Ingress**
     - Basic manual scaling and ingress routing.
     - Advanced Horizontal Pod Autoscalers (HPA), custom metric scaling (KEDA), and ingress controllers.
   * - **Target Workload**
     - Small to medium single-cluster deployments.
     - Enterprise, multi-region, distributed production platforms.

---

.. _devops-docker-interview-qa:

Docker Engineering Quick Reference and Interview Q&A
====================================================

Frequently Asked Interview Questions
------------------------------------

1. **What is Docker and how does it differ from a Virtual Machine?**
   Docker is an OS-level virtualization platform that runs applications in
   isolated containers. Unlike VMs that require a hypervisor and full guest OS,
   Docker shares the host Linux kernel, using namespaces and cgroups to achieve
   near-instant startup and minimal resource consumption.
2. **What is the difference between an Image and a Container?**
   An **Image** is a static, read-only, content-addressable blueprint containing
   operating system layers, dependencies, and code. A **Container** is a running
   instance of that image, featuring an active process tree and a transient,
   writable Copy-on-Write layer.
3. **What are the differences between ``RUN``, ``CMD``, and ``ENTRYPOINT``?**
   ``RUN`` executes at **build time** and commits a new image layer. ``CMD``
   provides default arguments at **runtime** that are easily overridden.
   ``ENTRYPOINT`` defines the fixed executable binary that runs when the
   container launches.
4. **How do Docker Volumes differ from Bind Mounts?**
   **Named Volumes** are managed entirely by Docker in ``/var/lib/docker/volumes/``,
   isolated from host permissions, and recommended for production databases.
   **Bind Mounts** map arbitrary host directory paths directly into the container,
   ideal for local development live-reloading.
5. **How does Docker provide network isolation between containers?**
   Docker creates virtual ethernet pairs (``veth``) and connects them to software
   bridges (``bridge`` driver). User-defined bridges provide private subnets and
   automatic embedded DNS resolution by container name.
6. **How can you dramatically reduce the size of a Docker image?**
   Use multi-stage builds to discard compiler tools, choose minimal base images
   (Alpine, Distroless), order instructions to optimize cache reuse, chain
   ``RUN`` commands, and exclude local bloat using ``.dockerignore``.
7. **What is the significance of PID 1 inside a container?**
   In Linux, PID 1 is responsible for reaping orphaned child processes and
   handling system termination signals (``SIGTERM``, ``SIGKILL``). If an
   application does not handle signals properly, the container will hang for 10
   seconds on shutdown until forced down.
8. **What is the role of ``dockerd`` vs. ``containerd`` vs. ``runc``?**
   ``dockerd`` handles user API commands, image registries, and network/volume
   orchestration. ``containerd`` manages the container lifecycle, image downloads,
   and snapshot storage. ``runc`` is the low-level OCI runtime that configures
   Linux namespaces and cgroups to execute the container.
9. **Why is running a container as the ``root`` user dangerous?**
   Because containers share the host kernel, a root process inside a container
   has UID 0. If a container breakout vulnerability occurs, the attacker has
   unrestricted root access to the host operating system.
10. **How do you safely clean up unused Docker resources?**
    Run ``docker system prune -a --volumes`` to remove stopped containers,
    unused networks, dangling build caches, and unattached volumes.

Golden Rules of Production Dockerization
----------------------------------------

* **Rule 1: Build Once, Deploy Everywhere:** Never rebuild an image for different
  environments. Build one immutable image and inject environment-specific
  configuration at runtime via environment variables or secret mounts.
* **Rule 2: Never Run as Root:** Always add an unprivileged user (``USER app``)
  in your Dockerfile.
* **Rule 3: Keep Images Lean:** Use multi-stage builds and minimal base images to
  minimize attack surface and transfer times.
* **Rule 4: State Belongs in Volumes:** Never rely on the ephemeral writable
  container layer for persistent data.
* **Rule 5: Define Healthchecks:** Multi-container stacks must gate service
  dependencies using ``condition: service_healthy``.
* **Rule 6: Isolate Networks:** Put databases and message brokers on internal
  bridge networks without exposing host ports.
* **Rule 7: Enforce Resource Limits:** Always define ``--memory`` and ``--cpus``
  to prevent single container memory leaks from starving the host OS.

Related Topics
==============

* For hypervisor virtualization and VM architectures, see
  :doc:`Virtualization Fundamentals <virtualization/fundamentals>`.
* For container supply chain security, image signing, and artifact promotion, see
  :doc:`DevSecOps and Software Supply Chain Security <security>`.
* For container orchestration at enterprise scale, see
  :doc:`Kubernetes Architecture and Workloads <kubernetes/index>`.
* For continuous delivery pipelines and automated container testing, see
  :doc:`CI/CD Fundamentals <delivery/cicd>`.
