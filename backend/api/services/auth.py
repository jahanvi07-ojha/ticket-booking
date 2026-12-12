from datetime import datetime, timedelta, timezone

import jwt
from django.conf import settings
from django.contrib.auth.hashers import check_password, make_password
from pymongo.errors import DuplicateKeyError

from api.errors import Conflict, Unauthorized


class AuthService:
    def __init__(self, users):
        self.users = users

    def register(self, email, password):
        role = "admin" if email in settings.ADMIN_EMAILS else "user"
        try:
            user = self.users.add({"email": email, "password": make_password(password), "role": role})
        except DuplicateKeyError:
            raise Conflict("Email is already registered.")
        return {"id": user["id"], "email": email, "role": role}

    def login(self, email, password):
        user = self.users.by_email(email)
        if not user or not check_password(password, user["password"]):
            raise Unauthorized("Invalid email or password.")
        expires = datetime.now(timezone.utc) + timedelta(hours=8)
        claims = {"sub": user["id"], "role": user["role"], "exp": expires}
        token = jwt.encode(claims, settings.SECRET_KEY, algorithm="HS256")
        return {"token": token, "role": user["role"]}
