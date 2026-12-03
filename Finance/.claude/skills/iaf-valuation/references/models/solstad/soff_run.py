"""Solstad Offshore (SOFF) -- report tables, sensitivities, checks. docs/solstad-analysis.md v1.0, 3 Dec 2026.
Run from this folder: py soff_run.py   (writes results.json)
"""
import json, copy, datetime as dt
import soff_model as m

I = m.INP
FX, SH, P = I["fx"], I["sh"], I["P"]
nk = lambda x: x * FX / SH          # $m -> NOK per share
vd = I["val_date"]
R = {s: m.run(I, s) for s in m.SC}
N0 = {s: m.soff_nav0(I, s) for s in m.SC}
out = {}

def pr(*a):
    print(*a)

def f1(x): return f"{x:,.1f}"
def pct(x): return f"{x*100:.1f}%"

# ---------------------------------------------------------------- header
mcap = P * SH / FX
nav_mkt = N0["Base"]["nav"] - N0["Base"]["soma"] + N0["Base"]["soma_mkt"]
pr("== Header")
pr(f"P {P} NOK = ${P/FX:.3f}; mcap ${mcap:.1f}m; NIBD at val ${I['soff']['nibd0']}; EV ${mcap+I['soff']['nibd0']:.1f}m")
pr(f"SOMA stake at market ${N0['Base']['soma_mkt']:.1f}m = NOK {nk(N0['Base']['soma_mkt']):.2f}/sh; share of SOFF mcap {N0['Base']['soma_mkt']/mcap*100:.0f}%")
pr(f"NAV at market marks (SOMA at market, own at Base marks) ${nav_mkt:.1f}m = NOK {nk(nav_mkt):.2f} -> P/NAV {P/nk(nav_mkt):.2f}")
for s in m.SC:
    n = N0[s]; sn = n["soma_nav"]
    pr(f"NAV_0 {s}: ${n['nav']:.1f}m = NOK {nk(n['nav']):.2f}, P/NAV_0 {P/nk(n['nav']):.2f} | SOMA NAV_0 ${sn['nav']:.0f}m = NOK {sn['nav']*FX/I['soma_sh']:.2f}/SOMA sh (P_SOMA {I['soma_px']}, P/NAV {I['soma_px']/(sn['nav']*FX/I['soma_sh']):.2f}); fleet {sn['fleet']:.0f} prem {sn['prem']:.0f} recv {sn['recv']:.0f} nibd {sn['nibd']:.0f}")
    pr("   components $m:", {k: round(v, 1) for k, v in n.items() if isinstance(v, float)})
out["nav0"] = {s: dict(nav=N0[s]["nav"], nok=nk(N0[s]["nav"]), soma_nav_nok=N0[s]["soma_nav"]["nav"] * FX / I["soma_sh"]) for s in m.SC}
out["nav_mkt_nok"] = nk(nav_mkt)

# ---------------------------------------------------------------- decision
pr("\n== Decision")
dec = {}
for s in m.SC:
    r = R[s]
    rn = m.run(I, s, use_fxpath=True)
    T = r["T"]
    d = r["sumD"] / T / P
    g = (r["VT_nok"] / P) ** (1 / T) - 1
    c = r["irr"] - d - g
    nav0 = nk(N0[s]["nav"])
    rer = (nav0 / P) ** (1 / T) - 1
    navg = (r["VT_nok"] / nav0) ** (1 / T) - 1
    st = m.run(I, s, structural=True)
    dst = st["sumD"] / T / P; gst = (st["VT_nok"] / P) ** (1 / T) - 1
    cum_cash = sum(nk(r["rows"][p]["mfcf"] + r["rows"][p]["soma_in"]) for p in m.PER)
    dec[s] = dict(irr=r["irr"], irr_nok=rn["irr"], VT=r["VT_nok"], Pk=r["Pk"], mos=r["Pk"] / P - 1, sumD=r["sumD"],
                  cap=r["sumD"] + r["VT_nok"], d=d, g=g, c=c, rer=rer, navg=navg, nav0=nav0, struct=st["irr"],
                  cyc=r["irr"] - st["irr"], dd=d - dst, dg=g - gst, cum_cash=cum_cash, nibdT=nk(r["nibd_T"]),
                  soma_nibdT=r["soma"]["nibd_T"])
    x = dec[s]
    pr(f"{s}: IRR {pct(x['irr'])} (NOK path {pct(x['irr_nok'])}); V_T {x['VT']:.1f}; P_k {x['Pk']:.1f} / MoS {pct(x['mos'])}; "
       f"SumD {x['sumD']:.1f}; SumD+V_T {x['cap']:.1f} ({(x['cap']/P-1)*100:+.0f}%); d/g/c {pct(d)}/{pct(g)}/{(c)*100:+.1f}pp; "
       f"rerating {pct(rer)} NAVg {pct(navg)} (P/NAV0 {P/nav0:.2f}); structural {pct(st['irr'])} cyc {(r['irr']-st['irr'])*100:+.1f}pp "
       f"(dd {(d-dst)*100:+.1f}, dg {(g-gst)*100:+.1f}); cum cash/sh {cum_cash:.2f}; SOFF NIBD_T/sh {x['nibdT']:.2f}; SOMA NIBD_T ${x['soma_nibdT']:.0f}m")
out["decision"] = dec

# leverage SOMA by scenario
pr("\n== SOMA leverage (NIBD / EBITDA) and dividends")
for s in m.SC:
    so = R[s]["soma"]["rows"]
    e27 = sum(so[p]["ebitda"] for p in ["Q1-27", "Q2-27", "Q3-27", "Q4-27"])
    pr(s, "EBITDA 2027/28/29", round(e27), round(so["2028"]["ebitda"]), round(so["2029"]["ebitda"]),
       "NIBD", round(so["Q4-27"]["nibd"]), round(so["2028"]["nibd"]), round(so["2029"]["nibd"]),
       "lev", round(so["Q4-27"]["nibd"] / e27, 2), round(so["2028"]["nibd"] / so["2028"]["ebitda"], 2), round(so["2029"]["nibd"] / max(so["2029"]["ebitda"], 1e-6), 2),
       "div decl 27/28/29", round(sum(R[s]["soma"]["decl"][p] for p in ["Q1-27", "Q2-27", "Q3-27", "Q4-27"])), round(R[s]["soma"]["decl"]["2028"]), round(R[s]["soma"]["decl"]["2029"]),
       "core 27/28/29", round(sum(so[p]["core"] for p in ["Q1-27", "Q2-27", "Q3-27", "Q4-27"])), round(so["2028"]["core"]), round(so["2029"]["core"]),
       "spot", round(sum(so[p]["spot"] for p in ["Q1-27", "Q2-27", "Q3-27", "Q4-27"]), 1), round(so["2028"]["spot"], 1), round(so["2029"]["spot"], 1))

# ---------------------------------------------------------------- period tables
pr("\n== Period tables ($m; NOK/sh)")
for s in m.SC:
    rows = R[s]["rows"]
    pr(f"-- {s}")
    for key in ["ebitda", "soma_in", "mfcf", "amort", "fcf_ads", "div_decl", "nibd", "cash", "debt"]:
        pr(f"{key:9s}", " | ".join(f"{rows[p][key]:7.1f} ({nk(rows[p][key]):5.2f})" for p in m.PER))
    pr("blocks:", {p: {k: round(v, 1) for k, v in rows[p]["blocks"].items() if v is not None} for p in m.PER[1:]})
    pr("soma decl $/SOMA sh:", {p: round(v / I["soma_sh"], 3) for p, v in R[s]["soma"]["decl"].items()})

# ---------------------------------------------------------------- year-end path with interim marks
def ystub_mark(I):
    """End-of-stub mark, identical in all scenarios: SOMA at market, own assets at Base marks, NIBD 31 Dec."""
    n = m.soff_nav0(I, "Base")
    r = R["Base"]
    return (n["nav"] - n["soma"] + n["soma_mkt"]) + n["nibd"] - r["rows"]["Q4-26"]["nibd"]

pr("\n== Year-end path (NOK/sh)")
M0 = nk(ystub_mark(I))
yp = {}
for s in m.SC:
    r = R[s]
    paid = {2027: 0.0, 2028: 0.0, 2029: 0.0}
    for d, v in r["cfs"]:
        paid[d.year] += v
    VT = r["VT_nok"]
    marks = {2026: M0, 2027: M0 + (VT - M0) / 3, 2028: M0 + (VT - M0) * 2 / 3, 2029: VT}
    rows = []
    prev = P
    for yr in (2026, 2027, 2028, 2029):
        Dt = paid.get(yr, 0.0)
        rt = (Dt + marks[yr] - prev) / prev
        cf = [(vd, -P)] + [(d, v) for d, v in r["cfs"] if d.year <= yr] + [(dt.date(yr, 12, 31), marks[yr])]
        irr_t = m.xirr(cf, vd) if yr > 2026 else None
        rows.append((yr, Dt, marks[yr], rt, irr_t))
        prev = marks[yr]
    yp[s] = rows
    pr(s, [(y, round(Dt, 2), round(V, 1), f"{rt*100:+.1f}%", (f"{i*100:+.1f}%" if i is not None else "n.m.")) for y, Dt, V, rt, i in rows])
out["yearpath"] = {s: [(y, Dt, V, rt, i) for y, Dt, V, rt, i in yp[s]] for s in m.SC}
out["stub_mark"] = M0

# ---------------------------------------------------------------- exit assets
pr("\n== Exit assets ($m)")
for s in m.SC:
    a = R[s]["assets"]; st = R[s]["soma_T"]
    pr(s, {k: round(v, 1) for k, v in a.items()}, "SOFF NIBD_T", round(R[s]["nibd_T"], 1), "V_T", round(R[s]["VT"], 1), "NOK", round(R[s]["VT_nok"], 2))
    pr("   SOMA_T:", {k: round(v, 1) for k, v in st.items()}, "NAV/SOMA sh NOK", round(st["nav"] * FX / I["soma_sh"], 2))
    pr("   tails:", {k: (round(v[0] * 100, 1), round(v[1], 2)) for k, v in m.soma_tail(I, s).items()},
       "carioca gap", round(m.soff_assets_T(I, s)["car_gap"] * 100, 1))

# ---------------------------------------------------------------- V_T bridge (Base)
pr("\n== V_T bridge Base ($m / NOK)")
n0 = N0["Base"]; rb = R["Base"]; sn0 = n0["soma_nav"]; snT = rb["soma_T"]; st = I["stake"]
AT = m.soff_assets_T(I, "Base")
br = [
    ("P", mcap),
    ("Re-rating P -> NAV_0", n0["nav"] - mcap),
    ("NAV_0", n0["nav"]),
    ("SOMA: fleet ageing at Base mid-cycle marks", st * (snT["fleet"] - sn0["fleet"])),
    ("SOMA: roll-off of the premium on contracts firm today", st * (snT["prem"] - sn0["prem"])),
    ("SOMA: backlog signed in the scenario + exit tails", st * (snT["signed"] + snT["tail"])),
    ("SOMA: retained cash (net debt fall incl. Maximus receivable)", st * (sn0["nibd"] - snT["nibd"] - sn0["recv"])),
    ("Own vessels ageing (Maximus, Superior, Carioca) + Carioca tail", (AT["mx"] - n0["mx"]) + (AT["sup"] - n0["sup"]) + (AT["car"] - n0["car"]) + AT["car_tail"]),
    ("Maximus: firm premium roll-off, option signed", AT["mx_sig"] - n0["mx_prem"]),
    ("Maximus: lease liability out (+), option price paid (-)", n0["lease"] - I["soff"]["max_loan"]),
    ("Brazil AHTS contracts run off; NISA; NI2 invested", (AT["ahts"] - n0["ahts"]) + (AT["nisa"] - n0["nisa"]) + (rb["assets"]["ni2"] - n0["ni2"])),
    ("SOFF retained cash (own MFCF + SOMA dividends - D_t paid - NI2 - NCI; purchase excluded)",
     -(rb["nibd_T"] - n0["nibd"]) + I["soff"]["max_loan"] + I["soff"]["nci"]),
]
vt_chk = n0["nav"] + sum(v for _, v in br[3:])
br.append(("= V_T", vt_chk))
for lab, v in br:
    pr(f"{lab:95s} {v:8.1f} {nk(v):7.2f}")
pr("check V_T model", round(rb["VT"], 1), "bridge", round(vt_chk, 1))
out["bridge"] = [(lab, v, nk(v)) for lab, v in br]
pr("SumD paid ($m)", round(rb["sumD"] * SH / FX, 1))

# ---------------------------------------------------------------- driver breakdown
pr("\n== Driver breakdown")
drv = {}
for s in ("Bear", "Bull"):
    steps = [("Base", m.run(I, "Base")),
             ("1 window paths (SOMA + own), Base exit", m.run(I, s, exit_scen="Base", other_scen="Base")),
             ("2 + exit marks, premiums, tails", m.run(I, s, other_scen="Base")),
             ("3 + platform, JVs, NI2 (= scenario)", m.run(I, s))]
    drv[s] = [(lab, r["irr"], r["Pk"]) for lab, r in steps]
    for lab, irr, pk in drv[s]:
        pr(s, lab, pct(irr), round(pk, 1))
out["drivers"] = drv

# ---------------------------------------------------------------- sensitivities (Base)
pr("\n== Sensitivities (Base)")
def sens(lab, **kw):
    r = m.run(I, "Base", **kw)
    pr(f"{lab:70s} IRR {pct(r['irr'])}  P_k {r['Pk']:.1f}  MoS {pct(r['Pk']/P-1)}")
    return (lab, r["irr"], r["Pk"], r["Pk"] / P - 1)

S = []
S.append(sens("Base"))
for v in (2.0, 2.4, 3.2):
    S.append(sens(f"Maximus mid-cycle spec {v} (Base 2.82)", overrides={"soff.max_spec": v}))
for v in (110.0, 150.0):
    S.append(sens(f"Maximus Saipem EBITDA ${v:.0f}k/day (Base 130)", overrides={"soff.max_day": v}))
S.append(sens("SOMA held at today's P/NAV_0 to exit (1.34x)", soma_exit="mkt"))
for v in (27.5, 30.0):
    S.append(sens(f"Economic life {v} years", life=v))
for v in (0.8, 0.9, 1.1, 1.2):
    S.append(sens(f"Exit vessel marks x{v}", factor=v))
S.append(sens("Without scenario-signed premiums (firm-today only)", signed=False))
S.append(sens("No exit tails", tails=False))
for v in (0, 6):
    o = copy.deepcopy(I["soff"]["plat_mult"]); o["Base"] = v
    S.append(sens(f"Brazil platform at {v}x mid-cycle margin (Base 4x)", overrides={"soff.plat_mult": o}))
for v in (0.6, 0.9):
    o = copy.deepcopy(I["soma"]); o["payout"] = v
    S.append(sens(f"SOMA payout {v:.0%} of FCF (Base 75%)", overrides={"soma": o}))
for v in (0.0, 1.0):
    S.append(sens(f"SOFF payout of own FCF {v:.0%} (Base 50%)", overrides={"soff.own_payout": v}))
for v in (28.3, 57.0):
    o = copy.deepcopy(I["soma"]); o["q4_div"] = v
    S.append(sens(f"SOMA Q4-26 dividend ${v}m (Base 45)", overrides={"soma": o}))
o = copy.deepcopy(I["ahts_q27"]); o["Base"] = ([57.6, 67.8, 49.2, 65.4], [.60, .66, .60, .62])
o2 = copy.deepcopy(I["ahts"]); o2["Base"] = [(43, .48), (60, .62), (65, .64), (60, .65), (38, .60)]
S.append(sens("NS AHTS turn call reversed (Base 2027 GBP60k)", overrides={"ahts_q27": o, "ahts": o2}))
o = copy.deepcopy(I["bpsv"]); o["Base"] = [(40, .84), (38, .84), (35, .83), (35, .85), (36, .83)]
S.append(sens("Brazil PSV watch call (2028-29 ~$35k)", overrides={"bpsv": o}))
for v in (9.29, 9.75, 10.25):
    S.append(sens(f"USD/NOK {v}", overrides={"fx": v}))
o = copy.deepcopy(I["soma"]); o["core26"] = 291.0 * 0.95
S.append(sens("SOMA core EBITDA base -5% ($276m)", overrides={"soma": o}))
o = copy.deepcopy(I["soff"]); o["ni2_T"] = {"Bear": 0.8, "Base": 0.5, "Bull": 1.2}
S.append(sens("NI2 worth 50% of equity paid at T", overrides={"soff": o}))
# exit re-discount at Oslo mid-cycle return 8.9%
S.append(sens("Exit marks re-discounted at 8.9% (Oslo mid-cycle return)", overrides={"r_asset": 0.089}))
S.append(sens("Tails on every material row (instead of the named reasons)", overrides={"all_tails": True}))
for kk in (0.10, 0.13, 0.14):
    r = m.run(I, "Base", overrides={"k": kk})
    pr(f"k {kk}: P_k {r['Pk']:.1f}")
    S.append((f"k {kk:.0%}", None, r["Pk"], r["Pk"] / P - 1))
out["sens"] = S

# ---------------------------------------------------------------- price-implied (Step 6b)
pr("\n== Price-implied")
def solve(fn, lo, hi, target):
    for _ in range(80):
        mid = (lo + hi) / 2
        if fn(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2
f_k = solve(lambda f: m.run(I, "Base", factor=f)["irr"], 0.5, 2.0, 0.12)
f_marg = solve(lambda f: m.run(I, "Base", factor=f)["Pk"] / P - 1, 0.5, 2.0, -0.02)
f_clear = solve(lambda f: m.run(I, "Base", factor=f)["Pk"] / P - 1, 0.5, 2.0, 0.02)
pr(f"SOFF: IRR = k needs exit vessel marks x{f_k:.3f}; marginal x{f_marg:.3f}; clears x{f_clear:.3f}")
mk = I["soma_sh"] * I["soma_px"] / I["fx"]
f_soma = solve(lambda f: m.soma_nav(I, "Base", vd, m.soma_nibd_at_val(I), f)["nav"], 0.5, 3.0, mk)
pr(f"SOMA price NOK {I['soma_px']} implies NAV_0 marks x{f_soma:.3f} of Base mid-cycle (Bull marks = x{m.soma_fleet_value(I,'Bull',vd)/m.soma_fleet_value(I,'Base',vd):.3f})")
# SOMA fleet value today implied vs scenarios
for s in m.SC:
    pr(s, "SOMA fleet NAV_0 $m", round(m.soma_fleet_value(I, s, vd)), "prem", round(m.soma_premium(I, s)[0]))
# price thresholds
p_marg = R["Base"]["Pk"] / 0.98; p_clear = R["Base"]["Pk"] / 1.02
pr(f"Marginal at P <= {p_marg:.1f}; clears at P <= {p_clear:.1f}")
f_fx = solve(lambda x: m.run(I, "Base", overrides={"fx": x})["irr"], 8.5, 12.0, 0.12)
pr(f"IRR = k at USD/NOK {f_fx:.3f}")
f_max = solve(lambda x: m.run(I, "Base", overrides={"soff.max_spec": x})["irr"], 1.0, 5.0, 0.12)
pr(f"IRR = k at Maximus spec {f_max:.2f}")
out["implied"] = dict(f_k=f_k, f_marg=f_marg, f_clear=f_clear, f_soma=f_soma, p_marg=p_marg, p_clear=p_clear, fx_k=f_fx, max_k=f_max)

# life implied by the SOMA price and the SOFF price
life_soma = solve(lambda L: m.soma_nav(I, "Base", vd, m.soma_nibd_at_val(I), 1.0, life=L)["nav"], 20.0, 40.0, mk)
life_soff = solve(lambda L: m.run(I, "Base", life=L)["irr"], 20.0, 40.0, 0.12)
pr(f"SOMA price implies a {life_soma:.1f}-year life at Base mid-cycle marks; SOFF IRR = k at a {life_soff:.1f}-year life")
out["implied"].update(life_soma=life_soma, life_soff=life_soff)
# Base 2027 EPS against consensus (accounting approximation: own D&A ~$22m, SOMA D&A ~$92m, JV results ~$6m)
rb_ = R["Base"]
e27 = sum(rb_["rows"][p]["ebitda"] - 22.0 / 4 - rb_["rows"][p]["interest"] for p in ["Q1-27", "Q2-27", "Q3-27", "Q4-27"])
so = rb_["soma"]["rows"]
soma_ni27 = sum(so[p]["ebitda"] - so[p]["tax"] - 92.0 / 4 - so[p]["interest"] for p in ["Q1-27", "Q2-27", "Q3-27", "Q4-27"])
soff_ni27 = e27 + I["stake"] * soma_ni27 + 6.0
pr(f"Base 2027 EPS: SOFF ${soff_ni27/SH:.2f} = NOK {nk(soff_ni27):.2f} (Yahoo fwd 11.48 -> x{nk(soff_ni27)/11.48:.2f}); "
   f"SOMA ${soma_ni27/I['soma_sh']:.3f} = NOK {soma_ni27*FX/I['soma_sh']:.2f} (Yahoo fwd 4.44 -> x{soma_ni27*FX/I['soma_sh']/4.44:.2f})")
out["eps27"] = dict(soff=nk(soff_ni27), soma=soma_ni27 * FX / I["soma_sh"])

# SOMA alone at its own price on our scenarios
for s_ in m.SC:
    x = m.soma_irr(I, s_)
    pr(f"SOMA alone at NOK {I['soma_px']}: {s_} IRR {pct(x['irr'])}, P_k NOK {x['Pk']:.2f}, NAV_T NOK {x['VT']:.2f}, SumD NOK {x['sumD']:.2f}")
    out.setdefault("soma_alone", {})[s_] = x

# ---------------------------------------------------------------- scenario-weighted reference
pr("\n== Reference and Bull priced")
def weighted():
    cfmap = {}
    for s, w in (("Bear", .25), ("Base", .5), ("Bull", .25)):
        for d, v in R[s]["cfs"]:
            cfmap[d] = cfmap.get(d, 0) + w * v
        cfmap[m.EXIT] = cfmap.get(m.EXIT, 0) + w * R[s]["VT_nok"]
    cfs = sorted(cfmap.items())
    irr = m.xirr([(vd, -P)] + cfs, vd)
    pk = sum(v / 1.12 ** m.yf(vd, d) for d, v in cfs)
    return irr, pk
wi, wp = weighted()
bull_priced = (P - R["Base"]["Pk"]) / (R["Bull"]["Pk"] - R["Base"]["Pk"])
pr(f"Weighted reference IRR {pct(wi)} P_k {wp:.1f}; Bull priced {bull_priced*100:.0f}%")
out["weighted"] = (wi, wp); out["bull_priced"] = bull_priced

# ---------------------------------------------------------------- Rule 3, exit cross-check
pr("\n== Rule 3 and exit cross-check")
def fcf_norm(s):
    r = R[s]; Ii = I; O = Ii["soff"]; mg = m.margins(Ii, s)
    own_e = O["max_spec"] * mg["C"] + O["sup_spec"] * mg["C"] + O["car_spec"] * mg["P"] + 6.0 + O["plat"][s][3]
    own = own_e - 1.0 - O["r_debt"] * max(r["nibd_T"], 0) - (O["maint_q"] * 4 + O["max_maint_yr"])
    soma_e = sum(sp * mg[t] for _, t, _, sp in Ii["soma_fleet"])
    soma = soma_e * (1 - Ii["soma"]["tax"]) - Ii["soma"]["capex_q"] * 4 - Ii["soma"]["r_int"] * r["soma"]["nibd_T"]
    lk = own + Ii["stake"] * soma
    # renewal charge: ageing at the scenario's mid-cycle marks / T
    sn0 = m.soma_nav(Ii, s, vd, m.soma_nibd_at_val(Ii)); age_soma = sn0["fleet"] - r["soma_T"]["fleet"]
    n0 = N0[s]; at = m.soff_assets_T(Ii, s)
    age_own = (n0["mx"] - at["mx"]) + (n0["sup"] - at["sup"]) + (n0["car"] - at["car"])
    ren = (Ii["stake"] * age_soma + age_own) / r["T"]
    return lk, ren, lk - ren, own_e, soma_e
rule3 = {}
for s in m.SC:
    lk, ren, fn, own_e, soma_e = fcf_norm(s)
    pf = P / nk(fn) if fn > 0 else float("inf")
    ceil = dec[s]["irr"] / 0.0144
    rule3[s] = dict(fcf_before=lk, renewal=ren, fcf_norm=fn, nok=nk(fn), pfcf=pf, ceiling=ceil, own_e=own_e, soma_e=soma_e)
    pr(f"{s}: FCF before renewal ${lk:.1f}m, renewal ${ren:.1f}m, FCF_norm ${fn:.1f}m = NOK {nk(fn):.2f}; P/FCF {pf:.1f}x vs ceiling {ceil:.1f}x; own mc EBITDA {own_e:.1f}, SOMA mc fleet EBITDA {soma_e:.1f}")
out["rule3"] = rule3

# exit P/E (V_T / FCF_norm), accounting P/E approx, P/B, buyer's return
xc = {}
for s in m.SC:
    r = R[s]; fn = rule3[s]["fcf_norm"]
    pe = r["VT"] / fn if fn > 0 else float("inf")
    # accounting earnings at mid-cycle: own mc EBITDA - own D&A (~$22m) - interest + stake x (SOMA mc EBITDA - D&A 92 - interest - tax)
    O = I["soff"]
    acc = (rule3[s]["own_e"] - 22.0 - O["r_debt"] * max(r["nibd_T"], 0)
           + I["stake"] * (rule3[s]["soma_e"] * (1 - I["soma"]["tax"]) - 92.0 - I["soma"]["r_int"] * r["soma"]["nibd_T"]) + 6.0)
    pe_acc = r["VT"] / acc if acc > 0 else float("inf")
    # book at exit: 511 (30 Sep, ex NCI) + window NI - dividends declared
    ni = 0.0
    for p in m.PER:
        y = m.YRS[p]; row = r["rows"][p]; so = r["soma"]["rows"][p]
        own_ni = row["ebitda"] - (22.0 * y) - row["interest"]
        soma_ni = so["ebitda"] - so["tax"] - 92.0 * y - so["interest"]
        ni += own_ni + I["stake"] * soma_ni + 6.0 * y
    book_T = 511.0 + ni - sum(r["decl"][p] for p in m.PER)
    pb = r["VT"] / book_T
    # buyer's implied return
    a = r["assets"]; st_ = r["soma_T"]
    vessels = I["stake"] * (st_["fleet"] + st_["prem"] + st_["signed"] + st_["tail"]) + a["mx"] + a["mx_sig"] + a["sup"] + a["car"] + a["car_tail"] + a["ahts"]
    other = a["nisa"] + a["omega"] + a["ni2"]
    earn = 0.08 * vessels + I["soff"]["plat"][s][3] + 0.08 * other
    debt_cost = 0.075 * (I["stake"] * r["soma"]["nibd_T"] + max(r["nibd_T"], 0)) - 0.03 * max(-r["nibd_T"], 0)
    br_ = (earn - debt_cost) / r["VT"]
    xc[s] = dict(pe=pe, pe_acc=pe_acc, pb=pb, book_T=book_T, buyer=br_)
    pr(f"{s}: exit P/E (FCF_norm) {pe:.1f}x; on accounting earnings {pe_acc:.1f}x; P/B {pb:.2f} (book ${book_T:.0f}m); buyer's return {br_*100:.1f}%")
out["xcheck"] = xc

# ---------------------------------------------------------------- growth capex test
pr("\n== Growth capex")
O = I["soff"]; mg = m.margins(I, "Base")
mx_oct27 = O["max_spec"] * mg["C"] * m.ann(0.08, 25 - (2027.77 - O["max_built"]))
roic = O["max_spec"] * mg["C"] / O["max_loan"]
pr(f"Maximus: price $125m (Oct 2027); Base mid-cycle margin ${O['max_spec']*mg['C']:.1f}m/yr -> ROIC_g {roic*100:.0f}% pre-tax on price; "
   f"value at delivery ${mx_oct27:.0f}m (+${mx_oct27-125:.0f}m); at T ${R['Base']['assets']['mx']:.0f}m")
for s in m.SC:
    mgs = m.margins(I, s)
    v = O["max_spec"] * mgs["C"] * m.ann(0.08, 25 - (2027.77 - O["max_built"]))
    pr(f"  {s}: value at delivery ${v:.0f}m vs $125m; at T ${R[s]['assets']['mx']:.0f}m")
ni2_paid = O["ni2_paid0"] + sum(O["ni2"].values())
pr(f"NI2 equity in the horizon ${ni2_paid:.1f}m; value at T = paid x {O['ni2_T']}")
out["growth"] = dict(mx_oct27=mx_oct27, roic=roic, ni2=ni2_paid)

# ---------------------------------------------------------------- near term
pr("\n== Near term")
rb = R["Base"]
pr("Q4-26 SOFF op adj EBITDA (quarter) $14m; Dec stub flows:", {k: round(v, 2) for k, v in rb["rows"]["Q4-26"].items() if isinstance(v, float)})
pr("SOMA Q4-26:", {k: round(v, 1) for k, v in rb["soma"]["rows"]["Q4-26"].items() if isinstance(v, float)})
pr("SOFF Q4-26 dividend declared $m", round(rb["decl"]["Q4-26"], 1), "= $/sh", round(rb["decl"]["Q4-26"] / SH, 3), "NOK", round(nk(rb["decl"]["Q4-26"]), 2))
pr("SOMA NIBD at val", round(m.soma_nibd_at_val(I), 1))

json.dump(out, open("results.json", "w"), indent=1, default=str)
pr("\nwritten results.json")
