def normalize(record):
    return {
        "event_type": "external",
        "timestamp": record["timestamp"],
        "geo": record["geo"],
        "entity_id": f"{record['geo'].lower()}_cluster",
        "domain": "RAN",
        "name": record["issue_type"],
        "value": 1,
        "severity": record["severity"],
        "tags": {
            "category": "user_complaint",
            "spike": record.get("spike", False)
        }
    }