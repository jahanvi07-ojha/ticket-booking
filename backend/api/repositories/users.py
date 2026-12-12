from .base import Repository


class UserRepository(Repository):
    collection = "users"

    def by_email(self, email):
        return self.public(self.items.find_one({"email": email}))
