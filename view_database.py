
from database import fetch_events

events = fetch_events(limit=100)

print("\nCAPTURED HONEYPOT EVENTS")
print("=" * 40)

for event in events:
    print("Event ID:", event["id"])
    print("Timestamp:", event["timestamp"])
    print("Event Type:", event["event_type"])
    print("Source IP:", event["source_ip"])
    print("Username:", event["username"])
    print("Path:", event["path"])
    print("Details:", event["details"])
    print("-" * 40)
