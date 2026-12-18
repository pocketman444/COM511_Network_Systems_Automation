[Personal Journal](../README.md) | [Session Notes](./README.md)

# Session 10 – GNS3 and Network Automation

## Topics covered

- Introduction to Graphical Network Simulator-3 (GNS3).
- Network simulation and emulation.
- Creating virtual network topologies.
- Configuring virtual routers, switches and workstations.
- Network Address Translation (NAT).
- Understanding network automation.
- Introduction to Application Programming Interfaces (APIs).
- Representational State Transfer (REST).
- Using JSON to represent network configuration information.
- Automating GNS3 project and network link creation.
- Testing network connectivity using ICMP.
- Validating network infrastructure before production deployment.

## Personal Notes and research following this session

### Introduction to GNS3

- GNS3 is a network simulation and emulation platform used to design, configure and test virtual network environments.
- It allows administrators to create network topologies without requiring a complete physical laboratory.
- GNS3 supports virtual routers, switches, firewalls, workstations and other network appliances.
- Network configurations can be tested before being introduced into production environments.
- GNS3 supports programmatic interaction through its application programming interface.
- Virtual network environments can be reproduced for testing, troubleshooting and training purposes.

### Network Simulation and Emulation

Network simulation and emulation provide different methods of representing network infrastructure.

| Feature | Simulation | Emulation |
|:--------|:-----------|:----------|
| Operating principle | Models device behaviour | Reproduces an environment capable of running network software |
| Resource requirements | Generally lower | Generally higher |
| Configuration flexibility | Depends on supported features | Depends on available device images |
| Typical application | Learning networking fundamentals | Testing more complex configurations |
| Example | Cisco Packet Tracer | GNS3 with supported virtual appliances |

GNS3 supports both simulated components and emulated network appliances, depending on the devices selected.

### GNS3 Architecture

GNS3 contains several components that work together to create and manage virtual network environments.

| Component | Purpose |
|:----------|:--------|
| GNS3 GUI | Provides a graphical interface for designing network topologies |
| GNS3 Server | Manages projects, devices and network connections |
| GNS3 VM | Provides a virtual environment for running supported appliances |
| Virtual PC (VPCS) | Provides a lightweight network endpoint |
| Ethernet Switch | Connects devices within a virtual network |
| Router | Provides routing between different networks |
| NAT Node | Provides translated connectivity to an external network |
| GNS3 API | Supports programmatic management of network projects |

### Network Automation

Traditional network administration often requires administrators to configure devices individually through command-line or graphical interfaces.

Network automation allows configuration tasks to be performed through scripts, configuration management tools and application programming interfaces.

The potential benefits include:

- Reduced manual configuration.
- Improved consistency across network devices.
- Faster deployment of repeated network configurations.
- Reduced risk of human error.
- Improved documentation and version control.
- Repeatable network testing.
- More efficient infrastructure management.

### Application Programming Interfaces (APIs)

An API provides a defined method through which software applications can communicate and exchange information.

The GNS3 API allows supported network operations to be performed programmatically instead of relying entirely on the graphical interface.

These operations can include:

- Creating network projects.
- Retrieving project information.
- Creating virtual network devices.
- Connecting network interfaces.
- Starting and stopping virtual devices.
- Retrieving network configuration information.

### REST API Methods

REST-based APIs commonly use HTTP methods to perform operations on resources.

| HTTP Method | Purpose | Example Application |
|:------------|:--------|:--------------------|
| GET | Retrieves information | Retrieve project details |
| POST | Creates a resource or initiates an operation | Create a network project |
| PUT | Updates or replaces a resource | Update project configuration |
| PATCH | Applies a partial modification | Modify selected resource properties |
| DELETE | Removes a resource | Remove an unused laboratory project |

The available operations depend on the implementation of the API.

### JavaScript Object Notation (JSON)

JSON is a lightweight data format commonly used to exchange information between applications.

It represents information using key-value pairs, objects and arrays.

The following example illustrates a JSON object representing a GNS3 project.

```json
{
    "name": "COM511_Session10"
}
```

JSON allows network automation tools to construct requests and interpret responses in a structured format.

### GNS3 and Infrastructure as Code

The ability to manage virtual network projects through an API supports Infrastructure as Code principles.

Network topologies can be represented through configuration files or scripts, allowing administrators to:

- Maintain network definitions within Git repositories.
- Review proposed configuration changes.
- Reproduce laboratory environments.
- Automate repetitive network deployment tasks.
- Test configuration changes before production deployment.

Ansible can also support network automation through modules that interact with network devices and REST APIs.

### Network Validation

Network validation involves confirming that infrastructure behaves according to its intended design.

Different validation methods provide different levels of assurance.

| Validation Method | Purpose |
|:------------------|:--------|
| Topology inspection | Confirms intended device connections |
| Interface verification | Checks the operational state of network interfaces |
| IP configuration review | Confirms network addressing |
| ICMP testing | Checks destination reachability |
| Routing verification | Examines available network paths |
| Application testing | Confirms that required services are accessible |
| Firewall validation | Confirms that access restrictions operate as intended |

Successful network connectivity is only one part of the overall validation process.

### Relevance to Sirius Cybernetics Corporation

Sirius Cybernetics Corporation requires a repeatable network design for its expanding regional office infrastructure.

GNS3 could provide a virtual testing environment representing the head office and regional network connections. Proposed routing configurations, firewall policies and network addressing schemes could be evaluated before deployment.

Using APIs to create repeatable network topologies could reduce the time required to prepare laboratory environments for new regional offices.

The organisation could also maintain network testing configurations within its central Git repository, allowing proposed changes to be reviewed and reproduced.

This approach supports customer requirement R4 by providing a method of evaluating regional connectivity before introducing changes into the production environment.

## Exercises and results

### Exercise 1 – Exploring the GNS3 environment

The initial practical activity introduced the GNS3 graphical interface and its network topology management capabilities.

The lecturer's Session 10 materials included a Vagrant-based environment for running GNS3 within VirtualBox.

This approach allows the network simulation environment to be prepared using a repeatable virtual machine configuration.

The following commands illustrate the management of the supplied Vagrant environment.

```bash
vagrant up
vagrant status
```

The environment provides a platform for exploring:

- Virtual network device placement.
- Network interface connections.
- Project management.
- Device console access.
- Network connectivity testing.
- API-based automation.

### Exercise 2 – Creating a virtual network topology

The first network example involved a graphical GNS3 project named `test1`.

The topology contained four principal components.

| Device | Device Type | Function |
|:-------|:------------|:---------|
| PC1 | Virtual PC | Provides a network endpoint for connectivity testing |
| Switch1 | Ethernet switch | Connects devices within the local network |
| R1 | Router | Supports communication between networks |
| NAT1 | NAT node | Provides translated external network connectivity |

The topology demonstrated how multiple virtual network devices could be connected within a single project.

The network connections were arranged as follows:

- PC1 connected to Switch1.
- R1 connected to Switch1.
- NAT1 connected to Switch1.

**Observed result:** The graphical project displayed the virtual PC, Ethernet switch, router and NAT node connected within the GNS3 environment.

The topology view confirmed the intended virtual connections. Additional connectivity and routing tests were required to establish whether traffic could travel successfully between destinations.

**Supporting evidence:** COM511 AE1 Report, Appendix N, Figure N1, page 57.

### Exercise 3 – Creating a GNS3 project through the API

The next practical example introduced programmatic project creation using the GNS3 API.

A separate project named `COM511_Session10` was created through an HTTP POST request to the local GNS3 server.

The following JSON object illustrates the project creation request.

```json
{
    "name": "COM511_Session10"
}
```

The API response contained several important properties.

| Property | Purpose |
|:---------|:--------|
| Project name | Identifies the network project |
| Project ID | Provides a unique identifier for subsequent operations |
| Project path | Identifies the project storage location |
| Status | Indicates the current project state |

The recorded project information included:

| Parameter | Observed Result |
|:----------|:----------------|
| Project name | COM511_Session10 |
| Request method | POST |
| Server environment | Local GNS3 server |
| Project status | Opened |
| Unique project identifier | Returned successfully |

**Observed result:** The GNS3 server returned the project information and confirmed that the project was open.

The returned project identifier could subsequently be used to associate network devices and connections with the correct project.

This demonstrates how a repeatable network environment can be initiated through an API.

**Supporting evidence:** COM511 AE1 Report, Appendix N, Figure N2, page 57.

### Exercise 4 – Creating an Ethernet connection through the API

The subsequent exercise examined how an Ethernet connection could be defined between two virtual network devices.

The API request used the project identifier returned during the previous exercise and specified the network interfaces associated with each endpoint.

The following simplified JSON example illustrates the connection structure.

```json
{
    "nodes": [
        {
            "node_id": "NODE_A_ID",
            "adapter_number": 0,
            "port_number": 0
        },
        {
            "node_id": "NODE_B_ID",
            "adapter_number": 0,
            "port_number": 0
        }
    ]
}
```

The example uses placeholders for the unique node identifiers.

The following parameters define the connection.

| Parameter | Purpose |
|:----------|:--------|
| node_id | Identifies the virtual network device |
| adapter_number | Selects the network adapter |
| port_number | Selects the connection port |
| link_id | Identifies the created connection |
| link_type | Identifies the network connection type |

The supporting evidence recorded the following information.

| Configuration | Observed Result |
|:--------------|:----------------|
| Project | COM511_Session10 |
| First adapter | 0 |
| First port | 0 |
| Second adapter | 0 |
| Second port | 0 |
| Connection type | Ethernet |
| Link identifier | Returned successfully |
| Suspended | False |

**Observed result:** The GNS3 API returned a unique link identifier and confirmed that an Ethernet connection had been created between the specified endpoints.

This demonstrated how network connections could be defined programmatically within a virtual laboratory environment.

**Supporting evidence:** COM511 AE1 Report, Appendix N, Figure N3, page 58.

### Exercise 5 – Verifying network connectivity

The final practical example examined IP connectivity from a virtual PC within the GNS3 environment.

The following command was used to test the reachability of the laboratory destination.

```text
ping 192.168.10.1
```

The supporting laboratory evidence recorded five consecutive successful ICMP replies.

| Parameter | Observed Result |
|:----------|:----------------|
| Destination IP address | 192.168.10.1 |
| Successful replies | 5 |
| Minimum recorded response time | 0.195 ms |
| Maximum recorded response time | 8.374 ms |
| Connectivity | Successful |

**Observed result:** The virtual PC received five consecutive responses from the destination address.

The result demonstrated that the destination was reachable during the laboratory test.

The console output did not establish the complete routing path, source address or availability of additional application services. These would require separate validation.

**Supporting evidence:** COM511 AE1 Report, Appendix N, Figure N4, page 58.

### Comparison of Graphical and API-Based Configuration

The practical examples demonstrated two approaches to creating and managing virtual network environments.

| Feature | Graphical Configuration | API-Based Configuration |
|:--------|:------------------------|:------------------------|
| Device management | Manual interaction | Programmatic requests |
| Project creation | Graphical interface | Structured API request |
| Network connections | Manual link creation | JSON-based connection definitions |
| Repeatability | Requires repeated manual actions | Can be automated |
| Version control | Requires exported configurations | Scripts and configuration files can be tracked directly |
| Scalability | Suitable for smaller environments | Suitable for repeated deployments |
| Troubleshooting | Visual inspection | API responses and execution logs |

Graphical configuration provides a useful visual representation of network infrastructure, while API-based configuration supports consistent and repeatable deployment.

### Proposed Application to the Sirius Network

The GNS3 environment could be extended to represent the proposed Sirius regional office design.

The following components could be included within the virtual test environment.

| Component | Proposed Purpose |
|:----------|:-----------------|
| Head office router | Represents central network routing |
| Regional router | Represents branch connectivity |
| OPNsense firewall | Enforces regional network security policies |
| Regional switch | Provides workstation and server connectivity |
| Virtual PCs | Represent hot-desk workstations |
| Proxy servers | Represent regional application access |
| VPN connection | Represents encrypted communication between locations |

The proposed validation process would include:

- Verifying the regional IP addressing scheme.
- Confirming workstation connectivity to authorised proxy services.
- Checking communication between regional and head office infrastructure.
- Confirming that management services remain restricted.
- Examining connectivity following a controlled VPN interruption.
- Verifying service recovery after connectivity is restored.
- Documenting results before approving production deployment.

These activities relate to the proposed validation tests T05 and T06 within Appendix D of the assessment report.

The existing practical evidence demonstrates basic topology creation and connectivity. The complete Sirius network would require further implementation and testing.

### Challenges and Technical Considerations

The GNS3 practical highlighted several important considerations.

- Virtual network appliances require sufficient processing power and memory.
- Incorrect network adapter assignments can prevent communication.
- Network devices require appropriate IP addressing and routing configurations.
- API requests depend on accurate project and node identifiers.
- Incorrect JSON formatting can cause configuration requests to fail.
- A successfully created network connection does not guarantee successful IP communication.
- Virtual laboratory response times may differ significantly from production network performance.
- Network automation scripts should include error handling and configuration validation.
- Configuration files should be reviewed before changes are applied to production infrastructure.

### Practical Files

- [Session 10 Teaching Materials](../../../sessions/session10/)
- [Session 10 Notes](../../../sessions/session10/docs/sessionNotes.md)
- [GNS3 Virtual Machine Environment](../../../sessions/session10/gns3-vm/)
- [GNS3 Vagrantfile](../../../sessions/session10/gns3-vm/Vagrantfile)
- [GNS3 Virtual Machine Instructions](../../../sessions/session10/gns3-vm/README.md)
- [Solent Online Learning – Session 10](https://learn.solent.ac.uk/course/view.php?id=68823&section=13)

## Summary of learning

- I developed an understanding of network simulation and emulation using GNS3.
- I learned how virtual network devices can be connected within a graphical topology.
- I understood the relationship between virtual workstations, switches, routers and NAT devices.
- I developed an understanding of REST APIs and their application within network automation.
- I learned how JSON represents structured network configuration information.
- I understood how unique project and node identifiers support automated network management.
- I learned how Ethernet connections can be defined programmatically.
- I recognised the importance of validating network connectivity following configuration changes.
- I understood the differences between graphical and API-based network administration.
- I recognised the potential benefits of testing infrastructure changes before production deployment.

During my first year, I gained experience designing and configuring network topologies using Cisco Packet Tracer. This session expanded my understanding by introducing GNS3 and the programmatic management of virtual network environments.

I found API-based network configuration particularly interesting because it connected my previous programming experience with network administration. Using structured requests to create projects and network connections demonstrated how repetitive configuration activities could be automated.

The practical examples also reinforced the importance of validating network behaviour after configuration changes. A network topology may appear correctly connected within a graphical interface while still containing addressing, routing or service configuration problems.

From a cyber security perspective, virtual network environments provide a valuable opportunity to evaluate proposed security controls and network designs within an isolated environment. This could reduce the operational risks associated with introducing untested configurations into production infrastructure.

## References and Further Reading

- [COM511 – Session 10 Course Materials](../../../sessions/session10/)
- [COM511 – GNS3 Session Notes](../../../sessions/session10/docs/sessionNotes.md)
- [GNS3 – Official Website](https://www.gns3.com/)
- [GNS3 – Official Documentation](https://docs.gns3.com/)
- [GNS3 – API Documentation](https://api.gns3.net/en/stable/)
- [Ansible – Network Automation](https://docs.ansible.com/ansible/latest/network/index.html)
- [Ansible – URI Module](https://docs.ansible.com/ansible/latest/collections/ansible/builtin/uri_module.html)
- [RFC 8259 – JavaScript Object Notation](https://www.rfc-editor.org/rfc/rfc8259)
- [RFC 9110 – HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 792 – Internet Control Message Protocol](https://www.rfc-editor.org/rfc/rfc792)

---

[Previous Session – Firewalls and VPNs](./session9.md) | [Next Session – Consolidation of Practical Work](./session11.md)
