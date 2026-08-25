#!/usr/bin/env python3
"""Deterministic structural checks for generated Markdown coverage reports."""

from dataclasses import dataclass
import argparse
import pathlib
import re
import sys
from typing import List


@dataclass
class GateResult:
    ok: bool
    errors: List[str]
    warnings: List[str]


REQUIRED_SECTIONS = (
    "Executive conclusions",
    "Industry outlook",
    "Company outlook",
    "Market sizing",
    "Capital cycle",
    "Financial model and scenarios",
    "Valuation and implied expectations",
    "Contrarian check",
    "Catalysts and invalidation conditions",
    "Claim-evidence ledger",
    "Risks and red flags",
    "Sources",
)

PLACEHOLDER_PATTERNS = (
    r"\bTODO\b",
    r"\bTBD\b",
    r"\[insert[^\]]*\]",
    r"\[complete/limited/not applicable",
)


def validate_report(text: str) -> GateResult:
    errors: List[str] = []
    warnings: List[str] = []

    for phase in range(1, 6):
        if not re.search(rf"\bPhase\s+{phase}\b", text, re.IGNORECASE):
            errors.append(f"Missing Phase {phase} in the research manifest")

    for section in REQUIRED_SECTIONS:
        if not re.search(rf"^#+\s+.*{re.escape(section)}", text, re.IGNORECASE | re.MULTILINE):
            errors.append(f"Missing required section: {section}")

    for pattern in PLACEHOLDER_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            errors.append(f"Unresolved placeholder matches pattern: {pattern}")

    ledger_header = re.search(
        r"\|\s*Claim\s*\|.*\bEvidence\b.*\bSource tier\b.*\bConfidence\b.*\|",
        text,
        re.IGNORECASE,
    )
    if not ledger_header:
        errors.append("Claim-evidence ledger lacks Claim, Evidence, Source tier, and Confidence columns")

    if len(text.split()) < 150:
        warnings.append("Report is unusually short; confirm that Quick mode still covers all phases")

    return GateResult(ok=not errors, errors=errors, warnings=warnings)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=pathlib.Path, help="Markdown report to validate")
    args = parser.parse_args()

    if not args.report.is_file():
        print(f"ERROR: report not found: {args.report}", file=sys.stderr)
        return 2

    result = validate_report(args.report.read_text(encoding="utf-8"))
    for warning in result.warnings:
        print(f"WARNING: {warning}")
    for error in result.errors:
        print(f"ERROR: {error}")
    if result.ok:
        print("PASS: report satisfies the deterministic quality gate")
        return 0
    print(f"FAIL: {len(result.errors)} error(s)")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
