"""Calculate the gap between two recovery events from Appendix I, Figure I6."""
from datetime import datetime
def parse(value):
    return datetime.strptime(value, "%H:%M:%S")
gap = parse("12:03:50") - parse("12:01:41")
print("Seconds from node recovery to SNMP recovery:", int(gap.total_seconds()))
