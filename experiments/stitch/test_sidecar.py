"""Sidecar contract. Do not import autoquant."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from adapter import KIND, build_sidecar, write_sidecar

HERE = Path(__file__).resolve().parent


class SidecarTests(unittest.TestCase):
    def test_adapter_source_does_not_import_autoquant(self) -> None:
        lines = [
            line.strip()
            for line in (HERE / "adapter.py").read_text(encoding="utf-8").splitlines()
            if line.strip().startswith(("import ", "from "))
        ]
        self.assertFalse(any("autoquant" in line for line in lines))

    def test_sidecar_is_untrusted_even_without_engine(self) -> None:
        payload = build_sidecar()
        self.assertEqual(payload["kind"], KIND)
        self.assertEqual(payload["authority"], "none")
        self.assertEqual(payload["engine"], "akquant")
        self.assertIn(payload["status"], {"ok", "engine-unavailable", "engine-error"})
        self.assertEqual(payload["barCount"], 20)
        self.assertEqual(payload["symbol"], "DEMO")
        self.assertTrue(payload["sourceSha256"])
        if payload["status"] == "ok":
            self.assertIn("total_return_pct", payload["metrics"])

    def test_write_sidecar_file(self) -> None:
        target = HERE / "output" / "test-sidecar.json"
        path = write_sidecar(output=target)
        payload = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(payload["kind"], KIND)
        self.assertIn("Not an AutoQuant Run", payload["disclaimer"])


if __name__ == "__main__":
    unittest.main()
