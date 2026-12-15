
from database import (
    fetch_recent_login_counts,
    fetch_events
)

LOGIN_THRESHOLD = 5


def analyze_recent_activity():

    alerts = []

    # Rule 1: Repeated login attempts
    recent_activity = fetch_recent_login_counts(
        window_minutes=10
    )

    for item in recent_activity:

        if item["attempts"] >= LOGIN_THRESHOLD:

            alerts.append({
                "severity": "HIGH",
                "rule": "Repeated login attempts",
                "source_ip": item["source_ip"],
                "count": item["attempts"],
                "message": (
                    f'{item["attempts"]} login attempts '
                    f'from {item["source_ip"]}'
                )
            })

    # Rule 2: Access to monitored decoy paths
    recent_events = fetch_events(limit=200)

    for event in recent_events:

        if event["event_type"] == "suspicious_path":

            alerts.append({
                "severity": "MEDIUM",
                "rule": "Decoy path accessed",
                "source_ip": event["source_ip"],
                "count": 1,
                "message": (
                    f'{event["source_ip"]} requested '
                    f'{event["path"]}'
                )
            })

    return alerts
