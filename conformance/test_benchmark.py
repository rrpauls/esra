import json
import tempfile
import unittest
from pathlib import Path
from subprocess import CompletedProcess
from unittest.mock import patch

from benchmarks.run import (
    DEFAULT_IMPLEMENTATIONS,
    ROOT,
    load_scenarios,
    load_validators,
    markdown_report,
    run_benchmark,
    run_case,
)


class BenchmarkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.validators = load_validators()
        cls.scenarios_dir = ROOT / "benchmarks" / "scenarios"

    def test_required_scenario_coverage(self):
        scenarios = load_scenarios(
            self.scenarios_dir, self.validators["benchmark-scenario"]
        )
        self.assertEqual(
            {scenario["id"] for scenario in scenarios},
            {
                "completed-cycle",
                "empty-source",
                "invalid-timestamp",
                "malformed-record",
                "missing-id-private-fields",
                "recommended-not-run",
            },
        )
        self.assertTrue(all(scenario["required"] for scenario in scenarios))

    def _empty_case(self, second_output):
        scenarios = load_scenarios(self.scenarios_dir, self.validators["benchmark-scenario"])
        scenario = next(s for s in scenarios if s["id"] == "empty-source")
        outputs = iter((b"", second_output))

        def export(args, **kwargs):
            data = next(outputs)
            if data is not None:
                Path(args[args.index("--output") + 1]).write_bytes(data)
            return CompletedProcess(args, 0)

        with patch("benchmarks.run.subprocess.run", side_effect=export):
            return run_case("esra-agents", ROOT, "0.0.0", scenario, self.validators["cycle-event"])

    def test_empty_export_requires_both_files(self):
        self.assertEqual(self._empty_case(b"")["status"], "pass")
        result = self._empty_case(None)
        self.assertEqual(result["status"], "fail")
        self.assertFalse(result["deterministic"])
        self.assertIn("run 2: exporter did not create an output file", result["errors"])

    def test_second_run_reports_privacy_and_schema_failures(self):
        result = self._empty_case(b'{"prompt": "fixture"}')
        self.assertFalse(result["deterministic"])
        self.assertIn("run 2: forbidden key at $[0].prompt", result["privacy_violations"])
        self.assertTrue(result["schema_errors"])

    def test_invalid_utf8_yields_a_failed_case(self):
        result = self._empty_case(b"\xff")
        self.assertEqual(result["status"], "fail")
        self.assertIn("run 2: exporter output is not valid UTF-8", result["errors"])

    def test_available_implementations_pass_benchmark(self):
        available = tuple(
            name for name in DEFAULT_IMPLEMENTATIONS if (ROOT.parent / name).is_dir()
        )
        if not available:
            self.skipTest("sibling implementation checkouts are unavailable")
        report = run_benchmark(self.scenarios_dir, ROOT.parent, available)
        self.validators["benchmark-result"].validate(report)
        self.assertEqual(report["status"], "pass")
        self.assertEqual(report["summary"]["pass_rate"], 1.0)
        self.assertEqual(report["summary"]["privacy_violations"], 0)
        self.assertEqual(report["summary"]["schema_errors"], 0)
        self.assertTrue(all(result["deterministic"] for result in report["results"]))
        rendered = markdown_report(report)
        self.assertIn("Duration and output size are recorded as baselines", rendered)
        self.assertIn("not native host lifecycle behavior", rendered)

    def test_missing_implementation_is_a_required_failure(self):
        with tempfile.TemporaryDirectory() as temporary:
            report = run_benchmark(
                self.scenarios_dir,
                Path(temporary),
                ("esra-agents",),
            )
        self.assertEqual(report["status"], "fail")
        self.assertEqual(report["summary"]["passed_cases"], 0)
        self.assertTrue(
            all("checkout is missing" in result["errors"][0] for result in report["results"])
        )

    def test_incompatible_manifest_is_a_required_failure(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "esra-agents"
            root.mkdir()
            (root / "esra-conformance.json").write_text(
                json.dumps(
                    {
                        "implementation": "esra-agents",
                        "implementation_version": "9.0.0",
                        "protocol_version": "9.9",
                        "runtime": "fixture",
                        "capabilities": {
                            "portable_cycle_event_export": {
                                "status": "planned",
                                "evidence": ["fixture"],
                            }
                        },
                    }
                ),
                encoding="utf-8",
            )
            report = run_benchmark(
                self.scenarios_dir,
                Path(temporary),
                ("esra-agents",),
            )
        self.assertEqual(report["status"], "fail")
        self.assertTrue(
            all("manifest is incompatible" in result["errors"][0] for result in report["results"])
        )

    def test_invalid_scenario_is_rejected_before_execution(self):
        with tempfile.TemporaryDirectory() as temporary:
            scenarios = Path(temporary)
            (scenarios / "invalid.json").write_text(
                '{"schema_version":"1.0.0","protocol_version":"1.2"}',
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "invalid benchmark scenario"):
                load_scenarios(scenarios, self.validators["benchmark-scenario"])


if __name__ == "__main__":
    unittest.main()
