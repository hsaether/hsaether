"""Vår Energi (VAR) IAF run - document figures for docs/var-analysis.md v1.3 (3 Dec 2026).
Run from this folder:  py var_run.py      (prints all tables; writes results.json beside it)
Inputs: oil-market-bbb 28 Nov (Brent and TTF paths), equity-market-bbb 28 Nov (Oslo exit P/E, P/B, NOK path).
v1.3: V_T = Oslo exit P/E x FCF_norm (var_model.VT_METHOD = "pe"); the asset NAV (v1.2 V_T), Oslo P/B x book and
the run-off NAV are cross-checks.
"""
import json
import var_model as vm
from var_model import (run, irr_pk, per_share_flows, xirr, VAL, EXIT, P_NOK, USDNOK, K, SHARES,
                       BLOCKS, ASSET_R, PER, BRENT, TTF, BRENT_MID, TTF_MID, EXIT_PE, PP_NET, Q3DIV)

T = (EXIT - VAL).days / 365
NOKPATH = {"Bear": lambda y: 1.12 if y <= 2027 else 1.09, "Bull": lambda y: .97,
           "Base": lambda y: 1.0}
OSLO_PB = {"Bear": 1.43, "Base": 1.71, "Bull": 1.92}      # equity-market-bbb 28 Nov (gas split)
OSLO_R = {"Bear": .080, "Base": .089, "Bull": .092}
NK = lambda usd_m, res: usd_m / res["shares"] * USDNOK     # $m -> NOK/share


def pv(flows, r, t0=VAL):
    return sum(cf / (1 + r) ** ((d - t0).days / 365) for d, cf in flows)


def book_exit(res):
    book = 157 + PP_NET + 248.4 * P_NOK / USDNOK
    for r in res["rows"]:
        pbt = r["ebitdax"] - r["dda"] - r["expl"] - r["interest"]
        book += pbt - (r["tax_acc"] + r["tax_dk"]) - r["hybrid"] - r["decl"]
    return NK(book, res)


def with_vt(f, vt):
    g = list(f[:-1]) + [(EXIT, max(vt, 0.0))]
    return xirr([(VAL, -P_NOK)] + g), pv(g, K), g


def mid_realised(bm, tm):
    q = rq = 0.0
    for k_, p in BLOCKS.items():
        q0 = p["kboe"][6] * .365
        q += q0; rq += q0 * vm.mid_margin(k_, p, bm, tm)[0]
    return rq / q


R = {}
for sc in ("Bear", "Base", "Bull"):
    res = run(sc)
    irr, pk, f = irr_pk(res)
    st = run(sc, mid_from_2027=True)
    irr_s, pk_s, f_s = irr_pk(st)
    irr_nok = irr_pk(res, fx=NOKPATH[sc])[0]
    nt = run(sc, use_tail=False); irr_nt, pk_nt, _ = irr_pk(nt)
    sumD = sum(cf for d, cf in f[:-1]); VT = f[-1][1]
    d_ = sumD / T / P_NOK
    g_ = (VT / P_NOK) ** (1 / T) - 1 if VT > 0 else None
    nav0 = pv(f_s, ASSET_R)                       # value today of the structural run (P/E exit), at 8%
    rer = (nav0 / P_NOK) ** (1 / T) - 1
    navg = (VT / nav0) ** (1 / T) - 1 if VT > 0 else None
    sumD_s = sum(cf for d, cf in f_s[:-1]); VT_s = f_s[-1][1]
    d_s = sumD_s / T / P_NOK
    g_s = (VT_s / P_NOK) ** (1 / T) - 1 if VT_s > 0 else None
    fcfn = NK(res["fcfn"], res)
    book = book_exit(res)
    # cross-checks
    nav = run(sc, vt_method="nav"); i_nav, p_nav, f_nav = irr_pk(nav)
    i_pb, p_pb, _ = with_vt(f, OSLO_PB[sc] * book)
    ro = run(sc, vt_method="nav", exit_method="runoff"); i_ro, p_ro, f_ro = irr_pk(ro)
    R[sc] = dict(res=res, f=f, irr=irr, pk=pk, irr_nok=irr_nok, irr_s=irr_s, pk_s=pk_s, irr_nt=irr_nt,
                 pk_nt=pk_nt, sumD=sumD, VT=VT, d=d_, g=g_, nav0=nav0, rer=rer, navg=navg,
                 cyc=irr - irr_s, dd=d_ - d_s, dg=(g_ - g_s) if (g_ is not None and g_s is not None) else None,
                 fcfn=fcfn, book=book, sumD_s=sumD_s, VT_s=VT_s,
                 nav=dict(irr=i_nav, pk=p_nav, VT=f_nav[-1][1], raw=nav["vt_raw"] * USDNOK, ev=nav["ev_exit"]),
                 pb=dict(irr=i_pb, pk=p_pb, VT=OSLO_PB[sc] * book),
                 ro=dict(irr=i_ro, pk=p_ro, VT=f_ro[-1][1], raw=ro["vt_raw"] * USDNOK),
                 maxlev=max(r["lev"] for r in res["rows"]), maxN=max(r["N"] for r in res["rows"]))

pc = lambda x: "n/m" if x is None else f"{x*100:.1f}%"
print(f"T = {T:.3f} y; P = NOK {P_NOK}; USD/NOK {USDNOK}; shares pro forma {SHARES:,.1f}m; V_T method {vm.VT_METHOD}")
print("\n== Decision and results ==")
for sc in ("Bear", "Base", "Bull"):
    x = R[sc]; res = x["res"]
    ceil = x["irr"] / K ** 2
    print(f"{sc}: IRR {pc(x['irr'])} | NOK path {pc(x['irr_nok'])} | V_T {x['VT']:.2f} (before floor {res['vt_raw']*USDNOK:.2f}) "
          f"= P/E {res['pe']} x FCF_norm {x['fcfn']:.3f} + tail {NK(res['tail_add'], res):.2f} | P_k {x['pk']:.2f} "
          f"MoS {(x['pk']/P_NOK-1)*100:+.1f}% | sumD {x['sumD']:.2f} | sumD+VT {x['sumD']+x['VT']:.2f} ({(x['sumD']+x['VT'])/P_NOK*100-100:+.0f}%)")
    print(f"   d {pc(x['d'])} g {pc(x['g'])} c {pc(None if x['g'] is None else x['irr']-x['d']-x['g'])} | NAV0 {x['nav0']:.2f} "
          f"P/NAV0 {P_NOK/x['nav0']:.2f} re-rating {pc(x['rer'])} NAV growth {pc(x['navg'])} | structural {pc(x['irr_s'])} "
          f"(P_k {x['pk_s']:.2f}) cyclical {x['cyc']*100:+.1f}pp (dd {x['dd']*100:+.1f}, dg {'n/m' if x['dg'] is None else f'{x[chr(100)+chr(103)]*100:+.1f}'})")
    print(f"   no tail: IRR {pc(x['irr_nt'])} P_k {x['pk_nt']:.2f} | P/FCFn {P_NOK/x['fcfn']:.1f}x vs ceiling "
          f"{'n/m' if ceil <= 0 else f'{ceil:.1f}x'} | exit P/B {x['VT']/x['book']:.2f} (book {x['book']:.2f}) "
          f"| max NIBD/EBITDAX {x['maxlev']:.2f}, max NIBD ${x['maxN']:,.0f}m")
    print(f"   FCF_norm $m: unlevered {res['unlev']:,.0f} (incl. synergy run-rate {res['syn']*ASSET_R/(1+ASSET_R)**.5:.0f}) "
          f"- interest {.055*res['N_exit']*.78:,.0f} (5.5% x NIBD {res['N_exit']:,.0f} x 0.78) - hybrid 105 = {res['fcfn']:,.0f}")
    print(f"   cross-checks: NAV (v1.2 V_T) V_T {x['nav']['VT']:.2f} (raw {x['nav']['raw']:.2f}, EV {x['nav']['ev']:,.0f}) IRR {pc(x['nav']['irr'])} "
          f"P_k {x['nav']['pk']:.2f} | P/B {OSLO_PB[sc]} x book: V_T {x['pb']['VT']:.2f} IRR {pc(x['pb']['irr'])} P_k {x['pb']['pk']:.2f} "
          f"| run-off NAV: V_T {x['ro']['VT']:.2f} (raw {x['ro']['raw']:.2f}) IRR {pc(x['ro']['irr'])} P_k {x['ro']['pk']:.2f}")
    ev_pe = res["eq_pe"] + res["N_exit"] + res["hybrid"]
    print(f"   implied EV at exit (equity + NIBD + hybrid) ${ev_pe:,.0f}m; debt+hybrid share {(res['N_exit']+res['hybrid'])/ev_pe*100:.0f}%; "
          f"buyer's equity yield FCF_norm/V_T {res['fcfn']/res['eq_pe']*100 if res['eq_pe']>0 else 0:.1f}%")
nav_mkt = pv(per_share_flows(run("Base")), ASSET_R)
print(f"Value at today's marks (Base flows incl. P/E exit, 8%): {nav_mkt:.2f} (P/value {P_NOK/nav_mkt:.2f})")
dates = {}
for sc, w in (("Bear", .25), ("Base", .5), ("Bull", .25)):
    for d, cf in R[sc]["f"]:
        dates[d] = dates.get(d, 0) + w * cf
print(f"Scenario-weighted reference (convention): IRR {xirr([(VAL, -P_NOK)] + sorted(dates.items()))*100:.1f}%")
print(f"Share of Bull priced: {(P_NOK - R['Base']['pk']) / (R['Bull']['pk'] - R['Base']['pk'])*100:.0f}%")

print("\n== Deal fails (COP does not complete; placement and BlueNord stand; no COP synergies) ==")
DF = {}
for sc in ("Bear", "Base", "Bull"):
    r = run(sc, cop_close=False); i, p, f = irr_pk(r)
    rn = run(sc, cop_close=False, vt_method="nav"); i_n, p_n, f_n = irr_pk(rn)
    sD = sum(cf for d, cf in f[:-1])
    DF[sc] = dict(irr=i, pk=p, VT=f[-1][1], sumD=sD, N=NK(r["N_exit"], r), fcfn=NK(r["fcfn"], r),
                  maxlev=max(x["lev"] for x in r["rows"]), mfcf=NK(sum(x["mfcf"] for x in r["rows"]), r))
    print(f" {sc}: IRR {pc(i)} P_k {p:.2f} MoS {(p/P_NOK-1)*100:+.1f}% V_T {f[-1][1]:.2f} (FCF_norm {DF[sc]['fcfn']:.3f}) "
          f"sumD {sD:.2f} sumD+VT {sD+f[-1][1]:.2f} ({(sD+f[-1][1])/P_NOK*100-100:+.0f}%) cum MFCF {DF[sc]['mfcf']:.2f} "
          f"NIBD/sh exit {DF[sc]['N']:.2f} max lev {DF[sc]['maxlev']:.2f} | NAV method: IRR {pc(i_n)} P_k {p_n:.2f} V_T {f_n[-1][1]:.2f}")
b, d0 = R["Base"], DF["Base"]
print(f" COP deal cost in hurdle terms (Base): P_k {d0['pk']:.2f} -> {b['pk']:.2f} = {b['pk']-d0['pk']:+.2f} ({(b['pk']-d0['pk'])/P_NOK*100:+.1f}% of P); "
      f"IRR {(b['irr']-d0['irr'])*100:+.1f} pp")

print("\n== Period tables (USD m; NOK/share at spot on pro forma shares; independent of the V_T method) ==")
for sc in ("Base", "Bear", "Bull"):
    res = R[sc]["res"]; ps = USDNOK / res["shares"]
    print(sc)
    for r in res["rows"]:
        print(f" {r['lab']:6} prod {r['prod']:6.1f} Brent {r['brent']:5.1f} TTF {r['ttf']:5.1f} rev {r['rev']:6.0f} EBITDAX {r['ebitdax']:6.0f} "
              f"({r['ebitdax']*ps:5.2f}) int {r['interest']:4.0f} (avg NIBD {r['N_avg']:,.0f}) tax paid {r['tax_nor_paid']+r['tax_dk']:6.0f} "
              f"CFFO {r['cffo']:6.0f} MFCF {r['mfcf']:6.0f} ({r['mfcf']*ps:5.2f}) decl {r['decl']:5.0f} paid {r['div_paid']:5.0f} "
              f"NIBD {r['N']:6.0f} ({r['N']*ps:5.2f}) lev {r['lev']:.2f}")
    print("  D_t:", ", ".join(f"{d.isoformat()} {cf/res['shares']*USDNOK:.2f}" for d, cf in res["divs"]))

print("\n== Year-end path (NOK/share; V_t = 8% PV of remaining flows incl. the P/E exit) ==")
ends = [(2026, PER[0][2]), (2027, PER[4][2]), (2028, PER[5][2]), (2029, PER[6][2])]
for sc in ("Bear", "Base", "Bull"):
    f = R[sc]["f"]; prevV = P_NOK; line = []
    for y, e in ends:
        src = R["Base"]["f"] if y == 2026 else f
        Vt = f[-1][1] if y == 2029 else max(pv([(d, cf) for d, cf in src if d > e], ASSET_R, e), 0)
        Dy = sum(cf for d, cf in f[:-1] if d.year == y)
        rt = (Dy + Vt - prevV) / prevV
        upto = [(d, cf) for d, cf in f[:-1] if d <= e] + [(e, Vt)]
        it = xirr([(VAL, -P_NOK)] + upto) if y > 2026 else None
        line.append(f"{y}: D {Dy:.2f} V {Vt:.2f} r {rt*100:+.1f}% IRR {pc(it)}")
        prevV = Vt
    print(sc, " | ".join(line))

print("\n== Driver breakdown (one at a time from Base; COP floor on in every step) ==")
for sc in ("Bear", "Bull"):
    vm.BRENT["X"], vm.TTF["X"] = list(BRENT[sc]), list(TTF[sc])
    vm.BRENT_MID["X"], vm.TTF_MID["X"] = BRENT_MID["Base"], TTF_MID["Base"]
    i1, p1, _ = irr_pk(run("X", use_tail=False, exit_pe=EXIT_PE["Base"]))
    vm.BRENT_MID["X"], vm.TTF_MID["X"] = BRENT_MID[sc], TTF_MID[sc]
    i2, p2, _ = irr_pk(run("X", use_tail=False, exit_pe=EXIT_PE["Base"]))
    i3, p3, _ = irr_pk(run("X", use_tail=False, exit_pe=EXIT_PE[sc]))
    i4, p4, _ = irr_pk(run(sc))
    print(f" {sc}: 1 window paths {pc(i1)} P_k {p1:.2f} | 2 + mid-cycle FCF_norm at exit {pc(i2)} P_k {p2:.2f} | "
          f"3 + exit P/E {EXIT_PE[sc]} {pc(i3)} P_k {p3:.2f} | 4 + Bear refinancing / Bull tail {pc(i4)} P_k {p4:.2f}")
for sc in ("Bear", "Base", "Bull"):
    a = irr_pk(run(sc)); b_ = irr_pk(run(sc, cop_floor=False))
    print(f" COP floor value {sc}: IRR {(a[0]-b_[0])*100:+.2f} pp, P_k {a[1]-b_[1]:+.2f}")

print("\n== Base return bridge (NOK/share) ==")
b = R["Base"]
print(f" P {P_NOK} -> NAV_0 {b['nav0']:.2f} (gap {b['nav0']-P_NOK:+.2f}); dividends {b['sumD']:.2f}; V_T - NAV_0 {b['VT']-b['nav0']:+.2f}; "
      f"sum D + V_T {b['sumD']+b['VT']:.2f}")
print(f" structural run: sum D {b['sumD_s']:.2f}, V_T {b['VT_s']:.2f}; cycle in the window adds {b['sumD']-b['sumD_s']:+.2f} in D and "
      f"{b['VT']-b['VT_s']:+.2f} in V_T")
print(f" V_T = 11.5 x FCF_norm {b['fcfn']:.3f}; FCF_norm per share = unlevered {NK(b['res']['unlev'], b['res']):.2f} - interest "
      f"{NK(.055*b['res']['N_exit']*.78, b['res']):.2f} - hybrid {NK(105, b['res']):.2f}")

print("\n== Sensitivities (Base unless stated) ==")
sens = [("Synergies full ($850m)", dict(synergy=850)), ("Synergies none", dict(synergy=0)),
        ("Exit P/E 10.5 (Bear multiple)", dict(exit_pe=10.5)), ("Exit P/E 12.5 (Bull multiple)", dict(exit_pe=12.5)),
        ("FCF_norm with the 2% carry on $7.9bn gross bonds", dict(carry_exit=True)),
        ("Brent mid-cycle 75 (+5)", dict(brent_mid=75)), ("Brent mid-cycle 65 (-5)", dict(brent_mid=65)),
        ("TTF mid-cycle 31 (+5)", dict(ttf_mid=31)), ("TTF mid-cycle 21 (-5)", dict(ttf_mid=21)),
        ("COP gas floor off", dict(cop_floor=False)),
        ("Payout 40% of CFFO", dict(payout=.40)), ("Q4-26 dividend scaled for the placement ($491m)", dict(q4div=491)),
        ("COP capex x1.3", dict(cop_capex_mult=1.3)), ("BlueNord does not close", dict(bn_close=False)),
        ("Gas paths x0.8 from 2027", dict(gas_scale=.8)), ("Gas paths x1.2 from 2027", dict(gas_scale=1.2)),
        ("NAV method (v1.2 V_T: EV at 8% - NIBD - hybrid - tax payable)", dict(vt_method="nav")),
        ("Run-off reserve NAV at exit (2P + 50% 2C)", dict(exit_method="runoff", vt_method="nav"))]
for lab, kw in sens:
    r = run("Base", **kw); i, p, _ = irr_pk(r)
    print(f" {lab}: IRR {pc(i)} P_k {p:.2f} MoS {(p/P_NOK-1)*100:+.1f}% V_T {r['vt_usd']*USDNOK:.2f} (before floor {r['vt_raw']*USDNOK:.2f}) "
          f"FCF_norm {NK(r['fcfn'], r):.3f}")
for k_ in (.10, .13):
    print(f" k {k_*100:.0f}%: P_k {pv(R['Base']['f'], k_):.2f} MoS {(pv(R['Base']['f'], k_)/P_NOK-1)*100:+.1f}%")
sB = {k: list(v) for k, v in vm.BRENT.items()}
sT = {k: list(v) for k, v in vm.TTF.items()}
vm.BRENT["Base"] = [sB["Base"][0]] + [x + 5 for x in sB["Base"][1:5]] + sB["Base"][5:]
i, p, _ = irr_pk(run("Base")); print(f" Turn call: Brent 2027 +$5 (50%): IRR {pc(i)} P_k {p:.2f} MoS {(p/P_NOK-1)*100:+.1f}%")
vm.BRENT["Base"] = sB["Base"][:5] + [x - 5 for x in sB["Base"][5:]]
i, p, _ = irr_pk(run("Base")); print(f" Turn call: Brent 2028-29 -$5 (40%): IRR {pc(i)} P_k {p:.2f} MoS {(p/P_NOK-1)*100:+.1f}%")
vm.BRENT["Base"] = sB["Base"]
vm.TTF["Base"] = [sT["Base"][0]] + [x + 8 for x in sT["Base"][1:5]] + sT["Base"][5:]
i, p, _ = irr_pk(run("Base")); print(f" Turn call: TTF 2027 +EUR 8 (45%): IRR {pc(i)} P_k {p:.2f} MoS {(p/P_NOK-1)*100:+.1f}%")
vm.TTF["Base"] = sT["Base"][:5] + [31, 24]
i, p, _ = irr_pk(run("Base")); print(f" Turn call: TTF 2028-29 to 31 / 24 (40%): IRR {pc(i)} P_k {p:.2f} MoS {(p/P_NOK-1)*100:+.1f}%")
vm.TTF["Base"] = sT["Base"]

print("\n== Step 6b: what the price implies ==")


def solve(fn, lo, hi):
    for _ in range(60):
        m = (lo + hi) / 2
        if irr_pk(fn(m))[0] < K:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


BM0, TM0 = BRENT_MID["Base"], TTF_MID["Base"]
pe_k = solve(lambda x: run("Base", exit_pe=x), 1, 200)
fpr = solve(lambda x: run("Base", brent_mid=BM0 * x, ttf_mid=TM0 * x), .5, 4)
bm = solve(lambda x: run("Base", brent_mid=x), 40, 300)
tm = solve(lambda x: run("Base", ttf_mid=x), 10, 300)
rk = run("Base", brent_mid=BM0 * fpr, ttf_mid=TM0 * fpr)
print(f" Exit P/E on FCF_norm at which Base returns k: {pe_k:.1f}")
print(f" Lasting price for IRR = k: pro rata Brent ${BM0*fpr:.1f} / TTF EUR {TM0*fpr:.1f} (realised ${mid_realised(BM0*fpr, TM0*fpr):.1f}/boe; "
      f"FCF_norm {NK(rk['fcfn'], rk):.2f}, V_T {rk['vt_usd']*USDNOK:.2f}); Brent alone ${bm:.1f} (TTF 26; realised ${mid_realised(bm, TM0):.1f}); "
      f"TTF alone EUR {tm:.1f} (Brent 70; realised ${mid_realised(BM0, tm):.1f})")
for sc in ("Bear", "Base", "Bull"):
    x_ = R[sc]
    if x_["fcfn"] > 0 and x_["VT"] > 0:
        pe_ = x_["VT"] / x_["fcfn"]
        print(f" {sc}: exit P/E {pe_:.1f}: implied g at r {OSLO_R[sc]*100:.1f}% = {(OSLO_R[sc]-1/pe_)*100:+.1f}%, at r+1pp = "
              f"{(OSLO_R[sc]+.01-1/pe_)*100:+.1f}%")
print(f" Price-implied exit P/E {pe_k:.1f}: implied g at 8.9% = {(.089-1/pe_k)*100:+.1f}%, at 9.9% = {(.099-1/pe_k)*100:+.1f}%")
b29 = [r for r in R["Base"]["res"]["rows"] if r["lab"] == "2029"][0]
print(f" Payout check: 2029 dividend declared {b29['decl']/SHARES*USDNOK:.2f} NOK/sh vs FCF_norm {R['Base']['fcfn']:.2f} "
      f"({b29['decl']/SHARES*USDNOK/R['Base']['fcfn']:.1f}x); 2029 MFCF {b29['mfcf']/SHARES*USDNOK:.2f}")
for k_, p in BLOCKS.items():
    real = vm.mid_margin(k_, p, BM0, TM0)[0]
    q0 = p["kboe"][6] * .365
    cost = p["opex"][6] + (p["other"][6] + p["capex"][6] + p["expl"][6] + p["abex"][6] + p["lease"][6]) / q0
    print(f" {k_}: mid realised ${real:.1f}/boe, sustaining cost ${cost:.1f}/boe, post-tax ${(real-cost)*(1-p['tax']):.2f}/boe, "
          f"2029 {q0:.1f} mmboe")

print("\n== Value vs lasting price (Base window; exit 11.5 x FCF_norm at the lasting price, tail rule applied) ==")
for lab, bmx, tmx in (("Oil baseline mid-cycle", 70, 26), ("2028 futures", 73, 37), ("Vår impairment deck", 79, 31),
                      ("Bull mid-cycle", 82, 32), ("P_k = P", BM0 * fpr, TM0 * fpr)):
    r = run("Base", brent_mid=bmx, ttf_mid=tmx); i, p, _ = irr_pk(r)
    print(f" {lab}: Brent {bmx:.1f} / TTF {tmx:.1f}: realised ${mid_realised(bmx, tmx):.1f}/boe; FCF_norm {NK(r['fcfn'], r):.2f}; "
          f"tail {NK(r['tail_add'], r):+.2f}; V_T {r['vt_usd']*USDNOK:.2f}; P_k {p:.2f} ({(p/P_NOK-1)*100:+.1f}%); IRR {pc(i)}")

print("\n== Exit consistency (Year-3 vs mid-cycle) ==")
for sc in ("Bear", "Base", "Bull"):
    gb = (BRENT[sc][6] - BRENT_MID[sc]) / BRENT_MID[sc]; gt = (TTF[sc][6] - TTF_MID[sc]) / TTF_MID[sc]
    tail = sum(vm.exit_tail(k_, p, sc, BRENT_MID[sc], TTF_MID[sc], p["kboe"][6] * .365) for k_, p in BLOCKS.items())
    print(f" {sc}: Brent {BRENT[sc][6]} vs {BRENT_MID[sc]} ({gb*100:+.1f}%); TTF {TTF[sc][6]} vs {TTF_MID[sc]} ({gt*100:+.1f}%); "
          f"tail ${tail:,.0f}m = NOK {tail/SHARES*USDNOK:.2f}/share")

print("\n== Deal tests (Base, 8%, value at 31 Dec 2026; asset values, method-independent) ==")
res = R["Base"]["res"]
for name, cost in (("COP", 3900.0), ("BN", 1000 + 235 + 248.4 * P_NOK / USDNOK)):
    v = 0.0
    for r in res["rows"]:
        if name in r["blk"]:
            tt = (r["end"] - PER[0][2]).days / 365 - r["yrs"] / 2
            v += r["blk"][name]["posttax_cf"] / 1.08 ** tt
    v += res["nav_blocks"][name] / 1.08 ** ((EXIT - PER[0][2]).days / 365)
    print(f" {name}: value {v:,.0f} vs cost {cost:,.0f} -> {v/cost:.2f}x")

json.dump({"version": "v1.3 2026-12-03", "vt_method": vm.VT_METHOD,
           **{sc: dict(irr=R[sc]["irr"], pk=R[sc]["pk"], VT=R[sc]["VT"], sumD=R[sc]["sumD"], fcfn=R[sc]["fcfn"],
                       irr_nok=R[sc]["irr_nok"], nav0=R[sc]["nav0"],
                       nav_method=dict(irr=R[sc]["nav"]["irr"], pk=R[sc]["nav"]["pk"], VT=R[sc]["nav"]["VT"])) for sc in R},
           "deal_fails": {sc: dict(irr=DF[sc]["irr"], pk=DF[sc]["pk"], VT=DF[sc]["VT"]) for sc in DF},
           "price_implied": {"exit_pe": pe_k, "brent_mid": BM0 * fpr, "ttf_mid": TM0 * fpr,
                             "realised": mid_realised(BM0 * fpr, TM0 * fpr)}},
          open("results.json", "w"), indent=1)
