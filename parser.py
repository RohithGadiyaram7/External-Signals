def parse_complaint(record):
    text = record["text"].lower()

    if "no signal" in text:
        issue_type = "no_signal"
        severity = "high"

    elif "call drop" in text or "call drops" in text:
        issue_type = "call_drop"
        severity = "medium"

    elif "slow" in text:
        issue_type = "slow_internet"
        severity = "low"

    else:
        issue_type = "unknown"
        severity = "low"

    words = text.split()
    location = words[-1].capitalize()

    return {
        "text": record["text"],
        "issue_type": issue_type,
        "geo": location,
        "severity": severity,
        "timestamp": record["timestamp"]
    }