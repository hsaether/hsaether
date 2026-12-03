"""msft_d03.py - docs/msft-analysis.md, version 3.4 (3 Dec 2026), iaf-valuation 2026-11-27.1.
Re-mark at the 2 Dec 2026 close ($476.54) on msft_remark.py, plus Microsoft's pre-IPO Anthropic
holding (primary-source transcripts, user input 3 Dec):
  - Q4 FY26 call (29 Jul 2026): "a $3.2 billion gain from our investment in Anthropic" [E];
  - Anthropic S-1/A-3 (17 Nov 2026), Item 15: Series G-2 non-voting preferred at $259.1364
    (Jan-May 2026) and Series H at $589.0095 (May-Jun 2026), 10-for-1 split on 17 Sep 2026
    -> $25.91364 and $58.90095 per common share [F];
  - Microsoft's measurement-alternative bucket $2.9bn (30 Jun 2025) -> $5.0bn (31 Dec 2025)
    -> $12.4bn (30 Jun and 30 Sep 2026) [F].
  Cost = 3.2 / (58.90095 / 25.91364 - 1) = $2.51bn -> 96.5m Class N after the split [A]
  (re-marked at the full Series H price; a discount to H would mean more shares, see ANT_HI).
Share-within-the-layer row (skill 2026-11-24.1): Azure share of E2 ~30% (124.8 of ~420bn run-rate)
-> share -10 pp from 2028, Azure x 20/30, lost revenue at the 45% group margin, 20% tax; capex kept.
Stakes pre-tax, as for OpenAI. Run from this folder: py msft_d03.py
"""
from datetime import date
import msft_remark as m

P, VD = 476.54, date(2026, 12, 2)
ANT_PX = 111.78                                   # ANT close 2 Dec 2026 (Yahoo)
G2, H = 259.1364 / 10, 589.0095 / 10
COST = 3.2 / (H / G2 - 1)                         # $bn
PRE = COST / G2 * 1000                            # m shares (pre-IPO holding)
ANT_HI = 5.0 / G2 * 1000                          # upper bound: full $5bn commitment at G-2
PLACE = 12.05
NIB, HYB = 0.0455, 0.073                          # HY BBB 28 Nov: NIBOR window, HY market Base

print(f'pre-IPO holding: cost {COST:.3f}bn, {PRE:.1f}m shares, carrying at H {PRE*H/1000:.2f}bn; '
      f'value at {ANT_PX}: {PRE*ANT_PX/1000:.2f}bn = {PRE*ANT_PX/m.SH:.3f}/sh; '
      f'placement {PLACE*ANT_PX/1000:.2f}bn = {PLACE*ANT_PX/m.SH:.3f}/sh')
gain_q2 = PRE * ANT_PX / 1000 - PRE * H / 1000 + PLACE * (ANT_PX - 83) / 1000
print(f'Q2 FY27 one-off gain at {ANT_PX} (pre-tax) {gain_q2:.2f}bn; after 21% tax {gain_q2*0.79:.2f}bn '
      f'= {gain_q2*0.79/7.446:.2f} per diluted share')
tax = (PRE * ANT_PX / 1000 - COST) * 0.21
print(f'tax on the pre-IPO gain over cost at 21%: {tax:.2f}bn = {tax*1000/m.SH:.3f}/sh')

cfg, meta = m.remark_cfg(P=P, vdate=VD, ant_px=ANT_PX, ant_sh=PLACE + PRE)
res = m.report(cfg, NIB, HYB, '2 Dec close re-mark (v3.4)', meta)

print('=== attribution v3.3 -> v3.4 (Base IRR, P_k, MoS)')
steps = [('v3.3 (20 Nov, $484.52, ANT 88.91 placement only)',
          m.remark_cfg(P=484.52, vdate=date(2026, 11, 20), ant_px=88.91)[0]),
         ('+ ANT 111.78 (placement)', m.remark_cfg(P=484.52, vdate=date(2026, 11, 20), ant_px=ANT_PX)[0]),
         ('+ pre-IPO holding 97.0m', m.remark_cfg(P=484.52, vdate=date(2026, 11, 20), ant_px=ANT_PX,
                                                  ant_sh=PLACE + PRE)[0]),
         ('+ date 2 Dec', m.remark_cfg(P=484.52, vdate=VD, ant_px=ANT_PX, ant_sh=PLACE + PRE)[0]),
         ('+ price 476.54', cfg)]
for lab, c in steps:
    r = m.build(c)['base']
    print(f'  {lab:52s} IRR {r["irr"]*100:6.2f}%  P_k {r["pk"]:7.2f}  MoS {r["mos"]*100:6.2f}%  V_T {r["VT"]:7.2f}')
r_old = m.build(m.remark_cfg(P=P, vdate=VD, ant_px=ANT_PX)[0])
print(f'  without the pre-IPO holding at {P}: IRR {r_old["base"]["irr"]*100:.2f}% P_k {r_old["base"]["pk"]:.2f} '
      f'MoS {r_old["base"]["mos"]*100:.2f}%')
print(f'  E/R at NIBOR 4.72 (old window): {m.er(res, 0.0472)[0]:.3f}')

m.sens(cfg, meta)
m.drivers(cfg)
m.bridge(cfg)

print('=== Anthropic sensitivities (replace the placement-only rows of sens())')
b = m.build(cfg)['base']
VTb, divs = b['VT'], b['divs']


def row(lab, VT):
    irr = m.xirr(P, VD, divs, VT)
    pk = m.pv(m.K, VD, divs, VT)
    print(f'  {lab:66s} IRR {irr*100:5.2f}%  P_k {pk:6.1f}  MoS {pk/P-1:+.2%}')


pre_ps = PRE * ANT_PX / m.SH
row('pre-IPO holding left out (placement only)', VTb - pre_ps)
row(f'upper bound: $5bn at G-2 = {ANT_HI:.0f}m shares', VTb - pre_ps + ANT_HI * ANT_PX / m.SH)
row('pre-IPO holding after 21% tax on the gain over cost', VTb - tax * 1000 / m.SH)
row('all Anthropic at the v1.1 price $97.17', VTb - (PRE + PLACE) * (ANT_PX - 97.17) / m.SH)
row('all Anthropic at its IAF P_k $58.9', VTb - (PRE + PLACE) * (ANT_PX - 58.9) / m.SH)
for px, lab in ((487.20, '30 Nov close $487.20'), (475.46, '1 Dec close $475.46')):
    c = m.remark_cfg(P=px, vdate=VD, ant_px=ANT_PX, ant_sh=PLACE + PRE)[0]
    r = m.build(c)['base']
    print(f'  {lab:66s} IRR {r["irr"]*100:5.2f}%  P_k {r["pk"]:6.1f}  MoS {r["mos"]:+.2%}')

print('=== share within the layer: Azure share of E2 -10 pp from 2028 (x 20/30), 45% margin, tax 20%, capex kept')
AZ = {2028: 215.2, 2029: 254.0, 2030: 284.4}
s0 = 124.8 / 420.0
f = (s0 - 0.10) / s0
dni = {y: -(AZ[y] * (1 - f)) * 0.45 * 0.8 for y in AZ}
deps = {y: dni[y] * 1000 / m.SH for y in AZ}
dnc = {2028: dni[2028], 2029: dni[2028] + dni[2029]}
c = dict(cfg, deps_s={'base': deps}, dnc_s={'base': dnc})
rb = m.build(c)['base']
print(f'  share {s0:.3f} -> x{f:.3f}; dEPS {[round(v,2) for v in deps.values()]}; IRR {rb["irr"]*100:.2f}% '
      f'P_k {rb["pk"]:.1f} MoS {rb["mos"]:+.2%} V_T {rb["VT"]:.1f}')
