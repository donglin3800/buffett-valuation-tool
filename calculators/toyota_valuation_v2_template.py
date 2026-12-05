#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Toyota Motor (7203.T / TM) Valuation Calculator - LOCKED TEMPLATE v2
Buffett skill, Patch 14 workflow, fixed-template rerun.

RULES FOR THE MODEL (FCC):
- Do NOT edit any formula below the INPUTS section. Only the INPUTS values
  may come from the verified data pack. If an input is not in the data pack,
  leave it as N/A and do NOT invent it. The ONE labelled estimate
  (oe_fy2024_m) is locked below with its derivation; do not change it.
- Run this script with: python toyota_valuation_v2_template.py
- Paste the FULL printed output verbatim as "Step 0: Computation Table"
  BEFORE the report. Every number in the report must be copied
  character-for-character from that output. Any report number differing
  from this output by >0.5% is a FAIL.
- Report structure (original skill template):
  Conclusion (first) -> 8-Question Quick Filter -> Circle of Competence
  -> Key Assumptions -> Business Quality -> Financial Snapshot
  -> Valuation -> Sell Criteria -> Key Risks -> Monitoring Indicators
  -> Overall Assessment -> Verification Checklist (LAST section).
  Conclusion, Q8, Overall must copy numbers verbatim from the
  Valuation Summary Table printed by this script.
- Currency: JPY throughout (millions unless noted). Do NOT convert to USD.
  Per-share figures use CURRENT shares 11,842.23426M, never FY2026
  average shares 13,033.273748M.
"""

import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

# ============================================================
# INPUTS — ONLY section the model may fill, from the verified
# data pack ONLY (2026-12-03). Do not change values.
# ============================================================
INPUTS = {
    # Price / shares (2026-12-03 close, Tokyo 7203)
    "current_price": 3447.0,           # JPY per share
    "shares_m": 11842.23426,           # million, current outstanding (2026-06-30)
    # Auto net cash (company disclosure, approx): auto business is net
    # cash, ~JPY 7T net current assets as emergency reserve. This is the
    # ONLY balance-sheet figure added in Method 1 and DCF.
    "auto_net_cash_m": 7000000.0,      # JPY million, approx
    # Consolidated net debt (for display ONLY — NEVER use in valuation):
    # total debt 43,296,160 - cash 12,659,622 = 30,636,538. Mostly FS
    # financing debt backed by finance receivables. Deducting it would
    # double-count FS liabilities that have matching FS assets.
    "consolidated_net_debt_m": 30636538.0,  # JPY million, display only
    # Owner earnings: 3-yr avg PP&E-basis FCF (OCF - PP&E capex).
    # FY2026 2,945,920 (= 5,472,920 - 2,527,000), FY2025 1,435,930
    # (= 3,696,934 - 2,261,010). FY2024 is an ESTIMATE (locked):
    # OCF ~4,210,000 (data pack, approx) minus PP&E capex ~2,260,000
    # (in line with FY2025 2,261,010) = 1,950,000. Report must cite it
    # as an estimate, not a data-pack fact.
    "oe_fy2024_m": 1950000.0,          # ESTIMATE, see note above
    "oe_fy2025_m": 1435930.0,
    "oe_fy2026_m": 2945920.0,
    # DCF base (locked): Year 0 owner earnings = FY2027 guidance
    # attributable net income 3,000,000. D&A approx = maintenance capex,
    # so net income approximates owner earnings (v1 Key Assumption 1).
    # Growth 2% nominal (1% volume + 1% pricing). WACC 5.5% (JGB 10Y ~1%
    # + 4.5% risk premium). Terminal growth 1%.
    "dcf_base_m": 3000000.0,           # JPY million, FY2027 guidance NI
    "growth_10yr": 0.02,
    "terminal_growth": 0.01,
    "discount_rate": 0.055,
    # Multiples (locked, v1 verified): OE multiple 10-15x ("Average moat
    # + low growth" to "Solid moat + moderate growth", cyclical auto).
    # Graham 10-12x (conservative for cyclical, capital-intensive).
    "oe_multiple_low": 10,
    "oe_multiple_high": 15,
    "graham_multiple_low": 10,
    "graham_multiple_high": 12,
    # 5-yr avg attributable net income FY2022-26, JPY million:
    # (2,850,110 + 2,451,318 + 4,944,933 + 4,765,086 + 3,848,098) / 5
    "graham_earnings_m": 3771909.0,
    # Margin of safety tier (locked): "Uncertain factors present"
    # (EV transition + US tariffs) -> 40-50% discount per skill table.
    "discount_low": 0.40,              # buy high = midpoint * (1 - 0.40)
    "discount_high": 0.50,             # buy low  = midpoint * (1 - 0.50)
    # Narrative ratios (all from the data pack)
    "bv_per_share": 3370.89,           # JPY, equity 39,918,854 / 11,842.23426M
    # NOTE: data pack printed BV/share 3,062.82, computed on FY2026 AVERAGE
    # shares 13,033.27M. That is WRONG. Correct value is 3,370.89 above.
    "dividend_per_share": 95.0,        # JPY, FY2026 total
    "eps_fy2026": 295.25,              # JPY
    "net_income_fy2026_m": 3848098.0,
    "ocf_fy2026_m": 5472920.0,
    "ocf_fy2025_m": 3696934.0,
    "ocf_fy2024_m": 4210000.0,         # approx, data pack
    "net_income_fy2025_m": 4765086.0,
    "net_income_fy2024_m": 4944933.0,
    "avg_net_3yr_m": 4519372.0,         # FY2024-26 avg attributable NI
    "dividend_total_fy2026_m": 1238224.0,
}

# ============================================================
# LOCKED CALCULATIONS — DO NOT EDIT BELOW THIS LINE.
# ============================================================

def dcf(oe_base, g, g_term, r):
    """Return dict with year-by-year earnings, PVs, terminal, EV, equity, ps.
    Year 1 = base * (1+g). Equity = EV + AUTO net cash (NOT consolidated
    net debt — FS debt is backed by finance receivables)."""
    earnings = []
    e = oe_base
    for i in range(10):
        e = e * (1 + g)
        earnings.append(e)
    # Self-check: Year 6 must equal Year 5 * (1 + g). If this fails, stop.
    assert abs(earnings[5] - earnings[4] * (1 + g)) < 0.01, "Year 6 break!"
    assert abs(earnings[9] - earnings[8] * (1 + g)) < 0.01, "Year 10 break!"
    pvs = [earnings[i] / (1 + r) ** (i + 1) for i in range(10)]
    sum_pv = sum(pvs)
    terminal = earnings[9] * (1 + g_term) / (r - g_term)
    pv_terminal = terminal / (1 + r) ** 10
    ev = sum_pv + pv_terminal
    equity = ev + INPUTS["auto_net_cash_m"]
    ps = equity / INPUTS["shares_m"]
    return {
        "earnings": earnings, "pvs": pvs, "sum_pv": sum_pv,
        "terminal": terminal, "pv_terminal": pv_terminal,
        "ev": ev, "equity": equity, "ps": ps,
    }


def main():
    inp = INPUTS
    r = inp["discount_rate"]
    print("=" * 70)
    print("Step 0: Computation Table — Toyota Motor (7203), LOCKED TEMPLATE v2")
    print("=" * 70)
    print()
    print("INPUTS (from verified data pack only):")
    for k in ["current_price", "shares_m", "auto_net_cash_m",
              "oe_fy2024_m", "oe_fy2025_m", "oe_fy2026_m", "dcf_base_m",
              "growth_10yr", "terminal_growth", "discount_rate",
              "oe_multiple_low", "oe_multiple_high",
              "graham_earnings_m", "graham_multiple_low",
              "graham_multiple_high", "discount_low", "discount_high"]:
        print(f"  {k}: {inp[k]}")
    print()
    print("  NOTE: oe_fy2024_m is an ESTIMATE (OCF ~4,210,000 minus PP&E")
    print("  capex ~2,260,000 in line with FY2025). Cite as estimate.")
    print("  NOTE: BV/share 3,370.89 corrects data pack 3,062.82 (avg shares).")
    print("  NOTE: consolidated net debt 30,636,538M is DISPLAY ONLY,")
    print("  never used in valuation (FS debt backed by receivables).")
    print()

    # --- Owner earnings 3-yr average ---
    oe_3yr = (inp["oe_fy2024_m"] + inp["oe_fy2025_m"] + inp["oe_fy2026_m"]) / 3
    print(f"Owner earnings 3-yr avg (PP&E FCF): JPY {oe_3yr:,.1f}M")
    print()

    # --- DCF base + sensitivity (same earnings path, different discount) ---
    scenarios = {}
    for label, rr in [("WACC -1% (4.5%)", r - 0.01),
                      ("WACC base (5.5%)", r),
                      ("WACC +1% (6.5%)", r + 0.01)]:
        d = dcf(inp["dcf_base_m"], inp["growth_10yr"],
                inp["terminal_growth"], rr)
        scenarios[label] = d
        print(f"--- DCF {label} ---")
        print("Year | Earnings (JPY M) | Disc Factor | PV (JPY M)")
        for i in range(10):
            df = 1 / (1 + rr) ** (i + 1)
            print(f"  {i+1:2d} | {d['earnings'][i]:14,.1f} | {df:.6f} | {d['pvs'][i]:12,.1f}")
        print(f"  Sum PV 10yr: {d['sum_pv']:,.1f}")
        print(f"  Terminal Value: {d['terminal']:,.1f}")
        print(f"  PV Terminal: {d['pv_terminal']:,.1f}")
        print(f"  Terminal % of EV: {d['pv_terminal'] / d['ev'] * 100:.1f}%")
        print(f"  EV: {d['ev']:,.1f}")
        print(f"  + Auto Net Cash: {inp['auto_net_cash_m']:,.1f}")
        print(f"  Equity: {d['equity']:,.1f}")
        print(f"  Per-share: JPY {d['ps']:,.2f}")
        print()

    dcf_base_ps = scenarios["WACC base (5.5%)"]["ps"]
    dcf_low_ps = scenarios["WACC +1% (6.5%)"]["ps"]
    dcf_high_ps = scenarios["WACC -1% (4.5%)"]["ps"]

    # --- Method 1: Owner-earnings multiple (Equity = OE x multiple + auto net cash) ---
    oe_low_eq = oe_3yr * inp["oe_multiple_low"] + inp["auto_net_cash_m"]
    oe_high_eq = oe_3yr * inp["oe_multiple_high"] + inp["auto_net_cash_m"]
    oe_low_ps = oe_low_eq / inp["shares_m"]
    oe_high_ps = oe_high_eq / inp["shares_m"]
    print(f"Method 1 OE multiple {inp['oe_multiple_low']}-{inp['oe_multiple_high']}x "
          f"on 3-yr avg OE JPY {oe_3yr:,.0f}M + auto net cash "
          f"JPY {inp['auto_net_cash_m']:,.0f}M:")
    print(f"  Equity: JPY {oe_low_eq:,.1f}M - {oe_high_eq:,.1f}M")
    print(f"  Per-share: JPY {oe_low_ps:,.2f} - {oe_high_ps:,.2f}")

    # --- Method 3: Graham / P/E on 5-yr avg net income (Equity directly) ---
    gr_low_eq = inp["graham_earnings_m"] * inp["graham_multiple_low"]
    gr_high_eq = inp["graham_earnings_m"] * inp["graham_multiple_high"]
    gr_low_ps = gr_low_eq / inp["shares_m"]
    gr_high_ps = gr_high_eq / inp["shares_m"]
    print(f"Method 3 Graham P/E {inp['graham_multiple_low']}-{inp['graham_multiple_high']}x "
          f"on 5-yr avg net JPY {inp['graham_earnings_m']:,.0f}M (Equity directly):")
    print(f"  Equity: JPY {gr_low_eq:,.1f}M - {gr_high_eq:,.1f}M")
    print(f"  Per-share: JPY {gr_low_ps:,.2f} - {gr_high_ps:,.2f}")
    print()

    # --- Reconciliation (LOCKED): envelope of the TWO RELIABLE methods only.
    # DCF is EXCLUDED from the envelope: even its LOW (6.5% WACC) exceeds
    # the Graham HIGH, and terminal value is ~66% of EV at 5.5% WACC, so
    # the DCF range carries no information for the buy decision. It is
    # reported as a rate-sensitive ceiling. This follows Rule 37:
    # disagreement >2x -> use the overlapping/conservative range.
    iv_low = min(oe_low_ps, gr_low_ps)
    iv_high = max(oe_high_ps, gr_high_ps)
    iv_mid = (iv_low + iv_high) / 2
    print("Reconciliation (locked: envelope of OE multiple + Graham ONLY;")
    print("  DCF excluded as non-overlapping outlier, see below):")
    print(f"  Method lows: OE {oe_low_ps:,.2f}, Graham {gr_low_ps:,.2f} "
          f"-> IV Low = JPY {iv_low:,.2f}")
    print(f"  Method highs: OE {oe_high_ps:,.2f}, Graham {gr_high_ps:,.2f} "
          f"-> IV High = JPY {iv_high:,.2f}")
    print(f"  IV Midpoint = JPY {iv_mid:,.2f}")
    print(f"  DCF (excluded): base JPY {dcf_base_ps:,.2f}, "
          f"sensitivity JPY {dcf_low_ps:,.2f} - {dcf_high_ps:,.2f}")
    print(f"  DCF low (6.5%) / Graham high = {dcf_low_ps / gr_high_ps:.2f}x "
          f"(DCF low is above Graham high -> no overlap)")
    print(f"  Full spread incl. DCF: JPY {iv_low:,.2f} - {dcf_high_ps:,.2f} "
          f"= {dcf_high_ps / iv_low:.2f}x (>2x -> Rule 37 triggered)")
    print()

    # --- Buy range (LOCKED) ---
    buy_low = iv_mid * (1 - inp["discount_high"])
    buy_high = iv_mid * (1 - inp["discount_low"])
    print(f"Buy range (locked: low=mid*(1-{inp['discount_high']:.0%}), "
          f"high=mid*(1-{inp['discount_low']:.0%})): "
          f"JPY {buy_low:,.2f} - {buy_high:,.2f}")
    print()

    # --- Current price positioning ---
    mktcap = inp["current_price"] * inp["shares_m"]
    print("Current price positioning:")
    print(f"  Market cap: JPY {mktcap:,.1f}M")
    print(f"  Price vs IV midpoint: "
          f"{(inp['current_price'] - iv_mid) / iv_mid * 100:+.1f}%")
    print(f"  Price vs IV low: "
          f"{(inp['current_price'] - iv_low) / iv_low * 100:+.1f}%")
    print(f"  Price vs IV high: "
          f"{(inp['current_price'] - iv_high) / iv_high * 100:+.1f}%")
    print(f"  Price vs buy low: "
          f"{(inp['current_price'] - buy_low) / buy_low * 100:+.1f}%")
    print(f"  Price vs DCF base: "
          f"{(inp['current_price'] - dcf_base_ps) / dcf_base_ps * 100:+.1f}%")
    print()

    # --- Narrative ratios (LOCKED formulas, from data pack only) ---
    print("Narrative ratios (locked formulas):")
    print(f"  Dividend yield: {inp['dividend_per_share'] / inp['current_price'] * 100:.2f}%")
    print(f"  Payout ratio FY2026: "
          f"{inp['dividend_total_fy2026_m'] / inp['net_income_fy2026_m'] * 100:.1f}%")
    print(f"  P/E FY2026 (EPS {inp['eps_fy2026']}): "
          f"{inp['current_price'] / inp['eps_fy2026']:.2f}x")
    print(f"  P/E 3-yr avg EPS: "
          f"{inp['current_price'] / (inp['avg_net_3yr_m'] / inp['shares_m']):.2f}x")
    print(f"  P/B (BV/share {inp['bv_per_share']}): "
          f"{inp['current_price'] / inp['bv_per_share']:.2f}x")
    print(f"  FCF yield (3-yr avg OE / mktcap): "
          f"{oe_3yr / mktcap * 100:.2f}%")
    print(f"  OCF / Net Income FY2026: "
          f"{inp['ocf_fy2026_m'] / inp['net_income_fy2026_m'] * 100:.1f}%")
    print(f"  OCF / Net Income FY2025: "
          f"{inp['ocf_fy2025_m'] / inp['net_income_fy2025_m'] * 100:.1f}%")
    print(f"  OCF / Net Income FY2024: "
          f"{inp['ocf_fy2024_m'] / inp['net_income_fy2024_m'] * 100:.1f}%")
    print(f"  Owner earnings / Net Income FY2026 (PP&E FCF): "
          f"{inp['oe_fy2026_m'] / inp['net_income_fy2026_m'] * 100:.1f}%")
    print()
    print("=" * 70)
    print("Valuation Summary Table (SINGLE SOURCE OF TRUTH — copy verbatim):")
    print(f"  IV Low: JPY {iv_low:,.2f}")
    print(f"  IV High: JPY {iv_high:,.2f}")
    print(f"  IV Midpoint: JPY {iv_mid:,.2f}")
    print(f"  Buy Low: JPY {buy_low:,.2f}")
    print(f"  Buy High: JPY {buy_high:,.2f}")
    print(f"  Discount tier: {inp['discount_low']:.0%}-{inp['discount_high']:.0%} "
          f"(midpoint 50%-60%)")
    print(f"  Auto Net Cash: JPY {inp['auto_net_cash_m']:,.0f}M (approx, company)")
    print(f"  Shares: {inp['shares_m']:.5f}M")
    print(f"  Discount rate: {r:.1%}")
    print(f"  Growth: 10yr {inp['growth_10yr']:.1%}, "
          f"terminal {inp['terminal_growth']:.1%}")
    print(f"  DCF base per-share: JPY {dcf_base_ps:,.2f} (CEILING, excluded)")
    print(f"  DCF sensitivity: JPY {dcf_low_ps:,.2f} - {dcf_high_ps:,.2f}")
    print("=" * 70)
    print("CHECKS PASSED: Year 6 = Year 5 x (1+g); Year 10 chain intact;")
    print("  reconciliation = envelope of OE + Graham; DCF excluded as outlier;")
    print("  buy range from midpoint; BV/share uses current shares.")
    print("=" * 70)


if __name__ == "__main__":
    main()
