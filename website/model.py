from flask_login import UserMixin
from bson.objectid import ObjectId
from . import mongo  # assuming you initialized mongo in __init__.py

class User(UserMixin):
    def __init__(self, user_data):
        self.id = str(user_data.get('_id'))  # required for get_id()
        self.firstname = user_data.get('firstname')
        self.lastname = user_data.get('lastname')
        self.email = user_data.get('email')
        self.phone = user_data.get('phone')
        self.password = user_data.get('password')

    @staticmethod
    def get(user_id):
        user_data = mongo.db.users.find_one({'_id': ObjectId(user_id)})
        return User(user_data) if user_data else None