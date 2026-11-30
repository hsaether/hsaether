"""Storebrand (STB) v2.0 run (30 Nov 2026): decision figures, tables, sensitivities, triggers,
driver breakdown, Base return bridge, exit cross-check, Step 6b, attribution 24 Oct -> 30 Nov.
Run from this folder: `py stb_run.py` (writes results.json)."""
import copy
import json
from stb_model import INPUTS, COMMON, K, run, all3, solve_price, er, xirr, xnpv, d

V = 'NOV30'
inp = INPUTS[V]
P = inp['P']
res = all3(inp)
out = {}
f1 = lambda x: round(x, 1)
f2 = lambda x: round(x, 2)


def pr(*a):
    print(*a)


pr('== Decision (P %.2f, %s, T %.3f)' % (P, inp['val'], res['Base']['T']))
for n in ('Bear', 'Base', 'Bull'):
    x = res[n]
    pr(n, 'IRR %.2f%% Pk %.1f MoS %.1f%% VT %.1f sumD %.2f cap %.1f%% EPS %s D %s V %s S %s pe %s'
       % (x['irr'] * 100, x['pk'], x['mos'] * 100, x['VT'], x['sumD'], x['capital'] * 100,
          [f2(e) for e in x['eps']], [f2(e) for e in x['D']], [f1(e) for e in x['V']],
          [f1(e) for e in x['S']], [f2(e) for e in x['pe']]))
    pr('   op', [f2(e) for e in x['op']], 'grp', [f2(e) for e in x['grp']], 'ni', [f2(e) for e in x['ni']],
       'dv', [f2(e) for e in x['dv']], 'bvps', [f1(e) for e in x['bvps']],
       'roe', [f1(e * 100) for e in x['roe']], 'r', [f1(e * 100) for e in x['r']],
       'cc %.2f book_exit %.2f S26 %.2f' % (x['cash_conv'], x['book_exit'], x['S26']))
    out[n] = dict(irr=x['irr'], pk=x['pk'], mos=x['mos'], VT=x['VT'], sumD=x['sumD'], cap=x['capital'],
                  eps=x['eps'], D=x['D'], V=x['V'], S=x['S'], pe=x['pe'], grp=x['grp'], op=x['op'],
                  bvps=x['bvps'], roe=x['roe'], r=x['r'], cc=x['cash_conv'], dv=x['dv'])
b = res['Base']
pr('pe0 %.2f  Base CY27 EPS %.2f  P/E CY26E %.1f  P/B %.2f' % (b['pe0'], b['eps'][0], P / inp['eps26'], P / 78.10))
# buyback NOK per share outstanding
pr('buyback per share', [f2(b['bb'][i] * 1000 / ([b['S26s']] + b['S'])[i]) for i in range(3)])

# NOK path (Equity BBB 28 Nov: I-44 Bear +8/+6/+6%, Bull -2%); 30% of earnings on I-44
def nok_path(x, fac):
    m = [0.7 + 0.3 * (1 + f) for f in fac]
    t0 = x['t0']
    flows = [(t0, -x['P'])] + [(d(COMMON['pay'][i]), x['D'][i] * m[i]) for i in range(3)] + \
            [(d(COMMON['exit']), x['VT'] * m[2])]
    return xirr(flows, t0)
nokb = nok_path(res['Bear'], [0.08, 0.06, 0.06])
noku = nok_path(res['Bull'], [-0.02, -0.02, -0.02])
pr('NOK path Bear %.2f%% Bull %.2f%%' % (nokb * 100, noku * 100))
out['nok'] = dict(bear=nokb, bull=noku)

# Rule 1 screen / Rule 3
for n in ('Bear', 'Base', 'Bull'):
    x = res[n]
    ds = x['sumD'] / x['T'] / P
    gs = (x['eps'][2] / inp['eps26']) ** (1 / 3) - 1
    gv = (x['VT'] / P) ** (1 / x['T']) - 1
    c = x['irr'] - ds - gv
    ceil = (ds + gs) / K ** 2
    pr(n, 'screen d %.1f g %.1f = %.1f | dated d %.1f g %.1f c %.1f | Rule3 PE %.1f vs %.1f'
       % (ds * 100, gs * 100, (ds + gs) * 100, ds * 100, gv * 100, c * 100, P / inp['eps26'], ceil))
    out[n].update(d=ds, g_screen=gs, g=gv, c=c, ceil=ceil)

# structural
for n in ('Bear', 'Base', 'Bull'):
    s = run(inp, n, structural=True)
    x = res[n]
    gv_s = (s['VT'] / P) ** (1 / s['T']) - 1
    ds_s = s['sumD'] / s['T'] / P
    pr(n, 'structural %.2f%% cyclical %+.2f pp (dd %+.2f dg %+.2f)' % (
        s['irr'] * 100, (x['irr'] - s['irr']) * 100, (out[n]['d'] - ds_s) * 100, (out[n]['g'] - gv_s) * 100))
    out[n]['struct'] = s['irr']

# scenario-weighted reference
t0 = b['t0']
w = {'Bear': .25, 'Base': .5, 'Bull': .25}
Dw = [sum(w[n] * res[n]['D'][i] for n in w) for i in range(3)]
VTw = sum(w[n] * res[n]['VT'] for n in w)
flows = [(t0, -P)] + [(d(COMMON['pay'][i]), Dw[i]) for i in range(3)] + [(d(COMMON['exit']), VTw)]
ref = xirr(flows, t0)
bullpriced = (P - b['pk']) / (res['Bull']['pk'] - b['pk'])
pr('weighted ref %.2f%%  Bull priced %.0f%%' % (ref * 100, bullpriced * 100))
out['ref'] = ref
out['bull_priced'] = bullpriced

# E / R
E, R, ER = er(res, inp)
pr('E %.2f R %.1f E/R %.3f' % (E, R, ER))
out['er'] = dict(E=E, R=R, ER=ER)

# triggers
pk_tr = solve_price(inp, lambda r: r['Base']['irr'] - K)
er_tr = solve_price(inp, lambda r: er(r, inp)[2] - 0.254)
pre_tr = solve_price(inp, lambda r: r['Base']['irr'] - 0.073)
pr('Triggers: Base=k %.1f (%.1f%%), E/R=0.254 %.1f (%.1f%%), pre-alert 7.3%% %.1f (%.1f%%)' % (
    pk_tr, (pk_tr / P - 1) * 100, er_tr, (er_tr / P - 1) * 100, pre_tr, (pre_tr / P - 1) * 100))
out['triggers'] = dict(k=pk_tr, er=er_tr, pre=pre_tr)
for p in (pk_tr, er_tr, pre_tr):
    eps27 = all3(inp, P=p)['Base']['eps'][0]
    pr('  at %.1f: P/E on Base CY27 %.1f, on cons 13.59 %.1f, P/B %.2f' % (p, p / eps27, p / 13.59, p / 78.10))

# sensitivities (Base unless stated)
def sens(label, n='Base', **kw):
    x = run(inp, n, **kw)
    pr('%-58s %s IRR %.2f%% Pk %.1f MoS %.1f%%' % (label, n, x['irr'] * 100, x['pk'], x['mos'] * 100))
    return dict(irr=x['irr'], pk=x['pk'], mos=x['mos'])
S = {}
S['pe12'] = sens('Exit P/E 12.0', over=dict(exit_pe=12.0))
S['pe14'] = sens('Exit P/E 14.0', over=dict(exit_pe=14.0))
S['pe_today'] = sens('Exit P/E today %.2f' % b['pe0'], over=dict(exit_pe=b['pe0']))
lo, hi = 8, 30
for _ in range(80):
    mid = (lo + hi) / 2
    if run(inp, 'Base', over=dict(exit_pe=mid))['irr'] < K:
        lo = mid
    else:
        hi = mid
be_pe = (lo + hi) / 2
pr('Break-even exit P/E %.2f' % be_pe)
out['be_pe'] = be_pe
# exit P/E for pre-alert / HY Base 7.3%
lo, hi = 8, 30
for _ in range(80):
    mid = (lo + hi) / 2
    if run(inp, 'Base', over=dict(exit_pe=mid))['irr'] < 0.073:
        lo = mid
    else:
        hi = mid
pr('Exit P/E for 7.3%% %.2f' % ((lo + hi) / 2))
out['pe_73'] = (lo + hi) / 2
# break-even op growth (uniform)
lo, hi = 0.0, 0.4
for _ in range(80):
    mid = (lo + hi) / 2
    if run(inp, 'Base', over=dict(g=[mid] * 4))['irr'] < K:
        lo = mid
    else:
        hi = mid
be_g = (lo + hi) / 2
pr('Break-even uniform op growth %.1f%%' % (be_g * 100))
out['be_g'] = be_g
S['nib45'] = sens('NIBOR held at 4.5% through 2030', over=dict(nibor=[4.5] * 4))
S['g6'] = sens('Op growth +6% a year', over=dict(g=[0.06] * 4))
S['g11'] = sens('Op growth +11% a year', over=dict(g=[0.11] * 4))
S['ps04'] = sens('Profit sharing 0.4bn a year', over=dict(ps=[0.4] * 4))
S['bb_guided'] = sens('Buybacks at guidance 2.0/1.5/1.5', over=dict(bb=[2.0, 1.5, 1.5]))
S['bb_none'] = sens('No buybacks', over=dict(bb=[0, 0, 0]))
S['bear_pe9'] = sens('Bear exit P/E 9.0', n='Bear', over=dict(exit_pe=9.0))
S['bear_pe115'] = sens('Bear exit P/E 11.5 (Oslo Base exit)', n='Bear', over=dict(exit_pe=11.5))
# pending refinements: Knif 0.08, DPS >= +10% FY27-28, buybacks 1.5bn 2028-29
inp_p = copy.deepcopy(inp)
inp_p['knif_op'] = 0.08
xp = run(inp_p, 'Base', over=dict(div=('growth', 0.10, 0.50), bb=[2.0, 1.5, 1.5]))
pr('Pending refinements together: IRR %.2f%% Pk %.1f MoS %.1f%%' % (xp['irr'] * 100, xp['pk'], xp['mos'] * 100))
S['pending'] = dict(irr=xp['irr'], pk=xp['pk'], mos=xp['mos'])
# HY watch calls: spread +50 bp, FTD higher -> 2027 profit sharing -0.2bn, MTM -0.1bn
S['hywatch'] = sens('HY watch calls (2027 PS -0.2bn, MTM -0.1bn)',
                    over=dict(ps=[0.45, 0.70, 0.75, 0.75], mtm=[-0.10, 0, 0, 0]))
# tax case won: NOK 1.6bn reversed, paid out Apr 2028 (special dividend per share)
sp = 1.6 * 1000 / b['S'][0]
S['tax'] = sens('Tax case won: special dividend %.2f in Apr 2028' % sp, extra_div={2028: sp})
S['tax_bull'] = sens('Tax case won (Bull)', n='Bull', extra_div={2028: sp})
out['sens'] = S
out['tax_ps'] = sp

# driver breakdown: Base -> scenario, one driver at a time
def breakdown(n):
    tgt = inp['scen'][n]
    steps = []
    o1 = dict(g=tgt['g'], ps=tgt['ps'], mtm=tgt['mtm'], nibor=tgt['nibor'])
    x1 = run(inp, 'Base', over=o1)
    steps.append(('sector path (markets, NIBOR, profit sharing)', x1['irr']))
    o2 = dict(o1, exit_pe=tgt['exit_pe'], bear_pe=tgt['bear_pe'])
    x2 = run(inp, 'Base', over=o2)
    steps.append(('+ exit multiple %.1f' % tgt['exit_pe'], x2['irr']))
    o3 = dict(o2, bb=tgt['bb'], div=tgt['div'])
    x3 = run(inp, 'Base', over=o3)
    steps.append(('+ buybacks and dividend rule', x3['irr']))
    return steps
for n in ('Bear', 'Bull'):
    st = breakdown(n)
    pr(n, 'breakdown: Base %.2f ->' % (b['irr'] * 100), '; '.join('%s %.2f%%' % (a, v * 100) for a, v in st))
    out['bd_' + n] = st

# Base return bridge (per share): P -> sum D + V_T
nobb = run(inp, 'Base', over=dict(bb=[0, 0, 0]))
eps27, eps30 = b['eps'][0], b['eps'][3]
pe0 = b['pe0']
# organic EPS growth: no-buyback run, scaled to Base 2027 EPS
eps30_org = eps30 * (nobb['eps'][3] / nobb['eps'][0]) / (eps30 / eps27)
earn_org = pe0 * (eps27 * nobb['eps'][3] / nobb['eps'][0] - eps27)
earn_bb = pe0 * (eps30 - eps27) - earn_org
rerate = (inp['scen']['Base']['exit_pe'] - pe0) * eps30
pr('Bridge: P %.2f | EPS growth organic %+.1f, buybacks %+.1f | re-rating %+.1f | dividends %+.2f | = %.1f (check %.1f)'
   % (P, earn_org, earn_bb, rerate, b['sumD'], P + earn_org + earn_bb + rerate + b['sumD'], b['sumD'] + b['VT']))
cagr_eps = (eps30 / eps27) ** (1 / 3) - 1
cagr_org = (nobb['eps'][3] / nobb['eps'][0]) ** (1 / 3) - 1
pr('EPS CAGR 2027-30 %.1f%% (organic %.1f%%), de-rating %.1f%%/yr' % (
    cagr_eps * 100, cagr_org * 100, ((13.0 / pe0) ** (1 / b['T']) - 1) * 100))
out['bridge'] = dict(org=earn_org, bb=earn_bb, rerate=rerate, D=b['sumD'], cagr=cagr_eps, cagr_org=cagr_org)

# exit cross-check and implied growth after exit (Track A)
roe_x = b['roe'][3]
for r_ in (0.089, 0.099):
    for pe_ in (13.0, be_pe, 11.5):
        roe_used = roe_x if pe_ != 11.5 else 0.152
        g_ = (pe_ * r_ - 1) / (pe_ - 1 / roe_used)
        pr('implied g at r %.1f%%, P/E %.1f, ROE %.1f%%: %.2f%%' % (r_ * 100, pe_, roe_used * 100, g_ * 100))
for n, gl in (('Bear', .025), ('Base', .04), ('Bull', .0475)):
    x = res[n]
    pb = x['VT'] / x['bvps'][2]
    pr(n, 'exit P/E %.1f P/B %.2f ROE30 %.1f%% cc %.2f buyer return %.1f%%' % (
        inp['scen'][n]['exit_pe'], pb, x['roe'][3] * 100, x['cash_conv'],
        (x['cash_conv'] / inp['scen'][n]['exit_pe'] + gl) * 100))
    out[n]['pb_exit'] = pb

# Step 6b: price-implied (exit P/E and growth) already above; op growth for k shown
# exit consistency: Year-3 NIBOR vs mid-cycle, after tax, share of profit
for n in ('Bear', 'Base', 'Bull'):
    x = res[n]
    gap = COMMON['sens'] * (x['nibor'][2] - x['nibor'][3]) * (1 - COMMON['tax'])
    pr(n, 'exit consistency NIBOR %.2f vs %.2f: %.3f bn after tax = %.1f%% of 2029 profit; PS %.2f vs %.2f'
       % (x['nibor'][2], x['nibor'][3], gap, gap / x['ni'][2] * 100, x['ps'][2], x['ps'][3]))

# attribution 24 Oct check run -> 30 Nov
steps = []
a = copy.deepcopy(INPUTS['OCT24'])
def b3(i):
    r_ = all3(i)
    return r_['Base']['irr'], r_['Base']['pk'], r_['Bear']['irr'], r_['Bull']['irr']
steps.append(('24 Oct check run (P 188.40)', b3(a)))
a['val'] = '2026-11-30'
a['rest_bb'] = 0.40 * 0  # placeholder replaced below
a = copy.deepcopy(INPUTS['OCT24']); a['val'] = '2026-11-30'
steps.append(('date 30 Nov', b3(a)))
a['scen']['Base']['nibor'] = [4.79, 4.49, 4.31, 3.45]
steps.append(('HY BBB 28 Nov NIBOR path', b3(a)))
a['eps26'] = inp['eps26']; a['S0'] = inp['S0']; a['rest_bb'] = inp['rest_bb']
steps.append(('shares 30 Nov, Q4 consensus', b3(a)))
a['P'] = P
steps.append(('price 201.20', b3(a)))
for s, v in steps:
    pr('%-32s Base %.2f%% Pk %.1f Bear %.2f%% Bull %.2f%%' % (s, v[0] * 100, v[1], v[2] * 100, v[3] * 100))
out['attrib'] = steps
# standing 19 Oct -> 30 Nov
pr('19 Oct standing', b3(INPUTS['OCT19']))

json.dump(out, open('results.json', 'w'), indent=1, default=str)
