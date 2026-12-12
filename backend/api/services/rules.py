"""Business rules shared by the services."""
from datetime import datetime, timezone


def has_started(event):
    return event["starts_at"] <= datetime.now(timezone.utc)