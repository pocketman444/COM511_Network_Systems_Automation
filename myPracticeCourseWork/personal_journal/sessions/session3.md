[Personal Journal](../README.md) | [Session Notes](./README.md)

# Session 3 – Core Network Services: DNS and DHCP

## Topics covered

- Understanding core network infrastructure services.
- Domain Name System (DNS).
- Dynamic Host Configuration Protocol (DHCP).
- Automatic IP address allocation and lease management.
- Configuring Dnsmasq for DNS and DHCP services.
- Deploying BIND9 using Ansible.
- Understanding forward and reverse DNS lookups.
- Managing DNS records and zone files.
- Automating network service configuration.
- Testing hostname resolution and network connectivity.

## Personal Notes and research following this session

### Domain Name System (DNS)

- DNS translates human-readable domain names into IP addresses.
- It allows users and applications to access network resources without remembering numerical IP addresses.
- DNS operates using both UDP and TCP port 53.
- DNS servers can provide local name resolution and forward requests to other DNS servers.
- Centralised DNS management simplifies the administration of large network environments.

The following DNS records are commonly used within network infrastructure.

| Record Type | Purpose |
|:------------|:--------|
| A | Maps a hostname to an IPv4 address |
| AAAA | Maps a hostname to an IPv6 address |
| PTR | Maps an IP address to a hostname |
| CNAME | Creates an alias for another hostname |
| MX | Identifies mail servers for a domain |
| NS | Identifies authoritative name servers |
| SOA | Contains administrative information about a DNS zone |

### Dynamic Host Configuration Protocol (DHCP)

- DHCP automatically assigns network configuration information to client devices.
- It reduces the need to configure individual devices manually.
- DHCP can distribute IP addresses, subnet masks, default gateways and DNS server addresses.
- DHCP uses UDP ports 67 and 68.
- Address leases allow IP addresses to be reused when clients leave the network.

The initial DHCP address allocation process is commonly known as DORA.

| Stage | Description |
|:------|:------------|
| Discover | The client searches for available DHCP servers |
| Offer | A DHCP server offers an available IP address |
| Request | The client requests the offered configuration |
| Acknowledge | The server confirms the address allocation |

### Dnsmasq

- Dnsmasq is a lightweight application that provides DNS forwarding, caching and DHCP services.
- It can provide local hostname resolution for devices within a network.
- DHCP reservations can associate specific devices with predetermined IP addresses.
- Its relatively simple configuration makes it suitable for smaller network environments and regional offices.
- Ansible can automate the generation and deployment of Dnsmasq configuration files.

### BIND9

- BIND9 is an open-source DNS server that supports authoritative DNS services.
- It uses zone files to store and manage DNS records.
- Forward lookup zones resolve hostnames into IP addresses.
- Reverse lookup zones resolve IP addresses into hostnames.
- Ansible can automate the installation, configuration and validation of BIND9 servers.

### Comparison of Dnsmasq and BIND9

| Feature | Dnsmasq | BIND9 |
|:--------|:--------|:------|
| DNS resolution | Supported | Supported |
| Integrated DHCP | Yes | No |
| DNS forwarding | Supported | Supported |
| Configuration complexity | Relatively low | Higher |
| Resource requirements | Generally lower | Dependent on deployment scale |
| Proposed application | Regional offices | Centralised authoritative DNS |

### Relevance to Sirius Cybernetics Corporation

Sirius Cybernetics Corporation requires a consistent method of assigning IP addresses and resolving hostnames across its expanding regional infrastructure.

Dnsmasq could provide local DHCP and DNS services within regional offices, allowing hot-desk workstations to receive network configuration automatically. BIND9 could provide centralised authoritative DNS services at the head office.

Ansible could generate configuration files from approved inventory information, reducing manual administration and the likelihood of inconsistent DNS records or address allocations.

This approach supports customer requirement R2 within the proposed solution.

## Exercises and results

### Exercise 1 – Automating Dnsmasq configuration

The first practical exercise involved configuring Dnsmasq using Ansible and generating local DNS entries from inventory information.

The laboratory environment included the following Ubuntu hosts.

| Hostname | IP Address |
|:---------|:-----------|
| ubuntu-1.lab.example.com | 192.168.100.10 |
| ubuntu-2.lab.example.com | 192.168.100.20 |

The Dnsmasq deployment playbook can be executed from the relevant Ansible project directory using:

```bash
ansible-playbook setup-dnsmasq-server.yml
```

The deployment process included:

- Installing Dnsmasq.
- Generating configuration information from the Ansible inventory.
- Creating local hostname mappings.
- Starting the Dnsmasq service.
- Restarting the service through an Ansible handler when configuration changes were made.

An illustrative example of a Dnsmasq hostname configuration is shown below.

```ini
host-record=ubuntu-1.lab.example.com,192.168.100.10
host-record=ubuntu-2.lab.example.com,192.168.100.20
```

**Observed result:** The Ansible playbook configured the local DNS entries and started the Dnsmasq service successfully.

| Play recap | Result |
|:-----------|:-------|
| OK | 12 |
| Changed | 9 |
| Unreachable | 0 |
| Failed | 0 |

**Supporting evidence:** COM511 AE1 Report, Appendix F, Figure F1, page 41.

### Exercise 2 – Verifying DHCP leases and hostname resolution

The next exercise examined DHCP address allocation and communication between the Ubuntu virtual machines.

The DHCP lease file can be inspected using:

```bash
cat /var/lib/misc/dnsmasq.leases
```

Network connectivity and hostname resolution can be tested using:

```bash
ping -c 4 ubuntu-2.lab.example.com
```

The purpose of these checks was to:

- Verify that DHCP leases had been allocated.
- Confirm that the assigned IP addresses matched the expected configuration.
- Verify that hostnames resolved correctly.
- Confirm communication between the virtual machines.

**Observed result:** The DHCP lease file contained both Ubuntu hosts with their expected addresses. The hostname `ubuntu-2.lab.example.com` resolved to `192.168.100.20`, and all four ICMP requests received replies.

| Connectivity Test | Result |
|:------------------|:-------|
| Destination | ubuntu-2.lab.example.com |
| Resolved IP address | 192.168.100.20 |
| Packets transmitted | 4 |
| Packets received | 4 |
| Packet loss | 0% |

The lease information demonstrated address allocation, while the successful ping demonstrated hostname resolution and network connectivity.

**Supporting evidence:** COM511 AE1 Report, Appendix F, Figure F2, page 41.

### Exercise 3 – Deploying BIND9 using Ansible

The second Ansible project demonstrated the automated deployment of a BIND9 DNS server.

The deployment playbook can be executed using:

```bash
ansible-playbook -i inventory.ini dns_server.yml
```

The configuration process included:

- Installing BIND9.
- Deploying DNS configuration files.
- Creating directories for DNS zones and logs.
- Configuring forward lookup zones.
- Configuring reverse lookup zones.
- Validating the DNS configuration.
- Enabling and starting the DNS service.

The laboratory environment used the following DNS server.

| Parameter | Value |
|:----------|:------|
| Server hostname | dns1 |
| DNS server address | 192.168.100.250 |
| Forward lookup zone | practice.local |
| Reverse lookup zone | 100.168.192.in-addr.arpa |

An illustrative example of the forward DNS records is shown below.

```dns
web01    IN    A    192.168.100.10
app01    IN    A    192.168.100.20
```

The corresponding reverse DNS records are shown below.

```dns
10    IN    PTR    web01.practice.local.
20    IN    PTR    app01.practice.local.
```

**Observed result:** The Ansible deployment successfully configured the forward and reverse zones, validated the configuration and started the BIND9 service.

| Play recap | Result |
|:-----------|:-------|
| OK | 12 |
| Changed | 8 |
| Failed | 0 |

**Supporting evidence:** COM511 AE1 Report, Appendix F, Figure F3, page 42.

### Exercise 4 – Testing forward and reverse DNS resolution

The `dig` command allows DNS servers to be queried directly and provides detailed information about DNS responses.

#### Forward DNS lookups

```bash
dig @192.168.100.250 web01.practice.local
dig @192.168.100.250 app01.practice.local
```

#### Reverse DNS lookups

```bash
dig @192.168.100.250 -x 192.168.100.10
dig @192.168.100.250 -x 192.168.100.20
```

The laboratory evidence produced the following results.

| Query | Expected Response | Status |
|:------|:------------------|:-------|
| web01.practice.local | 192.168.100.10 | Successful |
| app01.practice.local | 192.168.100.20 | Successful |
| 192.168.100.10 | web01.practice.local | Successful |
| 192.168.100.20 | app01.practice.local | Successful |

**Observed result:** All four DNS queries returned matching forward and reverse records. This demonstrated consistency between the A and PTR records configured on the BIND9 server.

The Dnsmasq and BIND9 exercises used different DNS zones. Further testing would be required to demonstrate DNS forwarding between regional offices and the central infrastructure.

**Supporting evidence:** COM511 AE1 Report, Appendix F, Figure F4, page 42.

### Practical Files

- [Session 3 Coursework](../../session3/)
- [Session 3 Teaching Materials](../../../sessions/session3/)
- [Dnsmasq Ansible Project](../../../sessions/session3/vagrant-examples/example3-1/ansible/project-ansible3-1/)
- [Dnsmasq Server Playbook](../../../sessions/session3/vagrant-examples/example3-1/ansible/project-ansible3-1/setup-dnsmasq-server.yml)
- [Guest DNS Configuration](../../../sessions/session3/vagrant-examples/example3-1/ansible/project-ansible3-1/setup-guest-dns.yml)
- [BIND9 Ansible Project](../../../sessions/session3/vagrant-examples/example3-1/ansible/project-ansible3-2/)
- [BIND9 Deployment Playbook](../../../sessions/session3/vagrant-examples/example3-1/ansible/project-ansible3-2/dns_server.yml)

## Summary of learning

- I developed a greater understanding of the relationship between DNS and DHCP.
- I learned how DHCP reduces manual network configuration and supports efficient address management.
- I understood how Dnsmasq combines DNS and DHCP functionality.
- I learned how BIND9 manages forward and reverse DNS zones.
- I developed an understanding of A and PTR records.
- I learned how to interpret DHCP lease information.
- I understood how the `dig` command can be used to verify DNS configurations.
- I recognised how Ansible can automate the deployment of essential network services.
- I understood the importance of validating configuration files before restarting network services.
- I recognised the need to test individual services and their integration separately.

During my first year, I studied DNS and DHCP as part of networking fundamentals. This session expanded my understanding by introducing the configuration and automation of these services within Linux environments.

I found the relationship between Ansible inventory information and automatically generated DNS records particularly useful. Maintaining a central source of configuration information could reduce administrative errors when deploying new regional offices.

The session also demonstrated the importance of verifying network services through multiple methods. A successful connectivity test alone does not confirm that every aspect of DNS and DHCP has been configured correctly.

## References and Further Reading

- [COM511 – Session 3 Course Materials](../../../sessions/session3/)
- [COM511 – Session 3 Notes](../../../sessions/session3/docs/sessionNotes.md)
- [Dnsmasq – Official Documentation](https://thekelleys.org.uk/dnsmasq/doc.html)
- [ISC – BIND9 Documentation](https://bind9.readthedocs.io/)
- [Ubuntu – Domain Name Service (DNS)](https://ubuntu.com/server/docs/how-to/networking/install-dns/)
- [RFC 1034 – Domain Names: Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034)
- [RFC 1035 – Domain Names: Implementation and Specification](https://www.rfc-editor.org/rfc/rfc1035)
- [RFC 2131 – Dynamic Host Configuration Protocol](https://www.rfc-editor.org/rfc/rfc2131)

---

[Previous Session – Automated Server Provisioning](./session2.md) | [Next Session – Automated Bare Metal Deployment](./session4.md)
