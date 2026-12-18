[Personal Journal](../README.md) | [Session Notes](./README.md)

# Session 9 – Firewalls, Virtual Private Networks and Secure Remote Administration

## Topics covered

- Introduction to network security and firewall management.
- Understanding firewall rules and traffic filtering.
- Linux firewall technologies including iptables, nftables and UFW.
- Network Address Translation (NAT).
- Introduction to OPNsense.
- Virtual Private Networks (VPNs).
- OpenVPN configuration and connectivity.
- Secure communication between distributed networks.
- Secure Shell (SSH) for remote administration.
- Public and private key authentication.
- Remote Ansible connectivity.
- Testing network availability and access restrictions.

## Personal Notes and research following this session

### Network Firewalls

- A firewall controls incoming and outgoing network traffic according to predefined security rules.
- Firewalls can restrict communication between trusted and untrusted networks.
- Traffic filtering can be based on source addresses, destination addresses, protocols, ports and interfaces.
- Stateful firewalls maintain information about established connections.
- Firewall rules should follow the principle of least privilege.
- Logging firewall activity can support troubleshooting, incident investigation and security monitoring.

### Types of Firewalls

| Firewall Type | Description |
|:--------------|:------------|
| Packet Filtering Firewall | Examines individual packets against predefined rules |
| Stateful Firewall | Tracks connection states and permits authorised traffic |
| Application Firewall | Examines traffic associated with specific applications |
| Host-Based Firewall | Protects an individual operating system |
| Network Firewall | Controls traffic between network segments |
| Next-Generation Firewall | Combines traditional filtering with additional inspection and security capabilities |

### Linux Firewall Technologies

Linux provides several tools for managing network traffic and firewall policies.

| Technology | Purpose |
|:-----------|:--------|
| iptables | Traditional Linux packet filtering and NAT management |
| nftables | Modern Linux packet filtering framework |
| UFW | Simplified firewall management interface |
| firewalld | Dynamic firewall management using zones and services |

These technologies allow administrators to control access to services and restrict unnecessary network communication.

Firewall configurations can also be managed through automation platforms such as Ansible, helping organisations maintain consistent policies across multiple servers.

### OPNsense

OPNsense is an open-source firewall and routing platform that provides a graphical interface for managing network infrastructure.

Its main capabilities include:

- Stateful packet filtering.
- Network Address Translation.
- Virtual Private Network connectivity.
- VLAN configuration.
- DHCP and DNS services.
- Intrusion detection and prevention.
- Traffic monitoring and logging.
- Network routing and gateway management.

OPNsense can provide a central security boundary between internal infrastructure and external networks.

### Network Address Translation

Network Address Translation allows network devices to communicate using translated IP addresses.

| NAT Type | Description |
|:---------|:------------|
| Static NAT | Provides a fixed mapping between addresses |
| Dynamic NAT | Assigns translated addresses from an available pool |
| Port Address Translation | Allows multiple devices to share an external address using different port numbers |
| Source NAT | Modifies the source address of outgoing traffic |
| Destination NAT | Modifies the destination address of incoming traffic |

NAT is commonly used to provide internet connectivity for devices using private address ranges.

Although NAT changes address visibility, dedicated firewall policies are still required to enforce access restrictions.

### Virtual Private Networks

A Virtual Private Network provides a protected communication channel across an underlying network.

VPN technologies commonly support:

- Confidentiality through encryption.
- Authentication of communicating endpoints.
- Integrity protection.
- Secure remote access.
- Communication between geographically separated networks.

### Remote Access and Site-to-Site VPNs

| Feature | Remote Access VPN | Site-to-Site VPN |
|:--------|:------------------|:-----------------|
| Purpose | Connects individual users | Connects separate networks |
| Typical endpoint | Laptop or workstation | Firewall or VPN gateway |
| Connection | Established by an individual client | Usually maintained between gateways |
| Typical application | Remote working | Regional office connectivity |
| Scalability | Based on individual users | Based on connected locations |

For Sirius Cybernetics Corporation, site-to-site VPN connectivity would be particularly relevant because regional offices require access to central infrastructure.

### OpenVPN

- OpenVPN is a VPN technology that supports encrypted network communication.
- It can operate using UDP or TCP.
- UDP port 1194 is commonly associated with OpenVPN.
- Digital certificates can authenticate communicating endpoints.
- VPN clients can receive virtual IP addresses for communication through the tunnel.
- Firewall policies determine which internal resources connected clients can access.

Establishing a VPN connection does not automatically establish that every internal application or network resource is accessible.

### Secure Shell (SSH)

SSH provides encrypted communication for remote system administration.

Its capabilities include:

- Secure remote command execution.
- Encrypted administrative sessions.
- Public key authentication.
- Secure file transfer.
- Remote infrastructure automation.

SSH commonly operates using TCP port 22.

### Public Key Authentication

SSH public key authentication uses a cryptographic key pair.

| Component | Purpose |
|:----------|:--------|
| Public Key | Registered with the authorised remote account |
| Private Key | Retained securely by its owner |
| Passphrase | Provides additional protection for the private key |
| Key Fingerprint | Identifies a particular cryptographic key |
| Authorised Keys | Defines which public keys can authenticate to an account |

Public key authentication supports automated administration without requiring passwords to be entered during every connection.

Private keys must be protected, and access should be revoked when an administrator no longer requires authorisation.

### SSH and Ansible

Ansible commonly uses SSH to communicate with managed Linux systems.

This allows administrators to perform configuration tasks remotely without installing a permanent Ansible agent on every managed server.

The main requirements include:

- Network connectivity between the controller and managed host.
- An authorised remote account.
- A supported authentication method.
- Appropriate administrative permissions.
- A compatible Python environment for standard Ansible modules.

### Relevant Network Protocols

| Protocol | Common Port | Purpose |
|:---------|:------------|:--------|
| SSH | TCP 22 | Secure remote administration |
| OpenVPN | UDP 1194 | Encrypted VPN connectivity |
| HTTPS | TCP 443 | Secure web-based administration |
| DNS | TCP/UDP 53 | Hostname resolution |
| ICMP | No transport-layer port | Network diagnostics |

### Relevance to Sirius Cybernetics Corporation

Sirius Cybernetics Corporation requires secure communication between its head office and an increasing number of regional offices.

OPNsense could provide firewall and routing functionality at each location. Site-to-site OpenVPN tunnels could protect communication between the regional infrastructure and central services.

Firewall rules could restrict regional workstations to approved applications while protecting management interfaces from unauthorised access.

SSH could provide secure administrative communication between the central Ansible controller and managed Linux servers. Individual authentication keys and restricted administrative permissions would support accountability and controlled automation.

These technologies support customer requirements R3, R4 and R6 within the proposed solution.

## Exercises and results

### Exercise 1 – Reviewing the OPNsense firewall configuration

The first practical example examined the firewall configuration required to allow OpenVPN communication.

The OPNsense WAN interface contained the following firewall rule.

| Parameter | Configuration |
|:----------|:--------------|
| Rule description | Allow OpenVPN Traffic |
| Interface | WAN |
| Direction | Inbound |
| IP version | IPv4 |
| Protocol | UDP |
| Source | Any |
| Destination | Firewall itself |
| Destination port | 1194 |
| Action | Pass |

The firewall rule allows incoming OpenVPN connection requests to reach the VPN service.

**Observed result:** The laboratory evidence shows that the OpenVPN firewall rule was applied successfully within OPNsense.

The laboratory configuration allowed traffic from any source address. For the proposed production environment, access should be restricted to approved regional gateways wherever their addresses are known.

Separate firewall rules would also be required to control access to internal services following VPN authentication.

**Supporting evidence:** COM511 AE1 Report, Appendix K, Figure K1, page 53.

### Exercise 2 – Reviewing the OpenVPN connection

The next practical example examined an established OpenVPN client connection through the OPNsense management interface.

The recorded VPN session contained the following information.

| Parameter | Observed Result |
|:----------|:----------------|
| VPN server | Sirius-OpenVPN |
| Client virtual address | 10.8.0.2 |
| VPN endpoint | 10.8.0.1 |
| Connection status | OK |
| Data sent | 1.38 MB |
| Data received | 70.32 KB |

The virtual address identifies the client within the VPN environment.

The recorded traffic counters demonstrate communication in both directions through the established session.

**Observed result:** OPNsense displayed an active OpenVPN client connection with an assigned virtual IP address.

**Supporting evidence:** COM511 AE1 Report, Appendix K, Figure K2, page 53.

### Exercise 3 – Testing connectivity with the VPN connected

The next exercise examined network connectivity while the VPN connection was active.

The following command was used within the Windows command-line environment.

```cmd
ping 10.8.0.1
```

The purpose of this test was to determine whether the client could communicate with the VPN endpoint through the established tunnel.

The supporting laboratory evidence recorded the following results.

| Parameter | Observed Result |
|:----------|:----------------|
| Destination address | 10.8.0.1 |
| Packets transmitted | 4 |
| Packets received | 4 |
| Packets lost | 0 |
| Packet loss | 0% |
| Minimum response time | 1 ms |
| Maximum response time | 4 ms |
| Average response time | 2 ms |

**Observed result:** All four ICMP echo requests received successful replies, demonstrating connectivity to the VPN endpoint while the tunnel was established.

**Supporting evidence:** COM511 AE1 Report, Appendix K, Figure K3, page 54.

### Exercise 4 – Testing connectivity after VPN disconnection

The connectivity test was repeated after disconnecting the VPN client.

The same destination address was used to allow a direct comparison between the connected and disconnected environments.

```cmd
ping 10.8.0.1
```

The resulting observations are summarised below.

| Parameter | VPN Connected | VPN Disconnected |
|:----------|:--------------|:-----------------|
| Destination | 10.8.0.1 | 10.8.0.1 |
| Packets transmitted | 4 | 4 |
| Packets received | 4 | 0 |
| Packets lost | 0 | 4 |
| Packet loss | 0% | 100% |
| Connectivity | Successful | Unsuccessful |

**Observed result:** All four requests timed out after the VPN was disconnected.

The comparison demonstrates that the VPN endpoint was reachable during the connected test and unavailable during the disconnected test.

Further examination of routing information and firewall logs would be required to identify the exact reason for the unsuccessful requests.

The exercise demonstrates client-to-endpoint connectivity. Additional testing would be necessary to validate complete site-to-site routing and access to head office applications.

**Supporting evidence:** COM511 AE1 Report, Appendix K, Figure K4, page 54.

### Exercise 5 – Verifying non-interactive SSH communication

The next practical example examined remote administration between the PXE server and the Ubuntu client introduced during Session 4.

The laboratory environment included the following systems.

| Parameter | Configuration |
|:----------|:--------------|
| Source machine | pxe-server |
| Administrative account | ansible |
| Destination address | 192.168.0.10 |
| Destination hostname | ubuntu24pxe1 |
| Communication protocol | SSH |

Non-interactive SSH communication can be checked using the following command.

```bash
ssh -o BatchMode=yes ansible@192.168.0.10 hostname
```

The command contains several important components.

| Component | Purpose |
|:----------|:--------|
| ssh | Initiates an encrypted remote connection |
| BatchMode=yes | Prevents interactive authentication prompts |
| ansible | Specifies the remote account |
| 192.168.0.10 | Identifies the managed client |
| hostname | Retrieves the remote computer's hostname |

The recorded response was:

```text
ubuntu24pxe1
```

**Observed result:** The remote hostname was returned without an interactive password prompt.

This demonstrates that non-interactive remote communication was available within the laboratory environment.

The result also links the remote administration exercise to the Ubuntu client identified during Session 4. Authentication logs would be required to confirm the exact authentication method and key fingerprint used.

**Supporting evidence:** COM511 AE1 Report, Appendix L, Figure L1, page 55.

### Exercise 6 – Verifying remote Ansible connectivity

The final practical example examined whether Ansible could communicate with the Ubuntu client and execute a remote module.

The following command illustrates the use of a single-host Ansible inventory.

```bash
ansible all -i '192.168.0.10,' -u ansible -m ping
```

The command performs the following operations:

- Defines an inventory containing a single managed host.
- Specifies the administrative account.
- Establishes remote communication.
- Executes the Ansible ping module.
- Returns the execution result.

The laboratory evidence recorded the following information.

| Parameter | Observed Result |
|:----------|:----------------|
| Managed host | 192.168.0.10 |
| Execution status | SUCCESS |
| Python interpreter | /usr/bin/python3 |
| Module response | pong |
| Configuration changed | false |

The following simplified output illustrates the returned module response.

```json
{
    "changed": false,
    "ping": "pong"
}
```

**Observed result:** Ansible successfully communicated with the remote Ubuntu client and executed the ping module without reporting a configuration change.

This demonstrates a prerequisite for automated infrastructure management.

**Supporting evidence:** COM511 AE1 Report, Appendix L, Figure L2, page 55.

### Comparison of ICMP, SSH and Ansible Connectivity Tests

The practical exercises demonstrated three different methods of verifying communication.

| Test | Purpose | What it verifies |
|:-----|:--------|:-----------------|
| ICMP Ping | Network connectivity | The destination responds to ICMP requests |
| SSH Hostname | Remote administration | An authenticated remote command can be executed |
| Ansible Ping | Automation connectivity | Ansible can connect and execute its module |

These tests provide different levels of assurance. A successful ICMP response does not establish that SSH authentication or Ansible module execution will be successful.

### Challenges and Security Considerations

The practical examples highlighted several important considerations.

- Firewall rules must permit legitimate services while restricting unnecessary access.
- Incorrect interface selection can prevent firewall rules from operating as intended.
- VPN connectivity depends on authentication, routing and appropriate firewall policies.
- Successful VPN authentication does not guarantee access to every internal resource.
- Private SSH keys must be protected from unauthorised access.
- Administrative accounts should operate with the minimum permissions required.
- Automation credentials should not be committed to public Git repositories.
- Remote management access should be monitored and logged.
- Authentication revocation procedures should be tested.
- Network communication should be verified again following configuration changes.

For the proposed Sirius infrastructure, additional validation would be required to confirm that private regional traffic remains protected during VPN interruptions and that revoked administrative credentials can no longer establish new sessions.

### Practical Files

- [Session 9 Teaching Materials](../../../sessions/session9/)
- [Session 9 Notes](../../../sessions/session9/docs/sessionNotes.md)
- [OPNsense Vagrant Environment](../../../sessions/session9/vagrant-opnsense/)
- [OPNsense Vagrantfile](../../../sessions/session9/vagrant-opnsense/Vagrantfile)
- [OPNsense Laboratory Instructions](../../../sessions/session9/vagrant-opnsense/README.md)
- [Session 4 PXE Environment](../../../sessions/session4/vagrant-examples/vagrant-pxe/)
- [Session 2 Ansible Examples](../../../sessions/session2/vagrant-examples/)

## Summary of learning

- I developed an understanding of firewall configuration and network access control.
- I learned how firewall rules use interfaces, addresses, protocols and ports to control communication.
- I understood the purpose of Network Address Translation.
- I developed an understanding of OPNsense and its network security capabilities.
- I learned the differences between remote access and site-to-site VPNs.
- I recognised how OpenVPN can protect communication across untrusted networks.
- I understood how to interpret active VPN sessions and traffic statistics.
- I learned how connectivity tests can be compared before and after VPN disconnection.
- I developed a greater understanding of SSH authentication and remote administration.
- I understood how Ansible uses SSH to manage remote Linux systems.
- I recognised the difference between ICMP connectivity and successful remote module execution.
- I understood the importance of protecting administrative credentials and restricting management access.

This session was particularly relevant to my Cyber Security degree because it combined network infrastructure management with practical security considerations.

During my first year, I studied networking fundamentals and access control through Cisco Packet Tracer. This session expanded that knowledge by introducing firewall management through OPNsense and examining encrypted communication using OpenVPN.

I found the comparison between connected and disconnected VPN tests particularly useful because it demonstrated how network accessibility can change depending on the availability of a secure tunnel.

The SSH and Ansible exercises also helped me understand the relationship between security and infrastructure automation. Administrative tasks can be performed remotely without repeated manual authentication, provided that appropriate authentication mechanisms and access restrictions are maintained.

One of the most important lessons from this session was that successful connectivity alone does not establish that a network is secure. Authentication, firewall restrictions, routing behaviour, service accessibility and recovery procedures must also be considered.

## References and Further Reading

- [COM511 – Session 9 Course Materials](../../../sessions/session9/)
- [COM511 – Session 9 Notes](../../../sessions/session9/docs/sessionNotes.md)
- [OPNsense – Official Documentation](https://docs.opnsense.org/)
- [OPNsense – Firewall Rules](https://docs.opnsense.org/manual/firewall.html)
- [OPNsense – OpenVPN](https://docs.opnsense.org/manual/vpnet.html)
- [OpenVPN – Community Documentation](https://openvpn.net/community-resources/)
- [OpenSSH – Official Documentation](https://www.openssh.com/manual.html)
- [Ansible – Ping Module](https://docs.ansible.com/ansible/latest/collections/ansible/builtin/ping_module.html)
- [Ansible – Connection Methods](https://docs.ansible.com/ansible/latest/inventory_guide/connection_details.html)
- [RFC 4251 – The Secure Shell Protocol Architecture](https://www.rfc-editor.org/rfc/rfc4251)
- [RFC 3022 – Traditional Network Address Translator](https://www.rfc-editor.org/rfc/rfc3022)
- [RFC 792 – Internet Control Message Protocol](https://www.rfc-editor.org/rfc/rfc792)

---

[Previous Session – Kubernetes](./session8.md) | [Next Session – GNS3 and Network Automation](./session10.md)
