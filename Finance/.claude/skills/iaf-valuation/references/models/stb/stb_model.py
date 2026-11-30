"""Storebrand (STB) IAF model -- docs/storebrand-analysis.md.

Version: v2.0 re-mark of 30 Nov 2026 (iaf-valuation 2026-11-27.1). Rebuilt from the published
inputs of the 19 Oct 2026 build (the 19 Oct and 24 Oct scratch scripts were not kept).
Input sets:
  OCT19  -- the 19 Oct 2026 build (P 189.00); must reproduce Base 5.3% / P_k 156.9,
            Bear -7.2% / 107.7, Bull 12.9% / 193.6.
  OCT24  -- the 24 Oct check run (P 188.40, Q3 facts); published 5.7% / 158.3, -6.9% / 108.6,
            13.4% / 195.4.
  NOV30  -- this run: P 201.20 (30 Nov close), Q3 facts, shares from the 30 Nov buyback status,
            HY BBB 28 Nov NIBOR path (Base 2028-29 4.49 / 4.31).
Standard library only. Track A: EPS x exit P/E, dividends at payment dates, buybacks through
the share count. Units: profit NOK bn, shares m, per-share NOK.
"""
import copy
import datetime as dt

K = 0.12
YEARS = [2027, 2028, 2029, 2030]


def d(s):
    return dt.date.fromisoformat(s)


BASE_SCEN = {
    'Base': dict(g=[0.09, 0.08, 0.07, 0.06], ps=[0.65, 0.70, 0.75, 0.75], mtm=[0, 0, 0, 0],
                 nibor=[4.79, 4.39, 3.86, 3.45], bb=[2.0, 2.0, 2.0], exit_pe=13.0,
                 div=('rule', 0.30, 0.50), bear_pe=False),
    'Bear': dict(g=[-0.12, 0.06, 0.09, 0.08], ps=[0.10, 0.35, 0.50, 0.60], mtm=[-0.30, 0, 0, 0],
                 nibor=[4.21, 3.55, 3.50, 3.25], bb=[0.0, 1.0, 1.5], exit_pe=10.5,
                 div=('held', 6.00), bear_pe=True),
    'Bull': dict(g=[0.12, 0.11, 0.10, 0.09], ps=[0.80, 0.85, 0.90, 0.90], mtm=[0, 0, 0, 0],
                 nibor=[4.65, 4.15, 3.65, 3.45], bb=[2.5, 2.5, 2.5], exit_pe=14.5,
                 div=('rule', 0.40, 0.52), bear_pe=False),
}
MIDCYCLE = {'Base': 3.45, 'Bear': 3.25, 'Bull': 3.45}

INPUTS = {
    'OCT19': dict(P=189.00, val='2026-10-19', S0=415.66, rest_bb=0.35, knif_sh=3.0,
                  op26=4.45, knif_op=0.04, book26=32.94, knif_eq=0.56, eps26=11.36,
                  nibor_window=4.38, scen=copy.deepcopy(BASE_SCEN)),
    'OCT24': dict(P=188.40, val='2026-10-24', S0=418.41, rest_bb=0.40, knif_sh=0.0,
                  op26=4.49, knif_op=0.04, book26=33.8, knif_eq=0.0, eps26=11.18,
                  nibor_window=4.38, scen=copy.deepcopy(BASE_SCEN)),
}
n30 = dict(P=201.20, val='2026-11-30', S0=416.82, rest_bb=0.093, knif_sh=0.0,
           op26=4.49, knif_op=0.04, book26=33.8, knif_eq=0.0, eps26=11.13,
           nibor_window=4.55, scen=copy.deepcopy(BASE_SCEN))
n30['scen']['Base']['nibor'] = [4.79, 4.49, 4.31, 3.45]   # HY BBB 28 Nov market path
INPUTS['NOV30'] = n30

COMMON = dict(exit='2029-12-31', pay=['2027-04-23', '2028-04-23', '2029-04-23'], tax=0.21,
              sens=0.25, div26=6.00, amort=0.25)


def xnpv(r, flows, t0):
    return sum(cf / (1 + r) ** ((day - t0).days / 365.0) for day, cf in flows)


def xirr(flows, t0):
    lo, hi = -0.9, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if xnpv(mid, flows, t0) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def run(inp, name, P=None, over=None, pe0=None, structural=False, extra_div=None):
    """Run one scenario. over: dict of overrides on the scenario. extra_div: {year: NOK/share}."""
    sc = copy.deepcopy(inp['scen'][name])
    if over:
        sc.update(over)
    P = inp['P'] if P is None else P
    t0 = d(inp['val'])
    g, ps, mtm, nib = list(sc['g']), list(sc['ps']), list(sc['mtm']), list(sc['nibor'])
    # operating profit (Knif added flat, outside the compounding)
    lvl, op = inp['op26'], []
    for gi in g:
        lvl *= 1 + gi
        op.append(lvl)
    if structural:
        c = (op[-1] / inp['op26']) ** 0.25 - 1
        op = [inp['op26'] * (1 + c) ** (i + 1) for i in range(4)]
        nib = [MIDCYCLE[name]] * 4
        ps = [ps[-1]] * 4
        mtm = [0, 0, 0, 0]
    op = [o + inp['knif_op'] for o in op]
    grp = [op[i] + ps[i] + COMMON['sens'] * nib[i] + mtm[i] for i in range(4)]
    ni = [x * (1 - COMMON['tax']) for x in grp]
    S26 = inp['S0'] - inp['rest_bb'] * 1000 / P
    S26s = S26 + inp['knif_sh']
    if pe0 is None:
        pe0 = P / base_eps27(inp, P)
    ex = sc['exit_pe']
    if sc['bear_pe']:
        pe = [ex, ex, ex]
    else:
        pe = [pe0 + (ex - pe0) * (i + 1) / 3 for i in range(3)]
    # fixed point on year-end values
    V = [P, P, P]
    for _ in range(200):
        S, prev, Vprev = [], S26s, P
        for i in range(3):
            s = prev - sc['bb'][i] * 1000 / (P if i == 0 else V[i - 1])
            S.append(s)
            prev = s
        eps = [ni[0] * 1000 / ((S26s + S[0]) / 2), ni[1] * 1000 / ((S[0] + S[1]) / 2),
               ni[2] * 1000 / ((S[1] + S[2]) / 2), ni[3] * 1000 / S[2]]
        Vn = [pe[0] * eps[1], pe[1] * eps[2], pe[2] * eps[3]]
        if max(abs(a - b) for a, b in zip(V, Vn)) < 1e-10:
            V = Vn
            break
        V = Vn
    # dividends declared FY27-FY29 (FY29 is inside V_T, cum dividend)
    dv = []
    prevd = COMMON['div26']
    for i in range(3):
        if sc['div'][0] == 'held':
            x = sc['div'][1]
        elif sc['div'][0] == 'growth':      # max(prev x (1 + step), payout x EPS)
            x = max(prevd * (1 + sc['div'][1]), sc['div'][2] * eps[i])
        else:
            x = max(prevd + sc['div'][1], sc['div'][2] * eps[i])
        dv.append(x)
        prevd = x
    D = [COMMON['div26'], dv[0], dv[1]]
    if extra_div:
        for yr, amt in extra_div.items():
            D[yr - 2027] += amt
    VT = V[2]
    flows = [(t0, -P)] + [(d(COMMON['pay'][i]), D[i]) for i in range(3)] + [(d(COMMON['exit']), VT)]
    irr = xirr(flows, t0)
    pk = xnpv(K, flows[1:], t0)
    T = (d(COMMON['exit']) - t0).days / 365.0
    # book roll (reporting only)
    B, starts, bvps, roe = inp['book26'], [S26s, S[0], S[1]], [], []
    for i in range(3):
        opening = B + (inp['knif_eq'] if i == 0 else 0)
        roe.append(ni[i] / opening)
        B = opening + ni[i] - COMMON['amort'] - D[i] * starts[i] / 1000 - sc['bb'][i]
        bvps.append(B * 1000 / S[i])
    roe.append(ni[3] / B)
    yr_vals = [P] + V
    r = [(D[i] + V[i] - yr_vals[i]) / yr_vals[i] for i in range(3)]
    cash_conv = (dv[2] * S[2] / 1000 + sc['bb'][2]) / ni[2]
    return dict(irr=irr, pk=pk, mos=pk / P - 1, VT=VT, D=D, sumD=sum(D), dv=dv, eps=eps, op=op,
                grp=grp, ni=ni, S=S, S26=S26, S26s=S26s, V=V, pe=pe, pe0=pe0, T=T, r=r,
                bvps=bvps, roe=roe, book_exit=B, cash_conv=cash_conv, flows=flows, P=P, t0=t0,
                capital=(sum(D) + VT) / P - 1, nibor=nib, ps=ps, bb=sc['bb'])


def base_eps27(inp, P):
    sc = inp['scen']['Base']
    op = inp['op26'] * (1 + sc['g'][0]) + inp['knif_op']
    ni = (op + sc['ps'][0] + COMMON['sens'] * sc['nibor'][0] + sc['mtm'][0]) * (1 - COMMON['tax'])
    S26s = inp['S0'] - inp['rest_bb'] * 1000 / P + inp['knif_sh']
    S27 = S26s - sc['bb'][0] * 1000 / P
    return ni * 1000 / ((S26s + S27) / 2)


def all3(inp, P=None, **kw):
    return {n: run(inp, n, P=P, **kw) for n in ('Bear', 'Base', 'Bull')}


def solve_price(inp, f, lo=60, hi=400):
    """Price p where f(results at p) crosses zero (f decreasing in p)."""
    for _ in range(80):
        mid = (lo + hi) / 2
        if f(all3(inp, P=mid)) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def er(res, inp):
    E = res['Base']['irr'] * 100 - inp['nibor_window']
    R = (res['Base']['r'][0] - res['Bear']['r'][0]) * 100
    return E, R, E / R


if __name__ == '__main__':
    for v in ('OCT19', 'OCT24', 'NOV30'):
        res = all3(INPUTS[v])
        print(v, ' '.join(f"{n} {res[n]['irr']*100:.2f}% Pk {res[n]['pk']:.1f}"
                          for n in ('Bear', 'Base', 'Bull')))
