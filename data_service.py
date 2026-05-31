class DataService:
    def __init__(self, db):
        self.db = db
        self.log_count = 0  # Log Counter feature

    def get_user(self, user_id):
        return self.db.fetch(user_id)

    def _record_matches_id(self, record, user_id):
        return record[0] == user_id

    def find_user_name(self, user_records, user_id):
        for record in user_records:
            if self._record_matches_id(record, user_id):
                return record[1]
        return None

    def log(self, message):
        self.db.log(message)
        self.log_count += 1
