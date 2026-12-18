[Personal Journal](../README.md) | [Session Notes](./README.md)

# Session 11 – Consolidation of Practical Work and Assessment Preparation

## Topics covered

- Reviewing practical activities from Sessions 1–10.
- Consolidating knowledge of network systems automation.
- Reviewing the Sirius Cybernetics Corporation case study.
- Identifying customer requirements.
- Evaluating suitable infrastructure technologies.
- Developing the proposed network architecture.
- Organising practical evidence and supporting documentation.
- Reviewing infrastructure scalability, security and resilience.
- Preparing the assessment report and supporting appendices.

## Personal Notes and research following this session

### Consolidation of Previous Sessions

This session provided an opportunity to review the technologies introduced throughout the module and consider how they could contribute towards a complete infrastructure automation solution.

The following table summarises the relationship between the previous practical sessions and the proposed infrastructure.

| Session | Technology | Application to Sirius Cybernetics |
|:--------|:-----------|:---------------------------------|
| 1 | Git, Vagrant and VirtualBox | Version control and repeatable development environments |
| 2 | Ansible | Automated server provisioning and configuration |
| 3 | DNS and DHCP | Automated address allocation and hostname resolution |
| 4 | PXE, TFTP and NFS | Network-based operating system deployment |
| 5 | Docker | Consistent application packaging |
| 6 | Docker Compose and NGINX | Multi-container deployment and load distribution |
| 7 | OpenNMS and Semaphore | Centralised monitoring and automation management |
| 8 | Kubernetes | Application orchestration and horizontal scaling |
| 9 | OPNsense, OpenVPN and SSH | Secure connectivity and remote administration |
| 10 | GNS3 | Virtual network testing and configuration validation |

### Reviewing Customer Requirements

The Sirius Cybernetics Corporation case study requires an infrastructure solution capable of supporting continued regional expansion.

The principal requirements considered included:

- Establishing a new regional office every week.
- Deploying two regional proxy servers per office.
- Deploying two additional head office servers per regional opening.
- Supporting up to twenty hot-desk workstations per regional office.
- Maintaining centralised configuration management.
- Providing secure communication between locations.
- Automating server and application deployment.
- Monitoring infrastructure availability.
- Maintaining control of critical infrastructure through self-hosted services.

### Infrastructure Capacity Planning

The proposed solution must remain manageable as additional regional offices are introduced.

Based on a consistent weekly deployment schedule, the following additional capacity would be required.

| Resource | Weekly Increase | Increase After 52 Weeks |
|:---------|:----------------|:------------------------|
| Regional offices | 1 | 52 |
| Regional proxy servers | 2 | 104 |
| Head office servers | 2 | 104 |
| Total additional servers | 4 | 208 |
| Maximum additional hot desks | 20 | 1,040 |

These calculations demonstrate the importance of developing a repeatable deployment process.

Manually configuring every additional server would increase administrative workload and create opportunities for inconsistent configurations.

### Proposed Infrastructure Integration

The technologies introduced throughout the module could be combined into a coordinated deployment process.

| Deployment Stage | Proposed Technology |
|:-----------------|:--------------------|
| Configuration management | Git |
| Operating system deployment | PXE |
| Server configuration | Ansible |
| Automation execution | Semaphore |
| Network addressing | DHCP |
| Name resolution | Dnsmasq and BIND9 |
| Application deployment | Docker Compose |
| Secure connectivity | OPNsense and OpenVPN |
| Remote administration | SSH |
| Infrastructure monitoring | OpenNMS Horizon and Minion |
| Network validation | GNS3 |

Kubernetes could also be considered for future application requirements where additional orchestration and scaling capabilities justify its operational complexity.

### Security Considerations

The consolidation process highlighted several security requirements that should be incorporated into the proposed infrastructure.

- Restricting administrative access to authorised users.
- Separating management, workstation and provisioning networks.
- Protecting communication between regional offices and head office.
- Maintaining controlled access to configuration repositories.
- Protecting authentication keys and sensitive configuration information.
- Reviewing infrastructure changes before deployment.
- Monitoring network availability and service failures.
- Maintaining configuration backups and recovery procedures.

## Exercises and results

### Exercise 1 – Reviewing practical evidence

The practical material from previous sessions was organised according to its relevance to the assessment requirements.

The supporting evidence was categorised into the following report appendices.

| Appendix | Supporting Material |
|:---------|:--------------------|
| Appendix E | Vagrant and Ansible |
| Appendix F | DNS and DHCP |
| Appendix G | PXE provisioning |
| Appendix H | Docker and Docker Compose |
| Appendix I | OpenNMS monitoring |
| Appendix J | Semaphore automation |
| Appendix K | Firewall and VPN |
| Appendix L | SSH and remote Ansible |
| Appendix M | Kubernetes deployment |
| Appendix N | GNS3 network testing |

**Result:** The practical evidence was organised into technology-specific appendices, allowing individual examples to be referenced from the main assessment report.

### Exercise 2 – Developing the proposed architecture

The proposed architecture was developed around a central head office and repeatable regional office infrastructure.

The design considered:

- Centralised server infrastructure.
- Regional proxy servers.
- Secure VPN communication.
- Separate network segments.
- Centralised DNS and configuration management.
- Regional DHCP services.
- Distributed infrastructure monitoring.
- Automated application deployment.

**Result:** A proposed architecture was documented within Section 3 of the assessment report and supported by the detailed network design in Appendix B.

### Exercise 3 – Reviewing automation and deployment procedures

The proposed deployment workflow was organised into the following stages:

1. Create and approve the regional office configuration.
2. Store the approved configuration within Git.
3. Prepare the required physical and virtual infrastructure.
4. Install operating systems through network provisioning.
5. Apply approved Ansible configurations.
6. Configure network services and secure connectivity.
7. Deploy the required applications.
8. Register infrastructure with the monitoring platform.
9. Perform functional and security validation.
10. Approve the regional office for operational use.

**Result:** A proposed automation workflow was developed to support consistent regional deployment and reduce repetitive administrative activities.

The workflow is documented within Section 6 and Appendix C of the assessment report.

### Exercise 4 – Identifying validation requirements

The practical examples demonstrated individual infrastructure technologies within laboratory environments.

Further validation would be required before introducing the complete solution into production.

The proposed validation activities included:

- Verifying automated operating system deployment.
- Confirming DNS and DHCP functionality.
- Testing application availability.
- Validating firewall access restrictions.
- Checking VPN connectivity and recovery.
- Confirming monitoring and alarm generation.
- Testing administrative access controls.
- Verifying backup and recovery procedures.

**Result:** The proposed validation and recovery requirements were documented within Appendix D of the assessment report.

These tests provide a framework for future pilot implementation and acceptance testing.

## Summary of learning

- I consolidated my understanding of the technologies introduced throughout the module.
- I developed a clearer understanding of how individual infrastructure services interact.
- I recognised the importance of selecting technologies according to customer requirements.
- I learned how capacity planning influences infrastructure design.
- I understood the relationship between automation, scalability and operational efficiency.
- I recognised the importance of maintaining accurate technical documentation.
- I developed an understanding of how practical evidence supports technical recommendations.
- I recognised the difference between individual laboratory demonstrations and complete production validation.

This session helped me bring together the knowledge developed throughout the previous ten sessions. Initially, I considered each technology as an individual practical exercise. Reviewing the Sirius Cybernetics Corporation case study helped me understand how these technologies could operate together within a larger infrastructure environment.

I particularly recognised the importance of selecting technologies according to business requirements. Although Kubernetes provides advanced orchestration capabilities, a simpler Docker Compose deployment may be more appropriate for smaller regional environments.

The consolidation process also demonstrated that infrastructure automation requires careful planning, documentation, security controls and validation. Automating an incorrect configuration could reproduce the same problem across multiple locations, making configuration review and testing particularly important.

## References and Supporting Materials

- [COM511 – Module Session Overview](../../../sessions/README.md)
- [COM511 – Assessment Brief](../../../sessions/AssessmentBrief.md)
- [COM511 – Assessment Advice](../../../sessions/AssessmentAdvice.md)
- [Personal Journal – Weekly Session Index](./README.md)
- [COM511 – Personal Coursework Repository](../../README.md)
- COM511 AE1 – Sirius Cybernetics Corporation Solution Recommendation Report, Sections 1–7 and Appendices A–N.

---

[Previous Session – GNS3 and Network Automation](./session10.md) | [Next Session – Final Consolidation and Submission Preparation](./session12.md)
