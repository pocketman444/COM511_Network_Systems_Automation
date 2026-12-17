[Personal Journal](../README.md) | [Session Notes](./README.md)

# Session 7 – OpenNMS Network Monitoring and Ansible Semaphore

## Topics covered

- Introduction to centralised network monitoring.
- OpenNMS Horizon architecture.
- Distributed monitoring using OpenNMS Minion.
- Network device discovery and inventory management.
- Simple Network Management Protocol (SNMP).
- Internet Control Message Protocol (ICMP).
- Network performance and availability monitoring.
- Event management, alarms and fault detection.
- Monitoring service recovery.
- Introduction to Ansible Semaphore.
- Centralised execution of Ansible playbooks.
- Task templates and deployment logs.
- Managing automated server configurations through a web interface.

## Personal Notes and research following this session

### Network Monitoring

- Network monitoring allows administrators to observe the availability and performance of infrastructure.
- Monitoring systems collect information from servers, routers, switches and network services.
- Centralised monitoring provides visibility across multiple locations.
- Automated alarms can help administrators identify service interruptions and performance problems.
- Historical monitoring information can support troubleshooting and capacity planning.

### OpenNMS

OpenNMS is an open-source network management platform that provides network discovery, performance monitoring, fault management and event processing capabilities.

The platform contains several components that support centralised and distributed monitoring.

| Component | Purpose |
|:----------|:--------|
| OpenNMS Horizon | Central network monitoring and management platform |
| OpenNMS Minion | Performs monitoring operations from remote locations |
| PostgreSQL | Stores monitoring and configuration information |
| ActiveMQ | Supports communication between distributed components in the laboratory configuration |
| Net-SNMP | Provides SNMP information from monitored devices |

### OpenNMS Horizon

- Horizon provides a centralised management interface.
- Administrators can configure network discovery ranges and monitoring locations.
- Discovered devices are represented as managed nodes.
- Network events can generate alarms according to configured monitoring conditions.
- Administrators can investigate device availability, service status and monitoring failures.

### OpenNMS Minion

- Minion allows monitoring tasks to be performed within remote network locations.
- It can collect information from devices that may not be directly accessible from the central monitoring server.
- Monitoring results are communicated back to OpenNMS Horizon.
- Multiple Minions can support geographically distributed infrastructure.
- Assigning monitoring locations helps administrators identify which regional office is experiencing a problem.

### Simple Network Management Protocol (SNMP)

SNMP provides a standardised method of collecting management information from network devices.

| SNMP Component | Function |
|:---------------|:---------|
| SNMP Manager | Requests and processes management information |
| SNMP Agent | Provides information about a monitored device |
| MIB | Defines the structure of management information |
| OID | Identifies an individual managed object |
| SNMP Trap | Sends an unsolicited event notification |

SNMP commonly uses UDP port 161 for management requests and UDP port 162 for trap notifications.

SNMPv3 supports authentication and encryption when appropriately configured, making it suitable for protecting sensitive monitoring information within production environments.

### ICMP Monitoring

- ICMP can be used to establish whether a network device responds to connectivity checks.
- Ping tests provide information about packet loss and round-trip time.
- A successful ping does not guarantee that every application or network service is functioning correctly.
- ICMP and SNMP monitoring can be combined to provide a more comprehensive understanding of device health.

### Events and Alarm Management

Network monitoring platforms use events and alarms to communicate changes in infrastructure status.

| Alarm Severity | General Meaning |
|:---------------|:----------------|
| Critical | A severe condition requiring urgent attention |
| Major | A significant infrastructure or service problem |
| Minor | A fault requiring investigation |
| Warning | A potential developing problem |
| Normal | Normal operational condition |
| Cleared | A previously recorded alarm has been resolved |

Monitoring both the initial failure and subsequent recovery is important when determining whether an incident can be closed.

### Ansible Semaphore

Semaphore provides a web-based interface for managing and executing automation tasks, including Ansible playbooks.

Its capabilities include:

- Managing automation projects.
- Connecting automation tasks to Git repositories.
- Managing server inventories.
- Creating reusable task templates.
- Executing Ansible playbooks.
- Scheduling automation tasks.
- Reviewing execution histories and logs.
- Managing user access and permissions.

### Comparison of OpenNMS and Semaphore

| Feature | OpenNMS | Semaphore |
|:--------|:--------|:----------|
| Primary purpose | Infrastructure monitoring | Infrastructure automation |
| Device discovery | Supported | Inventory-based management |
| Performance monitoring | Supported | Not its primary purpose |
| Alarm management | Supported | Task execution status |
| Ansible execution | Not its primary purpose | Supported |
| Scheduled operations | Monitoring and polling | Scheduled automation tasks |
| Centralised interface | Yes | Yes |

The two platforms can complement each other. OpenNMS can identify infrastructure problems, while Semaphore can provide controlled execution of approved configuration and recovery procedures.

### Relevance to Sirius Cybernetics Corporation

Sirius Cybernetics Corporation requires centralised management of an increasing number of regional offices and servers.

OpenNMS Horizon could operate at the head office, providing administrators with a centralised view of infrastructure availability. OpenNMS Minions could be deployed within regional offices to perform local monitoring and report results to the central platform.

Semaphore could provide a central interface for executing approved Ansible playbooks across regional and head office servers. This would allow administrators to review deployment results before progressing to additional locations.

Combining monitoring and configuration automation could reduce administrative workload, improve fault identification and support consistent infrastructure management.

These technologies support customer requirements R3 and R5 within the proposed solution.

## Exercises and results

### Exercise 1 – Configuring OpenNMS discovery

The first practical example involved defining network discovery ranges within OpenNMS Horizon.

The laboratory environment contained separate monitoring locations representing central and remote infrastructure.

| Parameter | Central Discovery | Regional Discovery |
|:----------|:------------------|:-------------------|
| Location | Default | minion1-location |
| Starting address | 172.20.0.1 | 172.20.2.1 |
| Ending address | 172.20.0.254 | 172.20.2.254 |
| Timeout | 2000 ms | 2000 ms |
| Retries | 1 | 1 |

The configuration demonstrates how different network ranges can be assigned to separate monitoring locations.

The main configuration stages included:

- Accessing the OpenNMS discovery configuration.
- Defining the starting and ending IP addresses.
- Selecting the appropriate monitoring location.
- Configuring timeout and retry values.
- Reviewing the discovery settings.

**Observed result:** The laboratory evidence shows separate discovery ranges configured for the Default and minion1-location monitoring environments.

**Supporting evidence:** COM511 AE1 Report, Appendix I, Figures I1–I2, page 48.

### Exercise 2 – Reviewing discovered network devices

The OpenNMS Nodes interface provides an inventory of devices associated with the monitoring platform.

The laboratory inventory included:

- OpenNMS Horizon.
- OpenNMS Minion entries.
- Four Net-SNMP entries.
- Devices associated with different monitoring locations.

The node inventory allows administrators to identify managed infrastructure and investigate the status of individual devices.

One of the monitored devices was identified as `netsnmp_2_1`. This device was also used in subsequent connectivity and alarm examples.

**Observed result:** The Horizon interface displayed devices across multiple monitoring locations.

The presence of a device within the inventory confirms that it has been registered within the monitoring platform. Additional checks are required to establish its current operational status.

**Supporting evidence:** COM511 AE1 Report, Appendix I, Figure I3, page 49.

### Exercise 3 – Verifying connectivity from a Minion

Network connectivity was examined between a Minion container and a monitored Net-SNMP device.

The following command illustrates how connectivity can be tested from within the Minion environment.

```bash
ping -c 7 netsnmp_2_1
```

The test provides information about hostname resolution, network reachability, packet loss and response time.

The supporting evidence recorded the following results.

| Parameter | Observed Result |
|:----------|:----------------|
| Source | minion1 |
| Destination | netsnmp_2_1 |
| Destination IP address | 172.20.2.101 |
| Packets transmitted | 7 |
| Packets received | 7 |
| Packet loss | 0% |
| Average round-trip time | 0.121 ms |

**Observed result:** All seven ICMP requests received successful replies, demonstrating connectivity between the Minion and the monitored device during the test.

The response time represents the local virtual laboratory environment. Additional testing would be required to establish performance across real regional VPN connections.

**Supporting evidence:** COM511 AE1 Report, Appendix I, Figure I4, page 49.

### Exercise 4 – Investigating network monitoring alarms

The next practical example examined how OpenNMS identifies monitoring and availability failures.

Two outstanding alarms were associated with the monitored device `netsnmp_2_1`.

| Time | Alarm Description | Severity |
|:-----|:------------------|:---------|
| 11:58:53 | SNMP data collection failed | Minor |
| 11:58:55 | Network node reported down | Major |

The results demonstrate that the monitoring platform identified two separate symptoms associated with the same device.

- SNMP performance information could no longer be collected.
- The monitored node was reported as unavailable.
- Different alarm severities communicated the significance of each condition.
- The recorded timestamps provided a sequence of monitoring events.

**Observed result:** OpenNMS displayed both the SNMP collection failure and the network availability failure within the alarm interface.

**Supporting evidence:** COM511 AE1 Report, Appendix I, Figure I5, page 50.

### Exercise 5 – Verifying alarm clearance and recovery

Following the monitoring interruption, the alarm records were examined to determine whether the affected services had recovered.

| Time | Recovery Event | Status |
|:-----|:---------------|:-------|
| 12:01:41 | Network node available again | Cleared |
| 12:03:50 | SNMP data collection restored | Cleared |

The recorded results show that SNMP data collection resumed two minutes and nine seconds after the node was reported available.

This demonstrates the importance of checking individual monitoring services following an infrastructure failure.

**Observed result:** Both original alarms were marked as cleared, confirming that Horizon had recorded recovery of network availability and SNMP collection.

The exact time at which the original interruption began was not recorded. Consequently, the evidence cannot establish the complete failure detection time.

**Supporting evidence:** COM511 AE1 Report, Appendix I, Figure I6, page 50.

### Exercise 6 – Exploring Ansible Semaphore

The second part of the session introduced Semaphore as a centralised automation management platform.

The laboratory environment demonstrated several task templates relating to Apache deployment and administration.

These included:

- Apache installation.
- Apache removal.
- Password-based Apache installation.
- Password-based Apache removal.
- SSH password loading.

Task templates allow administrators to associate an automation operation with an inventory, repository and playbook.

The general configuration workflow involves:

1. Creating an automation project.
2. Configuring the repository containing the playbooks.
3. Defining the target inventory.
4. Configuring appropriate authentication and permissions.
5. Creating a task template.
6. Launching the approved automation task.
7. Reviewing the execution log and results.

**Observed result:** The Semaphore dashboard displayed five available task templates before execution. Each template contained an associated playbook path and launch control.

**Supporting evidence:** COM511 AE1 Report, Appendix J, Figure J1, page 51.

### Exercise 7 – Executing an Apache deployment through Semaphore

The Apache installation template demonstrated how an Ansible playbook could be launched through the Semaphore web interface.

The equivalent command-line approach would involve executing an installation playbook directly from the relevant Ansible project.

```bash
ansible-playbook -i inventory.ini install_apache.yml
```

Semaphore provides a centralised method of managing this operation and reviewing its execution history.

The following simplified Ansible task demonstrates the installation of Apache on a Debian-based system.

```yaml
- name: Install Apache
  ansible.builtin.apt:
    name: apache2
    state: present
    update_cache: true
  become: true

- name: Enable and start Apache
  ansible.builtin.service:
    name: apache2
    state: started
    enabled: true
  become: true
```

The deployment evidence recorded the following Ansible play recap.

| Host | OK | Changed | Unreachable | Failed | Skipped |
|:-----|:---|:--------|:------------|:-------|:--------|
| almasd1 | 4 | 2 | 0 | 0 | 1 |
| ubuntusd1 | 6 | 2 | 0 | 0 | 1 |

**Observed result:** Semaphore reported a successful execution of Task #1. Both managed hosts completed the playbook without failed or unreachable tasks.

The results demonstrate successful playbook execution across two Linux hosts. A separate HTTP connectivity check would be required to confirm that the deployed web services were accessible to users.

The laboratory example also demonstrated manual task execution. Scheduled execution and independent approval procedures would require further validation.

**Supporting evidence:** COM511 AE1 Report, Appendix J, Figure J2, page 52.

### Useful Docker Compose Management Commands

The OpenNMS and Semaphore laboratory environments use Docker Compose to manage their supporting services.

The following commands are useful when administering and troubleshooting these environments.

| Command | Purpose |
|:--------|:--------|
| `docker compose up -d` | Starts the application environment |
| `docker compose ps` | Displays container status |
| `docker compose logs` | Displays application logs |
| `docker compose logs -f` | Monitors live application logs |
| `docker stats` | Displays container resource utilisation |
| `docker compose restart` | Restarts application services |
| `docker compose stop` | Stops the application environment |

### Challenges and Technical Considerations

The practical examples highlighted several important considerations when combining network monitoring and infrastructure automation.

- A successful ping does not guarantee that SNMP collection is operational.
- Monitoring systems depend on correct addressing, routing and service configuration.
- Discovery ranges should be carefully defined to avoid unnecessary monitoring traffic.
- Network connectivity can recover before performance data collection resumes.
- An incorrectly configured automation inventory could result in changes being applied to unintended servers.
- Successful playbook execution should be followed by independent service verification.
- Monitoring and automation platforms require appropriate access controls.
- Sensitive authentication information should be protected and excluded from public repositories.

### Practical Files

- [Session 7 Teaching Materials](../../../sessions/session7/)
- [Session 7 Notes](../../../sessions/session7/docs/sessionNotes.md)
- [OpenNMS Laboratory Example](../../../sessions/session7/docker-compose-examples/example7-1/)
- [OpenNMS Horizon and Minion Docker Compose Configuration](../../../sessions/session7/docker-compose-examples/example7-1/minimal-minion-activemq/docker-compose.yaml)
- [Ansible Semaphore Laboratory Example](../../../sessions/session7/docker-compose-examples/example7-2/)
- [Semaphore Docker Compose Configuration](../../../sessions/session7/docker-compose-examples/example7-2/ansible-semaphore-example/docker-compose.yml)
- [Apache Installation Playbook](../../../sessions/session7/docker-compose-examples/example7-2/ansible-semaphore-example/ansible/project-ansibleA/install_apache.yml)
- [Apache Removal Playbook](../../../sessions/session7/docker-compose-examples/example7-2/ansible-semaphore-example/ansible/project-ansibleA/uninstall_apache.yml)

## Summary of learning

- I developed an understanding of centralised and distributed network monitoring.
- I learned how OpenNMS Horizon manages infrastructure information.
- I understood how Minions support monitoring across remote network locations.
- I learned how discovery ranges can be associated with different monitoring locations.
- I developed a greater understanding of SNMP and ICMP monitoring.
- I learned how to interpret network availability and performance collection alarms.
- I recognised the importance of verifying service recovery before closing an incident.
- I developed an understanding of Semaphore and centralised Ansible execution.
- I learned how task templates simplify repeatable administrative operations.
- I understood how to interpret Ansible execution logs and deployment results.
- I recognised the importance of controlling access to monitoring and automation platforms.

This session expanded my understanding of how organisations manage and maintain distributed infrastructure. Previously, I was more familiar with manually testing connectivity through commands such as ping and investigating individual network devices.

OpenNMS demonstrated how monitoring information from multiple locations can be collected and presented through a centralised interface. I found the difference between network availability and SNMP data collection particularly interesting because the recovery of one service did not immediately result in the recovery of the other.

Semaphore also demonstrated how Ansible automation can be managed through a graphical interface. This could make routine deployment procedures more accessible to authorised administrators while providing a central record of execution results.

From a cyber security perspective, monitoring and automation platforms are particularly important because they provide extensive visibility and administrative control over infrastructure. Protecting these platforms through restricted access, secure authentication and appropriate logging would therefore be essential.

## References and Further Reading

- [COM511 – Session 7 Course Materials](../../../sessions/session7/)
- [COM511 – Session 7 Notes](../../../sessions/session7/docs/sessionNotes.md)
- [OpenNMS – Official Website](https://www.opennms.com/)
- [OpenNMS – Horizon Documentation](https://docs.opennms.com/horizon/)
- [OpenNMS – Official Documentation](https://docs.opennms.com/)
- [Net-SNMP – Official Documentation](https://www.net-snmp.org/docs/)
- [RFC 3411 – Architecture for SNMP Management Frameworks](https://www.rfc-editor.org/rfc/rfc3411)
- [RFC 3414 – User-Based Security Model for SNMPv3](https://www.rfc-editor.org/rfc/rfc3414)
- [Semaphore UI – Official Documentation](https://docs.semaphoreui.com/)
- [Ansible – Official Documentation](https://docs.ansible.com/)
- [Docker – Compose Documentation](https://docs.docker.com/compose/)

---

[Previous Session – Docker Compose](./session6.md) | [Next Session – Kubernetes](./session8.md)
