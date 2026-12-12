from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from api.container import event_service

from api.errors import Forbidden
from api.handlers.request import body_field
from api.security import IsAdmin
from api.serializers import EventSerializer, SearchSerializer, validated



def require_admin(request):
    if not IsAdmin().has_permission(request, None):
        raise Forbidden("Admin access required.")


@api_view(["GET", "POST"])
def collection(request):
    if request.method == "GET":
        return search_response(request)
    require_admin(request)
    return Response(event_service.create(validated(EventSerializer, request.data)), status=201)


@api_view(["GET"])
def search(request):
    return search_response(request)


def search_response(request):
    return Response(event_service.search(validated(SearchSerializer, request.query_params)))


@api_view(["PUT", "DELETE"])
@permission_classes([IsAdmin])
def detail(request, event_id):
    if request.method == "DELETE":
        event_service.delete(event_id)
        return Response(status=204)
    return Response(event_service.update(event_id, validated(EventSerializer, request.data)))


@api_view(["POST"])
@permission_classes([IsAdmin])
def add_seats(request, event_id):
    return Response(event_service.add_seats(event_id, body_field(request, "seats")))
