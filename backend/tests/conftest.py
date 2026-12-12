from datetime import datetime, timedelta, timezone

import mongomock
import pytest
from rest_framework.test import APIClient

from api import db


@pytest.fixture(autouse=True)
def database():
    database = mongomock.MongoClient(tz_aware=True).test
    db.use(database)
    return database


def client_for(email):
    client = APIClient()
    body = {"email": email, "password": "password123"}
    client.post("/api/auth/register", body, format="json")
    token = client.post("/api/auth/login", body, format="json").data["token"]
    client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
    return client


@pytest.fixture
def admin():
    return client_for("admin@example.com")


@pytest.fixture
def user():
    return client_for("user@example.com")


def event_data(**changes):
    starts = datetime.now(timezone.utc) + timedelta(days=5)
    return {"code": "EV1", "name": "Rock Night", "venue": "Arena", "category": "concert",
            "starts_at": starts.isoformat(), "price": 100, "seats": 10, **changes}
