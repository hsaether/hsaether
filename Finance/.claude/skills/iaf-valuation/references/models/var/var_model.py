"""Vår Energi (VAR) IAF model - engine and inputs.
Document: docs/var-analysis.md, version 1.3, 3 Dec 2026 (skill iaf-valuation 2026-11-27.1).
Track B: E&P with explicit capex, Norwegian 78% tax modelled on a cash-flow basis.
Standard library only. Run var_run.py for the document's figures; var_attrib.py for v1.0 -> v1.3.

v1.3 change (user and orchestrator, 3 Dec 2026): V_T at market pricing (VT_METHOD = "pe"): the Equity BBB
Oslo exit P/E (Bear 10.5 / Base 11.5 / Bull 12.5) x FCF_norm, floored at zero. FCF_norm = the continuing-
producer post-tax free cash flow at mid-cycle (2029 volumes, 2029 cost lines per boe as replacement cost, tax as
earned) + the synergy run-rate (8% x $350m, as a block) - 5.5% x exit NIBD after the 22% shield - the hybrid
coupon. The Bull reversion tail is added to V_T as a value (not capitalised). The 2029 tax payable is not
deducted: with tax as earned in FCF_norm the half-year payable rolls over as working capital. VT_METHOD = "nav"
keeps the v1.0-v1.2 asset NAV (EV at 8% - NIBD - hybrid - tax payable) as a cross-check. FCFN_XCHECK = True
reproduces the v1.2 cross-check definition (no synergies; Bull tail inside the capitalised flow).
Also fixed: COP synergies are dropped when the COP deal fails (v1.2 kept $350m in the deal-fails exit).

v1.2 change (user, 3 Dec 2026: "Yes, fix the interest"): net interest is charged each period on the
time-weighted average NIBD of that period (INT_ACTUAL = True), not on the opening $3,110m. Within a period,
Maintenance FCF accrues evenly; dividends and deal payments enter at their dates (Q3 dividend 25 Nov,
placement 27 Nov, asset sales 15 Dec, BlueNord 31 Dec, COP cash 31 Mar 2027, COP 2026 tax 1 Apr / 1 Jun 2027).
The circularity (interest -> tax, CFFO, dividend -> NIBD -> interest) is solved by fixed-point iteration.
Rate 5.5% (Bear +1 pp from 2028), the 2% carry on $7.9bn gross bonds and the 22% shield are unchanged.

v1.1 changes against v1.0 (25 Nov): price 44.65 -> 44.01 (27 Nov close), FX 27 Nov fixings, valuation
date 29 Nov; Brent Year-1 quarters and Bear/Bull quarter shapes from oil-market-bbb 28 Nov; TTF paths
and mid-cycles from oil-market-bbb 28 Nov (replace the own gas assumptions); the COP gas floor applies
in every scenario (a put, now in the money in Base); Q3-26 dividend to Var holders NOK 3,415m at the
25 Nov fixing (v1.0: $364m); 'deal fails' switch (cop_close=False).

Simplifications (stated in the document):
- Norwegian tax = 78% x (EBITDAX - dev capex - exploration - abex) - 22% x net interest - shield
  (special tax expenses capex at once since 2022; CIT 6-year depreciation treated as expensed;
  'shield' = remaining pre-2022 depreciation and uplift, calibrated to 9M-2026 current tax).
  Paid 1/6 Q3, 2/6 Q4 of the income year and 1/6 Q1, 2/6 Q2 of the next year.
- Danish (BlueNord) tax 64% of (EBITDAX - capex - abex), paid in-year.
- Working capital zero; hedges ignored except the COP gas floor (Bear).
"""
import datetime as dt
import math

D = dt.date
VAL = D(2026, 11, 29)          # valuation date (price = Oslo close Fri 27 Nov 2026)
EXIT = D(2029, 12, 31)
P_NOK = 44.01                   # [F] Yahoo VAR.OL close 27 Nov 2026 (15:28 UTC)
USDNOK = 9.7518                 # [F] Norges Bank fixing 27 Nov 2026
EURUSD = 10.685 / 9.7518        # [F] Norges Bank EUR 10.685 / USD 9.7518 = 1.0957
K = 0.12
ASSET_R = 0.08                  # asset rate: Vår impairment test and deal NPVs (8% post-tax nominal)
MWH_PER_BOE = 1.70              # 5.8 MMBtu/boe / 3.412 MMBtu/MWh

SH_OLD = 2496.406               # [F] Q3 note 17, m shares
SH_PP = 249.0                   # [F] placement 24 Nov 2026, NOK 42
SH_BN = 248.4                   # [F] BlueNord merger consideration
SHARES = SH_OLD + SH_PP + SH_BN  # from BlueNord closing (assumed 31 Dec 2026)
Q3DIV = SH_OLD * 1.368 / 9.8562  # [F] Q3-26 dividend to Var holders, NOK 3,415m paid 25 Nov (fixing 9.8562)
PP_NET = SH_PP * 42 / USDNOK * .985  # placement NOK 10,458m, settled 27 Nov, ~1.5% fees [A]
BN_CASH = (1964 + 340) / USDNOK  # [F] BlueNord cash NOK 1,964m + NOK 340m in lieu of the Q3 dividend
COP_FLOOR = 110.0               # [F] COP Norway gas hedges: ~80% of added gas, 2027-Q1 2028, floor ~$110/boe
FLOOR_ALL = True                # v1.1: the floor applies in every scenario and run (v1.0: Bear only)
INT_ACTUAL = True               # v1.2: interest on each period's average NIBD (v1.0-v1.1: opening $3,110m)
VT_METHOD = "pe"                # v1.3: exit at market pricing (Oslo exit P/E x FCF_norm); "nav" = v1.0-v1.2 NAV
EXIT_PE = {"Bear": 10.5, "Base": 11.5, "Bull": 12.5}   # equity-market-bbb 28 Nov, Oslo exit P/E
FCFN_XCHECK = False             # True = v1.2 cross-check FCF_norm (no synergies, Bull tail inside the flow)

# periods: (label, years, end date, days)
PER = [("Q4-26", .25, D(2026, 12, 31), 92), ("Q1-27", .25, D(2027, 3, 31), 90),
       ("Q2-27", .25, D(2027, 6, 30), 91), ("Q3-27", .25, D(2027, 9, 30), 92),
       ("Q4-27", .25, D(2027, 12, 31), 92), ("2028", 1., D(2028, 12, 31), 366),
       ("2029", 1., D(2029, 12, 31), 365)]

# ---- scenario prices ---------------------------------------------------------
# Brent: docs/oil-market-bbb.md 28 Nov 2026 (Interface; Year 1 by quarter for all three scenarios).
BRENT = {
    "Base": [98.0, 85, 81, 78, 76, 73, 72], "Bear": [98.0, 69, 66, 63, 62, 60, 60],
    "Bull": [98.0, 126, 119, 115, 112, 102, 90]}
BRENT_MID = {"Base": 70, "Bear": 60, "Bull": 82}
# TTF EUR/MWh: docs/oil-market-bbb.md 28 Nov 2026 (Interface and "European gas (TTF) path"; Base = EEX strip).
TTF = {
    "Base": [85.7, 82, 62, 57, 55, 37, 28],
    "Bear": [85.7, 65, 40, 38, 37, 26, 21], "Bull": [85.7, 130, 95, 90, 85, 60, 40]}
TTF_MID = {"Base": 26, "Bear": 20, "Bull": 32}

# ---- blocks -------------------------------------------------------------------
BLOCKS = {
    # Vår standalone (after Goliat 20% / Fenja 25% / Fram 5% exits); production from guidance
    # (Q4 implied by FY ~390) and the impairment-test profile (note 12: 438 mmboe Q4-26..2029).
    "VAR": dict(start=0, kboe=[410, 375, 375, 375, 375, 365, 357], mix=(.63, .32, .05),
                opex=[11.0, 11.5, 11.5, 11.5, 11.5, 12.0, 12.3], other=[75, 80, 80, 80, 80, 320, 320],
                capex=[750, 650, 650, 650, 650, 2500, 2300], expl=[90, 70, 70, 70, 65, 275, 275],
                abex=[100, 50, 50, 50, 50, 200, 200], lease=[34, 34, 34, 34, 34, 136, 136],
                shield=[175, 150, 150, 150, 150, 450, 300], tax=.78, nor=True,
                R_exit_2p=807, R_exit_2c=855 * .5, opex_post=14.0, capex_post=10.0,
                aro_after=0.22 * 3840, dda=24.0),
    # ConocoPhillips Norway, economic consolidation from 1 Apr 2027 (Q1-27 inside the $2.5bn).
    "COP": dict(start=2, kboe=[0, 0, 115, 115, 115, 113, 108], mix=(.47, .48, .05),
                opex=[15] * 7, other=[0] * 7, capex=[0, 0, 212, 213, 212, 850, 850],
                expl=[0] * 7, abex=[0, 0, 25, 25, 25, 100, 100], lease=[0] * 7, shield=[0] * 7,
                tax=.78, nor=True, R_exit_2p=414 - 42 - 42 - 41.4 - 39.4, R_exit_2c=101 * .5,
                opex_post=17.0, capex_post=10.0, aro_after=0.22 * 2500, dda=18.0),
    # BlueNord (DUC 36.8%), from 1 Jan 2027 (closing assumed 31 Dec 2026).
    "BN": dict(start=1, kboe=[0, 45, 45, 45, 45, 43, 40], mix=(.50, .50, 0),
               opex=[14] * 7, other=[0] * 7, capex=[0, 50, 50, 50, 50, 200, 200],
               expl=[0] * 7, abex=[0, 10, 10, 10, 10, 40, 40], lease=[0] * 7, shield=[0] * 7,
               tax=.64, nor=False, R_exit_2p=150 - 15.5 - 16.4 - 15.7 - 14.6, R_exit_2c=45 * .5,
               opex_post=16.0, capex_post=6.0, aro_after=0.36 * 600, dda=20.0),
}


def realised(blk, i, sc, brent=None, ttf=None):
    b = brent if brent is not None else BRENT[sc][i]
    t = ttf if ttf is not None else TTF[sc][i]
    ttf_usd = t * MWH_PER_BOE * EURUSD
    oil = b + (2 if i == 0 else 1)
    if blk == "VAR" and i <= 1:      # ~30% of gas sold fixed/year-ahead at ~$82/boe (Q4-26, Q1-27) [F]
        gas = .3 * 82 + .7 * .95 * ttf_usd
    else:
        gas = .95 * ttf_usd
    ngl = .6 * b
    return oil, gas, ngl


def run(sc, **kw):
    """Scenario run. With INT_ACTUAL, iterate interest on each period's average NIBD to a fixed point."""
    if not INT_ACTUAL:
        return _run_once(sc, None, **kw)
    avg = None
    for _ in range(100):
        res = _run_once(sc, avg, **kw)
        new = [r["N_avg"] for r in res["rows"]]
        if avg is not None and max(abs(a - b) for a, b in zip(avg, new)) < 1e-7:
            break
        avg = new
    return res


def _run_once(sc, avgN, mid_from_2027=False, payout=.275, synergy=350.0, exit_r=ASSET_R, brent_mid=None,
        ttf_mid=None, q4div=450.0, r_mult=1.0, cop_capex_mult=1.0, bn_close=True,
        use_tail=True, cop_floor=True, gas_scale=None, exit_method="cont", cop_close=True,
        floor_all=None, q3div=None, vt_method=None, exit_pe=None, carry_exit=False):
    """Return dict with cash flows (USD m), per-share D_t (dated), V_T, path.
    cop_close=False: 'deal fails' - no COP block, no $3.9bn; the placement stands (not conditional)."""
    bm = brent_mid if brent_mid is not None else BRENT_MID[sc]
    tm = ttf_mid if ttf_mid is not None else TTF_MID[sc]
    floor_all = FLOOR_ALL if floor_all is None else floor_all
    q3div = Q3DIV if q3div is None else q3div
    blocks = dict(BLOCKS)
    if not bn_close:
        blocks.pop("BN")
    if not cop_close:
        blocks.pop("COP")
    shares = SHARES if bn_close else SH_OLD + SH_PP
    rows = []
    # opening (30 Sep 2026)
    N = 3110.0                              # [F] NIBD 30 Sep 2026
    tax_payable = 3313.0                    # [F] Norwegian tax payable 30 Sep 2026
    acc = {2026: 0.0, 2027: 0.0, 2028: 0.0, 2029: 0.0}
    acc_q27 = []
    divs = []                               # (date, USD m total)
    decl = []                               # declared per period
    ebitdax_hist = []
    for i, (lab, yrs, end, days) in enumerate(PER):
        year = end.year
        use_mid = mid_from_2027 and i >= 1
        b = bm if use_mid else BRENT[sc][i]
        t = tm if use_mid else TTF[sc][i]
        if gas_scale is not None and i >= 1:
            t = t * gas_scale
        ebitdax = 0.0; capex = 0.0; abex = 0.0; expl = 0.0; lease = 0.0
        tax_nor_acc = 0.0; tax_dk = 0.0; prod = 0.0; rev = 0.0; dda = 0.0; blk = {}
        for name, p in blocks.items():
            if i < p["start"]:
                continue
            q = p["kboe"][i] * days / 1000.0
            oil, gas, ngl = realised(name, i, sc, b, t)
            floor_on = floor_all or (sc == "Bear" and not use_mid)
            if name == "COP" and cop_floor and floor_on and i in (2, 3, 4, 5):
                share = .8 if i < 5 else .8 * .25                    # 2028: Q1 only, on the annual price [A]
                gas = share * max(gas, COP_FLOOR) + (1 - share) * gas  # floor ~$110/boe [F]
            mo, mg, mn = p["mix"]
            r = q * (mo * oil + mg * gas + mn * ngl)
            cx = p["capex"][i] * (cop_capex_mult if name == "COP" else 1)
            e = r - q * p["opex"][i] - p["other"][i]
            prod += q; rev += r; ebitdax += e
            capex += cx; abex += p["abex"][i]; expl += p["expl"][i]; lease += p["lease"][i]
            dda += q * p["dda"]
            base = e - cx - p["abex"][i] - p["expl"][i]
            blk[name] = dict(q=q, rev=r, ebitdax=e, pretax_cf=base, posttax_cf=(1 - p["tax"]) * base)
            if p["nor"]:
                tax_nor_acc += p["tax"] * base - p["shield"][i]
            else:
                tax_dk += p["tax"] * base
        # interest (net, cash): 5.5% on the period's average NIBD (v1.2; opening $3,110m when avgN is None)
        # + 2% carry on $7.9bn gross bonds; Bear +1 pp from 2028 (IG refinancing of the 2028-29 maturities)
        rN = .055 + (.01 if (sc == "Bear" and year >= 2028) else 0)
        n_int = N if avgN is None else avgN[i]
        interest = (rN * max(n_int, 0) + .02 * 7900) * yrs * r_mult
        hybrid = 105.0 * yrs
        tax_nor_acc -= .22 * interest
        acc[year] += tax_nor_acc
        # Norwegian tax paid
        if lab == "Q4-26":
            paid = 1700.0                                   # [F] company Q4-26 cash tax estimate
            tax_payable = tax_payable + tax_nor_acc - paid
            pay26 = tax_payable
        elif lab == "Q1-27":
            paid = pay26 / 3
        elif lab == "Q2-27":
            paid = pay26 * 2 / 3
        elif lab in ("Q3-27", "Q4-27"):
            paid = None                                     # set after 2027 accrual is known
        elif lab == "2028":
            paid = .5 * acc[2027] + .5 * acc[2028]
        else:
            paid = .5 * acc[2028] + .5 * acc[2029]
        cffo_pre = ebitdax - interest - hybrid - tax_dk
        rows.append(dict(lab=lab, end=end, yrs=yrs, prod=prod, rev=rev, ebitdax=ebitdax,
                         capex=capex, abex=abex, expl=expl, lease=lease, interest=interest,
                         hybrid=hybrid, tax_dk=tax_dk, tax_nor_paid=paid, tax_acc=tax_nor_acc,
                         cffo_pre=cffo_pre, brent=b, ttf=t, dda=dda, blk=blk))
    # 2027 Norwegian tax: Q3 1/6, Q4 2/6 of the 2027 accrual
    rows[3]["tax_nor_paid"] = acc[2027] / 6
    rows[4]["tax_nor_paid"] = acc[2027] * 2 / 6
    # second pass: net debt, dividends
    N = 3110.0
    out_div = []
    pending = q4div                                      # Q4-26 dividend, paid 25 Feb 2027
    pay_dates = {"Q4-26": D(2027, 2, 25), "Q1-27": D(2027, 5, 25), "Q2-27": D(2027, 8, 25),
                 "Q3-27": D(2027, 11, 25), "Q4-27": D(2028, 2, 25)}
    ltm = []
    for i, r in enumerate(rows):
        lab = r["lab"]
        tax_paid = r["tax_nor_paid"] + r["tax_dk"]
        cffo = r["ebitdax"] - r["interest"] - r["hybrid"] - tax_paid
        mfcf = cffo - r["capex"] - r["abex"] - r["expl"] - r["lease"]
        extra = 0.0
        ev = []                                            # (date, amount) for the period's average NIBD
        n_div0 = len(out_div)
        if lab == "Q4-26":
            extra += q3div                                 # Q3-26 dividend paid 25 Nov to VAR holders [F]
            extra -= 300.0                                 # Goliat/Fenja sale proceeds [A] ("up to $350m")
            extra -= PP_NET                                # placement, net of ~1.5% fees [A]
            ev += [(D(2026, 11, 25), q3div), (D(2026, 12, 15), -300.0), (D(2026, 11, 27), -PP_NET)]
            if bn_close:
                extra += 1000.0 + BN_CASH                  # BlueNord NIBD assumed [A] + cash consideration [F]
                ev.append((D(2026, 12, 31), 1000.0 + BN_CASH))
        if lab == "Q1-27" and cop_close:
            extra += 2500.0                                # COP cash at completion [F]
            ev.append((D(2027, 3, 31), 2500.0))
        if lab == "Q2-27" and cop_close:
            extra += 1400.0                                # COP 2026 tax liability paid H1-27 [F]
            ev += [(D(2027, 4, 1), 700.0), (D(2027, 6, 1), 700.0)]   # instalments 1 Apr, 1 Jun [A]
        # dividends paid in period
        paid_div = 0.0
        if lab == "Q1-27":
            paid_div += pending; out_div.append((D(2027, 2, 25), pending))
        if lab in ("Q2-27", "Q3-27", "Q4-27"):
            prev = rows[i - 1]["decl"]
            paid_div += prev; out_div.append((pay_dates[rows[i - 1]["lab"]], prev))
        ltm.append(r["ebitdax"] / r["yrs"])
        lev = N / (ltm[-1]) if ltm[-1] > 0 else 9
        po = payout * (.5 if lev > 1.3 else 1.0)
        if lab == "2028":
            q4 = rows[i - 1]["decl"]
            dec = po * cffo
            paid_div += q4 + .75 * dec
            out_div.append((D(2028, 2, 25), q4))
            for m in (5, 8, 11):
                out_div.append((D(2028, m, 25), dec / 4))
        if lab == "2029":
            q4 = rows[i - 1]["decl"] / 4
            dec = po * cffo
            paid_div += q4 + .75 * dec
            out_div.append((D(2029, 2, 25), q4))
            for m in (5, 8, 11):
                out_div.append((D(2029, m, 25), dec / 4))
        if lab in ("Q1-27", "Q2-27", "Q3-27", "Q4-27"):
            dec = po * cffo
        if lab == "Q4-26":
            dec = q4div
        r["decl"] = dec
        r["cffo"] = cffo; r["mfcf"] = mfcf; r["div_paid"] = paid_div; r["extra"] = extra
        days = PER[i][3]
        wsum = -.5 * mfcf                                  # Maintenance FCF accrues evenly over the period
        for d_, a_ in ev + out_div[n_div0:]:
            wsum += a_ * (r["end"] - d_).days / days
        r["N_avg"] = N + wsum
        r["N_open"] = N
        N = N - mfcf + paid_div + extra
        r["N"] = N
        r["lev"] = N / (r["ebitdax"] / r["yrs"]) if r["ebitdax"] > 0 else 99
    # exit
    vt_method = VT_METHOD if vt_method is None else vt_method
    exit_tax = .5 * acc[2029]
    tail_on = use_tail and not mid_from_2027
    nav_blocks = {}
    for name, p in blocks.items():
        nav_blocks[name] = block_nav(name, p, bm, tm, exit_r, sc, tail_on, exit_method)
    syn = synergy if cop_close else 0.0       # v1.3 fix: the synergies are COP's
    hybrid_notional = 1500 * EURUSD
    ev_exit = sum(nav_blocks.values()) + syn
    eq_nav = ev_exit - N - hybrid_notional - exit_tax
    # FCF_norm ($m a year): continuing-producer post-tax FCF at mid-cycle, after interest on exit NIBD and hybrid
    tails = sum(exit_tail(n_, p, sc, bm, tm, p["kboe"][6] * 365 / 1000.0) for n_, p in blocks.items()) if tail_on else 0.0
    if FCFN_XCHECK:
        unlev = sum(nav_blocks.values()) * ASSET_R / (1 + ASSET_R) ** .5
        tail_add = 0.0
    else:
        cont0 = sum(block_nav(n_, p, bm, tm, ASSET_R, sc, False, "cont") for n_, p in blocks.items())
        unlev = (cont0 + syn) * ASSET_R / (1 + ASSET_R) ** .5
        tail_add = tails
    fcfn = unlev - .055 * N * .78 - 105 - (.02 * 7900 * .78 if carry_exit else 0.0)
    pe = exit_pe if exit_pe is not None else EXIT_PE.get(sc, EXIT_PE["Base"])
    eq_pe = pe * fcfn + tail_add
    eq_exit = eq_pe if vt_method == "pe" else eq_nav
    vt_raw = eq_exit / shares
    vt_usd = max(vt_raw, 0.0)          # limited liability: a share is never worth less than zero
    return dict(sc=sc, rows=rows, divs=out_div, shares=shares, N_exit=N, exit_tax=exit_tax,
                nav_blocks=nav_blocks, ev_exit=ev_exit, eq_exit=eq_exit, vt_usd=vt_usd, vt_raw=vt_raw,
                acc=acc, hybrid=hybrid_notional, bm=bm, tm=tm, fcfn=fcfn, unlev=unlev, pe=pe, tails=tails,
                tail_add=tail_add, eq_nav=eq_nav, eq_pe=eq_pe, syn=syn, vt_method=vt_method)


def mid_margin(name, p, bm, tm):
    oil = bm + 1
    gas = .95 * tm * MWH_PER_BOE * EURUSD
    ngl = .6 * bm
    mo, mg, mn = p["mix"]
    real = mo * oil + mg * gas + mn * ngl
    pre = real - p["opex_post"] - p["capex_post"]
    return real, pre


def block_nav(name, p, bm, tm, rr, sc, tail=True, method="cont"):
    """V_T asset value at exit, mid-cycle prices.
    cont   (Base method): continuing producer - production held at the 2029 rate, every 2029 cost line
           per boe (opex, other, dev capex, exploration, abex, leases) kept as the replacement cost,
           post-tax cash flow capitalised at the asset rate, zero growth (mid-year).
    runoff (floor): exponential decline from the 2029 rate over R = 2P + 50% 2C, run-off costs, less
           after-tax ARO."""
    q0 = p["kboe"][6] * 365 / 1000.0
    if method == "cont":
        real = mid_margin(name, p, bm, tm)[0]
        cost = (p["opex"][6] + (p["other"][6] + p["capex"][6] + p["expl"][6] + p["abex"][6]
                + p["lease"][6]) / q0)
        pre = real - cost
        cf = q0 * ((1 - p["tax"]) * pre if pre > 0 else pre)
        pv = cf / rr * (1 + rr) ** .5
        if tail:
            pv += exit_tail(name, p, sc, bm, tm, q0)
        return pv
    R = p["R_exit_2p"] + p["R_exit_2c"]
    d = q0 / R
    real, pre = mid_margin(name, p, bm, tm)
    m = (1 - p["tax"]) * pre if pre > 0 else pre
    pv = 0.0
    for t in range(1, 60):
        q = R * d * (1 - d) ** (t - 1)
        pv += q * m / (1 + rr) ** (t - .5)
    pv -= p["aro_after"]
    if tail:
        pv += exit_tail(name, p, sc, bm, tm, q0)
    return pv


def exit_tail(name, p, sc, bm, tm, q0):
    """Reversion tail (skill Step 3) where |Year-3 - mid| / mid > 10%, per commodity."""
    t = 0.0
    w = 2 / 3 / 1.08 + 1 / 3 / 1.08 ** 2
    mo, mg, mn = p["mix"]
    b3, g3 = BRENT[sc][6], TTF[sc][6]
    if abs(b3 - bm) / bm > .10:
        t += (b3 - bm) * (mo + .6 * mn) * q0 * w * (1 - p["tax"])
    if abs(g3 - tm) / tm > .10:
        t += (g3 - tm) * MWH_PER_BOE * EURUSD * .95 * mg * q0 * w * (1 - p["tax"])
    return t


def xirr(flows):
    def npv(r):
        return sum(cf / (1 + r) ** ((d - flows[0][0]).days / 365) for d, cf in flows)
    lo, hi = -0.95, 3.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if npv(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def per_share_flows(res, fx=None):
    """Dated per-share flows in NOK for the buyer of one share at P (spot FX unless fx given)."""
    f = []
    for d, amt in res["divs"]:
        fac = fx(d.year) if fx else 1.0
        f.append((d, amt / res["shares"] * USDNOK * fac))
    fac = fx(2029) if fx else 1.0
    f.append((EXIT, res["vt_usd"] * USDNOK * fac))
    return f


def irr_pk(res, fx=None, p=P_NOK):
    f = per_share_flows(res, fx)
    irr = xirr([(VAL, -p)] + f)
    pk = sum(cf / (1 + K) ** ((d - VAL).days / 365) for d, cf in f)
    return irr, pk, f
