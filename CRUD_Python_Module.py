# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, user, password):
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = user 
        PASS = password 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        try:
            if data is not None and isinstance(data, dict):
                result = self.collection.insert_one(data)

                if result.inserted_id:
                    return True
                else:
                    return False
            else:
                raise Exception("Nothing to save, or data is not a dictionary")

        except Exception as e:
            print(f"Insert error: {e}")
            return False

    # Create method to implement the R in CRUD.
    def read(self, query=None):
        try:
            if query:
                cursor = self.collection.find(query)
            else:
                cursor = self.collection.find()

            return list(cursor)

        except:
            return []
    
    # Update method to implement the U in CRUD.
    def update(self, query, new_values):
        try:
            if query is not None and new_values is not None:
                result = self.collection.update_many(query, {"$set": new_values})
                return result.modified_count
            else:
                return 0

        except Exception as e:
            print(f"Update error: {e}")
            return 0

        # Delete method to implement the D in CRUD.
    def delete(self, query):
        try:
            if query is not None:
                result = self.collection.delete_many(query)
                return result.deleted_count
            else:
                return 0

        except Exception as e:
            print(f"Delete error: {e}")
            return 0