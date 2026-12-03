"""Vår Energi (VAR) - cash breakeven, docs/var-analysis.md v1.1 (added 3 Dec 2026; no valuation figure changes).
Run from this folder:  py var_cashbe.py
Net cash = CFFO (after cash tax, interest, hybrid coupon) - capex - exploration - abex - leases - policy dividend.
Policy dividend = 27.5% of the same period's CFFO (declared basis). Scenario table: as the model applies it (halved
when NIBD/EBITDAX > 1.3x); breakevens: flat 27.5% (the cover test, no halving). Deal payments (COP $2.5bn and its
$1.4bn 2026 tax) are outside net cash. Per-year breakeven: that year's Base prices scaled, every other year on Base
(so half of the year's Norwegian tax is still last year's, at Base prices). Steady state: 2029 volumes and cost
base, exit NIBD, the mid-cycle form of V_T (no lag).
"""
import var_model as vm
from var_model import run, SHARES, USDNOK, BRENT, TTF, BLOCKS, MWH_PER_BOE, EURUSD

YEARS = {2027: [1, 2, 3, 4], 2028: [5], 2029: [6]}
PAY = .275
SPEND = ("capex", "expl", "abex", "lease")


def ycash(res, y, applied=False, debt_int=False):
    rows = [res["rows"][i] for i in YEARS[y]]
    cffo = sum(r["cffo"] for r in rows)
    spend = sum(r[k] for r in rows for k in SPEND)
    div = sum(r["decl"] for r in rows) if applied else PAY * cffo
    xi = 0.0
    if debt_int:                         # interest on the period's average NIBD instead of the opening $3.1bn
        Nprev = res["rows"][YEARS[y][0] - 1]["N"]
        for r in rows:
            xi += .055 * ((Nprev + r["N"]) / 2 - 3110.0) * r["yrs"] * .78
            Nprev = r["N"]
    net = cffo - xi - spend - (PAY * (cffo - xi) if not applied else div)
    prod = sum(r["prod"] for r in rows); rev = sum(r["rev"] for r in rows)
    return dict(cffo=cffo, spend=spend, intr=sum(r["interest"] + r["hybrid"] for r in rows), div=div, net=net,
                prod=prod, real=rev / prod, brent=sum(r["brent"] * r["prod"] for r in rows) / prod,
                ttf=sum(r["ttf"] * r["prod"] for r in rows) / prod, tax=sum(r["tax_nor_paid"] + r["tax_dk"] for r in rows))


def scaled(fb, ft, y):
    idx = YEARS[y]
    vm.BRENT["X"] = [x * fb if i in idx else x for i, x in enumerate(BRENT["Base"])]
    vm.TTF["X"] = [x * ft if i in idx else x for i, x in enumerate(TTF["Base"])]
    vm.BRENT_MID["X"], vm.TTF_MID["X"] = vm.BRENT_MID["Base"], vm.TTF_MID["Base"]
    return run("X")


def solve(fn, lo=.02, hi=6.0):
    for _ in range(60):
        m = (lo + hi) / 2
        if fn(m) < 0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


ps = lambda x: x / SHARES                      # USD m -> USD per share
nk = lambda x: x / SHARES * USDNOK             # USD m -> NOK per share

print("== 1. Net cash after investment, interest, hybrid and the policy dividend (per share, USD / NOK) ==")
for sc in ("Base", "Bear", "Bull"):
    res = run(sc)
    line = []
    for y in YEARS:
        c = ycash(res, y, applied=True)
        line.append(f"{y}: CFFO {ps(c['cffo']):.3f} spend {ps(c['spend']):.3f} div {ps(c['div']):.3f} "
                    f"net ${ps(c['net']):+.3f} / NOK {nk(c['net']):+.2f}")
    print(f" {sc}: " + " | ".join(line))
resB = run("Base")

print("\n== 2. Breakeven: net cash after the 27.5% dividend = 0 (that year's prices scaled; other years Base) ==")
cases = {"a Brent+TTF pro rata": lambda f, y: scaled(f, f, y), "b Brent alone": lambda f, y: scaled(f, 1.0, y),
         "c TTF alone": lambda f, y: scaled(1.0, f, y)}
BE = {}
for lab, mk0 in cases.items():
    for y in YEARS:
        mk = lambda x: mk0(x, y)
        f = solve(lambda x: ycash(mk(x), y)["net"])
        c = ycash(mk(f), y)
        f0 = solve(lambda x: ycash(mk(x), y)["net"] + PAY * ycash(mk(x), y)["cffo"])   # no dividend
        c0 = ycash(mk(f0), y)
        BE[(lab, y)] = (c, c0)
        print(f" {lab} {y}: factor {f:.3f}: Brent {c['brent']:.1f} TTF {c['ttf']:.1f} realised ${c['real']:.1f}/boe | "
              f"no dividend: Brent {c0['brent']:.1f} TTF {c0['ttf']:.1f} realised ${c0['real']:.1f}")
f = solve(lambda x: ycash(scaled(x, x, 2027), 2027)["net"] - .725 * 1400)
c = ycash(scaled(f, f, 2027), 2027)
print(f" 2027 incl. the COP $1.4bn 2026 tax as tax in CFFO (pro rata): Brent {c['brent']:.1f} TTF {c['ttf']:.1f} "
      f"realised ${c['real']:.1f}; Base 2027 net with it ${ps(ycash(resB, 2027)['net'] - .725 * 1400):+.3f}/sh")
for y in YEARS:
    f = solve(lambda x: ycash(scaled(x, x, y), y, debt_int=True)["net"])
    c = ycash(scaled(f, f, y), y, debt_int=True)
    print(f" interest on actual NIBD (pro rata) {y}: Brent {c['brent']:.1f} TTF {c['ttf']:.1f} realised ${c['real']:.1f}; "
          f"Base net with it ${ps(ycash(resB, y, debt_int=True)['net']):+.3f}/sh")

print("\n== 2d. Steady state: 2029 volumes and cost base, exit NIBD (Base), mid-cycle form (no tail) ==")
N_EXIT = resB["N_exit"]
S = sum(p[k][6] for p in BLOCKS.values() for k in SPEND)


def steady(bm, tm):
    unlev = 0.0; q = 0.0; rq = 0.0
    for name, p in BLOCKS.items():
        nav = vm.block_nav(name, p, bm, tm, vm.ASSET_R, "Base", tail=False)
        unlev += nav * vm.ASSET_R / (1 + vm.ASSET_R) ** .5
        q0 = p["kboe"][6] * .365
        q += q0; rq += q0 * vm.mid_margin(name, p, bm, tm)[0]
    fcfn = unlev - .055 * N_EXIT * .78 - 105
    cffo = fcfn + S
    return dict(fcfn=fcfn, cffo=cffo, div=PAY * cffo, net=fcfn - PAY * cffo, real=rq / q, bm=bm, tm=tm)


s0 = steady(70, 26)
print(f" Base mid-cycle 70/26: FCF_norm ${s0['fcfn']:.0f}m = NOK {nk(s0['fcfn']):.2f}/sh (doc 1.84); CFFO_n {s0['cffo']:.0f}; "
      f"policy div {s0['div']:.0f} (NOK {nk(s0['div']):.2f}); net {s0['net']:.0f} (${ps(s0['net']):+.3f}, NOK {nk(s0['net']):+.2f}); realised ${s0['real']:.1f}")
for lab, key in (("dividend covered (FCF_norm = policy dividend)", "net"), ("FCF_norm = 0 (no dividend)", "fcfn")):
    f = solve(lambda x: steady(70 * x, 26 * x)[key])
    s = steady(70 * f, 26 * f)
    fb = solve(lambda x: steady(70 * x, 26)[key]); sb = steady(70 * fb, 26)
    ft = solve(lambda x: steady(70, 26 * x)[key]); st = steady(70, 26 * ft)
    print(f" {lab}: pro rata Brent {s['bm']:.1f} TTF {s['tm']:.1f} realised ${s['real']:.1f} | Brent alone {sb['bm']:.1f} "
          f"(TTF 26) realised ${sb['real']:.1f} | TTF alone {st['tm']:.1f} (Brent 70) realised ${st['real']:.1f}")

print("\n== 3. Reconciliation per share per quarter (USD) ==")
SH_Q3 = 2745.4                               # the user's count (shares after the placement)
q3 = dict(cffo=1518.0, spend=760.0, intr=83.0, div=400.0)   # [F] CFFO, capex 725 (FCF 758 -> other ~35); [B] interest 9M 250/3
print(f" Q3-26 actual (2,745.4m sh): CFFO {q3['cffo']/SH_Q3:.3f} invest {q3['spend']/SH_Q3:.3f} interest {q3['intr']/SH_Q3:.3f} "
      f"dividend {q3['div']/SH_Q3:.3f} net {(q3['cffo']-q3['spend']-q3['intr']-q3['div'])/SH_Q3:+.3f}")
r0 = resB["rows"][0]
pre = r0["cffo"] + r0["interest"] + r0["hybrid"]
print(f" Q4-26 model (2,993.8m): CFFO before interest {ps(pre):.3f} invest {ps(sum(r0[k] for k in SPEND)):.3f} "
      f"interest+hybrid {ps(r0['interest']+r0['hybrid']):.3f} dividend {ps(r0['decl']):.3f} net {ps(pre-sum(r0[k] for k in SPEND)-r0['interest']-r0['hybrid']-r0['decl']):+.3f}"
      f" (tax {ps(r0['tax_nor_paid']):.3f})")
for y in YEARS:
    c = ycash(resB, y, applied=True); n = len(YEARS[y]) if y == 2027 else 4
    print(f" {y} per quarter: CFFO before interest {ps(c['cffo']+c['intr'])/n:.3f} invest {ps(c['spend'])/n:.3f} "
          f"interest+hybrid {ps(c['intr'])/n:.3f} dividend {ps(c['div'])/n:.3f} net {ps(c['net'])/n:+.3f} (tax {ps(c['tax'])/n:.3f}; "
          f"realised ${c['real']:.1f})")
for lab in ("Q1-27", "Q2-27", "Q3-27", "Q4-27"):
    r = [x for x in resB["rows"] if x["lab"] == lab][0]
    print(f"   {lab}: CFFO {ps(r['cffo']):.3f} tax {ps(r['tax_nor_paid']+r['tax_dk']):.3f} net {ps(r['mfcf']-r['decl']):+.3f}")

print("\n== 3b. Sensitivity: after-tax cash per $1/boe, per share per quarter (USD) ==")
for vols, i in (("2027 pro forma (Q2-Q4)", 3), ("2029", 6)):
    allp = sum(p["kboe"][i] * 91.25 / 1000 * (1 - p["tax"]) for p in BLOCKS.values())
    oil = sum(p["kboe"][i] * 91.25 / 1000 * (p["mix"][0] + .6 * p["mix"][2]) * (1 - p["tax"]) for p in BLOCKS.values())
    print(f" {vols}: all production ${allp/SHARES:.4f}; Brent $1 (oil + 0.6 NGL) ${oil/SHARES:.4f}; "
          f"after the 27.5% dividend x0.725: ${.725*allp/SHARES:.4f} / ${.725*oil/SHARES:.4f}")
print(f"   on the 2,496.4m pre-placement shares at Q3 volumes (369 kboepd): all ${369*91.25/1000*.22/2496.4:.4f}, "
      f"oil only (234) ${234*91.25/1000*.22/2496.4:.4f}")
dg = 1 / (.95 * MWH_PER_BOE * EURUSD)        # EUR/MWh per $1/boe realised gas
b0 = {y: ycash(resB, y) for y in YEARS}
for lab, fb, ft in (("Brent -$1 from 2027", 1, 0), ("all realised -$1/boe from 2027", 1, dg)):
    vm.BRENT["X"] = [BRENT["Base"][0]] + [x - fb for x in BRENT["Base"][1:]]
    vm.TTF["X"] = [TTF["Base"][0]] + [x - ft for x in TTF["Base"][1:]]
    vm.BRENT_MID["X"], vm.TTF_MID["X"] = 70, 26
    rx = run("X")
    print(f" model in-year, {lab}: " + ", ".join(
        f"{y} ${ps(b0[y]['net'] - ycash(rx, y)['net']) / (len(YEARS[y]) if y == 2027 else 4):.4f}/q after div "
        f"(${ps(b0[y]['cffo'] - ycash(rx, y)['cffo']) / (len(YEARS[y]) if y == 2027 else 4):.4f} CFFO)" for y in YEARS))
