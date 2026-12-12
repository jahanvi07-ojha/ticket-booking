"""Composition root: the one place where services get their dependencies."""
from api.repositories.bookings import BookingRepository
from api.repositories.events import EventRepository
from api.repositories.users import UserRepository
from api.services.auth import AuthService
from api.services.bookings import BookingService
from api.services.events import EventService

events, bookings = EventRepository(), BookingRepository()
auth_service = AuthService(UserRepository())
event_service = EventService(events, bookings)
booking_service = BookingService(events, bookings)
