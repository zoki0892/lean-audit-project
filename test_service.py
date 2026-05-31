# test_service.py

import unittest
from unittest.mock import Mock
from data_service import DataService

class TestDataService(unittest.TestCase):

    def test_get_user_found(self):
        mock_db = Mock()
        mock_db.fetch.return_value = {"id": 1, "name": "Alice"}
        service = DataService(mock_db)

        result = service.get_user(1)
        self.assertEqual(result["name"], "Alice")

    def test_get_user_not_found(self):
        mock_db = Mock()
        mock_db.fetch.return_value = None
        service = DataService(mock_db)

        result = service.get_user(2)
        self.assertIsNone(result)
