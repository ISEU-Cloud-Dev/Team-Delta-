import unittest

from auth.config import settings
from auth.database import engine


class DatabaseConfigTests(unittest.TestCase):
    def test_settings_load_database_url_from_env(self):
        self.assertIn("postgresql+psycopg://", settings.database_url)
        self.assertIn("postgres:root@db:5432/api_db", settings.database_url)

    def test_engine_uses_database_url(self):
        self.assertEqual(engine.url.drivername, "postgresql+psycopg")
        self.assertEqual(engine.url.username, "postgres")
        self.assertEqual(engine.url.host, "db")
        self.assertEqual(engine.url.port, 5432)
        self.assertEqual(engine.url.database, "api_db")


if __name__ == "__main__":
    unittest.main()
