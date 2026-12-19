
from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter(object):
    """CRUD operations for the AAC animal collection."""

    def __init__(self, username="aacuser", password=None):
        # Connect to MongoDB using the AAC user account.
        if not password:
            raise ValueError("MongoDB password is required.")

        self.client = MongoClient(
            host="localhost",
            port=27017,
            username=username,
            password=password,
            authSource="admin"
        )

        # Select the AAC database and animals collection.
        self.database = self.client["aac"]
        self.collection = self.database["animals"]

    # Create a new animal document.
    def create(self, data):
        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except PyMongoError as error:
            print("Create error:", error)
            return False

    # Read animal documents that match the query.
    def read(self, query):
        if not isinstance(query, dict):
            return []

        try:
            result = self.collection.find(query)
            return list(result)
        except PyMongoError as error:
            print("Read error:", error)
            return []

    # Update animal documents that match the query.
    def update(self, query, new_values):
        if not isinstance(query, dict) or not query:
            return 0

        if not isinstance(new_values, dict) or not new_values:
            return 0

        try:
            result = self.collection.update_many(
                query,
                {"$set": new_values}
            )
            return result.modified_count
        except (PyMongoError, ValueError, TypeError) as error:
            print("Update error:", error)
            return 0

    # Delete animal documents that match the query.
    def delete(self, query):
        if not isinstance(query, dict) or not query:
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError as error:
            print("Delete error:", error)
            return 0
