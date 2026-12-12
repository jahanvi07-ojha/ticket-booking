"""HTTP layer: parse the request, call a service, return a response."""
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response

from api.container import auth_service

from api.serializers import CredentialsSerializer, validated



@api_view(["POST"])
@authentication_classes([])
@permission_classes([])
def register(request):
    return Response(auth_service.register(**validated(CredentialsSerializer, request.data)), status=201)


@api_view(["POST"])
@authentication_classes([])
@permission_classes([])
def login(request):
    return Response(auth_service.login(**validated(CredentialsSerializer, request.data)))
