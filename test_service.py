import unittest
from unittest.mock import Mock
from data_service import DataService

class TestDataService(unittest.TestCase):

    def setUp(self):
        self.mock_db = Mock()
        self.service = DataService(self.mock_db)

    def test_get_user_found(self):
        self.mock_db.fetch.return_value = {"id": 1, "name": "Alice"}
        result = self.service.get_user(1)
        self.assertEqual(result["name"], "Alice")

    def test_get_user_not_found(self):
        self.mock_db.fetch.return_value = None
        result = self.service.get_user(2)
        self.assertIsNone(result)

    def test_log_increments_log_count(self):
        self.service.log("hello")
        self.service.log("world")
        self.assertEqual(self.service.log_count, 2)

