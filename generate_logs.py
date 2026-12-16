import json
import os
import random
from datetime import datetime, timedelta, timezone

# Fixed seed ensures deterministic output every time the script runs
random.seed(42)

os.makedirs("logs", exist_ok=True)
output_file = "logs/siem_events.jsonl"

base_time = datetime(2026, 1, 15, 8, 0, 0, tzinfo=timezone.utc)
events = []

# 1. Normal baseline traffic (200 OK)
normal_users = ["alice", "bob", "charlie"]
for i in range(15):
    events.append({
        "timestamp": (base_time + timedelta(minutes=i * 2)).isoformat(),
        "event_type": "api_access",
        "user": random.choice(normal_users),
        "src_ip": f"10.0.1.{random.randint(10, 30)}",
        "endpoint": "/api/v1/profile",
        "method": "GET",
        "status_code": 200
    })

# 2. Brute-force authentication failures (401 Unauthorized)
attacker_ip = "198.51.100.77"
for i in range(8):
    events.append({
        "timestamp": (base_time + timedelta(minutes=35, seconds=i * 5)).isoformat(),
        "event_type": "auth_failure",
        "user": "admin",
        "src_ip": attacker_ip,
        "endpoint": "/api/v1/login",
        "method": "POST",
        "status_code": 401
    })

# 3. IDOR (Insecure Direct Object Reference) probes (403 Forbidden)
idor_ip = "203.0.113.45"
for target_id in range(1001, 1011):
    events.append({
        "timestamp": (base_time + timedelta(minutes=45, seconds=target_id - 1000)).isoformat(),
        "event_type": "idor_probe",
        "user": "bob",
        "src_ip": idor_ip,
        "endpoint": f"/api/v1/invoices/{target_id}",
        "method": "GET",
        "status_code": 403
    })

with open(output_file, "w") as f:
    for event in events:
        f.write(json.dumps(event) + "\n")

print(f"Generated {len(events)} deterministic SIEM events in {output_file}")
