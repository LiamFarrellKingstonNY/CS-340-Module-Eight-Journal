from pymongo import MongoClient
from bson.objectid import ObjectId


class AnimalShelter(object):
    """CRUD operations for the Animal collection in MongoDB."""

    def __init__(self, username, password):
        # Codio MongoDB runs without access control enabled, so credentials
        # are accepted as parameters (to match the class signature from the
        # project spec) but not actually used in the connection string.
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'

        self.client = MongoClient('mongodb://%s:%d' % (HOST, PORT))
        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    # CREATE
    def create(self, data):
        if data is not None:
            insert_result = self.database.animals.insert_one(data)
            return insert_result.acknowledged
        else:
            raise Exception("Nothing to save; data parameter is empty.")

    # READ
    def read(self, query):
        if query is not None:
            cursor = self.database.animals.find(query)
            return list(cursor)
        else:
            raise Exception("Nothing to read; query parameter is empty.")

    # UPDATE
    def update(self, query, new_values):
        if query is not None and new_values is not None:
            result = self.database.animals.update_many(query, {"$set": new_values})
            return result.modified_count
        else:
            raise Exception("Query or new_values parameter is empty.")

    # DELETE
    def delete(self, query):
        if query is not None:
            result = self.database.animals.delete_many(query)
            return result.deleted_count
        else:
            raise Exception("Nothing to delete; query parameter is empty.")