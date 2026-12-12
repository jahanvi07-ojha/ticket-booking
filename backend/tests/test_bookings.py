from datetime import datetime, timezone

import pytest
from conftest import client_for, event_data


@pytest.fixture
def event(admin):
    return admin.post("/api/events", event_data(), format="json").data["id"]


def book(client, event, tickets):
    return client.post(f"/api/events/{event}/book", {"tickets": tickets}, format="json")


def seats(client):
    return client.get("/api/events").data["results"][0]["seats"]


def test_booking_records_total_and_reduces_seats(user, event):
    response = book(user, event, 2)
    assert response.status_code == 201
    assert (response.data["total_price"], response.data["status"]) == (200, "confirmed")
    assert seats(user) == 8
    assert len(user.get("/api/bookings/me").data["results"]) == 1


@pytest.mark.parametrize("tickets", [0, -1, 1.5, "2", True, None, 11])
def test_invalid_ticket_count_leaves_seats_unchanged(user, event, tickets):
    assert book(user, event, tickets).status_code == 400
    assert seats(user) == 10


def test_past_event_cannot_be_booked(user, event, database):
    database.events.update_one({}, {"$set": {"starts_at": datetime(2020, 1, 1, tzinfo=timezone.utc)}})
    assert book(user, event, 1).status_code == 400


def test_cancel_once_by_owner_only(user, event):
    url = f"/api/bookings/{book(user, event, 3).data['id']}/cancel"
    assert client_for("other@example.com").post(url).status_code == 403
    assert user.post(url).data["status"] == "cancelled"
    assert user.post(url).status_code == 400
    assert seats(user) == 10


def test_cannot_cancel_after_event_starts(user, event, database):
    url = f"/api/bookings/{book(user, event, 1).data['id']}/cancel"
    database.events.update_one({}, {"$set": {"starts_at": datetime(2020, 1, 1, tzinfo=timezone.utc)}})
    assert user.post(url).status_code == 400


def test_event_with_active_bookings_cannot_be_deleted(admin, user, event):
    book(user, event, 1)
    assert admin.delete(f"/api/events/{event}").status_code == 409


def test_non_object_body_is_rejected(user, event):
    response = user.post(f"/api/events/{event}/book", [2], format="json")
    assert response.status_code == 400
    assert seats(user) == 10
def test_cancelled_booking_stays_rejected_after_event_is_deleted(admin, user, event):
    url = f"/api/bookings/{book(user, event, 1).data['id']}/cancel"
    user.post(url)
    admin.delete(f"/api/events/{event}")
    assert user.post(url).status_code == 400

def test_seats_cannot_be_added_after_event_starts(admin, event, database):
    database.events.update_one({}, {"$set": {"starts_at": datetime(2020, 1, 1, tzinfo=timezone.utc)}})
    response = admin.post(f"/api/events/{event}/add-seats", {"seats": 5}, format="json")
    assert response.status_code == 400
def test_my_bookings_show_new_date_after_reschedule(admin, user, event):
    book(user, event, 1)
    admin.put(f"/api/events/{event}", event_data(starts_at="2031-01-01T10:00:00Z"), format="json")
    mine = user.get("/api/bookings/me").data["results"][0]
    assert str(mine["starts_at"]).startswith("2031-01-01")
def test_cancel_some_tickets_keeps_the_rest(user, event):
    url = f"/api/bookings/{book(user, event, 10).data['id']}/cancel"
    data = user.post(url, {"tickets": 3}, format="json").data
    assert (data["status"], data["tickets"], data["total_price"]) == ("confirmed", 7, 700)
    assert seats(user) == 3