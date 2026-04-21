from datetime import datetime
from collections import defaultdict

def detect_spikes(parsed_data, threshold=3):
    buckets = defaultdict(list)

    for record in parsed_data:
        ts = datetime.fromisoformat(record["timestamp"])

        window = ts.replace(minute=(ts.minute // 5) * 5, second=0, microsecond=0)

        key = (record["geo"], window)
        buckets[key].append(record)

    for key, records in buckets.items():
        spike_flag = len(records) > threshold

        for r in records:
            r["spike"] = spike_flag

    return parsed_data