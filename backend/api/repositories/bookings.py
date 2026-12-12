from pymongo import ReturnDocument

from .base import Repository


class BookingRepository(Repository):
    collection = "bookings"

    def for_user(self, user_id):
        cursor = self.items.find({"user_id": user_id}).sort("booked_at", -1)
        return [self.public(item) for item in cursor]

    def has_active(self, event_id):
        return self.items.count_documents({"event_id": event_id, "status": "confirmed"}) > 0

    def mark_cancelled(self, booking_id, tickets):
        """Returns None if the booking changed in the meantime."""
        return self.public(self.items.find_one_and_update(
            {"_id": self.object_id(booking_id), "status": "confirmed", "tickets": tickets},
            {"$set": {"status": "cancelled"}}, return_document=ReturnDocument.AFTER))

    def reduce(self, booking_id, current, remaining, total_price):
        return self.public(self.items.find_one_and_update(
            {"_id": self.object_id(booking_id), "status": "confirmed", "tickets": current},
            {"$set": {"tickets": remaining, "total_price": total_price}},
            return_document=ReturnDocument.AFTER))
