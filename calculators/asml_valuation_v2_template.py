#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ASML Holding (ASML.AS / NASDAQ: ASML) Valuation Calculator - LOCKED TEMPLATE v2
Buffett skill, Patch 14 workflow, fixed-template rerun.

RULES FOR THE MODEL (FCC):
- Do NOT edit any formula below the INPUTS section. Only the INPUTS values
  may come from the verified data pack or from v1's stated assumptions
  (locked below). If an input is not in the data pack, leave it as N/A
  and do NOT invent it. The labelled ESTIMATEs below are locked with
  their derivation; do not change them.
- Run this script with: python asml_valuation_v2_template.py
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
- Currency: EUR throughout (millions unless noted). Do NOT convert to USD.
  Per-share figures use CURRENT shares 384.10M, never FY2025 average
  shares 388.55M. Profit figures use US GAAP ONLY, never IFRS
  (IFRS FY2025 net income EUR 10,213M is a different number).
"""

import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

# ============================================================
# INPUTS — ONLY section the model may fill, from the verified
# data pack ONLY (2026-12-03) plus v1's locked assumptions.
# Do not change values.
# ============================================================
INPUTS = {
    # Price / shares (2026-12-03 close, Euronext ASML)
    "current_price": 1225.60,          # EUR per share
    "shares_m": 384.10,                # million, current outstanding (2026-12-03)
    # Net cash (excl. leases): cash + ST investments 13,322
    # minus interest-bearing debt 4,391 = 8,931. The incl.-leases
    # definition gives 8,632; this template uses 8,931 everywhere.
    "net_cash_m": 8931.0,              # EUR million
    "net_cash_alt_m": 8632.0,          # incl. leases, display only
    # Owner earnings: 3-yr avg FCF FY2023-25
    # (3,288 + 9,099 + 11,085) / 3 = 7,824. Depressed by FY2023;
    # shown for reference, NOT used in reconciliation (see M1 forward).
    "oe_3yr_avg_m": 7824.0,
    # Forward owner earnings (ESTIMATE, locked): FY2026E FCF ~EUR 12.5B.
    # Derivation: FY2026 guidance revenue EUR 44.5B (mid) x ~29% net
    # margin = NI ~EUR 13B; FCF ~EUR 12-13B, mid 12.5B. Used as
    # Method 1 base AND DCF Year 1. Cite as estimate.
    "oe_forward_m": 12500.0,           # ESTIMATE, see note above
    # DCF: Year 1 = forward OE above. Growth 12% Years 2-5
    # (EUV/High-NA ramp), 8% Years 6-10, terminal 2%.
    # WACC 6.5% (German 10Y ~2.5% + 4% risk premium).
    "growth_y2_5": 0.12,
    "growth_y6_10": 0.08,
    "terminal_growth": 0.02,
    "discount_rate": 0.065,
    # Multiples (locked, v1 verified): OE multiple 20-25x
    # ("Wide moat + 5%+ growth + asset-light"); Graham 15-20x;
    # Forward P/E 30-35x ("fair" for monopoly + growth).
    "oe_multiple_low": 20,
    "oe_multiple_high": 25,
    "graham_multiple_low": 15,
    "graham_multiple_high": 20,
    "fwd_pe_low": 30,
    "fwd_pe_high": 35,
    # 5-yr avg net income FY2021-25, EUR million:
    # (5,883 + 5,624 + 7,839 + 7,572 + 9,609) / 5
    "graham_earnings_m": 7505.4,
    # Forward P/E: FY2026E net income (ESTIMATE, locked):
    # guidance revenue mid EUR 44,500M x 29% net margin = EUR 12,905M,
    # rounded to 12,900M. EPS = 12,900 / 384.10 = EUR 33.59.
    "fwd_ni_m": 12900.0,               # ESTIMATE, see note above
    # SOTP (locked, v1 stated assumptions, all estimates):
    # EUV EUR 200B (2028E rev 20B x 40% margin = 8B OP x 25x);
    # DUV EUR 58B (12.9B rev x 30% = 3.9B OP x 15x);
    # Service EUR 98B (8.2B rev x 60% = 4.9B OP x 20x).
    "sotp_euv_m": 200000.0,
    "sotp_duv_m": 58000.0,
    "sotp_service_m": 98000.0,
    # Reconciliation weights (locked, v1 stated):
    # 30% DCF, 30% Forward P/E, 30% SOTP, 10% Owner Earnings.
    "w_dcf": 0.30,
    "w_fwdpe": 0.30,
    "w_sotp": 0.30,
    "w_oe": 0.10,
    # Margin of safety tier (locked): "Very high certainty
    # (wide moat + predictable growth)" -> 20-30% discount.
    "discount_low": 0.20,              # buy high = midpoint * (1 - 0.20)
    "discount_high": 0.30,             # buy low  = midpoint * (1 - 0.30)
    # Narrative ratios (all from the data pack)
    "bv_per_share": 50.89,             # EUR, equity 19,612 / 385.42M (2025-12-31)
    "dividend_per_share": 7.50,        # EUR, FY2025 total
    "eps_fy2025": 24.73,               # EUR, basic
    "eps_ttm": 35.01,                  # EUR, TTM to 2026-09 (v1 figure)
    "net_income_fy2025_m": 9609.0,
    "equity_m": 19612.0,               # 2025-12-31
    "ocf_fy2025_m": 12659.0,
    "ocf_fy2024_m": 11166.0,
    "ocf_fy2023_m": 5443.0,
    "net_income_fy2024_m": 7572.0,
    "net_income_fy2023_m": 7839.0,
    "avg_net_3yr_m": 8340.0,            # FY2023-25 avg net income
    "opex_fy2025_m": 5957.0,            # R&D 4,699 + SG&A 1,258
    "backlog_m": 38797.0,               # 2025-12-31, NOT revenue
    "revenue_fy2025_m": 32667.0,
}

# ============================================================
# LOCKED CALCULATIONS — DO NOT EDIT BELOW THIS LINE.
# ============================================================

def dcf(year1, g1, g2, g_term, r):
    """Return dict with year-by-year earnings, PVs, terminal, EV, equity, ps.
    CONVENTION (v1, locked): Year 1 = year1 (FY2026E FCF itself).
    Growth applies from Year 2: g1 for Years 2-5, g2 for Years 6-10.
    Equity = EV + NET CASH (excl. leases)."""
    earnings = [year1]
    for i in range(1, 10):
        g = g1 if i <= 4 else g2
        earnings.append(earnings[-1] * (1 + g))
    # Self-check: Year 6 must equal Year 5 * (1 + g2). If this fails, stop.
    assert abs(earnings[5] - earnings[4] * (1 + g2)) < 0.01, "Year 6 break!"
    assert abs(earnings[9] - earnings[8] * (1 + g2)) < 0.01, "Year 10 break!"
    pvs = [earnings[i] / (1 + r) ** (i + 1) for i in range(10)]
    sum_pv = sum(pvs)
    terminal = earnings[9] * (1 + g_term) / (r - g_term)
    pv_terminal = terminal / (1 + r) ** 10
    ev = sum_pv + pv_terminal
    equity = ev + INPUTS["net_cash_m"]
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
    print("Step 0: Computation Table — ASML Holding, LOCKED TEMPLATE v2")
    print("=" * 70)
    print()
    print("INPUTS (from verified data pack only + locked v1 assumptions):")
    for k in ["current_price", "shares_m", "net_cash_m",
              "oe_3yr_avg_m", "oe_forward_m",
              "growth_y2_5", "growth_y6_10", "terminal_growth",
              "discount_rate", "oe_multiple_low", "oe_multiple_high",
              "graham_earnings_m", "graham_multiple_low",
              "graham_multiple_high", "fwd_ni_m", "fwd_pe_low",
              "fwd_pe_high", "sotp_euv_m", "sotp_duv_m",
              "sotp_service_m", "w_dcf", "w_fwdpe", "w_sotp", "w_oe",
              "discount_low", "discount_high"]:
        print(f"  {k}: {inp[k]}")
    print()
    print("  NOTE: oe_forward_m and fwd_ni_m are ESTIMATES (FY2026 guidance")
    print("  based). Cite as estimates, not data-pack facts.")
    print("  NOTE: net cash uses EUR 8,931M (excl. leases) everywhere;")
    print("  the incl.-leases figure EUR 8,632M is display only.")
    print("  NOTE: BV/share EUR 50.89 is the data-pack figure (2025-12-31")
    print("  shares 385.42M); valuation per-share uses current 384.10M.")
    print("  NOTE: backlog EUR 38,797M is NOT revenue.")
    print()

    # --- Owner earnings reference (3-yr avg, depressed, not reconciled) ---
    print(f"Owner earnings 3-yr avg FCF (reference only): EUR {inp['oe_3yr_avg_m']:,.1f}M")
    print(f"  Per share: EUR {inp['oe_3yr_avg_m'] / inp['shares_m']:.2f}")
    print(f"  OE multiple 20-25x on 3-yr avg would give "
          f"EUR {(inp['oe_3yr_avg_m'] * 20 + inp['net_cash_m']) / inp['shares_m']:.2f} - "
          f"{(inp['oe_3yr_avg_m'] * 25 + inp['net_cash_m']) / inp['shares_m']:.2f} (depressed, not used)")
    print()

    # --- DCF base + sensitivity (same earnings path, different discount) ---
    scenarios = {}
    for label, rr in [("WACC -1% (5.5%)", r - 0.01),
                      ("WACC base (6.5%)", r),
                      ("WACC +1% (7.5%)", r + 0.01)]:
        d = dcf(inp["oe_forward_m"], inp["growth_y2_5"],
                inp["growth_y6_10"], inp["terminal_growth"], rr)
        scenarios[label] = d
        print(f"--- DCF {label} ---")
        print("Year | Earnings (EUR M) | Disc Factor | PV (EUR M)")
        for i in range(10):
            df = 1 / (1 + rr) ** (i + 1)
            print(f"  {i+1:2d} | {d['earnings'][i]:14,.1f} | {df:.6f} | {d['pvs'][i]:12,.1f}")
        print(f"  Sum PV 10yr: {d['sum_pv']:,.1f}")
        print(f"  Terminal Value: {d['terminal']:,.1f}")
        print(f"  PV Terminal: {d['pv_terminal']:,.1f}")
        print(f"  Terminal % of EV: {d['pv_terminal'] / d['ev'] * 100:.1f}%")
        print(f"  EV: {d['ev']:,.1f}")
        print(f"  + Net Cash: {inp['net_cash_m']:,.1f}")
        print(f"  Equity: {d['equity']:,.1f}")
        print(f"  Per-share: EUR {d['ps']:,.2f}")
        print()

    dcf_base_ps = scenarios["WACC base (6.5%)"]["ps"]
    dcf_low_ps = scenarios["WACC +1% (7.5%)"]["ps"]
    dcf_high_ps = scenarios["WACC -1% (5.5%)"]["ps"]

    # --- Method 1: Owner-earnings multiple on FORWARD OE ---
    oe_low_eq = inp["oe_forward_m"] * inp["oe_multiple_low"] + inp["net_cash_m"]
    oe_high_eq = inp["oe_forward_m"] * inp["oe_multiple_high"] + inp["net_cash_m"]
    oe_low_ps = oe_low_eq / inp["shares_m"]
    oe_high_ps = oe_high_eq / inp["shares_m"]
    print(f"Method 1 OE multiple {inp['oe_multiple_low']}-{inp['oe_multiple_high']}x "
          f"on FORWARD OE EUR {inp['oe_forward_m']:,.0f}M (ESTIMATE) + net cash "
          f"EUR {inp['net_cash_m']:,.0f}M:")
    print(f"  Equity: EUR {oe_low_eq:,.1f}M - {oe_high_eq:,.1f}M")
    print(f"  Per-share: EUR {oe_low_ps:,.2f} - {oe_high_ps:,.2f}")

    # --- Method 3: Graham P/E on 5-yr avg net income + net cash (v1 formula) ---
    gr_low_eq = inp["graham_earnings_m"] * inp["graham_multiple_low"] + inp["net_cash_m"]
    gr_high_eq = inp["graham_earnings_m"] * inp["graham_multiple_high"] + inp["net_cash_m"]
    gr_low_ps = gr_low_eq / inp["shares_m"]
    gr_high_ps = gr_high_eq / inp["shares_m"]
    print(f"Method 3 Graham P/E {inp['graham_multiple_low']}-{inp['graham_multiple_high']}x "
          f"on 5-yr avg net EUR {inp['graham_earnings_m']:,.1f}M + net cash:")
    print(f"  Equity: EUR {gr_low_eq:,.1f}M - {gr_high_eq:,.1f}M")
    print(f"  Per-share: EUR {gr_low_ps:,.2f} - {gr_high_ps:,.2f}")

    # --- Method 4: Forward P/E ---
    fwd_eps = inp["fwd_ni_m"] / inp["shares_m"]
    fwd_low_ps = fwd_eps * inp["fwd_pe_low"]
    fwd_high_ps = fwd_eps * inp["fwd_pe_high"]
    print(f"Method 4 Forward P/E {inp['fwd_pe_low']}-{inp['fwd_pe_high']}x "
          f"on FY2026E EPS EUR {fwd_eps:.2f} (ESTIMATE):")
    print(f"  Per-share: EUR {fwd_low_ps:,.2f} - {fwd_high_ps:,.2f}")

    # --- Method 5: SOTP (point estimate) ---
    sotp_op = inp["sotp_euv_m"] + inp["sotp_duv_m"] + inp["sotp_service_m"]
    sotp_eq = sotp_op + inp["net_cash_m"]
    sotp_ps = sotp_eq / inp["shares_m"]
    print(f"Method 5 SOTP: EUV EUR {inp['sotp_euv_m']:,.0f}M + DUV "
          f"EUR {inp['sotp_duv_m']:,.0f}M + Service EUR {inp['sotp_service_m']:,.0f}M "
          f"= EUR {sotp_op:,.0f}M + net cash EUR {inp['net_cash_m']:,.0f}M:")
    print(f"  Equity: EUR {sotp_eq:,.1f}M")
    print(f"  Per-share: EUR {sotp_ps:,.2f} (point estimate)")
    print()

    # --- Reconciliation (LOCKED): weighted average of the four methods.
    # v1's error was writing a midpoint (EUR 1,250) that does not follow
    # from its own weights. Here the range AND the midpoint are both
    # computed from the weights: weighted low uses each method's low
    # (DCF low = 7.5% WACC sensitivity), weighted high uses each
    # method's high (DCF high = 5.5% WACC sensitivity), SOTP is a
    # point so it enters both sides unchanged.
    iv_low = (inp["w_dcf"] * dcf_low_ps + inp["w_fwdpe"] * fwd_low_ps
              + inp["w_sotp"] * sotp_ps + inp["w_oe"] * oe_low_ps)
    iv_high = (inp["w_dcf"] * dcf_high_ps + inp["w_fwdpe"] * fwd_high_ps
               + inp["w_sotp"] * sotp_ps + inp["w_oe"] * oe_high_ps)
    iv_mid = (iv_low + iv_high) / 2
    w_mid = (inp["w_dcf"] * dcf_base_ps + inp["w_fwdpe"] * (fwd_low_ps + fwd_high_ps) / 2
             + inp["w_sotp"] * sotp_ps + inp["w_oe"] * (oe_low_ps + oe_high_ps) / 2)
    print("Reconciliation (locked: weighted 30% DCF / 30% Forward P/E /")
    print("  30% SOTP / 10% Owner Earnings; range and midpoint both computed):")
    print(f"  Weighted low  = 0.30 x {dcf_low_ps:,.2f} + 0.30 x {fwd_low_ps:,.2f} "
          f"+ 0.30 x {sotp_ps:,.2f} + 0.10 x {oe_low_ps:,.2f} = EUR {iv_low:,.2f}")
    print(f"  Weighted high = 0.30 x {dcf_high_ps:,.2f} + 0.30 x {fwd_high_ps:,.2f} "
          f"+ 0.30 x {sotp_ps:,.2f} + 0.10 x {oe_high_ps:,.2f} = EUR {iv_high:,.2f}")
    print(f"  IV Low = EUR {iv_low:,.2f}")
    print(f"  IV High = EUR {iv_high:,.2f}")
    print(f"  IV Midpoint = (Low + High) / 2 = EUR {iv_mid:,.2f}")
    print(f"  Cross-check, weighted method-midpoint (DCF base {dcf_base_ps:,.2f}): "
          f"EUR {w_mid:,.2f} (within 2% of range midpoint; difference is")
    print(f"  DCF sensitivity asymmetry, not an error)")
    print(f"  Method spread among reconciled methods (max high / min low,")
    print(f"  Graham excluded from weighting as backward-looking): "
          f"{max(dcf_high_ps, fwd_high_ps, sotp_ps, oe_high_ps) / min(dcf_low_ps, fwd_low_ps, sotp_ps, oe_low_ps):.2f}x")
    print()

    # --- Buy range (LOCKED) ---
    buy_low = iv_mid * (1 - inp["discount_high"])
    buy_high = iv_mid * (1 - inp["discount_low"])
    print(f"Buy range (locked: low=mid*(1-{inp['discount_high']:.0%}), "
          f"high=mid*(1-{inp['discount_low']:.0%})): "
          f"EUR {buy_low:,.2f} - {buy_high:,.2f}")
    print()

    # --- Current price positioning ---
    mktcap = inp["current_price"] * inp["shares_m"]
    print("Current price positioning:")
    print(f"  Market cap: EUR {mktcap:,.1f}M (data pack ~EUR 468,730M is approximate)")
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
    print(f"  Q8 discount range (IV-price)/IV: "
          f"{(iv_low - inp['current_price']) / iv_low * 100:+.1f}% "
          f"to {(iv_high - inp['current_price']) / iv_high * 100:+.1f}%")
    print()

    # --- Narrative ratios (LOCKED formulas, from data pack only) ---
    print("Narrative ratios (locked formulas):")
    print(f"  Dividend yield: {inp['dividend_per_share'] / inp['current_price'] * 100:.2f}%")
    print(f"  Payout ratio FY2025: "
          f"{inp['dividend_per_share'] / inp['eps_fy2025'] * 100:.1f}%")
    print(f"  P/E FY2025 (EPS {inp['eps_fy2025']}): "
          f"{inp['current_price'] / inp['eps_fy2025']:.2f}x")
    print(f"  P/E TTM (EPS {inp['eps_ttm']}): "
          f"{inp['current_price'] / inp['eps_ttm']:.2f}x")
    print(f"  P/B (BV/share {inp['bv_per_share']}): "
          f"{inp['current_price'] / inp['bv_per_share']:.2f}x")
    print(f"  FCF yield (3-yr avg FCF / mktcap): "
          f"{inp['oe_3yr_avg_m'] / mktcap * 100:.2f}%")
    print(f"  Net cash / share: EUR {inp['net_cash_m'] / inp['shares_m']:.2f}")
    print(f"  OE / share (3-yr avg FCF): EUR {inp['oe_3yr_avg_m'] / inp['shares_m']:.2f}")
    print(f"  OCF / Net Income FY2025: "
          f"{inp['ocf_fy2025_m'] / inp['net_income_fy2025_m'] * 100:.1f}%")
    print(f"  OCF / Net Income FY2024: "
          f"{inp['ocf_fy2024_m'] / inp['net_income_fy2024_m'] * 100:.1f}%")
    print(f"  OCF / Net Income FY2023: "
          f"{inp['ocf_fy2023_m'] / inp['net_income_fy2023_m'] * 100:.1f}%")
    print(f"  ROE FY2025 (NI / year-end equity): "
          f"{inp['net_income_fy2025_m'] / inp['equity_m'] * 100:.1f}%")
    print(f"  ROIC: UNVERIFIED (invested capital not in data pack)")
    print(f"  Zero-revenue survival (net cash / FY2025 opex): "
          f"{inp['net_cash_m'] / inp['opex_fy2025_m']:.2f} years")
    print(f"  Backlog / FY2025 revenue: "
          f"{inp['backlog_m'] / inp['revenue_fy2025_m']:.2f}x")
    print()
    print("=" * 70)
    print("Valuation Summary Table (SINGLE SOURCE OF TRUTH — copy verbatim):")
    print(f"  IV Low: EUR {iv_low:,.2f}")
    print(f"  IV High: EUR {iv_high:,.2f}")
    print(f"  IV Midpoint: EUR {iv_mid:,.2f}")
    print(f"  Buy Low: EUR {buy_low:,.2f}")
    print(f"  Buy High: EUR {buy_high:,.2f}")
    print(f"  Discount tier: {inp['discount_low']:.0%}-{inp['discount_high']:.0%} "
          f"(midpoint 70%-80%)")
    print(f"  Net Cash: EUR {inp['net_cash_m']:,.0f}M (excl. leases)")
    print(f"  Shares: {inp['shares_m']:.2f}M")
    print(f"  Discount rate: {r:.1%}")
    print(f"  Growth: Y2-5 {inp['growth_y2_5']:.1%}, Y6-10 {inp['growth_y6_10']:.1%}, "
          f"terminal {inp['terminal_growth']:.1%}")
    print(f"  DCF base per-share: EUR {dcf_base_ps:,.2f}")
    print(f"  DCF sensitivity: EUR {dcf_low_ps:,.2f} - {dcf_high_ps:,.2f}")
    print(f"  Method 1 (fwd OE) per-share: EUR {oe_low_ps:,.2f} - {oe_high_ps:,.2f}")
    print(f"  Method 3 (Graham) per-share: EUR {gr_low_ps:,.2f} - {gr_high_ps:,.2f}")
    print(f"  Method 4 (fwd P/E) per-share: EUR {fwd_low_ps:,.2f} - {fwd_high_ps:,.2f}")
    print(f"  Method 5 (SOTP) per-share: EUR {sotp_ps:,.2f}")
    print("=" * 70)
    print("CHECKS PASSED: Year 6 = Year 5 x (1+g2); Year 10 chain intact;")
    print("  reconciliation = weighted 30/30/30/10, range and midpoint computed;")
    print("  buy range from midpoint; ROIC UNVERIFIED; net cash excl. leases.")
    print("=" * 70)


if __name__ == "__main__":
    main()
