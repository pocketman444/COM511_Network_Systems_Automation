# Session 7 – OpenNMS recovery and Semaphore

[Course materials](../../sessions/session7/) · [Journal](../personal_journal/sessions/session7.md)

Reconstructed with ChatGPT assistance using the COM511 course materials and report appendices I and J. These files were prepared after the lab. Earlier screenshots do not validate this version. Live deployment remains untested.

Run `python recovery.py` to calculate the 129-second interval from Figure I6. This uses recorded times only. The interruption start is unknown, so detection time cannot be calculated.

For an isolated Ansible lab, replace the example hostnames in inventory.ini with authorised lab hosts. In Semaphore use group lab_web and select install_apache.yml with the repository-relative path. Check the inventory before launching. Keep authentication outside Git. From this directory an equivalent syntax check is `ansible-playbook -i inventory.ini install_apache.yml --syntax-check`.

The playbook expects an accessible index page. A default installation returning 403 fails the final check. After a successful deployment, repeat it and compare changed tasks. Record the actual host results separately. This folder does not provision Horizon or Semaphore.
