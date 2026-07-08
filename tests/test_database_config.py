import unittest

from auth.config import settings
from auth.database import engine


class DatabaseConfigTests(unittest.TestCase):
    def test_settings_load_database_url_from_env(self):
        self.assertIn("postgresql+psycopg://", settings.database_url)
        self.assertIn("postgres:root@db:5432/api_db", settings.database_url)

    def test_engine_uses_database_url(self):
        self.assertEqual(str(engine.url), settings.database_url)


if __name__ == "__main__":
    unittest.main()
