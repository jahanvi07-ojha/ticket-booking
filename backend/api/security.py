from types import SimpleNamespace

import jwt
from django.conf import settings
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.permissions import BasePermission


class JWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        scheme, _, token = request.headers.get("Authorization", "").partition(" ")
        if scheme != "Bearer":
            return None
        try:
            claims = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        except jwt.InvalidTokenError:
            raise AuthenticationFailed("Invalid or expired token.")
        return SimpleNamespace(id=claims["sub"], role=claims["role"], is_authenticated=True), token

    def authenticate_header(self, request):
        return "Bearer"


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user) and request.user.role == "admin"
