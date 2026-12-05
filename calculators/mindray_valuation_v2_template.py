#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mindray 迈瑞医疗 (300760.SZ) Valuation Calculator - LOCKED TEMPLATE v2
Buffett skill, Patch 14 workflow, fixed-template rerun.

RULES FOR THE MODEL (FCC):
- Do NOT edit any formula below the INPUTS section. Only the INPUTS values
  may come from the verified data pack or from locked estimates below.
  If an input is not in the data pack, leave it as N/A and do NOT invent it.
  The labelled ESTIMATEs below are locked with their derivation; do not change them.
- Run this script with: python mindray_valuation_v2_template.py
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
- Currency: CNY throughout (millions unless noted). Per-share figures use
  CURRENT shares 1,211.80M. Profit figures use attributable net income
  (归母净利润) ONLY, never total net income (2025 total NI CNY 8,451M
  is a different number).
"""

import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

# ============================================================
# INPUTS — ONLY section the model may fill, from the verified
# data pack ONLY (2026-12-04) plus locked estimates.
# Do not change values.
# ============================================================
INPUTS = {
    # Price / shares (2026-12-04 close)
    "current_price": 184.00,          # CNY per share
    "shares_m": 1211.80,              # million, current outstanding
    # Net cash: cash & equivalents CNY 17,690M (2025-12-31)
    # minus interest-bearing debt CNY 128M = 17,562M.
    # Broad money funds CNY 18,485M is a different definition, display only.
    "net_cash_m": 17562.0,            # CNY million
    "net_cash_alt_m": 18357.0,        # broad money 18,485 - debt 128, display only
    # Owner earnings = OCF - CapEx (broker cash-flow table, CNY M):
    # 2023: OCF 11,062 - CapEx 2,689 = 8,373
    # 2024: OCF 12,432 - CapEx 1,959 = 10,473
    # 2025: OCF 10,145 - CapEx 2,038 = 8,107
    "oe_3yr_avg_m": 8984.0,           # (8,373 + 10,473 + 8,107) / 3 = 8,984.3
    # Forward owner earnings (ESTIMATE, locked):
    # 2026E OCF CNY 11,307M (broker, Nov 2026) - CapEx CNY 2,000M
    # (run-rate, 2023-25 CapEx 2,689 / 1,959 / 2,038) = 9,307M
    "oe_forward_m": 9307.0,
    "growth_y2_5": 0.08,
    "growth_y6_10": 0.05,
    "terminal_growth": 0.02,
    "discount_rate": 0.08,            # WACC 8.0%, template assumption (A-share)
    "oe_multiple_low": 15,
    "oe_multiple_high": 20,
    # Graham: 5-yr avg attributable NI 2021-25:
    # (8,002 + 9,607 + 11,582 + 11,668 + 8,136) / 5 = 9,799.0
    "graham_earnings_m": 9799.0,
    "graham_multiple_low": 15,
    "graham_multiple_high": 20,
    # Forward NI (ESTIMATE, locked): 2026E attributable NI CNY 8,468M
    # (Caixin Securities, Nov 2026, after Q3). Forward EPS = 8,468 / 1,211.80
    "fwd_ni_m": 8468.0,
    "fwd_pe_low": 20,
    "fwd_pe_high": 25,
    # Reconciliation weights: 40% DCF / 40% Forward P/E / 20% Forward OE.
    # Graham is backward-looking, shown for reference only, NOT weighted.
    # No SOTP: no locked segment-value inputs in the data pack.
    "w_dcf": 0.4,
    "w_fwdpe": 0.4,
    "w_oe": 0.2,
    "discount_low": 0.2,
    "discount_high": 0.3,
}

def dcf(price_shares, oe1, g25, g610, gterm, wacc):
    earnings = []
    e = oe1
    earnings.append(e)
    for _ in range(4):
        e = e * (1 + g25)
        earnings.append(e)
    for _ in range(5):
        e = e * (1 + g610)
        earnings.append(e)
    pvs = []
    for i, val in enumerate(earnings, start=1):
        df = 1 / (1 + wacc) ** i
        pvs.append(val * df)
    sum_pv = sum(pvs)
    e10 = earnings[-1]
    tv = e10 * (1 + gterm) / (wacc - gterm)
    pv_tv = tv / (1 + wacc) ** 10
    ev = sum_pv + pv_tv
    return earnings, pvs, sum_pv, tv, pv_tv, ev

def main():
    I = INPUTS
    print("=" * 70)
    print("Step 0: Computation Table — Mindray 迈瑞医疗, LOCKED TEMPLATE v2")
    print("=" * 70)
    print()
    print("INPUTS (from verified data pack only + locked estimates):")
    for k, v in I.items():
        print(f"  {k}: {v}")
    print()
    print("  NOTE: oe_forward_m and fwd_ni_m are ESTIMATES (broker, Nov 2026).")
    print("  Cite as estimates, not data-pack facts.")
    print("  NOTE: net cash uses CNY 17,562M (cash & equivalents 17,690 - debt 128);")
    print("  broad money funds CNY 18,485M is a different definition, display only.")
    print("  NOTE: BV/share CNY 31.44 is the data-pack figure (2025-12-31);")
    print("  valuation per-share uses current 1,211.80M shares.")
    print("  NOTE: NI is attributable net income (归母净利润) only;")
    print("  2025 total net income CNY 8,451M is a different number — never used.")
    print()
    print(f"Owner earnings 3-yr avg FCF (reference only): CNY {I['oe_3yr_avg_m']:.1f}M")
    print(f"  Per share: CNY {I['oe_3yr_avg_m'] / I['shares_m']:.2f}")
    print(f"  OE multiple 15-20x on 3-yr avg would give CNY "
          f"{(I['oe_3yr_avg_m']*15+I['net_cash_m'])/I['shares_m']:.2f} - "
          f"{(I['oe_3yr_avg_m']*20+I['net_cash_m'])/I['shares_m']:.2f} (depressed, not used)")
    print()
    for label, wacc in [("WACC -1% (7.0%)", 0.07), ("WACC base (8.0%)", 0.08), ("WACC +1% (9.0%)", 0.09)]:
        earnings, pvs, sum_pv, tv, pv_tv, ev = dcf(
            I["shares_m"], I["oe_forward_m"], I["growth_y2_5"],
            I["growth_y6_10"], I["terminal_growth"], wacc)
        print(f"--- DCF {label} ---")
        print("Year | Earnings (CNY M) | Disc Factor | PV (CNY M)")
        for i, (val, pv) in enumerate(zip(earnings, pvs), start=1):
            df = 1 / (1 + wacc) ** i
            print(f"  {i:2d} | {val:14,.1f} | {df:.6f} | {pv:12,.1f}")
        print(f"  Sum PV 10yr: {sum_pv:,.1f}")
        print(f"  Terminal Value: {tv:,.1f}")
        print(f"  PV Terminal: {pv_tv:,.1f}")
        print(f"  Terminal % of EV: {pv_tv/ev*100:.1f}%")
        print(f"  EV: {ev:,.1f}")
        print(f"  + Net Cash: {I['net_cash_m']:,.1f}")
        eq = ev + I["net_cash_m"]
        print(f"  Equity: {eq:,.1f}")
        print(f"  Per-share: CNY {eq/I['shares_m']:.2f}")
        print()
    # Method values
    _, _, _, _, _, ev_base = dcf(I["shares_m"], I["oe_forward_m"], I["growth_y2_5"],
                                 I["growth_y6_10"], I["terminal_growth"], I["discount_rate"])
    dcf_base_ps = (ev_base + I["net_cash_m"]) / I["shares_m"]
    _, _, _, _, _, ev_low = dcf(I["shares_m"], I["oe_forward_m"], I["growth_y2_5"],
                                I["growth_y6_10"], I["terminal_growth"], 0.09)
    _, _, _, _, _, ev_high = dcf(I["shares_m"], I["oe_forward_m"], I["growth_y2_5"],
                                 I["growth_y6_10"], I["terminal_growth"], 0.07)
    dcf_low_ps = (ev_low + I["net_cash_m"]) / I["shares_m"]
    dcf_high_ps = (ev_high + I["net_cash_m"]) / I["shares_m"]
    oe_low_ps = (I["oe_forward_m"] * I["oe_multiple_low"] + I["net_cash_m"]) / I["shares_m"]
    oe_high_ps = (I["oe_forward_m"] * I["oe_multiple_high"] + I["net_cash_m"]) / I["shares_m"]
    graham_low_ps = (I["graham_earnings_m"] * I["graham_multiple_low"] + I["net_cash_m"]) / I["shares_m"]
    graham_high_ps = (I["graham_earnings_m"] * I["graham_multiple_high"] + I["net_cash_m"]) / I["shares_m"]
    fwd_eps = I["fwd_ni_m"] / I["shares_m"]
    fwdpe_low_ps = fwd_eps * I["fwd_pe_low"]
    fwdpe_high_ps = fwd_eps * I["fwd_pe_high"]
    print(f"Method 1 OE multiple {I['oe_multiple_low']}-{I['oe_multiple_high']}x on FORWARD OE CNY {I['oe_forward_m']:.0f}M (ESTIMATE) + net cash CNY {I['net_cash_m']:.0f}M:")
    print(f"  Equity: CNY {I['oe_forward_m']*I['oe_multiple_low']+I['net_cash_m']:,.1f}M - {I['oe_forward_m']*I['oe_multiple_high']+I['net_cash_m']:,.1f}M")
    print(f"  Per-share: CNY {oe_low_ps:.2f} - {oe_high_ps:.2f}")
    print(f"Method 3 Graham P/E {I['graham_multiple_low']}-{I['graham_multiple_high']}x on 5-yr avg net CNY {I['graham_earnings_m']:.1f}M + net cash:")
    print(f"  Equity: CNY {I['graham_earnings_m']*I['graham_multiple_low']+I['net_cash_m']:,.1f}M - {I['graham_earnings_m']*I['graham_multiple_high']+I['net_cash_m']:,.1f}M")
    print(f"  Per-share: CNY {graham_low_ps:.2f} - {graham_high_ps:.2f}")
    print(f"Method 4 Forward P/E {I['fwd_pe_low']}-{I['fwd_pe_high']}x on FY2026E EPS CNY {fwd_eps:.2f} (ESTIMATE):")
    print(f"  Per-share: CNY {fwdpe_low_ps:.2f} - {fwdpe_high_ps:.2f}")
    print()
    print("Reconciliation (locked: weighted 40% DCF / 40% Forward P/E /")
    print("  20% Forward OE; Graham shown for reference only, NOT weighted):")
    w_low = I["w_dcf"] * dcf_low_ps + I["w_fwdpe"] * fwdpe_low_ps + I["w_oe"] * oe_low_ps
    w_high = I["w_dcf"] * dcf_high_ps + I["w_fwdpe"] * fwdpe_high_ps + I["w_oe"] * oe_high_ps
    w_mid = (w_low + w_high) / 2
    print(f"  Weighted low = 0.40x{dcf_low_ps:.2f} + 0.40x{fwdpe_low_ps:.2f} + 0.20x{oe_low_ps:.2f} = CNY {w_low:.2f}")
    print(f"  Weighted high = 0.40x{dcf_high_ps:.2f} + 0.40x{fwdpe_high_ps:.2f} + 0.20x{oe_high_ps:.2f} = CNY {w_high:.2f}")
    print(f"  IV Midpoint = CNY {w_mid:.2f}")
    # Cross-check: weighted with DCF base instead of sensitivity midpoint
    dcf_mid_sens = (dcf_low_ps + dcf_high_ps) / 2
    fwdpe_mid = (fwdpe_low_ps + fwdpe_high_ps) / 2
    oe_mid = (oe_low_ps + oe_high_ps) / 2
    cross = I["w_dcf"] * dcf_base_ps + I["w_fwdpe"] * fwdpe_mid + I["w_oe"] * oe_mid
    print(f"  Cross-check (DCF base CNY {dcf_base_ps:.2f} weighted): CNY {cross:.2f}")
    print(f"  Cross-check diff vs midpoint: {(w_mid-cross)/w_mid*100:.2f}%")
    print(f"  Method spread (max high / min low, excl. Graham): {max(dcf_high_ps, fwdpe_high_ps, oe_high_ps)/min(dcf_low_ps, fwdpe_low_ps, oe_low_ps):.2f}x")
    print(f"  Method spread (max high / min low, incl. Graham): {max(dcf_high_ps, fwdpe_high_ps, oe_high_ps, graham_high_ps)/min(dcf_low_ps, fwdpe_low_ps, oe_low_ps, graham_low_ps):.2f}x")
    print()
    buy_low = w_mid * (1 - I["discount_high"])
    buy_high = w_mid * (1 - I["discount_low"])
    print("Valuation Summary Table:")
    print(f"  IV Low: CNY {w_low:.2f}")
    print(f"  IV High: CNY {w_high:.2f}")
    print(f"  IV Midpoint: CNY {w_mid:.2f}")
    print(f"  Buy Low: CNY {buy_low:.2f} (midpoint x 0.70)")
    print(f"  Buy High: CNY {buy_high:.2f} (midpoint x 0.80)")
    print(f"  Current Price: CNY {I['current_price']:.2f}")
    print(f"  Price vs Midpoint: {(I['current_price']-w_mid)/w_mid*100:+.1f}%")
    print(f"  Price vs IV High: {(I['current_price']-w_high)/w_high*100:+.1f}%")
    print(f"  Price vs IV Low: {(I['current_price']-w_low)/w_low*100:+.1f}%")
    print(f"  Price vs Buy Low: {(I['current_price']-buy_low)/buy_low*100:+.1f}%")
    print(f"  Price vs Buy High: {(I['current_price']-buy_high)/buy_high*100:+.1f}%")
    print(f"  Q8 discount (IV-Price)/IV: {(w_low-I['current_price'])/w_low*100:.1f}% to {(w_high-I['current_price'])/w_high*100:+.1f}%")
    print(f"  DCF base per-share: CNY {dcf_base_ps:.2f}")
    print(f"  DCF sensitivity: CNY {dcf_low_ps:.2f} - {dcf_high_ps:.2f}")

if __name__ == "__main__":
    main()
