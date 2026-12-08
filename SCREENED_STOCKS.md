# Screened Stocks — 13 Companies

This file lists every stock screened with this project so far: 13 in
total. Educational use only — **this is not investment advice.**

## Two tiers — read this first

The 13 stocks fall into two tiers, and the difference matters:

- **Tier 1 — locked-template calculators (4 stocks):** ASML, Toyota,
  LVMH, Mindray. Each has a locked Python calculator in
  `calculators/` and a verbatim Step 0 computation-table output in
  `examples/`. Every number in the table below for these four is
  copied character-for-character from those outputs.
- **Tier 2 — FCC-screened reports (9 stocks):** Zhangzidao, Kweichow
  Moutai, BYD, Tencent, Apple, NVIDIA, Coca-Cola, Pfizer, SAP.
  These were screened earlier with the buffett skill (8-question
  quick filter + 5-step deep analysis) in Free Claude Code, with
  hand-verified data packs and Muse checking every number in the
  returned report. They have **no locked-template calculator and no
  Step 0 output file in this repo**. Their figures below are the
  final verified versions of those screened reports, with the
  limitations noted per stock. Do not treat them as
  locked-template results. A workspace search on 2026-12-07
  found no verified calculator or Step 0 output for any of
  these nine stocks, so none was added here.

Summary: of the 13, only Tencent is a Buy; Zhangzidao is do-not-buy
at any price; all others are Do not buy / watch.

## Table — all 13

Prices are the prices at screening, in the currency labelled. Do
not convert currencies. A "—" means the figure was not recorded in
the verified notes; it is left blank rather than estimated. All
prices and data packs are dated 2026-12-02 to 2026-12-04 and are
already stale — verify before acting; no figure here is current.

| Company | Ticker | Price | IV low – high | IV midpoint | Buy range | Verdict | Date / version |
|---|---|---|---|---|---|---|---|
| ASML Holding | ASML | EUR 1,225.60 | EUR 968.42 – 1,228.86 | EUR 1,098.64 | EUR 769.05 – 878.91 | Do not buy / watch | 2026-12-03, template v2 |
| Toyota Motor | 7203.T | JPY 3,447.00 | JPY 2,373.38 – 3,822.16 | JPY 3,097.77 | JPY 1,548.89 – 1,858.66 | Do not buy / watch | 2026-12-03, template v2 |
| LVMH | MC | EUR 398.80 | EUR 261.63 – 393.75 | EUR 327.69 | EUR 196.62 – 229.39 | Do not buy / watch | 2026-12-03, template v3 |
| Mindray 迈瑞医疗 | 300760.SZ | CNY 184.00 | CNY 146.47 – 193.33 | CNY 169.90 | CNY 118.93 – 135.92 | Do not buy / watch | 2026-12-04, template v2; report `reports/mindray_report.md` (2026-12-07) |
| Zhangzidao 獐子岛 | 002069 | CNY 3.38 | — (none) | — (none) | — (none) | Do not buy at any price | 2026-12-02 |
| Kweichow Moutai 贵州茅台 | 600519 | CNY 1,469.78 | CNY 1,000 – 1,238 | — (not recorded) | CNY 1,035 – 1,185 | Keep Watching | 2026-12-02, rerun |
| BYD 比亚迪 | 002594 | CNY 73.13 | CNY 50 – 70 | CNY 60 | CNY 48 – 56 | Keep Watching | 2026-12-02, rerun |
| Tencent 腾讯 | 00700.HK | HKD 337.40 | HKD 530 – 670 | HKD 600 | HKD 300 – 355 | Buy | 2026-12-02, rerun |
| Apple | AAPL | USD 350.95 | USD 156 – 201 | — (not recorded) | USD 125 – 143 | Keep Watching | 2026-12-02/03, patch-7 version |
| NVIDIA | NVDA | USD 151.72 | USD 102.49 – 112.86 | USD 107.68 | USD 53.84 – 64.61 | Do not buy | 2026-12-03, v4, score 10/10 |
| Coca-Cola | KO | USD 94.58 | USD 41.54 – 55.39 | USD 48.46 | USD 29.08 – 33.92 | Do not buy | 2026-12-03, score 10/10 |
| Pfizer | PFE | — (not recorded) | USD 12.71 – 13.17 | USD 12.94 | USD 6.47 – 7.76 | Do not buy | 2026-12-03, score 10/10, checklist 112 PASS / 0 FAIL |
| SAP | SAP.DE | EUR 186.02 | EUR 43.94 – 139.24 | EUR 91.59 | EUR 54.96 – 64.12 | Do not buy | 2026-12-03, v1, score 10/10 |

## Tier 1 — locked-template calculators

- **ASML Holding (ASML).** Calculator
  `calculators/asml_valuation_v2_template.py`, output
  `examples/asml_step0_output.txt`. IV EUR 968.42–1,228.86,
  midpoint EUR 1,098.64, buy EUR 769.05–878.91, price EUR 1,225.60
  (+11.6% above the IV midpoint). Do not buy / watch. Also run
  once under Grok Build on 2026-12-06 with output matching the
  example exactly — see `grok-verification-asml.txt`.
- **Toyota Motor (7203.T).** Calculator
  `calculators/toyota_valuation_v2_template.py`, output
  `examples/toyota_step0_output.txt`. IV JPY 2,373.38–3,822.16,
  midpoint JPY 3,097.77, buy JPY 1,548.89–1,858.66, price
  JPY 3,447.00 (+11.3% above the IV midpoint). Do not buy / watch.
  Also run once under Grok Build on 2026-12-07 with output
  matching the example exactly — see
  `grok-verification-toyota.txt`.
- **LVMH (MC).** Calculator
  `calculators/lvmh_valuation_v3_template.py`, output
  `examples/lvmh_step0_output.txt`. IV EUR 261.63–393.75,
  midpoint EUR 327.69, buy EUR 196.62–229.39, price EUR 398.80
  (+1.3% above the IV high). Do not buy / watch. Attempted twice
  under Grok Build on 2026-12-07 and **not** claimed as verified:
  Grok's printed output differed by one digit on the same line
  in both runs (DCF WACC −1%, year 5 discount factor: 0.691559,
  then 0.687559, against the correct 0.696559; printed PV
  unchanged at 8931.4). The independent local rerun diffs 0 lines
  against the example file. Limitation: its
  58-item verification checklist is **56 PASS / 2 FAIL, not all
  pass** — the two failures are a draft-report IV midpoint written
  as 330.00 against the computed 327.69, and a FY2024
  operating-profit figure of 19.9 against 19.5710.
- **Mindray 迈瑞医疗 (300760.SZ).** Calculator
  `calculators/mindray_valuation_v2_template.py`, output
  `examples/mindray_step0_output.txt`. IV CNY 146.47–193.33,
  midpoint CNY 169.90, buy CNY 118.93–135.92, price CNY 184.00
  (+8.3% above the IV midpoint). Do not buy / watch. Full report
  `reports/mindray_report.md` (2026-12-07): the verdict rests on
  the verified valuation arithmetic; qualitative questions the
  verified data pack does not cover are marked UNVERIFIED in the
  report. Its forward owner earnings and forward net income are
  broker estimates (November 2026), locked in the template and
  labelled as estimates.

## Tier 2 — FCC-screened reports (no locked template, no Step 0 file)

- **Zhangzidao 獐子岛 (002069), 2026-12-02.** Price CNY 3.38.
  Do not buy at any price. Integrity veto (Q7): the 2020 CSRC
  penalty found false statements in the 2016 and 2017 annual
  reports. No IV and no buy range — the veto means no price makes
  it buyable.
- **Kweichow Moutai 贵州茅台 (600519), 2026-12-02.** Price
  CNY 1,469.78. Keep Watching. First-run IV CNY 1,000–1,238; the
  buy range in the table, CNY 1,035–1,185, is the rerun figure.
  Limitation: the first-run report contradicted itself (margin of
  safety stated both ways; owner-earnings yield and dividend yield
  double-counted), which is why the rerun figure is the one used.
- **BYD 比亚迪 (002594), 2026-12-02.** Price CNY 73.13. Keep
  Watching. IV CNY 50–70, midpoint CNY 60, buy CNY 48–56
  (rerun). Limitation: the first run used the wrong share count
  (about 72.4 billion shares instead of 91.17 billion), which
  overstated per-share value by about a quarter; the rerun
  corrected it.
- **Tencent 腾讯 (00700.HK), 2026-12-02.** Price HKD 337.40.
  Buy — the only Buy of the 13; it flipped from Keep Watching on
  the rerun. IV HKD 530–670, midpoint HKD 600, buy HKD 300–355.
  Limitation: the rerun report had internal number conflicts
  between its conclusion section and its valuation section; the
  figures in the table are the rerun's valuation-section figures.
- **Apple (AAPL), 2026-12-02/03.** Price USD 350.95. Keep
  Watching. IV USD 156–201, buy USD 125–143. Limitation: the IV
  drifted across versions as the skill's rules were patched; the
  figures given are the final patch-7 version.
- **NVIDIA (NVDA), 2026-12-03.** Price USD 151.72. Do not buy.
  IV USD 102.49–112.86, midpoint USD 107.68, buy USD 53.84–64.61.
  Final version (v4) scored 10/10 on the workflow checklist.
- **Coca-Cola (KO), 2026-12-03.** Price USD 94.58. Do not buy.
  IV USD 41.54–55.39, midpoint USD 48.46, buy USD 29.08–33.92.
  Scored 10/10 on the workflow checklist.
- **Pfizer (PFE), 2026-12-03.** Price at screening was not
  recorded in the verified notes, so no price is given here rather
  than an estimated one. Do not buy. IV USD 12.71–13.17, midpoint
  USD 12.94, buy USD 6.47–7.76. Scored 10/10; verification
  checklist 112 PASS / 0 FAIL.
- **SAP (SAP.DE), 2026-12-03.** Price EUR 186.02. Do not buy. IV
  EUR 43.94–139.24, midpoint EUR 91.59, buy EUR 54.96–64.12.
  Scored 10/10 on the workflow checklist (v1).

## What this does not claim

- The nine Tier 2 stocks were not run through the locked-template
  calculators, so their figures cannot be reproduced by running a
  script in this repo. They are screened reports, not template
  outputs.
- All prices and inputs are dated 2026-12-02 to 2026-12-04 and are
  already stale. Verify against the companies' own filings before
  acting on anything here. Educational use only; not investment
  advice.
