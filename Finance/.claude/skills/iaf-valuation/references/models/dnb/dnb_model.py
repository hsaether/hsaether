"""DNB Bank ASA (docs/dnb-analysis.md) - IAF Track A bank model.

Version v1.2 (30 Nov 2026), iaf-valuation 2026-11-27.1. Built at this run from the published
inputs of Update 1 (22 Oct 2026, v1.1); `py dnb_model.py OLD` reproduces v1.1's decision figures.
Run `py dnb_model.py` for the 30 Nov 2026 version (all tables), from this folder, no -I.

Earnings engine (NOK bn), per year 2027-2030 (2030 = exit EPS year at mid-cycle NIBOR and
normalised losses):
  NII_t   = NII_{t-1} * (1 + loan growth) + 3.0 * (NIBOR_t - NIBOR_{t-1}) + margin competition step
  fees_t  = fees_{t-1} * (1 + fee growth); other income as a level; costs_t = costs_{t-1} * (1 + c)
  losses  = bp * loans (loans 2,098bn at 30 Sep 2026 grown with loan growth)
  profit  = (income - costs - losses) * (1 - 23%) - AT1 coupons 1.63
Capital: CET1_t = CET1_{t-1} + profit - DPS_t * shares(start of year; 2027 after the state
redemption) - buyback; buyback = all CET1 above 17.3% of REA (REA grows with loans; Bear +4% / +3%
migration), none in Bear while CET1 < 17.3%. Buybacks at the start-of-year price path.
EPS = profit / average(start, end) shares; 2030 EPS on end-2029 shares.
Dividends: FY26 18.50 paid in May 2027 in all scenarios; then max(prior + step, payout * EPS).
V_t (year-end) = P/E_t * EPS_{t+1}; V_T = exit P/E * 2030 EPS (cum the FY29 dividend).
"""
import sys
from datetime import date

K = 0.12


def yf(d0, d1):
    return (d1 - d0).days / 365.0


def xnpv(r, flows, d0):
    return sum(cf / (1 + r) ** yf(d0, d) for d, cf in flows)


def xirr(flows, d0, lo=-0.9, hi=2.0):
    f = lambda r: xnpv(r, flows, d0)
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ---------------------------------------------------------------- inputs
def base_inputs(version="NEW"):
    """Common start and Base scenario. version OLD = v1.1 (22 Oct 2026)."""
    old = version == "OLD"
    S = dict(
        val=date(2026, 10, 22) if old else date(2026, 11, 30),
        P=314.70 if old else 325.10,
        exit=date(2029, 12, 31),
        # CY26E (9M actual + Q4E), NOK bn
        nii26=61.69, fees26=17.89, other26=9.09, costs26=35.36,
        nibor26=4.53,
        loans0=2098.0,
        # capital at start of 2027 (end-2026 + Luminor; v1.2 less the Q4 restructuring charge after tax)
        cet1_0=209.4 if old else 209.4 - 0.176,
        rea0=1203.0,
        cet1_work=0.173,
        # shares (m): end-2026 outstanding, state redemption at the April 2027 AGM
        sh0=1414.55 if old else 1414.6,
        redeem=13.5 if old else 13.42,
        # book equity incl. allocated dividend at end-2026 (NOK bn) and the state redemption cash
        book0=267.4 if old else 267.4 - 0.176,
        redeem_cash=4.12,
        dps26=18.50,
        tax=0.23, at1=1.63,
        # dividend payment dates
        pay=[date(2027, 5, 5), date(2028, 5, 5), date(2029, 5, 5)] if old else
            [date(2027, 5, 6), date(2028, 5, 5), date(2029, 5, 4)],
    )
    base = dict(
        name="Base",
        nibor=[4.79, 4.39, 3.86, 3.45] if old else [4.79, 4.49, 4.31, 3.45],
        loan_g=[0.035] * 4,
        rea_extra=[0, 0, 0, 0],
        fee_g=[0.07] * 4,
        other=[9.4, 9.6, 9.8, 10.0],
        cost_g=[0.035, 0.03, 0.03, 0.03] if old else [0.030, 0.025, 0.03, 0.03],
        mc=[-0.4, -0.4, -0.2, 0.0],
        bp=[11, 13, 13, 15],
        div_step=0.50, div_payout=0.65, div_hold=False, buyback=True,
        pe=[None, None, 10.5],  # end-2027, end-2028 glide; exit P/E
        pe_glide="linear",
    )
    return S, base


def scen(version="NEW"):
    S, base = base_inputs(version)
    old = version == "OLD"
    bear = dict(base, name="Bear",
                nibor=[4.21, 3.55, 3.50, 3.25],
                loan_g=[0.01, 0.01, 0.03, 0.035],
                rea_extra=[0.04, 0.03, 0, 0],
                fee_g=[-0.08, 0.03, 0.06, 0.06],
                other=[7.4, 8.9, 9.5, 9.8],
                cost_g=[0.025] * 4 if old else [0.020, 0.020, 0.025, 0.025],
                bp=[30, 40, 20, 15],
                div_hold=True,
                pe=[9.0, 9.0, 9.0], pe_glide="fixed")
    bull = dict(base, name="Bull",
                nibor=[4.65, 4.15, 3.65, 3.45],
                loan_g=[0.05] * 4,
                fee_g=[0.10] * 4,
                other=[9.7, 10.1, 10.5, 10.9],
                cost_g=[0.035] * 4 if old else [0.030, 0.030, 0.035, 0.035],
                mc=[-0.2, -0.2, 0.0, 0.0],
                bp=[7, 8, 9, 12],
                div_step=0.75,
                pe=[11.0, 11.25, 11.5], pe_glide="fixed")
    return S, {"Bear": bear, "Base": base, "Bull": bull}


# ---------------------------------------------------------------- engine
def run(S, sc, P=None, old_glide=False, struct=False):
    P = S["P"] if P is None else P
    sc = dict(sc)
    if struct:  # every rate-driven item at the scenario's own mid-cycle from 1 Jan 2027
        sc["nibor"] = [sc["nibor"][3]] * 4
        sc["bp"] = [sc["bp"][3]] * 4
    yrs = [2027, 2028, 2029, 2030]
    # first pass: earnings before shares
    nii, fees, costs, loans = S["nii26"], S["fees26"], S["costs26"], S["loans0"]
    nib_prev = S["nibor26"]
    E = []
    for i in range(4):
        g = sc["loan_g"][i]
        nii = nii * (1 + g) + 3.0 * (sc["nibor"][i] - nib_prev) + sc["mc"][i]
        nib_prev = sc["nibor"][i]
        fees = fees * (1 + sc["fee_g"][i])
        costs = costs * (1 + sc["cost_g"][i])
        loans = loans * (1 + g)
        inc = nii + fees + sc["other"][i]
        loss = sc["bp"][i] / 1e4 * loans
        pre = inc - costs - loss
        prof = pre * (1 - S["tax"]) - S["at1"]
        E.append(dict(year=yrs[i], nii=nii, fees=fees, other=sc["other"][i], inc=inc, costs=costs,
                      ci=costs / inc, loss=loss, pre=pre, profit=prof, loans=loans, nibor=sc["nibor"][i]))
    # iterate price path <-> buyback share counts
    V = [P, P, P, P]  # V_2026 (= P, stub flat), V_2027, V_2028, V_2029
    for _ in range(60):
        cet1, rea, sh_end, book = S["cet1_0"], S["rea0"], S["sh0"], S["book0"]
        dps_prev = S["dps26"]
        rows = []
        for i in range(4):
            y = yrs[i]
            e = E[i]
            rea = rea * (1 + sc["loan_g"][i]) * (1 + sc["rea_extra"][i])
            sh_start = sh_end
            sh_div = sh_start - (S["redeem"] if i == 0 else 0)
            if y == 2030:
                eps = e["profit"] / sh_start * 1000
                dps = max(dps_prev + sc["div_step"], sc["div_payout"] * eps) if not sc["div_hold"] else dps_prev
                rows.append(dict(e, eps=eps, dps=dps, bb=0.0, bbsh=0.0, sh_end=sh_start, cet1=None,
                                 cet1r=None, bvps=None, roe=e["profit"] / book))
                break
            # dividend declared for year y (paid next May); EPS needs shares -> solve with bb
            # approximate dps with prior-iteration EPS
            bb = 0.0
            for _j in range(30):
                # bb in NOK bn, V in NOK/share, shares in m
                sh_e = sh_div - bb / V[i] * 1000
                eps = e["profit"] / ((sh_start + sh_e) / 2) * 1000
                if sc["div_hold"]:
                    dps = dps_prev
                else:
                    dps = max(dps_prev + sc["div_step"], sc["div_payout"] * eps)
                div_cap = dps * sh_div / 1000
                surplus = cet1 + e["profit"] - div_cap - S["cet1_work"] * rea
                new_bb = max(0.0, surplus) if sc["buyback"] else 0.0
                if sc["div_hold"] and (cet1 + e["profit"] - div_cap) / rea < S["cet1_work"]:
                    new_bb = 0.0
                if abs(new_bb - bb) < 1e-9:
                    break
                bb = new_bb
            sh_e = sh_div - bb / V[i] * 1000
            eps = e["profit"] / ((sh_start + sh_e) / 2) * 1000
            cet1 = cet1 + e["profit"] - dps * sh_div / 1000 - bb
            div_paid = dps_prev * sh_div / 1000
            book = book + e["profit"] - div_paid - bb - (S["redeem_cash"] if i == 0 else 0)
            rows.append(dict(e, eps=eps, dps=dps, bb=bb, bbsh=bb / V[i] * 1000, sh_end=sh_e,
                             cet1=cet1, cet1r=cet1 / rea, rea=rea, book=book, bvps=book / sh_e * 1000,
                             roe=e["profit"] / ((book + (book - e["profit"] + div_paid + bb +
                                                         (S["redeem_cash"] if i == 0 else 0))) / 2)))
            dps_prev = dps
            sh_end = sh_e
        # price path
        eps = [r["eps"] for r in rows]
        pe_now = P / eps[0]
        if sc["pe_glide"] == "linear":
            pex = sc["pe"][2]
            pes = [pe_now + (pex - pe_now) * j / 3 for j in (1, 2, 3)]
        else:
            pes = list(sc["pe"])
        newV = [P, pes[0] * eps[1], pes[1] * eps[2], pes[2] * eps[3]]
        if max(abs(a - b) for a, b in zip(newV, V)) < 1e-7:
            V = newV
            break
        V = newV
    D = [S["dps26"], rows[0]["dps"], rows[1]["dps"]]  # paid May 2027 / 2028 / 2029
    flows = [(S["val"], -P)] + list(zip(S["pay"], D)) + [(S["exit"], V[3])]
    irr = xirr(flows, S["val"])
    pk = xnpv(K, flows[1:], S["val"])
    T = yf(S["val"], S["exit"])
    d = sum(D) / T / P
    g = (V[3] / P) ** (1 / T) - 1
    # year-end returns
    r = [(D[0] + V[1] - V[0]) / V[0], (D[1] + V[2] - V[1]) / V[1], (D[2] + V[3] - V[2]) / V[2]]
    return dict(rows=rows, V=V, D=D, irr=irr, pk=pk, mos=pk / P - 1, T=T, d=d, g=g,
                c=irr - d - g, pes=pes, pe_now=pe_now, r=r,
                cap=(sum(D) + V[3]) / P - 1, flows=flows)


def irr_from(S, D, VT, P):
    flows = [(S["val"], -P)] + list(zip(S["pay"], D)) + [(S["exit"], VT)]
    return xirr(flows, S["val"]), xnpv(K, flows[1:], S["val"])


def show(res, label):
    print(f"--- {label}: IRR {res['irr']*100:.2f}%  P_k {res['pk']:.1f}  MoS {res['mos']*100:.1f}%  "
          f"V_T {res['V'][3]:.1f}  D {[round(x,2) for x in res['D']]}  cap {res['cap']*100:.1f}%")
    for r in res["rows"]:
        print(f"  {r['year']}: NII {r['nii']:.2f} fees {r['fees']:.2f} oth {r['other']:.1f} inc {r['inc']:.2f} "
              f"cost {r['costs']:.2f} (C/I {r['ci']*100:.1f}%) loss {r['loss']:.2f} pre {r['pre']:.2f} "
              f"prof {r['profit']:.2f} EPS {r['eps']:.2f} DPS {r['dps']:.2f} bb {r['bb']:.2f} "
              f"({r['bbsh']:.1f}m) sh {r['sh_end']:.1f} CET1 {'' if r['cet1r'] is None else f'{r['cet1r']*100:.2f}%'} "
              f"BVPS {'' if r['bvps'] is None else f'{r['bvps']:.1f}'} ROE {r['roe']*100:.1f}%")
    print(f"  V path {[round(v,1) for v in res['V']]}  P/E now {res['pe_now']:.2f} glide {[round(p,2) for p in res['pes']]}"
          f"  r_t {[round(x*100,1) for x in res['r']]}  d/g/c {res['d']*100:.1f}/{res['g']*100:.1f}/{res['c']*100:.1f}")


if __name__ == "__main__":
    ver = "OLD" if "OLD" in sys.argv else "NEW"
    S, SC = scen(ver)
    out = {}
    for n in ("Bear", "Base", "Bull"):
        out[n] = run(S, SC[n])
        show(out[n], f"{ver} {n}")
    if ver == "OLD":
        print("Published v1.1: Base 7.0% / 275.2; Bear -3.5% / 206.1; Bull 14.1% / 332.3")
