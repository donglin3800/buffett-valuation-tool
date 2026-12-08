# Mindray 迈瑞医疗 (300760.SZ) — Buffett Valuation Report v2

Educational use only — **this is not investment advice.** Prices and
inputs are dated **2026-12-02 to 2026-12-04** and are already stale.
Verify everything against the company's own filings before acting
on it. All figures are in CNY unless labelled otherwise; do not
convert currencies.

- **Report date:** 2026-12-07 (figures as of the 2026-12-04 data pack)
- **Calculator:** `calculators/mindray_valuation_v2_template.py`
  (LOCKED TEMPLATE v2)
- **Step 0 output:** `examples/mindray_step0_output.txt` (verified:
  local rerun diffs 0 lines against the example file)
- **Current price:** CNY 184.00 (2026-12-04 close)
- **Verdict: Do not buy / watch** — price is +8.3% above the IV
  midpoint and far above the buy range. This is a **valuation
  verdict** from the locked-template arithmetic. It does **not**
  claim that all 8 quick-filter questions passed: several are
  marked UNVERIFIED below, because the verified data pack contains
  no evidence for them either way.

## Conclusion (first)

Mindray 迈瑞医疗 is not buyable at CNY 184.00 under the locked
template. Intrinsic value is **CNY 146.47–193.33**, midpoint
**CNY 169.90**; the buy range is **CNY 118.93–135.92**. The current
price sits **+8.3% above the IV midpoint**, **-4.8% below the IV
high**, **+54.7% above the buy low** and **+35.4% above the buy
high**. The price is inside the IV range but above its midpoint,
and a long way from any price at which the template would call it
a buy.

The business itself is under pressure on the verified numbers:
2025 revenue was CNY 33,282M (-9.38%) and attributable net income
was CNY 8,136M (-30.28%) — the first revenue-and-profit dual
decline since listing. Domestic revenue fell -22.97% to
CNY 15,632M while overseas revenue rose +7.40% to CNY 17,650M
(53% of revenue). The balance sheet is strong on the verified
figures (net cash CNY 17,562M; interest-bearing debt only
CNY 128M), and the 3-year owner-earnings average is CNY 8,984M —
but the valuation does not depend on the balance sheet alone, and
the price does not offer a margin of safety.

## Step 0: Computation Table (verbatim)

The full printed output of the locked template, copied
character-for-character from `examples/mindray_step0_output.txt`.
This output is the single source of truth for every number in
this report.

```
======================================================================
Step 0: Computation Table — Mindray 迈瑞医疗, LOCKED TEMPLATE v2
======================================================================

INPUTS (from verified data pack only + locked estimates):
  current_price: 184.0
  shares_m: 1211.8
  net_cash_m: 17562.0
  net_cash_alt_m: 18357.0
  oe_3yr_avg_m: 8984.0
  oe_forward_m: 9307.0
  growth_y2_5: 0.08
  growth_y6_10: 0.05
  terminal_growth: 0.02
  discount_rate: 0.08
  oe_multiple_low: 15
  oe_multiple_high: 20
  graham_earnings_m: 9799.0
  graham_multiple_low: 15
  graham_multiple_high: 20
  fwd_ni_m: 8468.0
  fwd_pe_low: 20
  fwd_pe_high: 25
  w_dcf: 0.4
  w_fwdpe: 0.4
  w_oe: 0.2
  discount_low: 0.2
  discount_high: 0.3

  NOTE: oe_forward_m and fwd_ni_m are ESTIMATES (broker, Nov 2026).
  Cite as estimates, not data-pack facts.
  NOTE: net cash uses CNY 17,562M (cash & equivalents 17,690 - debt 128);
  broad money funds CNY 18,485M is a different definition, display only.
  NOTE: BV/share CNY 31.44 is the data-pack figure (2025-12-31);
  valuation per-share uses current 1,211.80M shares.
  NOTE: NI is attributable net income (归母净利润) only;
  2025 total net income CNY 8,451M is a different number — never used.

Owner earnings 3-yr avg FCF (reference only): CNY 8984.0M
  Per share: CNY 7.41
  OE multiple 15-20x on 3-yr avg would give CNY 125.70 - 162.77 (depressed, not used)

--- DCF WACC -1% (7.0%) ---
Year | Earnings (CNY M) | Disc Factor | PV (CNY M)
   1 |        9,307.0 | 0.934579 |      8,698.1
   2 |       10,051.6 | 0.873439 |      8,779.4
   3 |       10,855.7 | 0.816298 |      8,861.5
   4 |       11,724.1 | 0.762895 |      8,944.3
   5 |       12,662.1 | 0.712986 |      9,027.9
   6 |       13,295.2 | 0.666342 |      8,859.1
   7 |       13,959.9 | 0.622750 |      8,693.5
   8 |       14,657.9 | 0.582009 |      8,531.0
   9 |       15,390.8 | 0.543934 |      8,371.6
  10 |       16,160.4 | 0.508349 |      8,215.1
  Sum PV 10yr: 86,981.6
  Terminal Value: 329,671.5
  PV Terminal: 167,588.3
  Terminal % of EV: 65.8%
  EV: 254,569.9
  + Net Cash: 17,562.0
  Equity: 272,131.9
  Per-share: CNY 224.57

--- DCF WACC base (8.0%) ---
Year | Earnings (CNY M) | Disc Factor | PV (CNY M)
   1 |        9,307.0 | 0.925926 |      8,617.6
   2 |       10,051.6 | 0.857339 |      8,617.6
   3 |       10,855.7 | 0.793832 |      8,617.6
   4 |       11,724.1 | 0.735030 |      8,617.6
   5 |       12,662.1 | 0.680583 |      8,617.6
   6 |       13,295.2 | 0.630170 |      8,378.2
   7 |       13,959.9 | 0.583490 |      8,145.5
   8 |       14,657.9 | 0.540269 |      7,919.2
   9 |       15,390.8 | 0.500249 |      7,699.2
  10 |       16,160.4 | 0.463193 |      7,485.4
  Sum PV 10yr: 82,715.5
  Terminal Value: 274,726.2
  PV Terminal: 127,251.4
  Terminal % of EV: 60.6%
  EV: 209,966.9
  + Net Cash: 17,562.0
  Equity: 227,528.9
  Per-share: CNY 187.76

--- DCF WACC +1% (9.0%) ---
Year | Earnings (CNY M) | Disc Factor | PV (CNY M)
   1 |        9,307.0 | 0.917431 |      8,538.5
   2 |       10,051.6 | 0.841680 |      8,460.2
   3 |       10,855.7 | 0.772183 |      8,382.6
   4 |       11,724.1 | 0.708425 |      8,305.7
   5 |       12,662.1 | 0.649931 |      8,229.5
   6 |       13,295.2 | 0.596267 |      7,927.5
   7 |       13,959.9 | 0.547034 |      7,636.6
   8 |       14,657.9 | 0.501866 |      7,356.3
   9 |       15,390.8 | 0.460428 |      7,086.4
  10 |       16,160.4 | 0.422411 |      6,826.3
  Sum PV 10yr: 78,749.5
  Terminal Value: 235,479.6
  PV Terminal: 99,469.1
  Terminal % of EV: 55.8%
  EV: 178,218.6
  + Net Cash: 17,562.0
  Equity: 195,780.6
  Per-share: CNY 161.56

Method 1 OE multiple 15-20x on FORWARD OE CNY 9307M (ESTIMATE) + net cash CNY 17562M:
  Equity: CNY 157,167.0M - 203,702.0M
  Per-share: CNY 129.70 - 168.10
Method 3 Graham P/E 15-20x on 5-yr avg net CNY 9799.0M + net cash:
  Equity: CNY 164,547.0M - 213,542.0M
  Per-share: CNY 135.79 - 176.22
Method 4 Forward P/E 20-25x on FY2026E EPS CNY 6.99 (ESTIMATE):
  Per-share: CNY 139.76 - 174.70

Reconciliation (locked: weighted 40% DCF / 40% Forward P/E /
  20% Forward OE; Graham shown for reference only, NOT weighted):
  Weighted low = 0.40x161.56 + 0.40x139.76 + 0.20x129.70 = CNY 146.47
  Weighted high = 0.40x224.57 + 0.40x174.70 + 0.20x168.10 = CNY 193.33
  IV Midpoint = CNY 169.90
  Cross-check (DCF base CNY 187.76 weighted): CNY 167.78
  Cross-check diff vs midpoint: 1.25%
  Method spread (max high / min low, excl. Graham): 1.73x
  Method spread (max high / min low, incl. Graham): 1.73x

Valuation Summary Table:
  IV Low: CNY 146.47
  IV High: CNY 193.33
  IV Midpoint: CNY 169.90
  Buy Low: CNY 118.93 (midpoint x 0.70)
  Buy High: CNY 135.92 (midpoint x 0.80)
  Current Price: CNY 184.00
  Price vs Midpoint: +8.3%
  Price vs IV High: -4.8%
  Price vs IV Low: +25.6%
  Price vs Buy Low: +54.7%
  Price vs Buy High: +35.4%
  Q8 discount (IV-Price)/IV: -25.6% to +4.8%
  DCF base per-share: CNY 187.76
  DCF sensitivity: CNY 161.56 - 224.57
```

## 8-Question Quick Filter

Each answer is grounded only in the verified data pack
(2026-12-04) or the Step 0 output. Anything the data pack does
not cover is marked **UNVERIFIED** — it is not claimed as a pass
or a fail.

- **Q1 — Understandable business: PASS (as far as the data pack
  goes).** Mindray makes medical devices. The 2025 revenue split
  in the data pack is: IVD (in-vitro diagnostics) CNY 12,241M,
  Life Information & Support CNY 9,837M, Medical Imaging
  CNY 5,717M, Emerging businesses CNY 5,378M; domestic
  CNY 15,632M and overseas CNY 17,650M. The business lines are
  disclosed and describable from those figures.
- **Q2 — Durable moat: UNVERIFIED.** The verified data pack
  contains no market-share, installed-base, or switching-cost
  evidence that would support a moat claim. Market-share and
  installed-base figures cited in an earlier draft (~40%
  monitoring share, ~25% IVD share, >500k monitors) had no
  source in the data pack and are **not used here**. No moat is
  claimed.
- **Q3 — Honest, capable management: UNVERIFIED.** The data pack
  contains no management-assessment evidence either way. No
  claim is made about management quality. (The founder's age,
  cited in an earlier draft as "~70s", had no source and is
  deleted here, not used.)
- **Q4 — Consistent, understandable earnings: FAIL.** 2025
  revenue CNY 33,282M (-9.38%) and attributable net income
  CNY 8,136M (-30.28%) are the first revenue-and-profit dual
  decline since listing. Attributable net income was CNY 11,582M
  in 2023 and CNY 11,668M in 2024 before falling to CNY 8,136M
  in 2025. Earnings are not consistent on the verified figures.
- **Q5 — Strong returns on capital: PASS on level, FAILING on
  trend.** Weighted ROE was 33.64% in 2023, 32.58% in 2024 and
  21.58% in 2025 — a high level, but falling. 2025 gross margin
  60.32% and attributable net margin 24.4% are strong; the
  direction of ROE is down.
- **Q6 — Circle of competence: UNVERIFIED.** The figures cited
  in an earlier draft for this question (high insider ownership,
  R&D expensing treatment, USD ~30% of revenue) had no source in
  the data pack and are **not used here**. No competence claim
  beyond the disclosed segment split in Q1 is made.
- **Q7 — Integrity (no red flags): NO ADVERSE FINDING IN THE
  DATA PACK — not verified as a pass.** Nothing in the verified
  data pack indicates a fraud or restatement. That is an absence
  of adverse evidence, not a verified clean bill of health, and
  it is not scored as a pass.
- **Q8 — Price (fair price): FAIL as a buy.** Price CNY 184.00
  is +8.3% above the IV midpoint (CNY 169.90) and +54.7% above
  the buy low (CNY 118.93). Q8 discount (IV − Price) / IV is
  -25.6% to +4.8% (Step 0). There is no margin of safety at
  this price.

Filter summary: Q1 pass, Q5 mixed, Q4 and Q8 fail, Q2 / Q3 / Q6
unverified, Q7 no adverse finding (not a verified pass). The
verdict below rests on the valuation arithmetic (Q8 and the buy
range), not on the unverified questions.

## Circle of Competence

What the data pack establishes: a medical-device maker with four
disclosed 2025 segments (IVD CNY 12,241M; Life Information &
Support CNY 9,837M; Medical Imaging CNY 5,717M; Emerging
CNY 5,378M) and a disclosed geographic split (domestic
CNY 15,632M, -22.97%; overseas CNY 17,650M, +7.40%, 53% of
revenue). Beyond those disclosed figures, no competence claim is
made in this report: the insider-ownership, R&D-accounting and
USD-revenue figures cited in an earlier draft were UNVERIFIED
and are excluded.

## Key Assumptions

All assumptions below are the locked template's own, from the
Step 0 INPUTS. Nothing here is a new assumption invented for
this report.

- Discount rate (WACC): 8.0%, sensitivity ±1% (7.0%–9.0%).
- Owner-earnings growth: 8% in years 2–5, 5% in years 6–10,
  terminal growth 2%.
- Reconciliation weights (locked): 40% DCF / 40% Forward P/E /
  20% Forward Owner Earnings. Graham P/E is shown for reference
  only and is NOT weighted. No SOTP: no locked segment-value
  inputs exist in the data pack.
- Margin-of-safety discount tier (locked): 20–30% off the IV
  midpoint, giving the buy range CNY 118.93–135.92.
- **Estimates, labelled as estimates, not data-pack facts:**
  forward owner earnings CNY 9,307M (2026E OCF CNY 11,307M
  minus CapEx CNY 2,000M run-rate) and forward net income
  CNY 8,468M (Caixin Securities, November 2026, after Q3),
  hence forward EPS CNY 6.99. If those broker estimates are
  wrong, the DCF, the forward P/E method and the IV all move.
- Net cash is CNY 17,562M throughout (cash & equivalents
  CNY 17,690M minus interest-bearing debt CNY 128M). Broad
  money funds CNY 18,485M (net-cash-alt CNY 18,357M) are a
  different definition, display only, never used.
- Profit is attributable net income (归母净利润) only. 2025
  total net income CNY 8,451M is a different number and is
  never used.
- Per-share figures use current shares outstanding, 1,211.80M.
  BV/share CNY 31.44 is the data-pack figure (2025-12-31).

## Business Quality

On the verified figures only:

- Scale and mix (2025, data pack): revenue CNY 33,282M across
  IVD CNY 12,241M, Life Information & Support CNY 9,837M,
  Medical Imaging CNY 5,717M and Emerging CNY 5,378M. No
  segment is claimed to be a moat: the data pack gives revenue
  by segment, not profitability or share by segment.
- Profitability (2025, data pack): gross margin 60.32%,
  attributable net margin 24.4%, weighted ROE 21.58% (down
  from 33.64% in 2023 and 32.58% in 2024), basic EPS
  CNY 6.7147, BV/share CNY 31.44.
- Cash generation (data pack, from the calculator header):
  OCF CNY 11,062M (2023) / CNY 12,432M (2024) / CNY 10,145M
  (2025); CapEx CNY 2,689M / CNY 1,959M / CNY 2,038M; owner
  earnings (OCF − CapEx) CNY 8,373M / CNY 10,473M /
  CNY 8,107M; 3-year average CNY 8,984M (CNY 7.41 per share).
- Balance sheet (2025-12-31, data pack): total assets
  CNY 59,267M, total liabilities CNY 16,255M, cash &
  equivalents CNY 17,690M, interest-bearing debt CNY 128M,
  net cash CNY 17,562M. Dividend payout was ~65% in 2024–25
  (corrected figure). Current ratio 2.36x in 2025.
- The weak point is the trend, not the level: 2025 was the
  first revenue-and-profit dual decline since listing
  (revenue -9.38%, attributable net income -30.28%), driven
  on the verified split by domestic revenue -22.97% while
  overseas revenue grew +7.40%.

## Financial Snapshot

All figures from the verified data pack (2026-12-04) and the
Step 0 output. Currency CNY millions unless noted.

| Item | 2023 | 2024 | 2025 |
|---|---:|---:|---:|
| Revenue | 34,932 | 36,726 | 33,282 (-9.38%) |
| Attributable net income (归母净利润) | 11,582 | 11,668 | 8,136 (-30.28%) |
| OCF | 11,062 | 12,432 | 10,145 |
| CapEx | 2,689 | 1,959 | 2,038 |
| Owner earnings (OCF − CapEx) | 8,373 | 10,473 | 8,107 |
| Weighted ROE | 33.64% | 32.58% | 21.58% |

2025 balance sheet (2025-12-31): total assets CNY 59,267M;
total liabilities CNY 16,255M; cash & equivalents CNY 17,690M;
interest-bearing debt CNY 128M; net cash CNY 17,562M; BV/share
CNY 31.44; basic EPS CNY 6.7147; gross margin 60.32%;
attributable net margin 24.4%; dividend payout ~65% (2024–25);
current ratio 2.36x.

2025 revenue split: IVD CNY 12,241M; Life Information & Support
CNY 9,837M; Medical Imaging CNY 5,717M; Emerging CNY 5,378M.
Domestic CNY 15,632M (-22.97%); overseas CNY 17,650M (+7.40%,
53% of revenue).

Forward estimates (broker, November 2026 — estimates, not facts):
2026E revenue CNY 34,870M; 2026E attributable net income
CNY 8,468M; 2026E EPS CNY 6.99; 2026E OCF CNY 11,307M;
forward owner earnings CNY 9,307M.

## Valuation

Copied verbatim from the Step 0 Valuation Summary Table. No
number here is re-derived.

- IV Low: CNY 146.47; IV High: CNY 193.33; IV Midpoint:
  CNY 169.90.
- Buy Low: CNY 118.93 (midpoint × 0.70); Buy High:
  CNY 135.92 (midpoint × 0.80).
- Current Price: CNY 184.00. Price vs Midpoint: +8.3%;
  Price vs IV High: -4.8%; Price vs IV Low: +25.6%;
  Price vs Buy Low: +54.7%; Price vs Buy High: +35.4%.
- Q8 discount (IV − Price) / IV: -25.6% to +4.8%.
- DCF base per-share: CNY 187.76; DCF sensitivity:
  CNY 161.56 – 224.57. Terminal value is 60.6% of EV at the
  base discount rate — more than half the DCF value sits in
  the terminal value.
- Method ranges: DCF CNY 161.56 – 224.57; Forward OE multiple
  CNY 129.70 – 168.10; Forward P/E CNY 139.76 – 174.70;
  Graham (reference only) CNY 135.79 – 176.22. Method spread
  1.73x. Cross-check (DCF base weighted): CNY 167.78,
  1.25% below the midpoint.
- Reconciliation (locked): weighted 40% DCF / 40% Forward P/E /
  20% Forward OE. Weighted low = 0.40×161.56 + 0.40×139.76 +
  0.20×129.70 = CNY 146.47. Weighted high = 0.40×224.57 +
  0.40×174.70 + 0.20×168.10 = CNY 193.33.

The price is inside the IV range (below the CNY 193.33 high)
but above the midpoint, and 35–55% above the buy range. On the
template's own rules that is not a buy.

## Sell Criteria

Sell (or, here, stay away) triggers, using the template's
thresholds and the corrected figures from verification:

- Price at or above the IV midpoint (CNY 169.90) with no
  margin of safety — **met now** (price CNY 184.00, +8.3%
  above the midpoint).
- Price far above the buy range (CNY 118.93–135.92) —
  **met now** (+54.7% above the buy low).
- Owner earnings falling for a second consecutive year on the
  verified figures (2024 CNY 10,473M → 2025 CNY 8,107M) —
  watch: a further fall in 2026 owner earnings would lower
  the 3-year average and the IV.
- Domestic revenue continuing to fall at the 2025 rate
  (-22.97%) without an overseas offset — watch.
- Forward estimates proving wrong: the IV depends on the
  broker estimates (forward OE CNY 9,307M, forward NI
  CNY 8,468M). If 2026E attributable net income comes in
  materially below CNY 8,468M, the IV range falls with it.

## Key Risks

- **Domestic demand (verified):** domestic revenue fell
  -22.97% in 2025 to CNY 15,632M while overseas grew +7.40%.
  The 2025 dual decline (revenue -9.38%, attributable net
  income -30.28%) is the first since listing.
- **Estimate risk (labelled):** forward owner earnings
  CNY 9,307M and forward net income CNY 8,468M are broker
  estimates (November 2026), not data-pack facts. Two of the
  three weighted valuation methods depend on them.
- **Terminal-value concentration (verified):** at the base
  8.0% discount rate the terminal value is 60.6% of EV
  (65.8% at 7.0%). Small changes in the terminal growth
  assumption (2%) or the discount rate move the DCF a lot:
  DCF sensitivity is CNY 161.56 – 224.57.
- **Volume-based procurement (VBP) pressure: ESTIMATE only.**
  A VBP impact of 200–400 bps on the FCF margin was cited in
  an earlier draft; it is an estimate, not a measured figure,
  and is cited here as an estimate only.
- **Moat and management (UNVERIFIED):** no verified evidence
  in the data pack supports or refutes a durable moat or a
  management-quality judgement. Do not treat the absence of
  adverse evidence as a verified strength.

## Monitoring Indicators

- International (overseas) revenue share: 53% in 2025
  (CNY 17,650M / CNY 33,282M). **Do not use "international
  breakout above 35%" as a catalyst — it has already happened.**
  Warning threshold: overseas share falling below **45%**
  (the earlier <25% threshold was useless as an early warning
  at a 53% starting level).
- Domestic revenue: watch for a second year of decline near
  the 2025 rate (-22.97%).
- Attributable net income vs the 2026E broker estimate of
  CNY 8,468M; owner earnings vs the CNY 9,307M forward
  estimate. A miss on either lowers the IV.
- Weighted ROE trend: 33.64% (2023) → 32.58% (2024) →
  21.58% (2025). A further step down would weaken the
  quality case.
- Price vs buy range: the stock becomes interesting only at
  or below the buy high of CNY 135.92, and only if the
  earnings trend has stabilised by then.

## Overall Assessment

Do not buy / watch at CNY 184.00. The valuation arithmetic is
clear and fully verified: IV CNY 146.47–193.33, midpoint
CNY 169.90, buy range CNY 118.93–135.92, price +8.3% above the
midpoint and +54.7% above the buy low. The balance sheet is
strong (net cash CNY 17,562M, debt CNY 128M) and returns are
still high in level (weighted ROE 21.58%), but 2025 was the
first dual decline since listing and the price offers no margin
of safety. Revisit only if the price falls into the buy range
(CNY 118.93–135.92) or the earnings trend turns — and re-run
the locked template with a fresh verified data pack before
acting, because the 2026-12-04 figures are already stale.

## Verification Checklist (LAST)

Every number in this report was re-checked against the Step 0
output (`examples/mindray_step0_output.txt`) or the verified
2026-12-04 data pack in the calculator header. Tolerance 0.5%
(or half a display unit for rounded figures). Items marked
UNVERIFIED are not counted as PASS.

| # | Item checked | Source | Result |
|---|---|---|---|
| 1 | Current price CNY 184.00 | Step 0 INPUTS | PASS |
| 2 | Shares 1,211.80M | Step 0 INPUTS | PASS |
| 3 | Net cash CNY 17,562M (17,690 − 128) | Step 0 INPUTS / notes | PASS |
| 4 | OE 3-yr avg CNY 8,984M; per share CNY 7.41 | Step 0 | PASS |
| 5 | Forward OE CNY 9,307M — ESTIMATE | Step 0 INPUTS / notes | PASS (as estimate) |
| 6 | Forward NI CNY 8,468M — ESTIMATE; forward EPS CNY 6.99 — ESTIMATE | Step 0 / calculator header | PASS (as estimates) |
| 7 | Discount rate 8.0%; growth 8% / 5% / terminal 2% | Step 0 INPUTS | PASS |
| 8 | DCF base per-share CNY 187.76; sensitivity CNY 161.56 – 224.57 | Step 0 | PASS |
| 9 | DCF terminal % of EV 60.6% (base) | Step 0 | PASS |
| 10 | OE multiple method CNY 129.70 – 168.10 | Step 0 | PASS |
| 11 | Graham method CNY 135.79 – 176.22 (reference only) | Step 0 | PASS |
| 12 | Forward P/E method CNY 139.76 – 174.70 | Step 0 | PASS |
| 13 | IV Low CNY 146.47 | Step 0 Summary Table | PASS |
| 14 | IV High CNY 193.33 | Step 0 Summary Table | PASS |
| 15 | IV Midpoint CNY 169.90 | Step 0 Summary Table | PASS |
| 16 | Buy Low CNY 118.93; Buy High CNY 135.92 | Step 0 Summary Table | PASS |
| 17 | Price vs midpoint +8.3%; vs IV high -4.8%; vs IV low +25.6% | Step 0 Summary Table | PASS |
| 18 | Price vs buy low +54.7%; vs buy high +35.4% | Step 0 Summary Table | PASS |
| 19 | Q8 discount -25.6% to +4.8% | Step 0 Summary Table | PASS |
| 20 | Cross-check CNY 167.78; diff vs midpoint 1.25% | Step 0 | PASS |
| 21 | Method spread 1.73x | Step 0 | PASS |
| 22 | Revenue 2023/2024/2025: 34,932 / 36,726 / 33,282; 2025 -9.38% | Data pack 2026-12-04 | PASS |
| 23 | Attributable NI 2023/2024/2025: 11,582 / 11,668 / 8,136; 2025 -30.28% | Data pack / calculator header | PASS |
| 24 | OCF 11,062 / 12,432 / 10,145; CapEx 2,689 / 1,959 / 2,038; OE 8,373 / 10,473 / 8,107 | Calculator header | PASS |
| 25 | Gross margin 60.32%; net margin 24.4%; weighted ROE 21.58% (2025) | Data pack 2026-12-04 | PASS |
| 26 | Weighted ROE 33.64% (2023); 32.58% (2024) | Segment 1 verification 2026-12-04 | PASS |
| 27 | BV/share CNY 31.44; basic EPS CNY 6.7147 | Data pack 2026-12-04 | PASS |
| 28 | Total assets 59,267; total liabilities 16,255; cash 17,690; debt 128 | Data pack 2026-12-04 | PASS |
| 29 | Segments 2025: IVD 12,241; Life Info & Support 9,837; Imaging 5,717; Emerging 5,378 | Data pack 2026-12-04 | PASS |
| 30 | Domestic 15,632 (-22.97%); overseas 17,650 (+7.40%, 53%) | Data pack 2026-12-04 | PASS |
| 31 | Dividend payout ~65% (2024–25); current ratio 2.36x (2025) | Segment 1 verification 2026-12-04 | PASS |
| 32 | 2026E revenue CNY 34,870M — ESTIMATE (Caixin, Nov 2026) | Data pack 2026-12-04 | PASS (as estimate) |
| 33 | 2025 total net income CNY 8,451M is a different number, never used | Step 0 notes | PASS |
| 34 | Weights 40% DCF / 40% Forward P/E / 20% Forward OE; Graham not weighted; no SOTP | Step 0 / METHOD.md | PASS |

**Checklist result: 34 items checked, 34 PASS, 0 FAIL** on
numbers. The following are explicitly **UNVERIFIED and not
counted as passes**: any moat claim (Q2); any management-quality
claim (Q3, including the founder's age, which is deleted);
circle-of-competence figures from the earlier draft (insider
ownership, R&D expensing, USD ~30% of revenue); market-share /
installed-base figures (~40% monitoring share, ~25% IVD share,
>500k monitors). The VBP 200–400 bps FCF-margin figure is an
ESTIMATE, not a measured figure.

**Limit of this report:** the original FCC-written Segment 2
(Business Quality → Financial Snapshot → Valuation) was never
returned to this workspace, so those sections above were rebuilt
here from the Step 0 output and the verified 2026-12-04 data
pack only. No figure in them comes from the unseen FCC draft.
If the FCC draft resurfaces, it must be diffed against this
report before either is treated as the record.
