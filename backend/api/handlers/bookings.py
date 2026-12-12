from rest_framework.decorators import api_view
from rest_framework.response import Response

from api.container import booking_service

from api.handlers.request import body_field



@api_view(["POST"])
def book(request, event_id):
    return Response(booking_service.book(request.user.id, event_id, body_field(request, "tickets")), status=201)


@api_view(["GET"])
def mine(request):
    return Response({"results": booking_service.history(request.user.id)})


@api_view(["POST"])
def cancel(request, booking_id):
    tickets = body_field(request, "tickets")
    return Response(booking_service.cancel(request.user.id, booking_id, tickets))
