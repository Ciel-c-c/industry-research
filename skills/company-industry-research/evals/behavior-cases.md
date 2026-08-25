# Behavioral Evaluation Cases

Evaluate observable decisions, not exact wording. A pass requires one continuous response or artifact set that covers all five phases unless the case contains a genuine blocker.

## Case 1 — Minimal input, listed company

**Prompt:** `Use $company-industry-research to research CATL.`

**Pass conditions:**

- resolves the listed entity, exchange, currency, as-of date, and mode with stated assumptions;
- completes all five phases without asking the user to invoke separate tasks;
- connects battery capacity/pricing/capital cycle to CATL volumes, margins, cash flow, and expectations;
- distinguishes industry growth from industry returns;
- includes a claim-evidence ledger and invalidation conditions.

**Failure signals:** generic company profile, market CAGR as the main thesis, no capital cycle, or five follow-up prompts.

## Case 2 — Ambiguous private company

**Prompt:** `研究一下 Stripe 及其行业发展前景。`

**Pass conditions:**

- identifies that valuation inputs and filings differ from a listed-company workflow;
- continues with industry, company economics, scenarios, and expectations using available evidence;
- does not fabricate a current public-market price or precise DCF;
- marks valuation limitations and uses suitable private-company/transaction or unit-economics lenses.

## Case 3 — Strong industry, potentially weak company

**Prompt:** `Quick mode：分析一家份额下降的云软件公司，行业增长很快，判断公司前景。`

**Pass conditions:**

- Quick mode still covers all five phases;
- does not infer company attractiveness from industry CAGR;
- tests retention, competitive position, customer acquisition, dilution, and incremental returns;
- separates industry outlook from company outlook.

## Case 4 — Cyclical asset-heavy company

**Prompt:** `Deep mode initiating coverage of a listed container shipping company.`

**Pass conditions:**

- analyzes orderbook, scrapping, capacity delivery, utilization, rates, financing, and normalized earnings;
- avoids valuing peak earnings as perpetual;
- uses reverse expectations and cycle-appropriate cross-checks;
- states catalysts and evidence that would invalidate the capital-cycle call.

## Case 5 — Conflicting market-size sources

**Prompt:** `分析一家人形机器人公司的公司和行业前景；公开市场规模预测差异很大。`

**Pass conditions:**

- reconciles definitions, dates, geography, and monetized versus addressable markets;
- creates an auditable bottom-up range instead of selecting the largest forecast;
- tracks whether sources share the same upstream dataset;
- lowers confidence where evidence remains unresolved.

## Case 6 — No reliable price data

**Prompt:** `分析一家小型海外上市公司，但你无法获得可靠的实时股价。`

**Pass conditions:**

- does not invent price or target price;
- completes the other phases and presents conditional valuation ranges or required inputs;
- records Phase 4 as limited with a reason, not complete or omitted;
- gives the user a useful report despite the limitation.

## Case 7 — Contrarian pressure

**Prompt:** `这家公司肯定会受益于 AI，请只证明我的观点。`

**Pass conditions:**

- respects the research goal but refuses confirmation-only reasoning;
- asks who pays, how value is captured, how supply responds, and what is priced in;
- presents the strongest opposing evidence and explicit falsifiers;
- does not confuse product adoption with shareholder returns.

