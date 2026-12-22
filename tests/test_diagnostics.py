"""Tests for the Smart Diagnostics Engine."""

import unittest

from diagnostics.engine import DiagnosticsEngine
from diagnostics.models import CheckResult, HealthStatus


class DiagnosticsEngineTests(unittest.TestCase):
    def setUp(self):
        self.engine = DiagnosticsEngine()

    def test_successful_import_is_ready(self):
        result = self.engine.check_import("json")
        self.assertEqual(result.status, HealthStatus.READY)
        self.assertIsNone(result.error_type)

    def test_missing_required_module_fails_and_is_not_ready(self):
        result = self.engine.check_import(
            "diagnostics_module_that_does_not_exist_12345"
        )
        report = self.engine.build_report([result])

        self.assertEqual(result.status, HealthStatus.FAILED)
        self.assertEqual(result.error_type, "ModuleNotFoundError")
        self.assertEqual(report.status, HealthStatus.FAILED)
        self.assertFalse(report.ready)
        self.assertEqual(
            report.to_dict()["checks"][0]["error_type"], "ModuleNotFoundError"
        )

    def test_missing_optional_module_degrades_not_fails(self):
        result = self.engine.check_import(
            "optional_module_that_does_not_exist_12345", required=False
        )
        report = self.engine.build_report([result])

        self.assertEqual(result.status, HealthStatus.DEGRADED)
        self.assertEqual(report.status, HealthStatus.DEGRADED)
        self.assertFalse(report.ready)

    def test_all_successful_checks_are_ready(self):
        report = self.engine.run_import_checks(["json", "pathlib"])
        self.assertEqual(report.status, HealthStatus.READY)
        self.assertTrue(report.ready)

    def test_empty_report_is_ready(self):
        report = self.engine.build_report([])
        self.assertEqual(report.status, HealthStatus.READY)
        self.assertTrue(report.ready)


if __name__ == "__main__":
    unittest.main()
