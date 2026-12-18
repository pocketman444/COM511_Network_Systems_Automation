"""Offline comparison of the recorded test counts. No traffic is sent."""
import csv
from pathlib import Path
with Path(__file__).with_name("policy.csv").open() as source:
    rows = list(csv.DictReader(source))
pilot = [r for r in rows if r["scope"] == "proposed pilot"]
assert pilot and all(r["source"] != "any" for r in pilot if r["action"] == "allow")
assert any(r["source"]=="desk clients" and r["destination"]=="management network" and r["action"]=="deny" for r in pilot)
print("Pilot table checks passed")
for state, sent, received in [("connected",4,4), ("disconnected",4,0)]:
    print(state, "recorded loss: {:.0%}".format(1 - received / sent))
