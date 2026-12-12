from rest_framework.test import APIClient

BODY = {"email": "a@b.com", "password": "password123"}


def post(path, body):
    return APIClient().post(f"/api/auth/{path}", body, format="json")


def test_register_then_login_returns_token():
    assert post("register", BODY).status_code == 201
    assert post("login", BODY).data["token"]


def test_duplicate_email_is_rejected():
    post("register", BODY)
    assert post("register", BODY).status_code == 409


def test_wrong_password_is_rejected():
    post("register", BODY)
    assert post("login", {**BODY, "password": "wrong-password"}).status_code == 401


def test_events_require_a_token():
    assert APIClient().get("/api/events").status_code == 401
def test_email_is_not_case_sensitive():
    post("register", BODY)
    assert post("register", {**BODY, "email": "A@B.com"}).status_code == 409
def test_spaces_in_password_are_kept():
    post("register", {**BODY, "password": "password123 "})
    assert post("login", BODY).status_code == 401
