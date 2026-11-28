import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
from main import get_response


class TestApp(unittest.TestCase):
    def test_health(self):
        status, data = get_response("/health")
        self.assertEqual(status, 200)
        self.assertEqual(data["status"], "healthy")

    def test_root(self):
        status, data = get_response("/")
        self.assertEqual(status, 200)
        self.assertEqual(data["version"], "1.0")

    def test_not_found(self):
        status, data = get_response("/nope")
        self.assertEqual(status, 404)
        self.assertIn("error", data)


if __name__ == "__main__":
    unittest.main()
