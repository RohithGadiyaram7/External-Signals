import json
from parser import parse_complaint

with open("complaints.json", "r") as f:
    data = json.load(f)

parsed = [parse_complaint(r) for r in data[:5]]

for p in parsed:
    print(p)