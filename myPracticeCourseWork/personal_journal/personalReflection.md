[Personal Journal](./README.md) | [Personal Reflection](./personalReflection.md)

# Personal Reflection

## 1. My Progress Throughout the Module

Before beginning the COM511 Network Systems Automation module, I had developed a foundation in computer networking, programming, operating systems and cyber security through my previous education and first year at Solent University.

Most of my previous networking experience involved manually configuring individual devices using Cisco Packet Tracer, working with IP addressing and investigating network connectivity. Although I understood the fundamental principles of networking, I had limited experience managing infrastructure through automated processes.

Throughout this module, I developed a greater understanding of how organisations provision, configure, monitor and maintain infrastructure on a larger scale.

The progression from virtualisation and server provisioning to containerisation, network monitoring and infrastructure automation helped me understand how different technologies can operate together within an enterprise environment.

The Sirius Cybernetics Corporation case study was particularly useful because it provided a realistic business scenario in which these technologies could be evaluated. Designing a solution capable of supporting weekly regional expansion encouraged me to consider scalability, reliability, security and administrative workload alongside technical functionality.

I have also improved my ability to interpret configuration files, investigate technical problems and document practical findings.

## 2. What I Have Learnt

### Infrastructure as Code and Automation

One of the most important concepts I encountered during this module was Infrastructure as Code (IaC).

Previously, I associated infrastructure configuration with manually installing software and changing individual system settings. Through Vagrant, Ansible and Git, I developed an understanding of how infrastructure can be defined through reusable configuration files.

I particularly found Ansible interesting because it allows administrators to describe the desired configuration of multiple systems through YAML playbooks.

Learning about idempotency also helped me understand why automation must be designed carefully. Repeatedly executing an automation task should maintain the required configuration without introducing unnecessary changes.

### Virtualisation and Automated Deployment

Working with VirtualBox and Vagrant expanded my understanding of virtual machine management and repeatable development environments.

The PXE deployment session introduced me to network-based operating system installation. I learned how DHCP, TFTP, HTTP and NFS contribute towards the deployment process.

I found this particularly useful because it demonstrated how organisations could prepare multiple servers without manually installing an operating system from physical installation media on every machine.

### Containerisation and Orchestration

Docker introduced me to a different method of deploying applications through containers.

I developed an understanding of Docker images, Dockerfiles, container networking, persistent volumes and multi-container applications using Docker Compose.

The Kubernetes material expanded this knowledge by introducing pods, deployments, services, replica management and horizontal scaling.

An important lesson was understanding the difference between scalability and resilience. Increasing the number of application replicas can improve capacity, but running every replica on a single physical host still creates a potential point of failure.

### Network Monitoring and Management

OpenNMS introduced me to centralised infrastructure monitoring and distributed monitoring through Minions.

I learned how network discovery, SNMP data collection, ICMP monitoring and alarm management contribute towards maintaining infrastructure availability.

The monitoring examples demonstrated that a device becoming reachable again does not necessarily mean that every associated service has recovered. This highlighted the importance of performing multiple verification checks before considering an incident resolved.

Semaphore also demonstrated how automation tasks can be managed through a centralised graphical interface, providing a convenient method of executing playbooks and reviewing deployment results.

### Network Security and Remote Administration

As a Cyber Security student, I found the sessions covering OPNsense, OpenVPN and SSH particularly relevant to my degree.

I developed a greater understanding of firewall policies, encrypted communication, remote authentication and secure infrastructure administration.

The relationship between SSH and Ansible demonstrated how administrators can manage remote systems without repeatedly entering authentication information.

These sessions also highlighted the importance of protecting administrative credentials, restricting unnecessary access and maintaining accurate records of infrastructure changes.

### Network Automation and APIs

The GNS3 session introduced me to programmatic network management using APIs.

My previous experience with Python and structured data helped me understand how JSON requests could represent network resources and configuration information.

I found this connection between programming and networking particularly interesting because it demonstrated how software development techniques can be applied to infrastructure administration.

## 3. Challenges and Difficulties

### Development Environment Configuration

One of the main challenges I experienced during the module was preparing and maintaining the development environment on my personal laptop.

Installing and configuring multiple technologies introduced several compatibility and dependency issues. Applications such as VirtualBox, Vagrant and Docker Desktop required appropriate system configuration before the practical activities could be undertaken.

During the Docker installation process, I encountered difficulties relating to Windows Subsystem for Linux and the Windows Virtual Machine Platform feature. Resolving these issues required me to investigate installation requirements, administrative permissions and Windows virtualisation settings.

This experience improved my understanding of software dependencies and the importance of checking system prerequisites.

### Storage and Hardware Limitations

Another significant difficulty involved the limited storage capacity available on my primary drive.

During the PXE deployment session, downloading the Ubuntu Server installation image and maintaining multiple virtual machines consumed a considerable amount of storage. My primary drive eventually had insufficient free space to continue comfortably with the practical environment.

To address this problem, I transferred my VirtualBox virtual machines and development directory from my C drive to my E drive, which had more available capacity.

I also experienced limitations when attempting to run multiple resource-intensive virtual environments. These restrictions affected my ability to repeat certain practical activities independently.

This experience helped me appreciate the importance of infrastructure capacity planning. Even a correctly configured deployment can fail when sufficient computing resources are unavailable.

### Troubleshooting Virtual Networks

I experienced difficulties understanding the interaction between virtual network adapters, IP addressing, host-only networks and port forwarding.

During earlier Vagrant activities, I encountered problems involving virtual network adapters and accessing web services through forwarded ports.

These issues encouraged me to investigate network configuration, service availability and application behaviour separately.

I learned that a running virtual machine does not necessarily mean that its applications are accessible. Similarly, successful network connectivity does not automatically confirm that every service has been configured correctly.

### Managing Git and GitHub

Although I had previous experience with programming, I needed to develop a better understanding of Git-based coursework management.

Keeping my personal repository synchronised with the lecturer's repository and maintaining the corresponding files on my local machine initially required additional attention.

Through repeated use, I became more familiar with the following operations:

- Forking repositories.
- Cloning repositories.
- Synchronising changes from an upstream repository.
- Pulling updated teaching materials.
- Editing Markdown files.
- Committing changes.
- Organising coursework within separate directories.

I now have a better understanding of how version control supports documentation, collaboration and infrastructure management.

### Evaluating Practical Evidence

Preparing the assessment report required me to consider what individual practical results actually demonstrated.

I learned to distinguish between a successful configuration command, a running service and a fully validated infrastructure solution.

For example, successful Kubernetes replica scaling demonstrated that additional application instances could be created. However, this did not establish how the application would perform under production workloads or respond to physical server failure.

Recognising these limitations helped me develop a more critical approach to evaluating technical evidence.

## 4. Personal Research and Independent Learning

Throughout the module, my independent learning focused on developing a better understanding of the technologies introduced during practical sessions and investigating their suitability for the Sirius Cybernetics Corporation case study.

### Infrastructure Automation

I explored the differences between Ansible, alternative configuration management technologies and traditional scripting.

The main areas I investigated included:

- Agent-based and agentless configuration management.
- Infrastructure as Code principles.
- Reusable Ansible roles.
- Inventory management.
- Idempotency and configuration consistency.
- Version control for infrastructure configurations.

This helped me understand why Ansible was suitable for the proposed infrastructure and how it could support repeated regional deployments.

### Containerisation and Application Management

I investigated the differences between virtual machines, Docker containers and Kubernetes.

The areas of interest included:

- Resource consumption.
- Application portability.
- Persistent storage.
- Container networking.
- Load balancing.
- Horizontal scaling.
- Application availability.
- Deployment complexity.

This helped me recognise that the most technically advanced solution is not necessarily the most appropriate solution for every organisation.

### Network Security

My independent learning also included investigating technologies associated with secure infrastructure management.

These included:

- Site-to-site VPN connectivity.
- Firewall access control.
- SSH public key authentication.
- Network segmentation.
- Secure administrative access.
- Protection of automation credentials.
- Centralised network monitoring.

These topics were particularly relevant to my Cyber Security degree and my interest in understanding how infrastructure can be protected throughout its operational lifecycle.

### Technical Documentation and Research Resources

The following resources supported the research and technical material associated with my journal and assessment.

| Resource | Area of Study |
|:---------|:--------------|
| Git Documentation | Version control |
| HashiCorp Vagrant Documentation | Virtual machine automation |
| Ansible Documentation | Configuration management |
| Ubuntu Server Documentation | Linux services and network deployment |
| Docker Documentation | Containerisation |
| Kubernetes Documentation | Application orchestration |
| OpenNMS Documentation | Network monitoring |
| Semaphore Documentation | Automation management |
| OPNsense Documentation | Firewall and VPN configuration |
| OpenSSH Documentation | Secure remote administration |
| GNS3 Documentation | Network simulation and emulation |
| RFC Editor | Networking protocol specifications |

Working with technical documentation helped me appreciate the importance of using reliable information when preparing infrastructure configurations and evaluating alternative technologies.

## 5. Future Development and Consolidation of Knowledge

Although I have developed a greater understanding of network systems automation, several areas require further practical experience.

### Improving My Ansible Skills

I would like to become more confident in writing Ansible playbooks independently rather than relying primarily on existing examples.

My future objectives include:

- Creating reusable Ansible roles.
- Managing larger inventories.
- Using variables and templates.
- Implementing error handling.
- Managing sensitive information securely.
- Testing playbook behaviour across different Linux distributions.

### Developing a Complete Virtual Laboratory

I intend to develop a more organised virtual laboratory when sufficient hardware resources are available.

The proposed laboratory would include:

- A dedicated Ansible controller.
- Multiple Linux managed nodes.
- DNS and DHCP services.
- A PXE provisioning server.
- Containerised applications.
- An OPNsense firewall.
- A centralised monitoring platform.

This would allow me to repeat practical activities independently and investigate how the different technologies interact within a single environment.

### Developing Kubernetes Knowledge

I would like to gain further experience with Kubernetes beyond basic deployment and manual scaling.

Areas for future study include:

- Multi-node Kubernetes clusters.
- Horizontal Pod Autoscaling.
- Container resource management.
- Persistent storage.
- Network policies.
- Role-Based Access Control.
- Application recovery and resilience.
- Secure management of Kubernetes Secrets.

### Developing Network Automation Skills

I intend to build upon my previous Python programming experience by exploring network automation through APIs and configuration management tools.

I would particularly like to investigate how automated processes can support:

- Network configuration management.
- Configuration backups.
- Infrastructure validation.
- Network performance monitoring.
- Security policy enforcement.
- Compliance checking.

### Improving Documentation and Evidence Collection

One area I would like to improve is documenting practical activities consistently as they are completed.

In future modules, I intend to:

- Maintain weekly learning records throughout the teaching period.
- Capture screenshots immediately after important practical results.
- Record configuration changes and troubleshooting steps.
- Commit working configuration files regularly.
- Maintain clear descriptions of unsuccessful and successful tests.
- Organise supporting evidence according to individual exercises.
- Review practical results against the intended learning outcomes.

This would make it easier to reproduce previous work, identify mistakes and demonstrate my individual technical development.

## 6. Overall Reflection

The COM511 Network Systems Automation module has significantly expanded my understanding of modern infrastructure management.

At the beginning of the module, I primarily viewed networking as the process of configuring devices, assigning addresses and establishing connectivity. I now have a broader understanding of how infrastructure can be treated as a collection of repeatable, manageable and version-controlled configurations.

The practical sessions demonstrated the potential benefits of combining virtualisation, automation, containerisation, monitoring and network security technologies.

The Sirius Cybernetics Corporation case study also encouraged me to consider the relationship between technical decisions and organisational requirements. An effective infrastructure solution needs to address business objectives, available resources, scalability, security and long-term maintenance.

Despite experiencing difficulties with software installation, storage capacity and hardware limitations, these challenges contributed to my understanding of troubleshooting and infrastructure planning.

From a Cyber Security perspective, one of my most important conclusions is that automation can improve security through consistent configurations, centralised management and repeatable verification. However, automation can also increase the impact of configuration mistakes if appropriate controls are not implemented.

I believe that the knowledge developed throughout this module will support my remaining university studies and future career within cyber security. I am particularly interested in developing the relationship between infrastructure automation, network security and secure systems administration.

## References and Further Learning

- [COM511 – Module Session Overview](../../sessions/README.md)
- [COM511 – Assessment Brief](../../sessions/AssessmentBrief.md)
- [COM511 – Assessment Advice](../../sessions/AssessmentAdvice.md)
- [Git Documentation](https://git-scm.com/doc)
- [Vagrant Documentation](https://developer.hashicorp.com/vagrant/docs)
- [Ansible Documentation](https://docs.ansible.com/)
- [Ubuntu Server Documentation](https://documentation.ubuntu.com/server/)
- [Docker Documentation](https://docs.docker.com/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [OpenNMS Documentation](https://docs.opennms.com/)
- [Semaphore Documentation](https://docs.semaphoreui.com/)
- [OPNsense Documentation](https://docs.opnsense.org/)
- [OpenSSH Documentation](https://www.openssh.com/manual.html)
- [GNS3 Documentation](https://docs.gns3.com/)
- [RFC Editor](https://www.rfc-editor.org/)

---

[Prior Experience](./priorExperience.md) | [Weekly Session Notes](./sessions/README.md) | [Personal Journal](./README.md)
