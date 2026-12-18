# Session 10 – GNS3 project and Ethernet link

[Course materials](../../sessions/session10/) · [Journal](../personal_journal/sessions/session10.md)

Reconstructed with ChatGPT assistance using the COM511 course materials and report appendices N. These files were prepared after the lab. Earlier screenshots do not validate this version. Live deployment remains untested.

project.json describes a new project. link.example.json models adapter 0 and port 0 at each end of the link in Figure N3. These are request bodies, not an exported .gns3 topology.

For an offline demonstration run the following with synthetic IDs.

```sh
python build_link.py 00000000-0000-4000-8000-000000000001 00000000-0000-4000-8000-000000000002
```

The script prints JSON only. For a lab exercise substitute two existing node IDs from the same project and verify that both ports are available. Record the returned link ID separately if you create the link in GNS3. The five replies in Figure N4 do not identify the source or establish the path through this link.
