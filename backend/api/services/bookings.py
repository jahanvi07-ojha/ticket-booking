from datetime import datetime, timezone

from api.errors import BadRequest, Forbidden, NotFound

from .events import whole_number

ALREADY_CANCELLED = "Booking is already cancelled."

class BookingService:
    def __init__(self, events, bookings):
        self.events = events
        self.bookings = bookings

    def book(self, user_id, event_id, tickets):
        whole_number(tickets, "tickets")
        self.events.find(event_id)
        event = self.events.reserve(event_id, tickets)
        if not event:
            raise BadRequest("Not enough seats, or the event has already started.")
        try:
            return self.bookings.add({
                "user_id": user_id, "event_id": event_id, "event_name": event["name"],
                "starts_at": event["starts_at"], "tickets": tickets,
                "total_price": round(event["price"] * tickets, 2),
                "booked_at": datetime.now(timezone.utc), "status": "confirmed"})
        except Exception:
            self.events.add_seats(event_id, tickets)  # undo the reservation
            raise

    def cancel(self, user_id, booking_id, tickets=None):
        booking = self.bookings.find(booking_id)
        if booking["user_id"] != user_id:
            raise Forbidden("You can only cancel your own bookings.")
        if booking["status"] == "cancelled":
            raise BadRequest("Booking is already cancelled.")
        if self.events.find(booking["event_id"])["starts_at"] <= datetime.now(timezone.utc):
            raise BadRequest("The event has already started.")
        if tickets is not None and tickets < booking["tickets"]:
            remaining = booking["tickets"] - tickets
            total = round(booking["total_price"] / booking["tickets"] * remaining, 2)
            updated = self.bookings.reduce(booking_id, booking["tickets"], remaining, total)
            if not updated:
                raise BadRequest("The booking changed. Please try again.")
            self.events.add_seats(booking["event_id"], tickets)
            return updated
        cancelled = self.bookings.mark_cancelled(booking_id, booking["tickets"])
        if not cancelled:
            raise BadRequest("The booking changed. Please try again.")
        self.events.add_seats(booking["event_id"], booking["tickets"])
        return cancelled

    def history(self, user_id):
        return [self._current(booking) for booking in self.bookings.for_user(user_id)]

    def _current(self, booking):
        try:
            event = self.events.find(booking["event_id"])
        except NotFound:
            return booking
        return {**booking, "starts_at": event["starts_at"]}
