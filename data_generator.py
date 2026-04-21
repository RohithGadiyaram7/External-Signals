import random
from datetime import datetime, timedelta, UTC
import json

locations = ["Pune", "Mumbai", "Hyderabad", "Delhi", "Bangalore"]
issues = [
    ("No signal in {}", "no_signal"),
    ("Call drops in {}", "call_drop"),
    ("Internet is very slow in {}", "slow_internet")
]

def generate_complaints(n=20):
    complaints = []
    base_time = datetime.now(UTC)

    for _ in range(n):
        location = random.choice(locations)
        text_template, issue = random.choice(issues)

        complaint = {
            "text": text_template.format(location),
            "timestamp": (base_time - timedelta(minutes=random.randint(0, 60))).isoformat()
        }

        complaints.append(complaint)

    return complaints


if __name__ == "__main__":
    data = generate_complaints()

    with open("complaints.json", "w") as f:
        json.dump(data, f, indent=2)

    print("Generated complaints.json ✅")