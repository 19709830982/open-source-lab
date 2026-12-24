"""Unit tests for license_checker."""

import tempfile
import unittest
from pathlib import Path

from src.license_checker import (
    detect_license,
    evaluate_compatibility,
    inspect_repository,
)


class TestLicenseChecker(unittest.TestCase):
    def test_detect_mit_license(self) -> None:
        sample = "MIT License\n\nPermission is hereby granted, free of charge..."
        self.assertEqual(detect_license(sample), "MIT")

    def test_detect_mulan_license(self) -> None:
        sample = "木兰宽松许可证，第2版\nMulan Permissive Software License, Version 2"
        self.assertEqual(detect_license(sample), "MulanPSL-2.0")

    def test_compatibility_mit_with_apache(self) -> None:
        res = evaluate_compatibility("MIT", "Apache-2.0")
        self.assertTrue(res["compatible"])

    def test_compatibility_mit_with_gpl3_conflict(self) -> None:
        res = evaluate_compatibility("MIT", "GPL-3.0")
        self.assertFalse(res["compatible"])

    def test_inspect_repository(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# Demo\n", encoding="utf-8")
            (root / "LICENSE").write_text("MIT License\n", encoding="utf-8")
            report = inspect_repository(root)
            self.assertEqual(report["detected_license"], "MIT")
            self.assertTrue(report["is_ready_for_open_source"])


if __name__ == "__main__":
    unittest.main()
