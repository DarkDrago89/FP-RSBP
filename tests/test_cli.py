import contextlib
import io
import os
import unittest
from unittest.mock import patch

from rsbp.__main__ import check_database, main


class CliTests(unittest.TestCase):
    def test_audit_missing_input_returns_failure(self):
        with contextlib.redirect_stderr(io.StringIO()) as error:
            self.assertEqual(main(["audit", "--data", "missing-input.csv"]), 1)
        self.assertIn("Gagal:", error.getvalue())

    def test_database_requires_password(self):
        with patch.dict(os.environ, {}, clear=True), self.assertRaises(ValueError):
            check_database()

    def test_database_probe_only_reads_and_closes_resources(self):
        with patch.dict(os.environ, {"NEO4J_PASSWORD": "local-test-only"}), patch(
            "neo4j.GraphDatabase.driver"
        ) as factory:
            driver = factory.return_value.__enter__.return_value
            session = driver.session.return_value.__enter__.return_value
            session.run.return_value.single.return_value = {"ok": 1}
            self.assertEqual(check_database(), {"connected": True, "database": "neo4j"})
            driver.verify_connectivity.assert_called_once()
            session.run.assert_called_once_with("RETURN 1 AS ok")
            factory.return_value.__exit__.assert_called_once()

    def test_database_failure_does_not_print_credentials(self):
        from neo4j.exceptions import ServiceUnavailable

        with patch("rsbp.__main__.check_database", side_effect=ServiceUnavailable("secret")):
            with contextlib.redirect_stderr(io.StringIO()) as error:
                self.assertEqual(main(["check-db"]), 1)
        self.assertNotIn("secret", error.getvalue())
