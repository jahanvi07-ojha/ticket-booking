import re
from datetime import datetime, timezone

from pymongo import ReturnDocument

from .base import Repository


class EventRepository(Repository):
    collection = "events"

    def search(self, filters, page, page_size):
        """Upcoming events only, soonest first."""
        now = datetime.now(timezone.utc)
        query = {"starts_at": {"$gt": now}}
        for field in ("name", "venue"):
            if field in filters:
                query[field] = {"$regex": re.escape(filters[field]), "$options": "i"}
        if "category" in filters:
            query["category"] = filters["category"]
        if "date_from" in filters:
            query["starts_at"]["$gte"] = filters["date_from"]
        if "date_to" in filters:
            query["starts_at"]["$lte"] = filters["date_to"]
        price = {op: filters[key] for op, key in (("$gte", "min_price"), ("$lte", "max_price"))
                 if key in filters}
        if price:
            query["price"] = price
        cursor = self.items.find(query).sort("starts_at", 1).skip((page - 1) * page_size).limit(page_size)
        return {"total": self.items.count_documents(query), "page": page, "page_size": page_size,
                "results": [self.public(item) for item in cursor]}

    def _change(self, query, update):
        return self.public(self.items.find_one_and_update(
            query, update, return_document=ReturnDocument.AFTER))

    def replace(self, event_id, data):
        return self._change({"_id": self.object_id(event_id)}, {"$set": data})

    def add_seats(self, event_id, count):
        return self._change({"_id": self.object_id(event_id)}, {"$inc": {"seats": count}})

    def reserve(self, event_id, count):
        """Atomic check-and-decrement, so concurrent requests cannot oversell."""
        query = {"_id": self.object_id(event_id), "seats": {"$gte": count},
                 "starts_at": {"$gt": datetime.now(timezone.utc)}}
        return self._change(query, {"$inc": {"seats": -count}})

    def delete(self, event_id):
        self.items.delete_one({"_id": self.object_id(event_id)})
