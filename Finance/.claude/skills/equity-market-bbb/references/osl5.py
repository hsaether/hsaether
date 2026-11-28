# Oslo, 28 Nov 2026 weekly update (skill 2026-11-28.1: energy block split into oil and gas). Price 27 Nov close (OSEBX 2,073.15); consensus Yahoo
# 28 Nov (bottomup3.py; CY27 sample P/E 11.234 at the Norges Bank 27 Nov fixings USD/NOK 9.7518, EUR/NOK 10.685, I-44 110.74 = the FX basis);
# block shares of CY27 consensus earnings E .465 F .212 O .323; payout per block (latest declared dividend annualised / trailing EPS, 27 Nov) E .57 F .64 O .50.
# Oil BBB 28 Nov: Brent Base 80 / 73 / 72 (mid-cycle 70), Bear 65 / 60 / 60 (60); TTF Base 64 / 37 / 28 (26), Bear 45 / 26 / 21 (20), Bull 100 / 60 / 40 (32).
# Energy block = (1 - g) x oil part (Brent - 30) / (B_cons - 30) + g x gas part (TTF - 16) / (G_cons - 16); g = .285 (European gas share of the block's
# CY27 consensus earnings: Equinor .44, Aker BP .12, Var .40 [A]); B_cons 77.2, G_cons 54.8 from Aker BP and Equinor jointly (bottomup3.py) [A].
# c = $30/boe for both (16 EUR/MWh at EUR/USD 1.0957). Subsea7 and Frontline stay on the oil part (no own lag modelled).
# HY BBB 28 Nov: NIBOR Base 4.80 / 4.79 / 4.49 / 4.31; HY market Base window 7.3%; E / R 0.254. F Base 2028-29 .99 / .99 -> .97 / .97 [A] (bank NII, ~0.06 per pp).
# Switch: py -I osl5.py OILONLY reruns the 20 Nov rule (all of E on Brent, B_cons 80.5 from Equinor alone) at today's inputs.
import sys
OILONLY = 'OILONLY' in sys.argv
STUB = 34/365; T = STUB+3; FEE = 0.20; K = 0.12
NIB = (4.80, 4.79, 4.49, 4.31)
nibw = ((1+NIB[0]/100)**STUB*(1+NIB[1]/100)*(1+NIB[2]/100)*(1+NIB[3]/100))**(1/T)-1
SC = ["Bear", "Base", "Bull"]
LEV = 2073.15
PE27 = 11.234; E27 = 100/PE27; P0 = 100.0
USD_NOW = 1.0; I44_NOW = 1.0
w = {"E": 0.465, "F": 0.212, "O": 0.323}
PAY = {"E": 0.57, "F": 0.64, "O": 0.50}
C_E = 0.80
G = 0.0 if OILONLY else 0.285
BC = (80.5 if OILONLY else 77.2) - 30.0; GCONS = 54.8; CG = 16.0
OIL = {"Bear": (65, 60, 60, 60), "Base": (80, 73, 72, 70), "Bull": (80, 73, 72, 70)}
GASP = {"Bear": (45, 26, 21, 20), "Base": (64, 37, 28, 26), "Bull": (64, 37, 28, 26)}
STUB_Y = (w["E"]*C_E+w["F"]*PAY["F"]+w["O"]*PAY["O"])/PE27     # stub cash yield = cash conversion x CY27 E/P [A]


def irr(fl):
    lo, hi = -0.9, 1.0
    for _ in range(200):
        m = (lo+hi)/2; v = sum(c/(1+m)**t for t, c in fl); lo, hi = (m, hi) if v > 0 else (lo, m)
    return m


def emult(oil, gas, g=None, cg=CG):
    g = G if g is None else g
    return [(1-g)*(b-30)/BC + g*(x-cg)/(GCONS-cg) for b, x in zip(oil, gas)]


def blocks(dB=0, dB_bear=0, dG=0, g=None, cg=CG, oil=None, gas=None):
    o = dict(OIL); gs = dict(GASP)
    if oil: o.update(oil)
    if gas: gs.update(gas)
    ob = {s: [b+(dB_bear if s == "Bear" else dB) for b in o[s]] for s in SC}
    gb = {s: [x+(0 if s == "Bear" else dG) for x in gs[s]] for s in SC}
    return {"Bear": {"E": emult(ob["Bear"], gb["Bear"], g, cg), "F": [.85, .80, .88, .90], "O": [.85, .85, .93, 1.00]},
            "Base": {"E": emult(ob["Base"], gb["Base"], g, cg), "F": [.98, .97, .97, .93], "O": [.97, 1.02, 1.07, 1.10]},
            "Bull": {"E": emult(ob["Bull"], gb["Bull"], g, cg), "F": [1.00, 1.03, 1.05, 1.02], "O": [1.00, 1.08, 1.15, 1.19]}}


USDP = {"Bear": [1.12, 1.09, 1.09, 1.09], "Base": [1, 1, 1, 1], "Bull": [0.97]*4}
I44P = {"Bear": [1.08, 1.06, 1.06, 1.06], "Base": [1, 1, 1, 1], "Bull": [0.98]*4}
PE = {"Bear": [10.5]*3, "Base": [11.7, 11.6, 11.5], "Bull": [12.0, 12.3, 12.5]}


def run(dp=0.0, dB=0, dB_bear=0, dG=0, g=None, cg=CG, vm=1.0, fxs=None, c_e=C_E, pay=None, struct=False, bl=None):
    bl = bl or blocks(dB, dB_bear, dG, g, cg); pay = pay or PAY; out = {}
    if struct: bl = {s: {b: [v[3]]*4 for b, v in x.items()} for s, x in bl.items()}
    for s in SC:
        up = fxs if (fxs and s == "Base") else USDP[s]; ip = fxs if (fxs and s == "Base") else I44P[s]
        fx = {"E": [USD_NOW*up[i] for i in range(4)], "F": [1]*4, "O": [0.5+0.5*I44_NOW*ip[i] for i in range(4)]}
        eb = {b: [w[b]*bl[s][b][i]*fx[b][i]*E27 for i in range(4)] for b in w}
        eps = [sum(eb[b][i] for b in w) for i in range(4)]
        D = [sum(pay[b]*eb[b][k] for b in w) for k in range(3)]
        cum = 0.0; V = []
        for k in range(3):
            cum += (c_e-pay["E"])*eb["E"][k]
            V.append(vm*(PE[s][k]*eps[k+1]+cum))
        P = P0*(1+dp); Dst = P0*STUB_Y*STUB
        r = []; prev = P
        for k in range(3): r.append((D[k]+V[k])/prev-1); prev = V[k]
        fl = [(0, -P), (STUB, Dst)]+[(STUB+k+0.5, D[k]) for k in range(3)]+[(T, V[2])]
        out[s] = dict(irr=irr(fl), r=r, stub=Dst/P, V=V, D=D, Dst=Dst, VT=V[2], cash=cum*vm, sumD=Dst+sum(D), eb=eb,
                      Pk=sum(c/(1+K)**t for t, c in fl[1:]), eps=[e/E27*100 for e in eps], epsu=eps, P=P)
    return out


def er(o): E = (o["Base"]["irr"]-nibw)*100-FEE; R = (o["Base"]["r"][0]-o["Bear"]["r"][0])*100; return E, R, E/R


def solve(fn, tgt, lo=-0.6, hi=0.6):
    for _ in range(80):
        m = (lo+hi)/2
        if fn(m) > tgt: lo = m
        else: hi = m
    return m


PB0 = 2.46*LEV/2144.97; FPE0 = 12.51*LEV/2144.97
if __name__ == "__main__":
    print(f"{'OIL-ONLY rule' if OILONLY else 'SPLIT'}: stub {STUB*365:.0f} d, NIBOR window {nibw*100:.2f}, stub cash yield {STUB_Y*100:.2f}% a year")
    bl = blocks()
    for s in SC: print(f" {s} E mult {[round(v,3) for v in bl[s]['E']]}  oil-part {[round((b-30)/BC,3) for b in OIL[s]]} gas-part {[round((x-CG)/(GCONS-CG),3) for x in GASP[s]]}")
    o = run()
    for s in SC:
        x = o[s]; P = x["P"]
        print(f"{s}: IRR {x['irr']*100:.2f} r {[round(v*100,1) for v in x['r']]} stub {x['stub']*100:.2f} EPS {[round(v,1) for v in x['eps']]} "
              f"sumD {x['sumD']/P*100:.1f} VT {x['VT']/P*100:.1f} (cash {x['cash']/P*100:.1f}) Pk {x['Pk']:.1f} MoS {x['Pk']/P-1:+.1%} kept {(x['sumD']+x['VT'])/P-1:+.1%} "
              f"payout27 {x['D'][0]/x['epsu'][0]:.3f} cash yld27 {x['D'][0]/P*100:.2f}")
        g = (x["VT"]/P)**(1/T)-1; d = x["sumD"]/T/P
        eg = (x["eps"][3]/100)**(1/T)-1; rr = (PE[s][2]/(P/E27))**(1/T)-1; cgr = (x["VT"]/(PE[s][2]*x["epsu"][3]))**(1/T)-1
        print(f"   split: d {d*100:.2f} g {g*100:.2f} = EPS {eg*100:.2f} re-rating {rr*100:.2f} retained cash {cgr*100:.2f}; c {(x['irr']-d-g)*100:.2f}")
        sh = {b: x["eb"][b][3]/x["epsu"][3] for b in w}; conv = sh["E"]*C_E+sh["F"]*PAY["F"]+sh["O"]*PAY["O"]
        gr = sh["E"]*0.02+sh["F"]*0.035+sh["O"]*0.045+{"Bear": -0.015, "Base": 0, "Bull": 0.0075}[s]
        print(f"   normalised 2030 shares E {sh['E']:.2f} F {sh['F']:.2f} O {sh['O']:.2f}; cash conversion {conv:.3f}; MC P/E {PE[s][2]}; cash yield {conv/PE[s][2]*100:.2f}; growth {gr*100:.2f}; mid-cycle return {(conv/PE[s][2]+gr)*100:.2f}"
              f"; implied return on retained {gr/(1-conv)*100:.1f}%")
    E, R, r = er(o); print(f"E {E:.2f} R {R:.1f} E/R {r:.3f} nibw {nibw*100:.2f}  P/E now on CY27 {P0/E27:.2f}  P/B now {PB0:.3f}  MSCI fwd now {FPE0:.2f}")
    st = run(struct=True); print("structural IRR:", {s: round(st[s]['irr']*100, 2) for s in SC}, " cyclical:", {s: round((o[s]['irr']-st[s]['irr'])*100, 2) for s in SC})
    print("sens Brent -10/+10 (Base, Bull; gas unchanged):", [round(run(dB=d)['Base']['irr']*100, 2) for d in (-10, 10)])
    if not OILONLY:
        print("sens TTF -10/+10 EUR (Base, Bull):", [round(run(dG=d)['Base']['irr']*100, 2) for d in (-10, 10)])
        print("sens gas share .20 / .35:", [round(run(g=gg)['Base']['irr']*100, 2) for gg in (0.20, 0.35)])
        print("sens gas c 10 / 20 EUR:", [round(run(cg=c)['Base']['irr']*100, 2) for c in (10.0, 20.0)])
    print("sens all values x0.9 / x1.1:", [round(run(vm=m)['Base']['irr']*100, 2) for m in (0.9, 1.1)])
    print("sens P/E path -1/+1:", end=" ")
    sv = {k: list(v) for k, v in PE.items()}
    for d in (-1, 1):
        for s in SC: PE[s] = [x+d for x in sv[s]]
        print(round(run()['Base']['irr']*100, 2), end=" ")
    for s in SC: PE[s] = sv[s]
    print()
    print("sens NOK -10% / +10% by 2029 (Base):", [round(run(fxs=f)['Base']['irr']*100, 2) for f in ([1.033, 1.067, 1.10, 1.10], [0.967, 0.933, 0.90, 0.90])])
    print("energy c = payout:", round(run(c_e=PAY['E'])['Base']['irr']*100, 2), " c = 1.0:", round(run(c_e=1.0)['Base']['irr']*100, 2))
    for lab, fn, tgt in [("E/R=0.254", lambda p: er(run(dp=p))[2], 0.254), ("E/R=0.216 (Bear as shock)", lambda p: er(run(dp=p))[2], 0.216), ("Base=12%", lambda p: run(dp=p)['Base']['irr'], 0.12),
                         ("Base=7.3% (HY market Base, hy-market-bbb 28 Nov)", lambda p: run(dp=p)['Base']['irr'], 0.073)]:
        p = solve(fn, tgt); print(f"trigger {lab}: {p*100:+.1f}% -> {LEV*(1+p):.0f}  P/B {PB0*(1+p):.2f}  fwd P/E (MSCI basis) {FPE0*(1+p):.1f}  CY27 P/E {PE27*(1+p):.1f}")
    t1 = solve(lambda q: er(run(dp=q))[2], 0.254)
    for d in (-10, 10):
        p1 = solve(lambda q: er(run(dp=q, dB=d))[2], 0.254); p2 = solve(lambda q: er(run(dp=q, dB=d, dB_bear=d))[2], 0.254)
        print(f" trigger1 at Brent {d:+d}: Base+Bull only {LEV*(1+p1):.0f} ({(1+p1)/(1+t1)-1:+.1%}); all scenarios {LEV*(1+p2):.0f} ({(1+p2)/(1+t1)-1:+.1%})")
    for s in SC:
        x = o[s]; e26 = E27/(1-0.092); B = x["P"]/PB0 + e26*STUB - x["Dst"]; roe = []
        for k in range(3): roe.append(x["epsu"][k]/B); B += x["epsu"][k]-x["D"][k]
        print(f" {s}: P/B now {PB0:.2f} ROE path {[round(v*100,1) for v in roe]} 2030 ROE {x['epsu'][3]/B*100:.1f}% exit P/B {x['VT']/B:.2f}  exit P/E {PE[s][2]}")
    for s in SC: print(f" gap {s}: E {bl[s]['E'][2]/bl[s]['E'][3]-1:+.1%} F {bl[s]['F'][2]/bl[s]['F'][3]-1:+.1%}")
    # oil side case (oil Bull 118 / 102 / 90 / 82 with gas Bull 100 / 60 / 40 / 32), Year 1: O block -7%, P/E 11.0, NOK flat
    sb = blocks(oil={"Base": (118, 102, 90, 82)}, gas={"Base": (100, 60, 40, 32)}); sb["Base"]["O"] = [.90, .95, 1.0, 1.05]
    PE["Base"] = [11.0, 11.0, 11.0]; so = run(bl=sb); PE["Base"] = sv["Base"]
    print(f" side case (oil and gas Bull) Oslo 2027: {so['Base']['r'][0]*100:.1f}%  E mult 2027 {sb['Base']['E'][0]:.2f}")
