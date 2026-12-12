from datetime import datetime, timezone

from pymongo.errors import DuplicateKeyError

from api.errors import BadRequest, Conflict


def whole_number(value, field):
    """Accept only real integers >= 1 (rejects "2", 1.5 and true)."""
    if type(value) is not int or value < 1:
        raise BadRequest(f"'{field}' must be a whole number of at least 1.")
    return value


class EventService:
    def __init__(self, events, bookings):
        self.events = events
        self.bookings = bookings

    def create(self, data):
        return self._unique_code(lambda: self.events.add(data))

    def update(self, event_id, data):
        self.events.find(event_id)
        return self._unique_code(lambda: self.events.replace(event_id, data))

    def delete(self, event_id):
        self.events.find(event_id)
        if self.bookings.has_active(event_id):
            raise Conflict("Event has active bookings and cannot be deleted.")
        self.events.delete(event_id)

    def add_seats(self, event_id, seats):
        if self.events.find(event_id)["starts_at"] <= datetime.now(timezone.utc):
            raise BadRequest("The event has already started.")
        return self.events.add_seats(event_id, whole_number(seats, "seats"))

    def search(self, filters):
        page, page_size = filters.pop("page"), filters.pop("page_size")
        return self.events.search(filters, page, page_size)

    @staticmethod
    def _unique_code(write):
        try:
            return write()
        except DuplicateKeyError:
            raise Conflict("An event with this code already exists.")
