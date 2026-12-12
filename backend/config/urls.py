from django.urls import path

from api.handlers import auth, bookings, events

urlpatterns = [
    path("api/auth/register", auth.register),
    path("api/auth/login", auth.login),
]
urlpatterns += [
    path("api/events", events.collection),
    path("api/events/search", events.search),
    path("api/events/<str:event_id>", events.detail),
    path("api/events/<str:event_id>/add-seats", events.add_seats),
]
urlpatterns += [
    path("api/events/<str:event_id>/book", bookings.book),
    path("api/bookings/me", bookings.mine),
    path("api/bookings/<str:booking_id>/cancel", bookings.cancel),
]
