[Personal Journal](../README.md) | [Session Notes](./README.md)

# Session 6 – Docker Compose and Multi-Container Applications

## Topics covered

- Introduction to Docker Compose.
- Managing multi-container applications.
- Defining services using YAML configuration files.
- Deploying multiple Apache web server containers.
- Container networking and port mapping.
- Configuring persistent storage using Docker volumes.
- Deploying WordPress and MariaDB.
- Introduction to NGINX reverse proxy configuration.
- Load balancing between multiple application containers.
- Monitoring container status and application logs.
- Understanding application scalability and availability.

## Personal Notes and research following this session

### Docker Compose

- Docker Compose allows multiple containerised services to be defined within a single YAML configuration file.
- Application services, networks, storage volumes and environment variables can be managed together.
- Multiple containers can be started and stopped using individual Compose commands.
- Configuration files can be stored within a Git repository to support version control.
- Docker Compose simplifies the deployment of applications that depend on multiple services.

### Docker and Docker Compose

Session 5 introduced individual Docker containers. This session expanded that knowledge by exploring how multiple containers can operate together as a complete application environment.

| Feature | Docker CLI | Docker Compose |
|:--------|:-----------|:---------------|
| Configuration | Individual commands | YAML configuration file |
| Deployment | Individual containers | Multiple related services |
| Networking | Configured through commands | Defined within the configuration |
| Storage | Individual volume configuration | Centralised volume definitions |
| Repeatability | Requires saved commands or scripts | Reusable configuration files |
| Typical application | Individual services | Multi-container applications |

### Docker Compose Configuration

A Docker Compose configuration contains several elements that define how applications are deployed.

| Configuration Element | Purpose |
|:----------------------|:--------|
| services | Defines application services |
| image | Specifies the container image |
| build | Defines how an image is built |
| container_name | Assigns a container name |
| ports | Maps host ports to container ports |
| volumes | Defines persistent storage and file mappings |
| networks | Configures container communication |
| environment | Defines environment variables |
| depends_on | Specifies service dependencies |
| restart | Defines the container restart policy |

### Persistent Storage

- Containers are designed to be replaceable.
- Data stored exclusively within a container's writable layer can be lost when the container is removed.
- Docker volumes allow application data to exist independently of individual containers.
- Database services require persistent storage to retain information between deployments.
- Persistent volumes must also be included within appropriate backup and recovery procedures.

### WordPress and MariaDB

WordPress is a content management system that requires a database to store application information.

A containerised WordPress deployment can separate the web application and database into individual services.

| Component | Function |
|:----------|:---------|
| WordPress | Provides the website and administration interface |
| MariaDB | Stores application and website data |
| Docker volumes | Retain database and application files |
| Docker networking | Enables communication between services |
| NGINX | Receives and forwards web requests |

Separating these components allows administrators to manage and maintain individual services independently, although application dependencies must still be considered.

### NGINX Reverse Proxy

- A reverse proxy receives requests from clients and forwards them to backend application servers.
- NGINX can provide a single entry point for multiple application instances.
- Backend containers can remain within an internal Docker network.
- Reverse proxies can support load balancing and centralised TLS termination.
- Administrators can use access logs to investigate application requests and service behaviour.

### Load Balancing

Load balancing distributes incoming requests between multiple application instances.

Common load balancing methods include:

| Method | Description |
|:-------|:------------|
| Round Robin | Distributes requests sequentially between available servers |
| Least Connections | Directs requests towards servers with fewer active connections |
| IP Hash | Selects a backend using the client's IP address |
| Weighted Load Balancing | Distributes requests according to assigned server weights |

Load balancing can improve resource utilisation and application responsiveness. However, multiple containers running on the same physical machine remain dependent on that machine's availability.

### Relevance to Sirius Cybernetics Corporation

Sirius Cybernetics Corporation requires repeatable application deployment across its expanding regional infrastructure.

Docker Compose could provide a standardised method of defining and deploying multiple application services. Configuration files could be maintained within a central Git repository and distributed using Ansible.

NGINX could support the regional proxy infrastructure by forwarding requests to appropriate backend services and distributing application traffic.

Deploying the regional proxy services across separate physical servers would reduce the impact of individual hardware failures. Additional monitoring and recovery mechanisms would be required to establish reliable service availability.

This approach supports customer requirement R3 within the proposed solution.

## Exercises and results

### Exercise 1 – Deploying multiple Apache containers

The first practical example demonstrates how Docker Compose can deploy two Apache containers using the same Docker image.

The following configuration is adapted from the Session 6 teaching materials.

```yaml
services:
  apache-1:
    build:
      context: /container-fs/apache2
    image: my-apache2
    container_name: apache-1
    ports:
      - "8081:80"
    restart: unless-stopped

  apache-2:
    image: my-apache2
    container_name: apache-2
    ports:
      - "8082:80"
    restart: unless-stopped
```

The configuration defines two separate Apache services.

- The first service builds the Docker image using the supplied Dockerfile.
- The second service reuses the same image.
- Both containers listen internally on TCP port 80.
- Different host ports allow each container to be accessed independently.
- The restart policy allows containers to restart automatically unless explicitly stopped.

The following command builds and starts the services in detached mode.

```bash
docker compose up -d --build
```

The status of the deployed services can be inspected using:

```bash
docker compose ps
```

The individual web servers can be accessed through the following addresses.

| Container | Host Port | Container Port | Local Address |
|:----------|:----------|:---------------|:--------------|
| apache-1 | 8081 | 80 | http://localhost:8081 |
| apache-2 | 8082 | 80 | http://localhost:8082 |

HTTP responses can also be checked using:

```bash
curl -I http://localhost:8081
curl -I http://localhost:8082
```

**Observed result:** The laboratory evidence shows Docker Compose building the `my-apache2` image and starting both Apache containers with their respective port mappings.

**Supporting evidence:** COM511 AE1 Report, Appendix H, Figure H2, page 45.

### Exercise 2 – Deploying WordPress and MariaDB

The next practical example introduces a multi-container application consisting of WordPress and MariaDB.

The application environment separates the web application from its database and uses persistent storage to retain information.

The following illustrative configuration demonstrates how named volumes are declared within Docker Compose.

```yaml
volumes:
  db_data: {}
  wp_data: {}
```

These volumes can then be associated with individual services to retain database and WordPress application files.

The main deployment stages included:

- Defining the database service.
- Defining the WordPress application service.
- Configuring communication between containers.
- Associating persistent storage with the services.
- Starting the application environment.
- Accessing the WordPress administration interface.

The following commands can be used to start and inspect the application.

```bash
docker compose up -d
docker compose ps
docker compose logs
```

**Observed result:** The laboratory evidence shows the WordPress administration dashboard within an authenticated browser session. The dashboard displayed the administration menu, a published post and the Quick Draft panel.

This provides application-level evidence that WordPress was accessible through the browser.

**Supporting evidence:** COM511 AE1 Report, Appendix H, Figure H3, page 46.

### Exercise 3 – Configuring NGINX load balancing

The subsequent practical example introduced three WordPress application containers operating behind an NGINX reverse proxy.

The application environment included the following services.

| Service | Purpose |
|:--------|:--------|
| nginx | Reverse proxy and load distribution |
| wordpress1 | First WordPress application instance |
| wordpress2 | Second WordPress application instance |
| wordpress3 | Third WordPress application instance |
| db | Shared MariaDB database |
| wordpress-cli | WordPress administrative operations |

The following upstream configuration is taken from the Session 6 NGINX example.

```nginx
upstream wordpress-servers {
    server wordpress1;
    server wordpress2;
    server wordpress3;
}
```

The configuration identifies three backend WordPress services using their Docker service names.

NGINX can forward incoming application requests to this upstream group using the `proxy_pass` directive.

```nginx
proxy_pass http://wordpress-servers/wordpress;
```

The supplied configuration is designed to distribute requests using the default round-robin method.

This demonstrates how multiple application containers can operate behind a common entry point.

### Exercise 4 – Monitoring application and proxy logs

Docker Compose provides logging functionality that allows administrators to investigate the behaviour of individual services.

The following commands can be used to inspect the application environment.

```bash
docker compose logs
```

```bash
docker compose logs nginx
```

```bash
docker compose logs wordpress1
docker compose logs wordpress2
docker compose logs wordpress3
```

Logs can also be monitored continuously using:

```bash
docker compose logs -f
```

The purpose of these checks is to:

- Verify that application services have started.
- Identify incoming HTTP requests.
- Examine application response codes.
- Identify service configuration errors.
- Investigate communication between the reverse proxy and backend containers.

**Observed result:** The laboratory evidence shows NGINX worker processes starting and an HTTP 200 response being recorded by the first WordPress container for a request to `/wordpress/`.

**Supporting evidence:** COM511 AE1 Report, Appendix H, Figure H4, page 46.

### Exercise 5 – Verifying request distribution

The final application exercise examined whether requests were being processed by multiple WordPress containers.

Docker Compose logs can be filtered to display recent HTTP GET requests.

```bash
docker compose logs --since 2m | grep "GET"
```

The supporting laboratory evidence recorded the following results.

| Container | Requested Path | HTTP Status | Response Size |
|:----------|:---------------|:------------|:--------------|
| wordpress1 | /wordpress/ | 200 | 69,767 bytes |
| wordpress2 | /wordpress/ | 200 | 69,767 bytes |
| wordpress3 | /wordpress/ | 200 | 69,767 bytes |

**Observed result:** All three WordPress containers processed HTTP requests and returned successful responses.

The results demonstrate that requests reached multiple backend application instances. However, the log timestamps alone do not establish the exact order in which requests were distributed.

Further testing would be required to confirm the behaviour of the application when an individual container or physical server becomes unavailable.

**Supporting evidence:** COM511 AE1 Report, Appendix H, Figure H5, page 47.

### Docker Compose Management Commands

The following commands are useful when administering multi-container applications.

| Command | Purpose |
|:--------|:--------|
| `docker compose up` | Creates and starts services |
| `docker compose up -d` | Starts services in detached mode |
| `docker compose build` | Builds service images |
| `docker compose ps` | Displays service status |
| `docker compose logs` | Displays service logs |
| `docker compose logs -f` | Follows live service logs |
| `docker compose restart` | Restarts services |
| `docker compose stop` | Stops running services |
| `docker compose down` | Stops and removes service containers and associated networks |
| `docker compose config` | Validates and displays the resolved configuration |

### Challenges and Technical Considerations

The multi-container examples highlighted several potential deployment challenges.

- Multiple containers cannot publish the same host port on the same host address simultaneously.
- Application containers must be able to communicate with their database service.
- Starting a database container does not necessarily mean that the database is ready to accept connections.
- Incorrect volume configuration can result in application data being lost.
- A running container does not guarantee that its application is functioning correctly.
- Multiple containers operating on a single physical host remain vulnerable to host failure.
- Application logs and HTTP responses provide additional information when troubleshooting deployment problems.

These considerations demonstrate the importance of testing the complete application environment rather than relying exclusively on container status.

### Practical Files

- [Session 6 Teaching Materials](../../../sessions/session6/)
- [Session 6 Notes](../../../sessions/session6/docs/sessionNotes.md)
- [Docker Compose Examples](../../../sessions/session6/docker-compose-examples/)
- [Example 6.1 – Apache Containers](../../../sessions/session6/docker-compose-examples/example6-1/docker-compose.yaml)
- [Example 6.2 – Apache Services](../../../sessions/session6/docker-compose-examples/example6-2/docker-compose.yaml)
- [Example 6.3 – WordPress and MariaDB](../../../sessions/session6/docker-compose-examples/example6-3/docker-compose.yaml)
- [Example 6.4 – NGINX and Multiple WordPress Instances](../../../sessions/session6/docker-compose-examples/example6-4/docker-compose.yaml)
- [NGINX Load Balancer Configuration](../../../sessions/session6/docker-compose-examples/example6-4/container-fs/nginx/conf.d/wp-load-balencer-with-ssl.conf)

## Summary of learning

- I developed an understanding of Docker Compose and multi-container application management.
- I learned how YAML configuration files define application services.
- I understood how multiple containers can reuse a single Docker image.
- I learned how port mapping allows multiple web servers to operate on the same host.
- I recognised the importance of persistent storage for databases and application files.
- I developed an understanding of communication between WordPress and MariaDB.
- I learned how NGINX can operate as a reverse proxy and load balancer.
- I understood how Docker Compose logs can be used to investigate application behaviour.
- I learned how HTTP response codes can help verify application availability.
- I recognised the difference between application scalability and infrastructure resilience.

This session expanded my understanding of Docker by demonstrating how individual containers can be combined to deliver a complete application environment.

I found the NGINX load balancing example particularly interesting because it demonstrated how several application instances can process requests through a single entry point. This approach could be useful when designing scalable infrastructure for an organisation operating across multiple locations.

Another important lesson was that deploying multiple containers does not automatically provide complete fault tolerance. If all application instances operate on the same physical server, a hardware failure could interrupt every instance.

From a cyber security perspective, I also recognised the importance of restricting database access, protecting application credentials, maintaining updated container images and monitoring application logs.

## References and Further Reading

- [COM511 – Session 6 Course Materials](../../../sessions/session6/)
- [COM511 – Docker Compose Notes](../../../sessions/session6/docs/sessionNotes.md)
- [Docker – Docker Compose Documentation](https://docs.docker.com/compose/)
- [Docker – Compose File Reference](https://docs.docker.com/reference/compose-file/)
- [Docker – Networking in Compose](https://docs.docker.com/compose/how-tos/networking/)
- [Docker – Volumes](https://docs.docker.com/engine/storage/volumes/)
- [Docker – Compose CLI Reference](https://docs.docker.com/reference/cli/docker/compose/)
- [NGINX – HTTP Load Balancing](https://nginx.org/en/docs/http/load_balancing.html)
- [NGINX – Reverse Proxy Documentation](https://docs.nginx.com/nginx/admin-guide/web-server/reverse-proxy/)
- [WordPress – Official Docker Image](https://hub.docker.com/_/wordpress)
- [MariaDB – Official Documentation](https://mariadb.com/docs/)

---

[Previous Session – Containerisation and Docker](./session5.md) | [Next Session – OpenNMS and Ansible Semaphore](./session7.md)
