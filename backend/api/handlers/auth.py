from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response

from api.container import auth_service
from api.serializers import CredentialsSerializer, validated


def public_post(handler):
    """A POST endpoint that needs no token."""
    handler = permission_classes([])(handler)
    handler = authentication_classes([])(handler)
    return api_view(["POST"])(handler)


@public_post
def register(request):
    return Response(auth_service.register(**validated(CredentialsSerializer, request.data)), status=201)


@public_post
def login(request):
    return Response(auth_service.login(**validated(CredentialsSerializer, request.data)))