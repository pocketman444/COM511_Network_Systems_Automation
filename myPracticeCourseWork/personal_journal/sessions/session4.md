[Personal Journal](../README.md) | [Session Notes](./README.md)

# Session 4 – Automated Bare Metal Deployment

## Topics covered

- Introduction to automated bare metal server deployment.
- Preboot Execution Environment (PXE).
- Network-based operating system installation.
- Dynamic Host Configuration Protocol (DHCP).
- Trivial File Transfer Protocol (TFTP).
- Network File System (NFS).
- HTTP-based installation using NGINX.
- Configuring PXE servers and clients using Vagrant.
- Ubuntu Server installation over a network.
- Verification of network boot services and operating system installation.
- Understanding automated and unattended operating system deployment.

## Personal Notes and research following this session

### Bare Metal Deployment

- Bare metal deployment involves installing an operating system directly onto physical hardware.
- Traditional installation methods often require physical installation media, such as USB drives.
- Network-based deployment allows administrators to distribute operating systems from a centralised server.
- Automated deployment can reduce installation time and improve configuration consistency.
- Virtual machines can simulate bare metal deployment environments for development and testing.

### Preboot Execution Environment (PXE)

PXE allows a computer to initiate the operating system boot process through a network interface before loading an operating system from its local storage.

A typical PXE deployment follows these stages:

1. The client starts with network boot enabled.
2. The client requests network configuration using DHCP.
3. The DHCP service provides network settings and boot information.
4. The client retrieves the initial boot files using TFTP.
5. The bootloader loads the required kernel and initial RAM filesystem.
6. Installation resources are retrieved through HTTP or NFS.
7. The operating system installation begins.
8. Following installation, the machine can be configured to boot from its local storage.

### Network Services Used in PXE Deployment

| Service | Function | Common Port |
|:--------|:---------|:------------|
| DHCP | Provides IP configuration and network boot information | UDP 67/68 |
| TFTP | Transfers initial network boot files | UDP 69 |
| HTTP | Distributes installation resources | TCP 80 |
| NFS | Provides access to shared installation files | TCP/UDP 2049 |
| SSH | Supports remote server administration | TCP 22 |

### Trivial File Transfer Protocol (TFTP)

- TFTP is a lightweight file transfer protocol.
- It is commonly used during the initial stages of network booting.
- TFTP can distribute bootloaders, kernel images and configuration files.
- TFTP does not provide built-in authentication or encryption.
- Access should therefore be restricted to trusted provisioning networks.

### Network File System (NFS)

- NFS allows directories hosted on a remote server to be accessed across a network.
- Installation files can be stored centrally and shared between multiple clients.
- NFS can reduce the need to maintain separate copies of installation media.
- Access permissions and network restrictions are important when configuring shared directories.

### HTTP-Based Installation

- An HTTP server such as NGINX can distribute operating system installation resources.
- Installation files can be retrieved from a centralised URL.
- HTTP-based deployment can simplify the distribution of large installation images.
- The choice between HTTP and NFS depends on available memory, network capacity and deployment requirements.

### Comparison of Deployment Methods

| Feature | Traditional Installation | PXE Deployment |
|:--------|:-------------------------|:---------------|
| Installation media | USB or physical media | Network-based resources |
| Manual intervention | Generally higher | Can be reduced through automation |
| Deployment consistency | Dependent on administrator | Standardised configurations |
| Scalability | Limited by manual processes | Supports multiple clients |
| Centralised management | Limited | Supported |
| Network dependency | Lower | Higher |

### Relevance to Sirius Cybernetics Corporation

Sirius Cybernetics Corporation requires the deployment of four additional servers whenever a new regional office is established. Two servers are required at the regional office and two additional servers are required at the head office.

PXE deployment could provide a standardised method of installing operating systems across these machines without requiring individual USB installation media.

Combining PXE with unattended installation configurations and Ansible would allow the organisation to automate the initial operating system installation and subsequent software configuration.

A dedicated provisioning VLAN could isolate deployment traffic from normal business operations and reduce the risk of unauthorised devices accessing installation resources.

## Exercises and results

### Exercise 1 – Preparing the PXE environment

The practical environment used Vagrant and VirtualBox to create separate virtual machines representing a provisioning server and a network boot client.

The environment included the following components.

| Component | Configuration |
|:----------|:--------------|
| PXE server | pxe_server |
| PXE client | pxe_client |
| Server operating system | Ubuntu 24.04 |
| PXE server address | 192.168.0.254 |
| Network | pxe_network |
| Virtualisation provider | VirtualBox |
| Deployment management | Vagrant |
| Server memory | 2048 MB |

The PXE server Vagrantfile included the following network configuration.

```ruby
pxe_server.vm.network "private_network",
  ip: "192.168.0.254",
  virtualbox__intnet: "pxe_network"
```

This configuration connects the provisioning server to an internal VirtualBox network, allowing communication with the PXE client.

The following commands are used from the server directory to start and inspect the virtual machine.

```bash
vagrant up
vagrant status
```

Remote access to the server is available using:

```bash
vagrant ssh
```

**Observed result:** Vagrant reported that the `pxe_server` virtual machine was running under VirtualBox.

**Supporting evidence:** COM511 AE1 Report, Appendix G, Figure G1, page 43.

### Exercise 2 – Verifying network boot services

The PXE environment required several supporting network services to distribute boot information and installation resources.

The following commands can be used to verify their operational status.

```bash
systemctl is-active nginx
systemctl is-active isc-dhcp-server
systemctl is-active nfs-kernel-server
systemctl is-active tftpd-hpa
```

The laboratory evidence demonstrated the following service states.

| Service | Status | Purpose |
|:--------|:-------|:--------|
| NGINX | Active | HTTP installation resources |
| ISC DHCP Server | Active | Address allocation and boot information |
| NFS Server | Active | Shared installation resources |
| TFTP Server | Active | Initial boot file distribution |

**Observed result:** All four services returned an active status.

Although these results confirmed that the services were running, additional client-side testing was required to verify that the installation resources were accessible.

**Supporting evidence:** COM511 AE1 Report, Appendix G, Figure G2, page 43.

### Exercise 3 – Preparing Ubuntu installation resources

The practical exercise involved preparing an Ubuntu Server installation image for network deployment.

The Ubuntu installation image used was:

```text
ubuntu-24.04.5-live-server-amd64.iso
```

The installation process required access to the Linux kernel and initial RAM filesystem.

| File | Purpose |
|:-----|:--------|
| vmlinuz | Linux kernel used during the boot process |
| initrd | Initial RAM filesystem containing resources required during startup |
| Ubuntu ISO | Operating system installation resources |

The boot files were prepared within the following directory.

```text
/srv/tftp/ubuntu/
```

The contents of the directory can be verified using:

```bash
ls -lh /srv/tftp/ubuntu/
```

NFS exports and mounted filesystems can also be inspected using:

```bash
sudo exportfs -v
findmnt
```

These checks help identify whether the required installation resources have been prepared and shared correctly.

### Exercise 4 – Booting the PXE client

The client virtual machine was used to test the network boot environment.

The following command starts the client from its corresponding Vagrant directory.

```bash
vagrant up
```

The practical process involved:

- Starting the PXE client virtual machine.
- Requesting network configuration through DHCP.
- Retrieving the network boot files.
- Accessing the PXE boot menu.
- Selecting an Ubuntu Server installation option.
- Loading the installation environment.
- Observing the operating system installation process.

The course materials provided alternative installation methods using HTTP and NFS.

**Observed result:** The Ubuntu installation environment was reached. The supporting laboratory evidence shows disk partitioning, logical volume configuration, filesystem preparation and the beginning of operating system image extraction.

**Supporting evidence:** COM511 AE1 Report, Appendix G, Figure G3, page 44.

### Exercise 5 – Verifying the installed operating system

Following operating system installation, several Linux commands can be used to verify the installed environment.

#### Checking the operating system

```bash
cat /etc/os-release
```

#### Checking the root filesystem

```bash
findmnt /
```

#### Checking network configuration

```bash
ip address
```

The supporting evidence recorded the following results.

| Parameter | Observed Result |
|:----------|:----------------|
| Operating system | Ubuntu 24.04.5 LTS |
| Root filesystem | ext4 |
| Storage configuration | Logical volume |
| Network interface | enp0s3 |
| Network address | 192.168.0.10/24 |
| Interface state | UP |

**Observed result:** The laboratory evidence identifies a running Ubuntu Server installation with an allocated network address and configured root filesystem.

Further testing would be required to confirm fully unattended installation and independent local disk booting on physical hardware.

**Supporting evidence:** COM511 AE1 Report, Appendix G, Figure G4, page 44.

### Challenges and Troubleshooting

During this session, I encountered storage capacity issues while preparing the Ubuntu installation image and virtual machine environment.

The available storage on my primary drive became insufficient for the required installation resources. To address this, I moved my VirtualBox virtual machines and development environment to a secondary drive with greater available capacity.

This experience highlighted several important considerations:

- Checking available storage before downloading operating system images.
- Planning sufficient storage for virtual machines and installation resources.
- Maintaining an organised development directory.
- Understanding the relationship between Vagrant project directories and VirtualBox virtual machines.
- Considering hardware limitations before deploying multiple virtual systems.

### Practical Files

- [Session 4 Teaching Materials](../../../sessions/session4/)
- [Session 4 Notes](../../../sessions/session4/docs/sessionNotes.md)
- [Vagrant PXE Deployment Project](../../../sessions/session4/vagrant-examples/vagrant-pxe/)
- [PXE Server Vagrantfile](../../../sessions/session4/vagrant-examples/vagrant-pxe/server/Vagrantfile)
- [PXE Client Vagrantfile](../../../sessions/session4/vagrant-examples/vagrant-pxe/client/Vagrantfile)

## Summary of learning

- I developed an understanding of automated bare metal deployment.
- I learned how PXE enables operating system installation through a network.
- I understood the relationship between DHCP, TFTP, HTTP and NFS during network booting.
- I gained experience preparing Ubuntu installation resources.
- I learned how to verify the operational status of Linux services.
- I understood the purpose of kernel images and initial RAM filesystems.
- I developed my troubleshooting skills when managing virtual machine storage requirements.
- I recognised the importance of isolating provisioning networks.
- I understood how PXE and Ansible can complement each other during infrastructure deployment.
- I recognised the importance of testing the complete deployment process before introducing it into a production environment.

This session demonstrated how organisations can simplify operating system deployment through centralised installation resources. Previously, I was more familiar with installing operating systems through locally attached installation media.

I found the interaction between different network services particularly interesting. Each service performs a specific function, and an incorrect configuration within any of these services could prevent the entire installation process from completing.

The practical exercise also helped me appreciate the importance of resource planning. Storage limitations within my own development environment demonstrated how hardware constraints can affect infrastructure deployment and the completion of automated processes.

## References and Further Reading

- [COM511 – Session 4 Course Materials](../../../sessions/session4/)
- [COM511 – PXE Deployment Example](../../../sessions/session4/vagrant-examples/vagrant-pxe/README.md)
- [Ubuntu – Automatic Installation Documentation](https://canonical-subiquity.readthedocs-hosted.com/en/latest/intro-to-autoinstall.html)
- [Ubuntu – Network File System](https://ubuntu.com/server/docs/how-to/networking/install-nfs/)
- [HashiCorp – Vagrant Documentation](https://developer.hashicorp.com/vagrant/docs)
- [NGINX – Official Documentation](https://nginx.org/en/docs/)
- [RFC 1350 – The TFTP Protocol](https://www.rfc-editor.org/rfc/rfc1350)
- [RFC 2131 – Dynamic Host Configuration Protocol](https://www.rfc-editor.org/rfc/rfc2131)
- [RFC 4578 – DHCP Options for PXE](https://www.rfc-editor.org/rfc/rfc4578)

---

[Previous Session – DNS and DHCP](./session3.md) | [Next Session – Containerisation and Docker](./session5.md)
