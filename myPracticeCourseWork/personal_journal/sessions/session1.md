[Personal Journal](../README.md) | [Session Notes](./README.md)

# Session 1 – Introduction to Network Systems Automation

## Topics covered

- Introduction to network systems automation and its importance in modern IT infrastructure.
- Understanding Infrastructure as Code (IaC).
- Introduction to DevOps and DevSecOps practices.
- Version control using Git and GitHub.
- Forking, cloning, committing and synchronising repositories.
- Virtualisation and the differences between Type 1 and Type 2 hypervisors.
- Installing and configuring Oracle VirtualBox and Vagrant.
- Introduction to Vagrantfiles and automated virtual machine deployment.
- Secure Shell (SSH) and remote system administration.

## Personal Notes and research following this session

### Infrastructure as Code (IaC)

- Infrastructure as Code allows infrastructure to be defined and managed through configuration files.
- Automating repetitive administrative tasks can reduce human error and improve consistency.
- Configuration files can be stored in a Git repository, allowing administrators to track changes and restore previous configurations.
- Identical environments can be recreated without manually repeating every installation and configuration step.

### Virtualisation

- Virtualisation allows multiple operating systems to run independently on a single physical computer.
- Type 1 hypervisors operate directly on physical hardware, whereas Type 2 hypervisors operate through a host operating system.
- Oracle VirtualBox is an example of a Type 2 hypervisor.
- Virtual machines provide an isolated environment for testing infrastructure configurations without directly modifying the host operating system.

### Git and GitHub

- Git is a distributed version control system that records changes to files.
- GitHub provides remote repository hosting and collaboration facilities.
- Forking creates a personal copy of an existing GitHub repository.
- Cloning creates a local working copy of a repository.
- Commits provide a record of changes, while pushing transfers local commits to a remote repository.

### Vagrant

- Vagrant simplifies the creation and management of virtual development environments.
- A Vagrantfile defines the configuration of a virtual machine.
- Vagrant boxes provide reusable base operating system images.
- Vagrant works with providers such as VirtualBox to manage virtual machines.

### Relevance to Sirius Cybernetics Corporation

Sirius Cybernetics Corporation requires a repeatable process for deploying infrastructure as new regional offices are established.

Infrastructure as Code could help the organisation maintain consistent configurations across multiple locations. GitHub could provide centralised version control, while Vagrant could be used to develop and test deployment configurations before introducing them into the production environment.

This approach could reduce administrative workload, configuration inconsistencies and deployment time.

## Exercises and results

### Exercise 1 – GitHub repository setup

- Forked the COM511 Network Systems Automation repository.
- Established a personal repository for practical coursework and learning records.
- Created a local working copy of the repository.
- Used Git to manage changes and synchronise course materials.
- Identified the `myPracticeCourseWork` directory as the designated location for personal practical exercises.

**Repository:** [My COM511 GitHub Repository](https://github.com/pocketman444/COM511_Network_Systems_Automation)

**Result:** A personal GitHub repository and local working environment were established for the module.

### Exercise 2 – Installation of development tools

The development environment included the following software:

| Software | Purpose |
|:---------|:--------|
| Git | Version control and repository management |
| GitHub | Remote repository hosting |
| Oracle VirtualBox | Virtual machine management |
| Vagrant | Automated virtual machine deployment |

The following commands can be used to verify the installation of these tools.

```bash
git --version
vagrant --version
VBoxManage --version
```

**Result:** Git, Vagrant and VirtualBox were installed and available for subsequent practical exercises.

### Exercise 3 – Understanding Vagrant configuration

The following example from the Session 1 course materials demonstrates how an Ubuntu virtual machine can be defined using a Vagrantfile.

```ruby
Vagrant.configure("2") do |config|
  config.vm.box = "bento/ubuntu-24.04"
end
```

- `Vagrant.configure("2")` specifies the Vagrant configuration format.
- `config.vm.box` identifies the operating system image used to create the virtual machine.
- `bento/ubuntu-24.04` specifies an Ubuntu 24.04 base box.

The following commands are used to manage the virtual machine throughout its lifecycle.

| Command | Function |
|:--------|:---------|
| `vagrant up` | Creates and starts the virtual machine |
| `vagrant status` | Displays the current virtual machine state |
| `vagrant ssh` | Establishes an SSH connection to the virtual machine |
| `vagrant halt` | Shuts down the virtual machine |
| `vagrant reload` | Restarts the virtual machine and applies configuration changes |
| `vagrant destroy` | Removes the virtual machine |

**Practical files:** [Session 1 Coursework](../../session1/)

**Course example:** [Ubuntu 24.04 Vagrantfile](../../../sessions/session1/vagrant-examples/bento/ubuntu-24.04/Vagrantfile)

## Summary of learning

- I developed an understanding of why automation is important when managing large numbers of servers and network devices.
- I learned how Git and GitHub support version control and the management of infrastructure configurations.
- I gained experience preparing a virtualisation environment using VirtualBox and Vagrant.
- I understood how a Vagrantfile can make virtual machine deployment repeatable.
- I recognised the importance of maintaining an organised repository and separating personal coursework from the original teaching materials.
- I identified the potential benefits of Infrastructure as Code for organisations experiencing rapid infrastructure growth.

Before this session, most of my experience involved manually configuring systems. This session introduced me to a different approach in which infrastructure can be defined, stored and reproduced using configuration files. I particularly found the relationship between version control and infrastructure automation useful, as it provides a way to track configuration changes and maintain consistency across multiple environments.

## References and Further Reading

- [COM511 – Session 1 Course Materials](../../../sessions/session1/)
- [HashiCorp – Introduction to Vagrant](https://developer.hashicorp.com/vagrant/intro)
- [HashiCorp – Vagrantfile Documentation](https://developer.hashicorp.com/vagrant/docs/vagrantfile)
- [HashiCorp – Vagrant Command-Line Interface](https://developer.hashicorp.com/vagrant/docs/cli)
- [Git – Official Documentation](https://git-scm.com/doc)
- [GitHub – Forking a Repository](https://docs.github.com/en/get-started/quickstart/fork-a-repo)
- [Oracle – VirtualBox User Manual](https://www.virtualbox.org/manual/)

---

[Next Session – Automated Server Provisioning](./session2.md)
