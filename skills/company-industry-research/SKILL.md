---
name: company-industry-research
description: Use when a user asks for company research, initiating coverage, equity research, investment thesis, 公司研究、个股研究、基本面分析、公司与行业前景、估值、竞争优势或公司所在行业的联动分析。
---

# Company & Industry Research

Produce decision-oriented coverage that connects industry structure to company operating drivers, financial outcomes, valuation, and observable invalidation conditions.

## Operating contract

Treat one user request as authorization to complete all five research phases in one continuous run. Do not stop after a phase or require five user turns. Pause only for a genuinely identity-changing ambiguity, unavailable required private input, or an action needing new authorization. Missing public data is not a reason to stop: disclose the gap, lower confidence, and continue.

The five phases are:

1. Company identity and evidence collection.
2. Industry and capital-cycle research.
3. Company fundamentals and financial model.
4. Valuation and market expectations.
5. Synthesis and independent review.

Do not outsource the conclusion to a template. Explain the causal chain:

`industry variable -> company operating driver -> financial statement effect -> valuation implication`

## Start with a research manifest

Resolve company name, ticker/listing, geography, reporting currency, fiscal period, as-of date, and user perspective. When omitted, use the most likely listed entity, current information, reported currency, and an investor/strategy perspective; state those assumptions.

Select a mode without asking unless the choice materially changes cost or scope:

| Mode | Use | Expected depth |
|---|---|---|
| Quick | Fast screen or limited data | All five phases, compact estimates, no false precision |
| Standard | Default coverage | Full industry-company bridge, scenarios, valuation triangulation |
| Deep | High-stakes or explicit deep dive | Segment model, wider source hunt, capital-cycle history, sensitivity work |

Record each phase as `complete`, `limited`, or `not applicable`, with the reason. Never label a skipped phase complete.

## Execute the five phases

Read [references/workflow.md](references/workflow.md) for the phase gates and mode-specific depth.

- Phase 1: establish entity identity and an evidence plan. Prefer primary documents and reconcile periods, units, currencies, adjusted metrics, and restatements.
- Phase 2: define the industry before sizing it. Analyze lifecycle, demand/supply, value chain, profit pools, competition, regulation/technology, market sizing, and capital cycle. Read [references/industry-framework.md](references/industry-framework.md).
- Phase 3: build the company driver tree, segment economics, competitive position, management/capital allocation view, historical financial bridge, and scenarios. Read [references/company-financial-framework.md](references/company-financial-framework.md).
- Phase 4: infer what the current price requires. Use reverse DCF where market data permits; triangulate with DCF, multiples, and SOTP only where economically appropriate. Read [references/valuation-decision-core.md](references/valuation-decision-core.md).
- Phase 5: assemble the report, perform a contrarian pass, audit claims against evidence, reconcile model outputs, and issue a calibrated conclusion.

## Evidence discipline

Read [references/source-ranking.md](references/source-ranking.md) before evaluating sources.

- Attach every material number, dated fact, and externally verifiable claim to a source.
- Maintain a claim-evidence ledger for thesis-critical claims.
- Seek two genuinely independent sources for important estimates when possible. Two articles repeating one dataset count as one evidence chain.
- Label statements as fact, estimate, market expectation, or analyst inference.
- Preserve conflicting evidence; explain which source is preferred and why.
- Use an explicit as-of date. Do not blend periods or currencies silently.
- Separate TAM from observable revenue pools and serviceable markets.

## Contrarian and capital-cycle checks

Before the conclusion, steelman the strongest opposite case. Search for evidence that could falsify the thesis, not merely risks that coexist with it.

For asset-heavy, cyclical, or capacity-sensitive industries, trace returns, investment, capacity additions, utilization, pricing, exits, and financing conditions. For asset-light sectors, translate the capital cycle into the scarce resource that attracts investment: talent, customer acquisition, compute, distribution, licenses, or working capital.

## Output

Use [templates/company-industry-report.md](templates/company-industry-report.md) as a coverage checklist, adapting sections to materiality. Lead with conclusions, not company history. Include:

- separate industry and company outlooks plus their causal bridge;
- market sizing with assumptions and range;
- base, upside, and downside scenarios;
- valuation or expectations analysis with sensitivity;
- catalysts, invalidation conditions, risks, and red flags;
- claim-evidence ledger and source list.

If the environment supports spreadsheets, create a transparent model when Standard or Deep mode would benefit from it. Keep assumptions editable and reconcile statements. If not, provide auditable tables and formulas in the report.

Run `python scripts/quality_gate.py <report.md>` when a Markdown report file is produced. A failing gate is a revision request, not a reason to hide limitations.

## Quality bar

Do not issue an attractive/unattractive or invest/avoid conclusion solely from industry growth, a low multiple, a management target, or a single valuation method. Calibrate confidence to evidence quality. A good report makes clear what must be true, what the market already prices, and what observation would prove the thesis wrong.

