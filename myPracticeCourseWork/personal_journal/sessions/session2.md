[Personal Journal](../README.md) | [Session Notes](./README.md)

# Session 2 – Automated Server Provisioning

## Topics covered

- Introduction to automated server provisioning.
- Understanding the Linux operating system structure.
- Linux package management using APT and YUM/DNF.
- Managing system services using systemd.
- Introduction to Ansible and configuration management.
- Understanding Ansible controllers and managed nodes.
- Creating and managing Ansible inventory files.
- Writing and executing YAML playbooks.
- Automating Apache web server installation.
- Using Ansible roles and conditional tasks across different operating systems.
- Understanding idempotency in infrastructure automation.

## Personal Notes and research following this session

### Automated Server Provisioning

- Server provisioning involves preparing a server for its intended operational purpose.
- Traditional provisioning requires administrators to install software, configure services and apply settings manually.
- Automated provisioning allows these tasks to be repeated across multiple servers using predefined configurations.
- Automation can reduce deployment time, administrative workload and configuration inconsistencies.

### Ansible

- Ansible is an open-source automation platform used for configuration management, application deployment and infrastructure provisioning.
- Ansible normally communicates with Linux managed nodes through SSH.
- An agent does not need to be permanently installed on each managed Linux machine.
- Configuration instructions are written in YAML playbooks.
- Ansible modules provide reusable functionality for tasks such as installing packages, managing files and controlling services.

### Ansible Inventory

An inventory identifies the machines managed by Ansible and allows them to be organised into groups.

An illustrative inventory structure is shown below.

```ini
[ubuntu_hosts]
ubuntu_1

[rocky_hosts]
rocky_1
```

Grouping servers allows administrators to apply different configurations according to operating system, location or operational purpose.

### Linux Package Management

Different Linux distributions use different package management systems and service names.

| Component | Ubuntu | Rocky Linux |
|:----------|:-------|:------------|
| Operating system family | Debian | Red Hat |
| Package manager | APT | DNF |
| Apache package | apache2 | httpd |
| Apache service | apache2 | httpd |
| Service management | systemd | systemd |

These differences must be considered when developing automation that supports multiple operating systems.

### Idempotency

- Idempotency means that repeatedly applying the same configuration should maintain the desired system state without making unnecessary changes.
- Ansible can check whether a package is already installed or a service is already running.
- This is particularly useful when maintaining large numbers of servers.
- Reviewing the Ansible play recap helps administrators identify whether a deployment introduced changes or encountered errors.

### Relevance to Sirius Cybernetics Corporation

Sirius Cybernetics Corporation requires two additional regional proxy servers and two additional head office servers whenever a new regional office is opened.

Ansible could automate software installation, service configuration and administrative tasks across these servers. Reusable playbooks and roles could establish a consistent configuration while allowing individual offices to have different network addresses and hostnames.

This would support the proposed weekly deployment schedule and reduce the amount of manual configuration required from system administrators.

## Exercises and results

### Exercise 1 – Provisioning Apache using Vagrant

The first practical example demonstrates how Vagrant can provision an Ubuntu virtual machine and install Apache automatically.

The following commands can be used to deploy the virtual machine and verify the web service.

```bash
vagrant up
vagrant ssh
```

```bash
sudo systemctl status apache2
curl -I http://localhost
```

The service status command checks whether Apache is running, while the HTTP request verifies whether the local web server responds.

**Observed result:** The laboratory evidence shows Apache being installed and enabled during provisioning. The subsequent service check confirms that Apache was running and returned an HTTP 200 response.

**Supporting evidence:** COM511 AE1 Report, Appendix E, Figures E1–E2, page 38.

### Exercise 2 – Automating Apache installation on Ubuntu

The following playbook is taken from the Session 2 teaching materials.

```yaml
---

- hosts: ubuntu_hosts

  tasks:
    - name: install apache2
      ansible.builtin.apt:
        name: apache2
        update_cache: yes
        state: latest
      become: true

    - name: Start Apache
      ansible.builtin.service:
        name: apache2
        state: started
        enabled: true
      become: true
```

The playbook performs the following operations:

- Targets machines belonging to the `ubuntu_hosts` inventory group.
- Updates the package cache.
- Installs the latest available Apache package.
- Starts the Apache service.
- Enables Apache to start automatically during system boot.
- Uses privilege escalation to perform administrative tasks.

The playbook can be executed using the following command.

```bash
ansible-playbook -i inventory.ini playbook-ubuntu-apache.yml
```

**Observed result:** The Ubuntu play recap recorded three successful tasks, including one changed task, with no failed or unreachable hosts.

| Play recap | Result |
|:-----------|:-------|
| OK | 3 |
| Changed | 1 |
| Unreachable | 0 |
| Failed | 0 |

**Supporting evidence:** COM511 AE1 Report, Appendix E, Figure E3, page 39.

### Exercise 3 – Automating Apache installation on Rocky Linux

Rocky Linux requires a different Apache package and service name. The playbook must also account for the operating system's firewall configuration.

The corresponding Session 2 playbook can be executed using:

```bash
ansible-playbook -i inventory.ini playbook-rocky-apache.yml
```

The practical example covers:

- Installing the `httpd` package.
- Starting and enabling the Apache service.
- Configuring firewall access for HTTP and HTTPS.
- Reviewing the Ansible play recap.

**Observed result:** The Rocky Linux playbook completed without reporting any changes. This is consistent with the server already meeting the requested configuration.

**Supporting evidence:** COM511 AE1 Report, Appendix E, Figure E4, page 39.

### Exercise 4 – Using reusable Ansible roles

The Session 2 course materials include an Ansible role named `installApache`. This role uses operating system information to determine which tasks should be executed.

```yaml
---
- debug:
    msg: "Running tasks for OS Family: {{ ansible_facts['os_family'] }}"

- name: Load OS specific tasks (RHEL)
  include_tasks: Rhel.yml
  when: ansible_facts["os_family"] == 'RedHat'

- name: Load OS specific tasks (Debian)
  include_tasks: Debian.yml
  when: ansible_facts["os_family"] == 'Debian'
```

This approach allows a single role to support multiple Linux distributions.

- Ansible collects information about each managed machine.
- Conditional statements identify the operating system family.
- Debian-based machines execute the Debian-specific tasks.
- Red Hat-based machines execute the RHEL-specific tasks.
- Unnecessary tasks are skipped.

The combined playbook can be executed using:

```bash
ansible-playbook -i inventory.ini playbook-all-apache.yml
```

**Observed result:** The laboratory example demonstrates that Ansible selected the appropriate tasks according to the operating system family. The play recap reported no failed or unreachable hosts.

The inclusion of the Ansible controller in the results also highlighted the importance of checking inventory groups before executing automated deployments.

**Supporting evidence:** COM511 AE1 Report, Appendix E, Figure E5, page 40.

### Practical Files

- [Session 2 Coursework](../../session2/)
- [Session 2 Teaching Materials](../../../sessions/session2/)
- [Ansible Inventory](../../../sessions/session2/vagrant-examples/example2-2/ansible/project-ansible2-2/inventory.ini)
- [Ubuntu Apache Playbook](../../../sessions/session2/vagrant-examples/example2-2/ansible/project-ansible2-2/playbook-ubuntu-apache.yml)
- [Rocky Linux Apache Playbook](../../../sessions/session2/vagrant-examples/example2-2/ansible/project-ansible2-2/playbook-rocky-apache.yml)
- [Reusable Apache Role](../../../sessions/session2/vagrant-examples/example2-2/ansible/project-ansible2-2/roles/installApache/tasks/main.yml)

## Summary of learning

- I developed an understanding of automated server provisioning using Ansible.
- I learned how inventory files organise managed machines into logical groups.
- I understood how YAML playbooks define repeatable configuration tasks.
- I learned how Ansible modules manage packages and system services.
- I recognised the differences between Ubuntu and Rocky Linux when installing and configuring Apache.
- I developed an understanding of conditional execution and reusable Ansible roles.
- I learned how to interpret Ansible play recaps and distinguish successful tasks from configuration changes.
- I understood the importance of idempotency when maintaining consistent infrastructure.
- I recognised the risks associated with targeting incorrect machines during automated deployments.

This session expanded my understanding of infrastructure automation by demonstrating how server configuration can be managed centrally. Previously, I was more familiar with installing packages and configuring services manually through terminal commands.

I found the use of reusable Ansible roles particularly useful because they allow administrators to support different operating systems without maintaining completely separate deployment processes. This approach would be valuable when managing infrastructure across multiple regional offices.

## References and Further Reading

- [COM511 – Session 2 Course Materials](../../../sessions/session2/)
- [COM511 – Session 2 Notes](../../../sessions/session2/docs/sessionNotes.md)
- [Ansible – Getting Started](https://docs.ansible.com/ansible/latest/getting_started/index.html)
- [Ansible – Building an Inventory](https://docs.ansible.com/ansible/latest/inventory_guide/intro_inventory.html)
- [Ansible – Introduction to Playbooks](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_intro.html)
- [Ansible – Roles](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_reuse_roles.html)
- [Apache HTTP Server Documentation](https://httpd.apache.org/docs/2.4/)

---

[Previous Session – Introduction to Network Systems Automation](./session1.md) | [Next Session – Core Network Services](./session3.md)
