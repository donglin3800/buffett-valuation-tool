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

## Verify

Re-run all four Tier 1 calculators and check each output against
its saved Step 0 output. Exits non-zero on any difference:

```sh
sh scripts/verify.sh
```

Expected: all four PASS. The script only checks the four Tier 1
calculators; Tier 2 stocks have no calculator or Step 0 output
in this repo (see above), so they are not covered by it.

## Results

The table below covers all 13 stocks screened so far, in two tiers.
**Tier 1 (ASML, Toyota, LVMH, Mindray)** have locked-template
calculators in `calculators/` and verbatim Step 0 outputs in
`examples/`; their figures are copied verbatim from those outputs.
**Tier 2 (Zhangzidao, Kweichow Moutai, BYD, Tencent, Apple,
NVIDIA, Coca-Cola, Pfizer, SAP)** were screened earlier with the
buffett skill in Free Claude Code; they have no locked-template
calculator and no Step 0 output file in this repo, and their figures
are the final verified versions of those screened reports. The full
per-stock notes, including each screened stock's limitations, are in
[SCREENED_STOCKS.md](SCREENED_STOCKS.md). A "—" means the figure
was not recorded in the verified notes. A workspace search on
2026-12-07 found no verified figure for Pfizer's screening price
or for Kweichow Moutai's IV midpoint, so both dashes stand as-is;
neither figure was guessed or computed from memory. No verified
calculator or Step 0 output was found in the workspace for any
Tier 2 stock either, so none was added: Tier 2 figures remain
screened-report figures, not Step 0-verified figures.

Prices and data packs are dated 2026-12-02 to 2026-12-04. All
figures are copied verbatim from the `examples/` outputs (Tier 1)
or the verified screened reports (Tier 2). Currencies are as
labelled; do not convert.

| Company | Price | IV low – high | IV midpoint | Buy range | Verdict |
|---|---|---|---|---|---|
| ASML Holding (ASML) | EUR 1,225.60 | EUR 968.42 – 1,228.86 | EUR 1,098.64 | EUR 769.05 – 878.91 | Do not buy / watch — price is +11.6% above the IV midpoint and at the top of the IV range, far above the buy range |
| Toyota Motor (7203.T) | JPY 3,447.00 | JPY 2,373.38 – 3,822.16 | JPY 3,097.77 | JPY 1,548.89 – 1,858.66 | Do not buy / watch — price is +11.3% above the IV midpoint, far above the buy range |
| LVMH (MC) | EUR 398.80 | EUR 261.63 – 393.75 | EUR 327.69 | EUR 196.62 – 229.39 | Do not buy / watch — price is +1.3% above the IV high and +21.7% above the IV midpoint, far above the buy range |
| Mindray 迈瑞医疗 (300760.SZ) | CNY 184.00 | CNY 146.47 – 193.33 | CNY 169.90 | CNY 118.93 – 135.92 | Do not buy / watch — price is +8.3% above the IV midpoint, far above the buy range. Full report: `reports/mindray_report.md` |
| Zhangzidao 獐子岛 (002069) | CNY 3.38 | — (none) | — (none) | — (none) | Do not buy at any price — integrity veto (Q7, 2020 CSRC penalty for false 2016/2017 annual reports) |
| Kweichow Moutai 贵州茅台 (600519) | CNY 1,469.78 | CNY 1,000 – 1,238 | — (not recorded) | CNY 1,035 – 1,185 | Keep Watching — IV is the first-run figure, buy range is the rerun figure |
| BYD 比亚迪 (002594) | CNY 73.13 | CNY 50 – 70 | CNY 60 | CNY 48 – 56 | Keep Watching |
| Tencent 腾讯 (00700.HK) | HKD 337.40 | HKD 530 – 670 | HKD 600 | HKD 300 – 355 | **Buy** — flipped from Keep Watching on rerun; figures are the rerun's valuation-section figures |
| Apple (AAPL) | USD 350.95 | USD 156 – 201 | — (not recorded) | USD 125 – 143 | Keep Watching — final patch-7 version |
| NVIDIA (NVDA) | USD 151.72 | USD 102.49 – 112.86 | USD 107.68 | USD 53.84 – 64.61 | Do not buy — score 10/10 |
| Coca-Cola (KO) | USD 94.58 | USD 41.54 – 55.39 | USD 48.46 | USD 29.08 – 33.92 | Do not buy — score 10/10 |
| Pfizer (PFE) | — (not recorded) | USD 12.71 – 13.17 | USD 12.94 | USD 6.47 – 7.76 | Do not buy — score 10/10, checklist 112 PASS / 0 FAIL |
| SAP (SAP.DE) | EUR 186.02 | EUR 43.94 – 139.24 | EUR 91.59 | EUR 54.96 – 64.12 | Do not buy — score 10/10 |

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

- 13 stocks screened in total: 4 with locked-template calculators
  (ASML, Toyota, LVMH, Mindray) and 9 screened with the buffett
  skill in Free Claude Code (Zhangzidao, Kweichow Moutai, BYD,
  Tencent, Apple, NVIDIA, Coca-Cola, Pfizer, SAP). Full per-stock
  notes are in [SCREENED_STOCKS.md](SCREENED_STOCKS.md).
- All verdicts are do not buy / watch, except Tencent (Buy) and
  Zhangzidao (do not buy at any price). Mindray's report is now
  finished — see `reports/mindray_report.md`; its verdict is
  do not buy / watch.
- ASML, Toyota, LVMH: calculators run, Step 0 outputs verified,
  verdicts are "do not buy / watch" at the prices above.
- ASML and Toyota calculators have now each been run once under
  Grok Build (ASML 2026-12-06, Toyota 2026-12-07, Grok Build CLI
  1.0.77, headless): both outputs matched their
  `examples/` files exactly — see `grok-verification-asml.txt`
  and `grok-verification-toyota.txt`. No calculator or example
  file was changed in those runs. LVMH was attempted twice under
  Grok Build on 2026-12-07 and is **not** claimed as verified:
  Grok's printed output differed from
  `examples/lvmh_step0_output.txt` by one digit on the same line
  in both runs (DCF WACC −1%, year 5 discount factor: Grok
  printed 0.691559, then 0.687559, against the correct 0.696559;
  the printed PV on that line, 8931.4, was unchanged in both
  runs, so this is a transcription slip in Grok's reply, not a
  calculator result). The independent local rerun of the LVMH
  calculator diffs 0 lines against the example file. No
  `grok-verification-lvmh.txt` was written.
- Mindray (300760.SZ): calculator runs, Step 0 output verified,
  full report finished 2026-12-07 — see
  `reports/mindray_report.md`. Verdict: do not buy / watch.
  The report's qualitative questions that the verified data pack
  does not cover are marked UNVERIFIED in the report; the
  verdict rests on the verified valuation arithmetic.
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
