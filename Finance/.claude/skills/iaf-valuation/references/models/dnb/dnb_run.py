"""DNB v1.2 (30 Nov 2026) - decision figures, structural runs, driver breakdown, sensitivities,
exit cross-check, triggers, bridge. Uses dnb_model.py. Run: py dnb_run.py  (OLD for v1.1 inputs)."""
import sys
from datetime import date
from dnb_model import scen, run, irr_from, xirr, xnpv, K, yf

ver = "OLD" if "OLD" in sys.argv else "NEW"
S, SC = scen(ver)
NIBOR_WIN = 4.38 if ver == "OLD" else 4.55
OSLO_MC = {"Bear": 0.080, "Base": 0.089, "Bull": 0.092} if ver == "NEW" else {"Bear": 0.082, "Base": 0.091, "Bull": 0.094}

R = {n: run(S, SC[n]) for n in ("Bear", "Base", "Bull")}
ST = {n: run(S, SC[n], struct=True) for n in ("Bear", "Base", "Bull")}
P = S["P"]


def pct(x):
    return f"{x*100:.1f}%"


print("=== Decision ===")
for n, r in R.items():
    rows = r["rows"]
    print(f"{n}: IRR {pct(r['irr'])} V_T {r['V'][3]:.1f} P_k {r['pk']:.1f} MoS {pct(r['mos'])} sumD {sum(r['D']):.2f} "
          f"cap {pct(r['cap'])} d/g/c {r['d']*100:.1f}/{r['g']*100:.1f}/{r['c']*100:.1f} "
          f"BVPS29 {rows[2]['bvps']:.1f} P/B exit {r['V'][3]/rows[2]['bvps']:.2f} "
          f"EPS {[round(x['eps'],2) for x in rows]} DPS {[round(x['dps'],2) for x in rows]} "
          f"bb {[round(x['bb'],2) for x in rows[:3]]} sh29 {rows[2]['sh_end']:.1f} losses {sum(x['loss'] for x in rows[:3]):.2f} "
          f"CET1 {[round(x['cet1r']*100,2) for x in rows[:3]]} ROE {[round(x['roe']*100,1) for x in rows]}")
    print(f"   V {[round(v,1) for v in r['V']]} r_t {[round(x*100,1) for x in r['r']]} PE now {r['pe_now']:.2f} glide {[round(p,2) for p in r['pes']]}")

print("=== Structural (NIBOR and losses at own mid-cycle from 2027) ===")
for n in R:
    s, r = ST[n], R[n]
    print(f"{n}: struct IRR {pct(s['irr'])} cyclical {(r['irr']-s['irr'])*100:+.1f} pp; d {s['d']*100:.1f} g {s['g']*100:.1f}; "
          f"dd {(r['d']-s['d'])*100:+.1f} dg {(r['g']-s['g'])*100:+.1f}")

# Rule 1 / Rule 3 screens
eps26u = 26.91
for n, r in R.items():
    rows = r["rows"]
    d1 = rows[0]["dps"] / P
    g1 = (rows[2]["eps"] / eps26u) ** (1 / 3) - 1
    pe = P / eps26u
    print(f"Rule1 {n}: d {d1*100:.1f} + g {g1*100:.1f} = {(d1+g1)*100:.1f}%; Rule3 P/E {pe:.1f} vs ceiling {(d1+g1)/K**2:.1f}")

# Scenario-weighted reference (levels)
D_w = [0.25 * a + 0.5 * b + 0.25 * c for a, b, c in zip(R["Bear"]["D"], R["Base"]["D"], R["Bull"]["D"])]
V_w = 0.25 * R["Bear"]["V"][3] + 0.5 * R["Base"]["V"][3] + 0.25 * R["Bull"]["V"][3]
print(f"Scenario-weighted reference IRR {pct(irr_from(S, D_w, V_w, P)[0])}")
print(f"Share of Bull priced: {(P-R['Base']['pk'])/(R['Bull']['pk']-R['Base']['pk'])*100:.0f}%")

# E / R
Rr = R["Base"]["r"][0] - R["Bear"]["r"][0]
E = R["Base"]["irr"] * 100 - NIBOR_WIN
print(f"E/R: E {E:.2f} pp, R {Rr*100:.1f} pp, E/R {E/(Rr*100):.3f}")


# triggers: price at which Base IRR = k, and E/R = 0.254
def at_price(p):
    b = run(S, SC["Base"], P=p)
    br = run(S, SC["Bear"], P=p)
    return b, br


def solve(f, lo, hi):
    for _ in range(60):
        m = (lo + hi) / 2
        if f(m) > 0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


pk_trig = solve(lambda p: at_price(p)[0]["irr"] - K, 150, 400)
ref = 0.254 if ver == "NEW" else 0.196


def er(p):
    b, br = at_price(p)
    return (b["irr"] * 100 - NIBOR_WIN) / ((b["r"][0] - br["r"][0]) * 100) - ref


er_trig = solve(er, 150, 400)
print(f"Triggers: Base = k at {pk_trig:.1f} ({pk_trig/P-1:+.1%}); E/R = {ref} at {er_trig:.1f} ({er_trig/P-1:+.1%})")

# exit cross-check
for n, r in R.items():
    rows = r["rows"]
    pe_x = r["V"][3] / rows[3]["eps"]
    roe30 = rows[3]["roe"]
    buyer = 0.85 / pe_x + roe30 * 0.15
    rr = OSLO_MC[n]
    gimp = lambda rq: (pe_x * rq - 1) / (pe_x - 1 / roe30)
    print(f"Exit {n}: P/E {pe_x:.2f} P/B {r['V'][3]/rows[2]['bvps']:.2f} ROE30 {roe30*100:.1f}% buyer {buyer*100:.1f}% "
          f"implied g at r {rr*100:.1f}: {gimp(rr)*100:.1f}%, at r+1: {gimp(rr+0.01)*100:.1f}%; "
          f"EPS growth 2028-29 {((rows[2]['eps']/rows[0]['eps'])**0.5-1)*100:.1f}% a year, 2029-30 {(rows[3]['eps']/rows[2]['eps']-1)*100:.1f}%")

# exit-consistency on profit: Year-3 NIBOR vs mid-cycle
for n, r in R.items():
    rows = r["rows"]
    dn = rows[2]["nibor"] - rows[3]["nibor"]
    eff = 3.0 * dn * (1 - S["tax"])
    dl = (rows[3]["loss"] - rows[2]["loss"] * rows[3]["loans"] / rows[2]["loans"]) * (1 - S["tax"])
    print(f"ExitCons {n}: NIBOR Y3 {rows[2]['nibor']} vs mc {rows[3]['nibor']} -> {eff:.2f}bn after tax = {eff/rows[2]['profit']*100:.1f}% of 2029 profit; "
          f"losses Y3 vs normalised: {dl:.2f}bn = {dl/rows[2]['profit']*100:.1f}%")


# sensitivities (Base)
def sens(label, **over):
    sc = dict(SC["Base"], **over)
    r = run(S, sc)
    print(f"Sens {label}: IRR {pct(r['irr'])} P_k {r['pk']:.1f} MoS {pct(r['mos'])}")
    return r


b = SC["Base"]
sens("exit P/E 9.5", pe=[None, None, 9.5])
sens("exit P/E 11.5", pe=[None, None, 11.5])
be = solve(lambda x: K - run(S, dict(b, pe=[None, None, x]))["irr"], 6, 20)
print(f"Break-even exit P/E {be:.2f}")
roe30 = R["Base"]["rows"][3]["roe"]
pe_idx = 0.85 / (OSLO_MC["Base"] - roe30 * 0.15)
sens(f"exit on Oslo mid-cycle return (P/E {pe_idx:.2f})", pe=[None, None, pe_idx])
sens("losses 15 bp every year", bp=[15, 15, 15, 15])
sens("losses 20 bp every year", bp=[20, 20, 20, 20])
sens("losses 25/25/25, normalised 20", bp=[25, 25, 25, 20])
sens("NIBOR MPR 3/26 path 4.79/4.39/3.86", nibor=[4.79, 4.39, 3.86, 3.45])
sens("NIBOR 2030 stays at 4.31 (no mid-cycle at exit)", nibor=[4.79, 4.49, 4.31, 4.31])
sens("NIBOR ~4.5 through 2030", nibor=[4.79, 4.5, 4.5, 4.5])
sens("costs +5% a year", cost_g=[0.05] * 4)
sens("costs +1.5% a year", cost_g=[0.015] * 4)
sens("no CMD cost credit (3.5/3/3/3)", cost_g=[0.035, 0.03, 0.03, 0.03])
# DNB meets its 2029 targets: C/I 38% in 2029 (costs solved), then +3%
r0 = R["Base"]["rows"]
c26 = S["costs26"]
c29 = 0.38 * r0[2]["inc"]
g_eq = (c29 / c26) ** (1 / 3) - 1
rt = sens(f"DNB meets C/I 38% in 2029 (costs +{g_eq*100:.2f}% a year 2027-29)", cost_g=[g_eq, g_eq, g_eq, 0.03])
print(f"   ROE 2029 {rt['rows'][2]['roe']*100:.1f}%")
sens("loan growth 5%", loan_g=[0.05] * 4)
sens("no buybacks", buyback=False)
sens("HY watch calls: loan growth 3.0%, losses +3 bp 2027-29", loan_g=[0.03] * 4, bp=[14, 16, 16, 15])
sens("fees +9% (DNB ambition)", fee_g=[0.09] * 4)

# driver breakdown
def chain(target, steps):
    cur = dict(SC["Base"])
    out = [("Base", run(S, cur)["irr"])]
    for label, keys in steps:
        for k_ in keys:
            cur[k_] = SC[target][k_]
        out.append((label, run(S, cur)["irr"]))
    return out


bear_steps = [("+ NIBOR Bear (HY BBB)", ["nibor"]),
              ("+ macro and credit: loans 1%, REA migration, fees, other income, losses 30/40/20", ["loan_g", "rea_extra", "fee_g", "other", "bp"]),
              ("+ exit and interim P/E 9.0", ["pe", "pe_glide"]),
              ("+ company: dividend held at 18.50, no buybacks, costs +2.0/2.0/2.5%", ["div_hold", "cost_g", "mc"])]
bull_steps = [("+ NIBOR Bull (HY BBB)", ["nibor"]),
              ("+ macro and credit: loans 5%, fees +10%, other income, losses 7/8/9, margin", ["loan_g", "fee_g", "other", "bp", "mc"]),
              ("+ P/E 11.0 / 11.25 / 11.5", ["pe", "pe_glide"]),
              ("+ company: dividend step 0.75, costs +3.0/3.0/3.5%", ["div_step", "cost_g"])]
print("Driver Bear:", [(l, round(x * 100, 1)) for l, x in chain("Bear", bear_steps)])
print("Driver Bull:", [(l, round(x * 100, 1)) for l, x in chain("Bull", bull_steps)])

# Base return bridge
rb = R["Base"]
rows = rb["rows"]
pe_now = rb["pe_now"]
eps27, eps30 = rows[0]["eps"], rows[3]["eps"]
growth = (eps30 - eps27) * pe_now
rerate = (10.5 - pe_now) * eps30
print(f"Bridge: P {P:.2f} = {pe_now:.2f} x EPS27 {eps27:.2f}; EPS growth at today's P/E {growth:+.1f}; re-rating {rerate:+.1f}; "
      f"V_T {rb['V'][3]:.1f} (check {P+growth+rerate:.1f}); dividends {sum(rb['D']):.2f}; total {sum(rb['D'])+rb['V'][3]:.1f}")
avg27 = (S["sh0"] + rows[0]["sh_end"]) / 2
print(f"  profit 2027 {rows[0]['profit']:.2f} -> 2030 {rows[3]['profit']:.2f} ({(rows[3]['profit']/rows[0]['profit']-1)*100:+.1f}%), "
      f"avg shares 2027 {avg27:.1f} -> 2030 {rows[2]['sh_end']:.1f} ({(avg27/rows[2]['sh_end']-1)*100:+.1f}% EPS from buybacks)")
T = rb["T"]
print(f"  EPS CAGR 27->30 {((eps30/eps27)**(1/3)-1)*100:.1f}%; re-rating per year over T {((10.5/pe_now)**(1/T)-1)*100:.1f}%; T {T:.3f}")
print(f"  P/E on CY26 underlying {P/eps26u:.2f}; on CY26 reported {P/26.29:.2f}; on Base CY27 {pe_now:.2f}; on consensus CY27 28.78 {P/28.78:.2f}")
print(f"  EPS vs CY27 consensus 28.78: {[round(x['eps']/28.78,3) for x in rows]}")
for n in ("Bear", "Bull"):
    print(f"  {n} EPS vs CY27 consensus: {[round(x['eps']/28.78,3) for x in R[n]['rows']]}")

# attribution v1.1 (22 Oct) -> v1.2 (30 Nov), Base P_k and IRR
from datetime import date as _d
So, SCo = scen("OLD")
steps = []
cur_S, cur_b = dict(So), dict(SCo["Base"])
def rec(label):
    r = run(cur_S, cur_b)
    steps.append((label, r["irr"], r["pk"], r["mos"]))
rec("v1.1 rebuilt (22 Oct, 314.70)")
cur_S.update(val=S["val"], pay=S["pay"]); rec("date 30 Nov, payment dates")
cur_S.update(P=S["P"]); rec("price 325.10")
cur_S.update(cet1_0=S["cet1_0"], book0=S["book0"], sh0=S["sh0"], redeem=S["redeem"]); rec("Q4 restructuring, shares")
cur_b.update(nibor=SC["Base"]["nibor"]); rec("NIBOR 2028-29 (HY BBB 28 Nov)")
cur_b.update(cost_g=SC["Base"]["cost_g"]); rec("CMD cost credit")
for l, i, pk, m in steps:
    print(f"Attrib {l}: IRR {i*100:.2f}% P_k {pk:.1f} MoS {m*100:.1f}%")
