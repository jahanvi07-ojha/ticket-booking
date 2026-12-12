import pytest
from conftest import event_data


def create(client, **changes):
    return client.post("/api/events", event_data(**changes), format="json")


def test_only_admin_can_create(admin, user):
    assert create(user).status_code == 403
    assert create(admin).status_code == 201


def test_duplicate_code_rejected_on_add_and_update(admin):
    create(admin)
    assert create(admin).status_code == 409
    other = create(admin, code="EV2").data["id"]
    assert admin.put(f"/api/events/{other}", event_data(), format="json").status_code == 409


def test_list_shows_only_upcoming_and_paginates(admin):
    create(admin)
    create(admin, code="OLD", starts_at="2020-01-01T00:00:00Z")
    create(admin, code="EV2")
    data = admin.get("/api/events?page_size=1").data
    assert (data["total"], len(data["results"])) == (2, 1)


@pytest.mark.parametrize("query,total", [
    ("name=rock", 1), ("venue=nowhere", 0), ("category=concert", 1),
    ("min_price=50&max_price=150", 1), ("min_price=101", 0), ("date_to=2020-01-01", 0),
])
def test_search(admin, query, total):
    create(admin)
    assert admin.get(f"/api/events/search?{query}").data["total"] == total


def test_update_delete_and_add_seats(admin, user):
    url = f"/api/events/{create(admin).data['id']}"
    assert admin.put(url, event_data(name="New"), format="json").data["name"] == "New"
    assert user.post(f"{url}/add-seats", {"seats": 5}, format="json").status_code == 403
    assert admin.post(f"{url}/add-seats", {"seats": 5}, format="json").data["seats"] == 15
    assert admin.delete(url).status_code == 204
    assert admin.delete(url).status_code == 404


@pytest.mark.parametrize("query", [
    "min_price=100&max_price=50", "date_from=2031-01-01&date_to=2030-01-01"])
def test_search_rejects_reversed_range(user, query):
    assert user.get(f"/api/events/search?{query}").status_code == 400


def test_event_code_is_unique_ignoring_case(admin):
    create(admin)
    assert create(admin, code=" ev1 ").status_code == 409

def test_search_rejects_unknown_category(user):
    assert user.get("/api/events/search?category=movie").status_code == 400
