from bson import ObjectId

from api import db
from api.errors import NotFound


class Repository:
    """Data access for one collection. Services never touch MongoDB directly."""
    collection = ""

    @property
    def items(self):
        return db.get()[self.collection]

    @staticmethod
    def object_id(value):
        if not ObjectId.is_valid(value):
            raise NotFound("Resource not found.")
        return ObjectId(value)

    @staticmethod
    def public(document):
        """Replace Mongo's _id with a string id."""
        if not document:
            return None
        rest = {key: value for key, value in document.items() if key != "_id"}
        return {**rest, "id": str(document["_id"])}

    def add(self, document):
        self.items.insert_one(document)
        return self.public(document)

    def find(self, item_id):
        found = self.public(self.items.find_one({"_id": self.object_id(item_id)}))
        if not found:
            raise NotFound("Resource not found.")
        return found
