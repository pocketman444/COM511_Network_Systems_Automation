[Personal Journal](../README.md) | [Session Notes](./README.md)

# Session 5 – Containerisation and Docker

## Topics covered

- Introduction to containerisation.
- Differences between virtual machines and containers.
- Docker architecture and components.
- Installing and configuring Docker Desktop.
- Windows Subsystem for Linux (WSL).
- Docker images and containers.
- Downloading container images from Docker Hub.
- Creating and managing containers.
- Writing and understanding Dockerfiles.
- Building custom Docker images.
- Container networking and port mapping.
- Deploying an Apache web server using Docker.

## Personal Notes and research following this session

### Containerisation

- Containerisation allows applications and their dependencies to be packaged into isolated environments.
- Containers share the underlying operating system kernel, reducing the overhead associated with running separate guest operating systems.
- Applications can be distributed through reusable container images.
- Containers generally require fewer resources and start more quickly than traditional virtual machines.
- Containerisation supports consistent application deployment across development, testing and production environments.

### Virtual Machines and Containers

The previous sessions introduced virtualisation using VirtualBox and Vagrant. This session introduced an alternative approach to application deployment through Docker containers.

| Feature | Virtual Machines | Containers |
|:--------|:-----------------|:-----------|
| Operating system | Separate guest operating system | Shared host kernel |
| Startup time | Generally slower | Generally faster |
| Resource consumption | Higher | Generally lower |
| Storage requirements | Larger virtual disks | Reusable image layers |
| Isolation | Hardware-level virtualisation | Operating system-level isolation |
| Portability | Virtual machine images | Container images |
| Typical use | Complete operating system environments | Application and service deployment |

Virtual machines remain useful when independent operating systems and stronger isolation boundaries are required. Containers are particularly useful when deploying multiple applications consistently and efficiently.

### Docker Architecture

Docker consists of several components that work together to build, distribute and execute containers.

| Component | Purpose |
|:----------|:--------|
| Docker Engine | Builds and manages containers |
| Docker Client | Provides the command-line interface |
| Docker Daemon | Processes Docker requests and manages resources |
| Docker Image | Read-only template used to create containers |
| Docker Container | Running or stopped instance of an image |
| Dockerfile | Instructions used to build a container image |
| Docker Hub | Online registry for distributing container images |
| Docker Volume | Provides persistent storage for container data |

### Docker Images and Containers

- A Docker image contains the application, required dependencies and configuration.
- Multiple containers can be created from a single image.
- Each container has its own writable layer.
- Removing a container can result in the loss of data stored exclusively within its writable layer.
- Docker volumes provide persistent storage independently of the container lifecycle.
- Image tags help identify different application releases and operating system versions.

### Dockerfiles

A Dockerfile contains instructions that automate the creation of Docker images.

The following instructions are commonly used.

| Instruction | Purpose |
|:------------|:--------|
| FROM | Specifies the base image |
| RUN | Executes commands during the image build |
| COPY | Copies files into the image |
| WORKDIR | Defines the working directory |
| ENV | Defines environment variables |
| EXPOSE | Documents the intended container port |
| CMD | Specifies the default command when the container starts |
| ENTRYPOINT | Defines the container's executable |

### Container Networking

Docker allows containers to communicate through virtual networks. Applications running inside containers can be accessed through published host ports.

For example, the following port mapping connects host port 8080 to container port 80.

```bash
-p 8080:80
```

This allows a web application running inside a container to be accessed through the host machine using port 8080.

Publishing ports should be carefully controlled to prevent unnecessary exposure of network services.

### Container Security Considerations

- Container images should be obtained from trusted sources.
- Unnecessary software packages should be removed from production images.
- Containers should operate with the minimum privileges required.
- Images should be regularly updated and reviewed for security issues.
- Sensitive credentials should not be embedded directly into Dockerfiles.
- Network access should be restricted to required services.
- Persistent application data should be protected through appropriate storage and backup arrangements.

### Relevance to Sirius Cybernetics Corporation

Sirius Cybernetics Corporation requires a consistent method of deploying applications across its expanding regional infrastructure.

Docker could simplify this process by packaging applications and their dependencies into standardised container images. These images could then be distributed across multiple regional offices, reducing differences between individual deployments.

Containerisation could also support efficient resource utilisation by allowing multiple services to operate on the same physical server.

Combining Docker with Ansible could automate the installation of Docker Engine, distribution of approved images and deployment of application containers. This would support the organisation's requirement for repeatable infrastructure and application provisioning.

## Exercises and results

### Exercise 1 – Installing Docker Desktop

The initial practical activity involved preparing Docker Desktop within a Windows development environment.

The installation process involved:

- Downloading Docker Desktop.
- Checking virtualisation requirements.
- Installing the required Windows components.
- Configuring Windows Subsystem for Linux.
- Launching Docker Desktop.
- Checking Docker Engine availability.

The following commands can be used to verify the installation.

```powershell
docker --version
docker version
docker info
```

The `docker --version` command identifies the installed Docker client version, while `docker version` and `docker info` provide additional information about the Docker environment and engine.

### Exercise 2 – Downloading a Docker image

Docker Hub provides pre-built container images that can be downloaded and executed locally.

The following command retrieves an Ubuntu 22.04 image.

```bash
docker pull ubuntu:22.04
```

Downloaded images can be displayed using:

```bash
docker images
```

This command provides information including:

- Repository name.
- Image tag.
- Image identifier.
- Image creation date.
- Image size.

Using a specified image version helps maintain consistency between development environments.

### Exercise 3 – Creating and running an Ubuntu container

An interactive Ubuntu container can be created using the following command.

```bash
docker run -it ubuntu:22.04 /bin/bash
```

The command contains several components.

| Parameter | Purpose |
|:----------|:--------|
| docker run | Creates and starts a container |
| -i | Keeps standard input open |
| -t | Allocates a terminal |
| ubuntu:22.04 | Specifies the container image |
| /bin/bash | Starts the Bash shell |

Running containers can be inspected using:

```bash
docker ps
```

All containers, including stopped containers, can be displayed using:

```bash
docker ps -a
```

**Observed result:** The laboratory evidence shows an Ubuntu 22.04 container running successfully with `/bin/bash` as its command.

| Parameter | Observed Result |
|:----------|:----------------|
| Container image | ubuntu:22.04 |
| Command | /bin/bash |
| Container status | Running |
| Recorded uptime | 21 seconds |
| Published ports | None |

The result confirms that the container was running. Additional application-level testing would be required to verify whether a network service was accessible.

**Supporting evidence:** COM511 AE1 Report, Appendix H, Figure H1, page 45.

### Exercise 4 – Understanding container management

Docker provides several commands for managing the lifecycle of containers.

| Command | Function |
|:--------|:---------|
| `docker images` | Displays locally available images |
| `docker ps` | Displays running containers |
| `docker ps -a` | Displays all containers |
| `docker start` | Starts an existing container |
| `docker stop` | Stops a running container |
| `docker restart` | Restarts a container |
| `docker logs` | Displays container logs |
| `docker inspect` | Displays detailed container information |
| `docker exec` | Executes a command inside a running container |
| `docker rm` | Removes a stopped container |
| `docker rmi` | Removes a Docker image |

Understanding these commands is important when deploying, maintaining and troubleshooting containerised applications.

### Exercise 5 – Creating an Apache Docker image

The following Dockerfile is based on the Apache example provided within the Session 5 teaching materials.

```dockerfile
FROM ubuntu:22.04

RUN apt-get update && apt-get install -y apache2

EXPOSE 80

CMD ["apachectl", "-D", "FOREGROUND"]
```

The Dockerfile performs the following operations:

1. Selects Ubuntu 22.04 as the base image.
2. Updates the package repository information.
3. Installs the Apache web server.
4. Documents TCP port 80 as the intended HTTP port.
5. Starts Apache in the foreground when the container runs.

The image can be built from the directory containing the Dockerfile.

```bash
docker build -t my-apache2 .
```

A container can then be created using the newly built image.

```bash
docker run -d --name apache-test -p 8080:80 my-apache2
```

The container status can be checked using:

```bash
docker ps
```

The web service can be tested through a browser using:

```text
http://localhost:8080
```

Alternatively, an HTTP request can be made using:

```bash
curl -I http://localhost:8080
```

**Expected result:** A correctly configured Apache container should return an HTTP response when accessed through the published host port.

This example provides the foundation for deploying multiple containerised web services using Docker Compose in Session 6.

### Challenges and Troubleshooting

During this session, I encountered difficulties installing Docker Desktop on my Windows laptop.

The installation required additional Windows virtualisation components and Windows Subsystem for Linux. Administrator privileges were also required to complete parts of the configuration.

The following commands were relevant to preparing and checking the WSL environment.

```powershell
wsl --install
wsl --status
wsl --list --verbose
```

I also encountered storage limitations on my primary drive while preparing the Docker environment. This demonstrated that containerisation still requires careful resource planning, particularly when downloading images and maintaining multiple development environments.

The installation difficulties helped me understand the importance of:

- Checking software prerequisites before installation.
- Understanding Windows virtualisation features.
- Using appropriate administrative permissions.
- Monitoring available disk space.
- Managing downloaded images and unused development resources.
- Distinguishing between Docker installation problems and individual container configuration problems.

### Practical Files

- [Session 5 Teaching Materials](../../../sessions/session5/)
- [Session 5 Notes](../../../sessions/session5/docs/sessionNotes.md)
- [Session 5 Vagrant Examples](../../../sessions/session5/vagrant-examples/)
- [Docker Examples](../../../sessions/session5/vagrant-examples/example5_1/docker-examples/)
- [Apache Dockerfile](../../../sessions/session5/vagrant-examples/example5_1/docker-examples/docker-apache/Dockerfile)

## Summary of learning

- I developed an understanding of containerisation and its advantages.
- I learned the differences between containers and virtual machines.
- I understood the relationship between Docker images, containers and Dockerfiles.
- I gained knowledge of Docker Desktop installation requirements.
- I learned how Docker images can be downloaded and managed.
- I understood how containers can be created, started, stopped and inspected.
- I learned how port mapping enables access to containerised applications.
- I developed an understanding of image creation using Dockerfiles.
- I recognised the importance of persistent storage and container security.
- I improved my understanding of virtualisation dependencies and development environment troubleshooting.

Before this session, my experience with virtualisation primarily involved creating complete virtual machines using VirtualBox and Vagrant. Docker introduced me to a more lightweight approach to application deployment.

I found the ability to package application dependencies within reusable images particularly useful. This could reduce configuration differences between development and production environments and simplify application distribution across multiple servers.

The difficulties I experienced during Docker Desktop installation also demonstrated the importance of checking operating system requirements and hardware resources before attempting to deploy new technologies.

From a cyber security perspective, I recognised that containerisation introduces additional security considerations, including image trust, privilege management, network exposure and dependency maintenance.

## References and Further Reading

- [COM511 – Session 5 Course Materials](../../../sessions/session5/)
- [COM511 – Containerisation and Docker Notes](../../../sessions/session5/docs/sessionNotes.md)
- [Docker – Docker Overview](https://docs.docker.com/get-started/docker-overview/)
- [Docker – What is a Container?](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)
- [Docker – Dockerfile Reference](https://docs.docker.com/reference/dockerfile/)
- [Docker – Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/)
- [Docker – Networking](https://docs.docker.com/engine/network/)
- [Docker – Volumes](https://docs.docker.com/engine/storage/volumes/)
- [Docker – Security](https://docs.docker.com/engine/security/)
- [Microsoft – Install Windows Subsystem for Linux](https://learn.microsoft.com/en-us/windows/wsl/install)

---

[Previous Session – Automated Bare Metal Deployment](./session4.md) | [Next Session – Docker Compose](./session6.md)
