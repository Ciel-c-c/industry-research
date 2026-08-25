import importlib.util
import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "scripts" / "quality_gate.py"


def load_quality_gate():
    spec = importlib.util.spec_from_file_location("quality_gate", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class QualityGateTests(unittest.TestCase):
    def setUp(self):
        self.gate = load_quality_gate()

    def test_accepts_complete_report_with_five_phase_manifest(self):
        report = """
# Company & Industry Research
## Research manifest
- Phase 1 — Company identity and evidence collection: complete
- Phase 2 — Industry and capital-cycle research: complete
- Phase 3 — Company fundamentals and financial model: complete
- Phase 4 — Valuation and market expectations: complete
- Phase 5 — Synthesis and independent review: complete
## Executive conclusions
## Industry outlook
## Company outlook
## Market sizing
## Capital cycle
## Financial model and scenarios
## Valuation and implied expectations
## Contrarian check
## Catalysts and invalidation conditions
## Claim-evidence ledger
| Claim | Evidence | Source tier | Confidence |
|---|---|---|---|
| Example | Filing | Tier 1 | High |
## Risks and red flags
## Sources
"""
        result = self.gate.validate_report(report)
        self.assertTrue(result.ok, result.errors)

    def test_rejects_report_that_skips_one_of_five_phases(self):
        report = """
# Company & Industry Research
## Research manifest
- Phase 1 — Company identity and evidence collection: complete
- Phase 2 — Industry and capital-cycle research: complete
- Phase 3 — Company fundamentals and financial model: complete
- Phase 4 — Valuation and market expectations: complete
## Executive conclusions
"""
        result = self.gate.validate_report(report)
        self.assertFalse(result.ok)
        self.assertTrue(any("Phase 5" in error for error in result.errors))

    def test_rejects_unresolved_placeholders(self):
        report = """
# Company & Industry Research
Phase 1 Phase 2 Phase 3 Phase 4 Phase 5
## Executive conclusions
TODO: add sources
"""
        result = self.gate.validate_report(report)
        self.assertFalse(result.ok)
        self.assertTrue(any("placeholder" in error.lower() for error in result.errors))


if __name__ == "__main__":
    unittest.main()
