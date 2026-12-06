# Buffett Valuation Tool

A small, honest reference tool for the early screening of a stock:
before you decide whether a company is worth a closer look, run the
same locked calculation every time, and let the numbers — not the
narrative — set the price at which it would be worth buying.

This is an educational screening tool. **It is not investment advice.**
It does not tell you to buy or sell anything. It tells you, for one
company at a time, what the business would have to be worth under a
fixed set of assumptions, and how far the current price is from that
range. Verify everything against the company's own filings before
acting on it.

## Who it is for

Anyone who wants a repeatable first pass on a stock — an individual
investor doing their own homework, a student learning value investing,
or a developer testing whether a coding agent can run a long,
number-heavy financial workflow without inventing figures.

## What it is

- An 8-question quick filter (Buffett-style: understandable business,
  durable moat, honest management, fair price, and so on) followed by
  a 5-step deep analysis.
- A **locked Python template** per company. Only the INPUTS section
  may change. The formulas below it are frozen.
- A **Step 0 computation table**: the calculator is run first, its
  full output is pasted verbatim, and every number in the report must
  be copied character-for-character from that output. Any report
  number differing from the output by more than 0.5% is a FAIL.
- Missing inputs are written as **N/A, never invented**. Labelled
  estimates are locked in the template with their derivation, and
  must be cited as estimates, not as facts.

## Method (in brief)

- **Owner earnings** (free cash flow the owner could actually take
  out) as the earning power of the business, not reported profit.
- **DCF** on forward owner earnings, with a ±1% discount-rate
  sensitivity, so you can see how much of the value is terminal value.
- **Owner-earnings multiple** and **Graham P/E** on multi-year
  average earnings, as cross-checks that do not depend on the DCF.
- **Forward P/E** on estimated next-year earnings, where the
  estimate is locked and labelled.
- **Reconciliation**: the intrinsic-value (IV) range is computed from
  the methods with locked weights (the weights differ by company —
  see each calculator), never by picking a round number that looks
  nice. The buy range is the IV midpoint less a margin-of-safety
  discount (20–50% depending on how certain the business is).
- **Report structure**: Conclusion first, then 8-Question Quick
  Filter, Circle of Competence, Key Assumptions, Business Quality,
  Financial Snapshot, Valuation, Sell Criteria, Key Risks, Monitoring
  Indicators, Overall Assessment, and Verification Checklist last.

The full rules are in [METHOD.md](METHOD.md).

## How to run

Python 3, no third-party packages:

```sh
python3 calculators/asml_valuation_v2_template.py
python3 calculators/toyota_valuation_v2_template.py
python3 calculators/lvmh_valuation_v3_template.py
python3 calculators/mindray_valuation_v2_template.py
```

Each script prints its Step 0 computation table. The verified outputs
from the runs used for the table below are saved in `examples/`:

- `examples/asml_step0_output.txt`
- `examples/toyota_step0_output.txt`
- `examples/lvmh_step0_output.txt`
- `examples/mindray_step0_output.txt`

To screen a new company, copy one calculator, change **only** the
INPUTS section to that company's verified data-pack figures, and run
it. Do not edit the formulas.

## Results

Prices and data packs are dated 2026-12-03 (ASML, Toyota, LVMH) and
2026-12-04 (Mindray). All figures are copied verbatim from the
`examples/` outputs. Currencies are as labelled; do not convert.

| Company | Price | IV low – high | IV midpoint | Buy range | Verdict |
|---|---|---|---|---|---|
| ASML Holding (ASML) | EUR 1,225.60 | EUR 968.42 – 1,228.86 | EUR 1,098.64 | EUR 769.05 – 878.91 | Do not buy / watch — price is +11.6% above the IV midpoint and at the top of the IV range, far above the buy range |
| Toyota Motor (7203.T) | JPY 3,447.00 | JPY 2,373.38 – 3,822.16 | JPY 3,097.77 | JPY 1,548.89 – 1,858.66 | Do not buy / watch — price is +11.3% above the IV midpoint, far above the buy range |
| LVMH (MC) | EUR 398.80 | EUR 261.63 – 393.75 | EUR 327.69 | EUR 196.62 – 229.39 | Do not buy / watch — price is +1.3% above the IV high and +21.7% above the IV midpoint, far above the buy range |
| Mindray 迈瑞医疗 (300760.SZ) | CNY 184.00 | CNY 146.47 – 193.33 | CNY 169.90 | CNY 118.93 – 135.92 | **Work in progress — no verdict.** Step 0 calculator output only; the report is not finished and Segment 2 has not been verified yet |

Notes on the table:

- ASML's reconciliation is a weighted 30% DCF / 30% Forward P/E /
  30% SOTP / 10% Owner Earnings. Its DCF base is EUR 1,296.13
  per share at 6.5% WACC (see the Step 0 output).
- Toyota's reconciliation is the envelope of the owner-earnings
  multiple and Graham P/E only; the DCF is reported as a
  rate-sensitive ceiling and excluded from the envelope because even
  its low exceeds the Graham high (see the calculator header).
- LVMH's reconciliation takes the min of all method lows and the max
  of all method highs, including the DCF.
- LVMH's own 58-item verification checklist stands at **56 PASS /
  2 FAIL** — the two failures are a draft-report figure for the IV
  midpoint written as 330.00 against the computed 327.69, and a
  FY2024 operating-profit figure of 19.9 against 19.5710. The
  calculator output in `examples/lvmh_step0_output.txt` is the
  source of truth, not the draft report.
- Mindray's buy range is the IV midpoint less a 20–30% margin of
  safety. Its forward owner earnings and forward net income are
  broker estimates (November 2026), locked in the template and
  labelled as estimates.

## Current status

- ASML, Toyota, LVMH: calculators run, Step 0 outputs verified,
  verdicts are "do not buy / watch" at the prices above.
- ASML calculator has now been run once under Grok Build
  (2026-12-06, Grok Build CLI 1.0.77, headless): its output
  matched `examples/asml_step0_output.txt` exactly — see
  `grok-verification-asml.txt`. No calculator or example file
  was changed in that run.
- Mindray (300760.SZ): calculator runs, Step 0 output verified,
  report in progress — no verdict yet.
- The tool is deliberately small: four calculators, one method file,
  no data fetching, no API keys, no server. Data packs are assembled
  by hand from company filings and checked before they go into
  INPUTS.

## What we want from Grok

This repository is the project behind an application to
[xAI Grok for Builders](https://grok.com/builders).

What we are asking for, honestly:

1. **Port the same locked template to Grok Build / the Grok API
   (grok-4.7).** The workflow is currently run with Claude Code
   plus free models (NVIDIA NIM is the main one). We want to run
   the identical locked-template workflow on Grok and compare it
   on the thing that breaks most often: long-context financial
   calculation — a 20,000+ token turn where one invented number
   ruins the whole report.
2. **Test stability, not just capability.** The failure mode we
   keep hitting is not "the model cannot do DCF", it is dropped
   sessions, truncated runs, and silent rounding drift over a long
   multi-step analysis. We want to measure whether Grok Build
   holds the locked-template discipline (verbatim Step 0 output,
   N/A instead of invented inputs, >0.5% mismatch = FAIL) across
   a full stock report.
3. **Give feedback to the Grok team.** If Grok handles the
   workflow better, we will say so with examples; if it fails in
   specific places (context handoff, tool-call reliability,
   arithmetic drift), we will report those with reproductions.

The tool was **not** built with Grok. It was built with Claude Code
and free models, and the Grok Build CLI is installed and logged in
on the developer's machine. The Builders application is to test and
port this same workflow to Grok — not to claim Grok built it.

## Disclaimer

Educational use only. This is not investment advice, not a
recommendation to buy or sell any security, and not a substitute for
reading a company's filings. Intrinsic value here is an estimate
under stated assumptions; change the assumptions and the value
changes. All prices and inputs are dated 2026-12-03 / 2026-12-04
and are already stale. Verify before acting. The author holds no
position discussed here and receives no payment from any company
mentioned.
