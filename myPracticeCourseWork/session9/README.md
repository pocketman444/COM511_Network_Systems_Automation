# Session 9 – Firewall policy and VPN observations

[Course materials](../../sessions/session9/) · [Journal](../personal_journal/sessions/session9.md)

Reconstructed with ChatGPT assistance using the COM511 course materials and report appendices K and L. These files were prepared after the lab. Earlier screenshots do not validate this version. Live deployment remains untested.

policy.csv separates the broad lab rule in Figure K1 from two proposed pilot controls. It is a design worksheet, not an OPNsense export. Never import it as a firewall backup.

Run `python check.py` to check the proposed rows and calculate loss from Figures K3 and K4. The recorded destination was 10.8.0.1. Timeouts cannot establish which rule determined the result. The SSH and Ansible checks in Appendix L concern a different endpoint, 192.168.0.10. No live network checks are performed.

For the pilot, record permitted application access, blocked management access and the result after tunnel recovery. Keep original VPN profiles, keys and device backups out of Git.
