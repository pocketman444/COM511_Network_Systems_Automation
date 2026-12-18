"""Build a GNS3 link request offline from two existing lab node UUIDs."""
from pathlib import Path
from uuid import UUID
import json, sys
if len(sys.argv)!=3:
    raise SystemExit("Supply two node UUIDs from the same lab project")
ids = [str(UUID(x)) for x in sys.argv[1:]]
if ids[0]==ids[1]:
    raise SystemExit("Choose two different nodes")
link = json.loads(Path(__file__).with_name("link.example.json").read_text())
for node, value in zip(link["nodes"],ids):
    node["node_id"] = value
print(json.dumps(link, indent=2))
