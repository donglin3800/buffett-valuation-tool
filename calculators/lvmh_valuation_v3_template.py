#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LVMH (MC) Valuation Calculator - LOCKED TEMPLATE v3
Buffett skill, Patch 14 workflow, fixed-template rerun.

RULES FOR THE MODEL (FCC):
- Do NOT edit any formula below the INPUTS section. Only the INPUTS values
  may come from the verified data pack. If an input is not in the data pack,
  leave it as N/A and do NOT invent it.
- Run this script with: python lvmh_valuation_v3_template.py
- Paste the FULL printed output verbatim as "Step 0: Computation Table"
  BEFORE the report. Every number in the report must be copied
  character-for-character from that output. Any report number differing
  from this output by >0.5% is a FAIL.
- Report structure (original skill template, NOT the v2 structure):
  Conclusion (first) -> 8-Question Quick Filter -> Circle of Competence
  -> Key Assumptions -> Business Quality -> Financial Snapshot
  -> Valuation -> Sell Criteria -> Key Risks -> Monitoring Indicators
  -> Overall Assessment -> Verification Checklist (LAST section).
  Conclusion, Q8, Overall must copy numbers verbatim from the
  Valuation Summary Table printed by this script.
"""

import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

# ============================================================
# INPUTS — ONLY section the model may fill, from the verified
# data pack ONLY. Every value below is from the LVMH data pack
# delivered 2026-12-03. Do not change values. Do not add inputs.
# ============================================================
INPUTS = {
    # Price / shares (2026-12-03 close, Euronext Paris MC)
    "current_price": 398.80,          # EUR per share
    "shares_m": 493.10,               # million, current outstanding
    # Net debt: Total Debt (incl. lease liabilities) - Cash & ST investments
    # Total debt 36,730 - cash 13,500 = 23,230. LVMH "net financial debt"
    # 6,857 EXCLUDES leases and must NOT be used here.
    "net_debt_m": 23230.0,            # EUR million
    # Owner earnings base: FY2025 Operating FCF (LVMH definition), EUR million.
    # Reason (locked): it already deducts lease payments, so using OCF - CapEx
    # (15,040) would double-count leases. Single-year figure because FY2023
    # Operating FCF was not provided; do NOT invent a 3-yr average for it.
    "oe_base_m": 11333.0,             # EUR million, FY2025 Operating FCF
    # Growth (locked, reason: H1 2026 organic +2%, 9M 2026 organic +2%,
    # historical 5-yr revenue CAGR ~4.5% but last 2 years negative, so
    # 2.5% Y1-5 / 2.0% Y6-10 is conservative; terminal 1.5% is below
    # long-term nominal growth).
    "growth_y1_5": 0.025,
    "growth_y6_10": 0.020,
    "terminal_growth": 0.015,
    # Discount rate (locked): 3% risk-free + 5.5% equity risk premium.
    "discount_rate": 0.085,
    # Multiples (locked, reason: wide moat BUT declining revenue 2 yrs,
    # declining profit 3 yrs, extreme F&L concentration 74% -> use
    # "Average moat + low growth" 12-15x from the skill table, NOT 16-25x).
    "oe_multiple_low": 12,
    "oe_multiple_high": 15,
    "graham_earnings_m": 12944.0,     # 5-yr avg Group net income, EUR million
    "graham_multiple_low": 12,
    "graham_multiple_high": 15,
    # Margin of safety tier (locked, reason: "Generally excellent business
    # with uncertain factors (declining trends, concentration)" -> 30-40%
    # per the skill table. NOT 10-20%.)
    "discount_low": 0.30,             # buy high = midpoint * (1 - 0.30)
    "discount_high": 0.40,            # buy low  = midpoint * (1 - 0.40)
    # Narrative ratios (all from the data pack, for Section 5.5)
    "dividend_per_share": 13.00,      # EUR, FY2025 total
    "group_net_fy2025_m": 10878.0,    # EUR million
    "fcf_fy2025_m": 15040.0,          # EUR million, OCF - CapEx
    "eps_diluted_fy2025": 21.85,      # EUR
    "ebit_fy2025_m": 17755.0,         # EUR million, recurring operating profit
    "bv_per_share": 136.83,           # EUR, Group equity / current shares
    "avg_net_3yr_m": 12867.0,         # EUR million, FY2023-25 avg Group net
}

# ============================================================
# LOCKED CALCULATIONS — DO NOT EDIT BELOW THIS LINE.
# ============================================================

def dcf(oe_base, g1, g2, g_term, r):
    """Return dict with year-by-year earnings, PVs, terminal, EV, equity, ps."""
    earnings = []
    e = oe_base
    for i in range(10):
        g = g1 if i < 5 else g2
        e = e * (1 + g)
        earnings.append(e)
    # Self-check: Year 6 must equal Year 5 * (1 + g2). If this fails, stop.
    assert abs(earnings[5] - earnings[4] * (1 + g2)) < 0.01, "Year 6 break!"
    assert abs(earnings[9] - earnings[8] * (1 + g2)) < 0.01, "Year 10 break!"
    pvs = [earnings[i] / (1 + r) ** (i + 1) for i in range(10)]
    sum_pv = sum(pvs)
    terminal = earnings[9] * (1 + g_term) / (r - g_term)
    pv_terminal = terminal / (1 + r) ** 10
    ev = sum_pv + pv_terminal
    equity = ev - INPUTS["net_debt_m"]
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
    print("Step 0: Computation Table — LVMH (MC), LOCKED TEMPLATE v3")
    print("=" * 70)
    print()
    print("INPUTS (from verified data pack only):")
    for k in ["current_price", "shares_m", "net_debt_m", "oe_base_m",
              "growth_y1_5", "growth_y6_10", "terminal_growth",
              "discount_rate", "oe_multiple_low", "oe_multiple_high",
              "graham_earnings_m", "graham_multiple_low",
              "graham_multiple_high", "discount_low", "discount_high"]:
        print(f"  {k}: {inp[k]}")
    print()

    # --- DCF base + sensitivity (same earnings path, different discount) ---
    scenarios = {}
    for label, rr in [("WACC -1% (7.5%)", r - 0.01),
                      ("WACC base (8.5%)", r),
                      ("WACC +1% (9.5%)", r + 0.01)]:
        d = dcf(inp["oe_base_m"], inp["growth_y1_5"], inp["growth_y6_10"],
                inp["terminal_growth"], rr)
        scenarios[label] = d
        print(f"--- DCF {label} ---")
        print("Year | Earnings (EUR M) | Disc Factor | PV (EUR M)")
        for i in range(10):
            df = 1 / (1 + rr) ** (i + 1)
            print(f"  {i+1:2d} | {d['earnings'][i]:12.1f} | {df:.6f} | {d['pvs'][i]:10.1f}")
        print(f"  Sum PV 10yr: {d['sum_pv']:.1f}")
        print(f"  Terminal Value: {d['terminal']:.1f}")
        print(f"  PV Terminal: {d['pv_terminal']:.1f}")
        print(f"  EV: {d['ev']:.1f}")
        print(f"  Net Debt: {inp['net_debt_m']:.1f}")
        print(f"  Equity: {d['equity']:.1f}")
        print(f"  Per-share: EUR {d['ps']:.2f}")
        print()

    dcf_base_ps = scenarios["WACC base (8.5%)"]["ps"]
    dcf_low_ps = scenarios["WACC +1% (9.5%)"]["ps"]
    dcf_high_ps = scenarios["WACC -1% (7.5%)"]["ps"]

    # --- Method 1: Owner-earnings multiple (Equity directly, NO net-debt deduction) ---
    oe_low_eq = inp["oe_base_m"] * inp["oe_multiple_low"]
    oe_high_eq = inp["oe_base_m"] * inp["oe_multiple_high"]
    oe_low_ps = oe_low_eq / inp["shares_m"]
    oe_high_ps = oe_high_eq / inp["shares_m"]
    print(f"Method 1 OE multiple {inp['oe_multiple_low']}-{inp['oe_multiple_high']}x "
          f"(Equity, no net-debt deduction): "
          f"EUR {oe_low_ps:.2f} - {oe_high_ps:.2f} per share")
    print(f"  Equity: {oe_low_eq:.1f} - {oe_high_eq:.1f} EUR M")

    # --- Method 3: Graham / P/E on 5-yr avg net income (Equity directly) ---
    gr_low_eq = inp["graham_earnings_m"] * inp["graham_multiple_low"]
    gr_high_eq = inp["graham_earnings_m"] * inp["graham_multiple_high"]
    gr_low_ps = gr_low_eq / inp["shares_m"]
    gr_high_ps = gr_high_eq / inp["shares_m"]
    print(f"Method 3 Graham P/E {inp['graham_multiple_low']}-{inp['graham_multiple_high']}x "
          f"on 5-yr avg net EUR {inp['graham_earnings_m']:.0f}M "
          f"(Equity, no net-debt deduction): "
          f"EUR {gr_low_ps:.2f} - {gr_high_ps:.2f} per share")
    print(f"  Equity: {gr_low_eq:.1f} - {gr_high_eq:.1f} EUR M")
    print()

    # --- Reconciliation (LOCKED): low = min of ALL method lows INCLUDING DCF ---
    all_lows = [oe_low_ps, gr_low_ps, dcf_low_ps]
    all_highs = [oe_high_ps, gr_high_ps, dcf_high_ps]
    iv_low = min(all_lows)
    iv_high = max(all_highs)
    iv_mid = (iv_low + iv_high) / 2
    print("Reconciliation (locked: low=min of ALL lows incl. DCF, "
          "high=max of ALL highs incl. DCF, mid=(low+high)/2):")
    print(f"  Method lows: OE {oe_low_ps:.2f}, Graham {gr_low_ps:.2f}, "
          f"DCF {dcf_low_ps:.2f} -> IV Low = EUR {iv_low:.2f}")
    print(f"  Method highs: OE {oe_high_ps:.2f}, Graham {gr_high_ps:.2f}, "
          f"DCF {dcf_high_ps:.2f} -> IV High = EUR {iv_high:.2f}")
    print(f"  IV Midpoint = EUR {iv_mid:.2f}")
    print()

    # --- Buy range (LOCKED) ---
    buy_low = iv_mid * (1 - inp["discount_high"])
    buy_high = iv_mid * (1 - inp["discount_low"])
    print(f"Buy range (locked: low=mid*(1-{inp['discount_high']:.0%}), "
          f"high=mid*(1-{inp['discount_low']:.0%})): "
          f"EUR {buy_low:.2f} - {buy_high:.2f}")
    print()

    # --- Current price positioning ---
    mktcap = inp["current_price"] * inp["shares_m"]
    print("Current price positioning:")
    print(f"  Market cap: EUR {mktcap:.1f}M")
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
    print(f"  Earnings yield (Group net / mktcap): "
          f"{inp['group_net_fy2025_m'] / mktcap * 100:.2f}%")
    print(f"  FCF yield (FCF / mktcap): "
          f"{inp['fcf_fy2025_m'] / mktcap * 100:.2f}%")
    print(f"  Operating FCF yield (OpFCF / mktcap): "
          f"{inp['oe_base_m'] / mktcap * 100:.2f}%")
    print(f"  P/E FY2025 (diluted EPS): "
          f"{inp['current_price'] / inp['eps_diluted_fy2025']:.2f}x")
    print(f"  P/E 3-yr avg EPS: "
          f"{inp['current_price'] / (inp['avg_net_3yr_m'] / inp['shares_m']):.2f}x")
    ev_now = mktcap + inp["net_debt_m"]
    print(f"  EV now: EUR {ev_now:.1f}M")
    print(f"  EV/EBIT now: {ev_now / inp['ebit_fy2025_m']:.2f}x")
    print(f"  EV/FCF now: {ev_now / inp['fcf_fy2025_m']:.2f}x")
    print(f"  Payback years (mktcap / Operating FCF): "
          f"{mktcap / inp['oe_base_m']:.2f} years")
    print(f"  BV/share: EUR {inp['bv_per_share']:.2f}")
    print(f"  P/B: {inp['current_price'] / inp['bv_per_share']:.2f}x")
    print(f"  Net debt / Operating FCF: "
          f"{inp['net_debt_m'] / inp['oe_base_m']:.2f}x")
    print()
    print("=" * 70)
    print("Valuation Summary Table (SINGLE SOURCE OF TRUTH — copy verbatim):")
    print(f"  IV Low: EUR {iv_low:.2f}")
    print(f"  IV High: EUR {iv_high:.2f}")
    print(f"  IV Midpoint: EUR {iv_mid:.2f}")
    print(f"  Buy Low: EUR {buy_low:.2f}")
    print(f"  Buy High: EUR {buy_high:.2f}")
    print(f"  Discount tier: {inp['discount_low']:.0%}-{inp['discount_high']:.0%} "
          f"(midpoint 60%-70%)")
    print(f"  Net Debt: EUR {inp['net_debt_m']:.0f}M")
    print(f"  Shares: {inp['shares_m']:.2f}M")
    print(f"  Discount rate: {r:.1%}")
    print(f"  Growth: Y1-5 {inp['growth_y1_5']:.1%}, Y6-10 {inp['growth_y6_10']:.1%}, "
          f"terminal {inp['terminal_growth']:.1%}")
    print(f"  DCF base per-share: EUR {dcf_base_ps:.2f}")
    print(f"  DCF sensitivity: EUR {dcf_low_ps:.2f} - {dcf_high_ps:.2f}")
    print("=" * 70)
    print("CHECKS PASSED: Year 6 = Year 5 x (1+g2); Year 10 chain intact; "
          "reconciliation includes DCF; buy range from midpoint.")
    print("=" * 70)


if __name__ == "__main__":
    main()
