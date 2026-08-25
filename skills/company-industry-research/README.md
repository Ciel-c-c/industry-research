# Company & Industry Research Skill

An installable Agent Skill for one-shot company coverage: enter a company name or ticker and the skill completes company research, industry research, financial scenarios, valuation, and an independent quality review in one invocation.

## Install

Copy the `company-industry-research` directory into your Codex skills directory, normally:

```text
%USERPROFILE%\.codex\skills\company-industry-research
```

Restart or reload Codex, then invoke it explicitly:

```text
Use $company-industry-research to research Microsoft in Standard mode.
```

The skill can also be selected automatically for company research, initiating coverage, and company-plus-industry outlook requests.

## Modes

- **Quick:** compact screen; all five phases still run.
- **Standard:** default end-to-end coverage.
- **Deep:** segment model, extended evidence search, capital-cycle history, and wider sensitivity analysis.

## Optional data environment

The workflow is source-agnostic but can use installed connectors and local data packages. Typical sources include exchange filings, company IR, SEC EDGAR, government statistics, industry associations, Tushare/Wind for China-market workflows, and licensed databases available to the user. Credentials are optional; unavailable sources trigger a disclosed downgrade rather than silent substitution.

## Validate

Validate the Skill structure with the official Skill Creator validator. Validate a generated Markdown report with:

```powershell
python scripts\quality_gate.py path\to\report.md
```

The report gate checks required coverage, the five-phase manifest, unresolved placeholders, and an evidence-ledger structure. It cannot judge whether a thesis is economically correct; that remains the analyst's responsibility.

## Contents

- `SKILL.md`: routing and core operating contract.
- `references/`: detailed workflow, source, industry, financial, and valuation guidance.
- `templates/`: adaptable report structure.
- `scripts/quality_gate.py`: deterministic Markdown quality checks.
- `tests/`: tests for the quality gate.
- `evals/`: behavioral evaluation cases for the Skill.

