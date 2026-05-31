# data_service.py

class DataService:
    def __init__(self, db):
        self.db = db

    # MUDA: Needless Complexity – unused parameter 'verbose'
    def get_user(self, user_id, verbose=False):
        try:
            # MUDA: Needless Complexity – unnecessary try/except
            result = self.db.fetch(user_id)
            return result
        except:
            raise

    # OPAQUE FUNCTION (for Phase 4)
    def p(self, d, x):
        for i in d:
            if i[0] == x:
                return i[1]
        return None
