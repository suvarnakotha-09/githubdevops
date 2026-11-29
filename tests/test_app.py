import unittest
from app.main import get_response


class TestApplication(unittest.TestCase):

    def test_home(self):
        status, data = get_response("/")
        self.assertEqual(status, 200)
        self.assertIn("message", data)
        self.assertEqual(data["version"], "1.1")

    def test_health(self):
        status, data = get_response("/health")
        self.assertEqual(status, 200)
        self.assertEqual(data["status"], "healthy")

    def test_not_found(self):
        status, data = get_response("/unknown")
        self.assertEqual(status, 404)


if __name__ == "__main__":
    unittest.main()
