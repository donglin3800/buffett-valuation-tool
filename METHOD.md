# METHOD — Locked-Template Rules

These rules are the whole point of the tool. A valuation that lets
the model rewrite its own formulas, or quietly fill in a missing
number, is not a valuation — it is a story with numbers in it.

## 1. Only INPUTS may change

Each calculator has exactly one editable section: `INPUTS` at the
top. Everything below the line marked
`LOCKED CALCULATIONS — DO NOT EDIT BELOW THIS LINE` is frozen:
discount rates, growth rates, multiples, reconciliation weights,
margin-of-safety tiers, and every formula.

To screen a new company, copy a calculator and change only INPUTS.
If a formula needs changing, that is a new template version, with a
new version number, a dated note saying what changed and why — never
a silent edit.

## 2. Inputs come from a verified data pack, or they are N/A

An INPUTS value must come from the verified data pack for that
company (company filings, checked before entry). If an input is not
in the data pack, leave it as `N/A` and **do not invent it**.

The only exceptions are labelled ESTIMATEs, locked in the template
with their derivation (for example, forward owner earnings derived
from guidance revenue × margin). An estimate must be cited as an
estimate in any report, never presented as a data-pack fact.

## 3. Step 0 first, verbatim, always

Before any report is written, run the calculator and paste the FULL
printed output verbatim as "Step 0: Computation Table". That output
is the single source of truth.

Every number in the report must be copied character-for-character
from that output. **Any report number differing from the Step 0
output by more than 0.5% is a FAIL.** There is no rounding
"close enough", and no re-deriving a number by hand in the report.

## 4. Reconciliation is computed, not chosen

The intrinsic-value (IV) range and midpoint are computed from the
methods with the locked weights written in the template. They are
never a round number picked because it looks reasonable, and the
midpoint is never written from memory.

The weights differ by company, because the methods do not agree
equally well everywhere:

- ASML v2: 30% DCF / 30% Forward P/E / 30% SOTP / 10% Owner
  Earnings.
- Toyota v2: envelope of Owner-Earnings multiple + Graham P/E only;
  the DCF is reported as a rate-sensitive ceiling and excluded
  because even its low exceeds the Graham high.
- LVMH v3: low = min of all method lows (including DCF),
  high = max of all method highs (including DCF).
- Mindray v2: 40% DCF / 40% Forward P/E / 20% Forward Owner
  Earnings; Graham shown for reference only, not weighted.

## 5. Buy range comes from the midpoint

Buy Low = IV midpoint × (1 − high discount), Buy High = IV midpoint
× (1 − low discount). The discount tier is locked per company
(ASML 20–30%, Toyota 40–50%, LVMH 30–40%, Mindray 20–30%) and
reflects how certain the business is, per the skill table — not
how much the author likes the stock.

## 6. Report structure is fixed

Conclusion (first) → 8-Question Quick Filter → Circle of
Competence → Key Assumptions → Business Quality → Financial
Snapshot → Valuation → Sell Criteria → Key Risks → Monitoring
Indicators → Overall Assessment → Verification Checklist (LAST).

Conclusion, Q8, and Overall must copy their numbers verbatim from
the Valuation Summary Table printed by the calculator.

## 7. Verification Checklist is the last section, and it is honest

The checklist re-checks every number in the report against the
Step 0 output, item by item, with a PASS / FAIL per item and a
tolerance of 0.5% (or half a display unit for rounded figures).
A report with FAILs is not presented as clean. LVMH v3, for
example, stands at 56 PASS / 2 FAIL out of 58 items, and that is
stated as-is in the README.

## 8. Currency and share-count discipline

- One currency per calculator, throughout; never convert mid-report.
- Per-share figures use current shares outstanding, never a
  fiscal-year average.
- Profit figures use one consistent definition per company
  (for example, attributable net income only for Mindray; US GAAP
  only for ASML), stated in the calculator header. A different
  definition of the "same" number is a different number.
