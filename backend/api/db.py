"""Single place that owns the MongoDB connection and indexes."""
from django.conf import settings
from pymongo import MongoClient

_database = None


def use(database):
    """Set the active database (tests inject their own)."""
    global _database
    database.users.create_index("email", unique=True)
    database.events.create_index("code", unique=True)
    database.bookings.create_index("user_id")
    _database = database


def get():
    if _database is None:
        use(MongoClient(settings.MONGO_URI, tz_aware=True)[settings.MONGO_DB])
    return _database
