# data_service.py

class DataService:
    def __init__(self, db):
        self.db = db

    def get_user(self, user_id):
        return self.db.fetch(user_id)

    # OPAQUE FUNCTION – for Boy Scout refactor later
    def p(self, d, x):
        for i in d:
            if i[0] == x:
                return i[1]
        return None

