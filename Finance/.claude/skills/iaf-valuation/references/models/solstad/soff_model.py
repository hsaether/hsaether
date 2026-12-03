"""Solstad Offshore ASA (SOFF) IAF engine -- docs/solstad-analysis.md v1.0, 3 Dec 2026.
Standard library only. $m unless stated. Track B, look-through of the 27.27% Solstad Maritime (SOMA) stake.
Periods: Q4-26 (stub), Q1-27..Q4-27, 2028, 2029. Exit 31 Dec 2029.
Run from this folder: py soff_run.py
"""
import datetime as dt, copy, math

D = dt.date
PER = ["Q4-26", "Q1-27", "Q2-27", "Q3-27", "Q4-27", "2028", "2029"]
YRS = {"Q4-26": 0.25, "Q1-27": 0.25, "Q2-27": 0.25, "Q3-27": 0.25, "Q4-27": 0.25, "2028": 1.0, "2029": 1.0}
SC = ["Bear", "Base", "Bull"]
EXIT = D(2029, 12, 31)
GBPUSD = 1.33265  # Supply BBB convention

def yf(d0, d1):
    return (d1 - d0).days / 365.0

def ann(r, n):
    """PV annuity factor, fractional years allowed."""
    if n <= 0:
        return 0.0
    return (1 - (1 + r) ** (-n)) / r

def xnpv(r, cfs, d0):
    return sum(cf / (1 + r) ** yf(d0, d) for d, cf in cfs)

def xirr(cfs, d0, lo=-0.95, hi=3.0):
    f = lambda r: xnpv(r, cfs, d0)
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m) > 0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2

# ---------------------------------------------------------------- inputs
INP = dict(
    val_date=D(2026, 12, 2), P=72.50, fx=9.8416, k=0.12,
    sh=82.346796,                 # SOFF shares (m), AR 2025 note 9; no issue since
    soma_sh=465.358555, stake=0.2727, soma_px=28.65,
    # ---- Supply BBB rows (28 Nov): rate (k/day) and utilisation, by scenario and year (stub, 2027, 2028, 2029, mc)
    csv={  # NS CSV vessel-only, GBP
        "Bear": [(55, .90), (45, .78), (40, .74), (38, .72), (38, .75)],
        "Base": [(55, .90), (55, .85), (52, .83), (50, .82), (45, .80)],
        "Bull": [(55, .90), (62, .90), (65, .90), (65, .89), (52, .85)]},
    ahts={  # NS AHTS spot, GBP
        "Bear": [(43, .48), (45, .52), (38, .50), (35, .50), (30, .52)],
        "Base": [(43, .48), (52, .62), (65, .64), (60, .65), (38, .60)],
        "Bull": [(43, .48), (120, .70), (110, .72), (100, .72), (50, .66)]},
    ahts_q27={  # Year-1 quarters (rate) ; Base utilisation by quarter, Bear/Bull annual
        "Bear": ([43.2, 50.9, 36.9, 49.1], [.52] * 4),
        "Base": ([49.9, 58.8, 42.6, 56.7], [.60, .66, .60, .62]),
        "Bull": ([115.2, 135.6, 98.4, 130.8], [.70] * 4)},
    bah={  # Brazil AHTS, USD
        "Bear": [(72, .84), (58, .80), (55, .78), (55, .78), (55, .78)],
        "Base": [(72, .84), (70, .84), (70, .84), (72, .85), (62, .83)],
        "Bull": [(72, .84), (78, .87), (82, .88), (85, .89), (70, .87)]},
    bpsv={  # Brazil PSV, USD
        "Bear": [(40, .84), (33, .80), (31, .77), (31, .77), (31, .78)],
        "Base": [(40, .84), (38, .84), (38, .83), (40, .85), (36, .83)],
        "Bull": [(40, .84), (42, .87), (45, .89), (47, .90), (41, .87)]},
    # mid-cycle anchors ($m) and the age they refer to (years left at 25-year life)
    anc_csv={"Bear": 54, "Base": 81, "Bull": 111}, anc_csv_left=13,     # 12-yr-old 150-250 t CSV
    anc_ahts={"Bear": 14, "Base": 37, "Bull": 70}, anc_ahts_left=10,    # 15-yr-old large AHTS
    anc_bpsv={"Bear": 31, "Base": 46, "Bull": 62}, anc_bpsv_left=13,    # 12-yr-old Brazil PSV
    life=25.0, r_asset=0.08, r_anchor=0.08, all_tails=False, opex_csv=18.0, opex_ahts=15.0, opex_bpsv=13.0,
    # ---- SOMA (look-through)
    soma=dict(
        nibd_30sep=488.0, q3_div=56.0, q4_div=45.0, q4_ebitda=75.0, q4_capex=25.0, q4_int=10.0,
        core26=291.0, roll=0.03, rev_core=600.0, w_csv=0.80,
        open_={"Q1-27": .26, "Q2-27": .26, "Q3-27": .26, "Q4-27": .26, "2028": .54, "2029": .78},
        infl={"Q1-27": 2, "Q2-27": 2, "Q3-27": 2, "Q4-27": 2, "2028": 16, "2029": 24},
        spot_n=3, pi=0.93,
        maxbb={"Q4-26": 7.6, "Q1-27": 7.6, "Q2-27": 7.6, "Q3-27": 7.6, "Q4-27": 1.7},
        max_sale=125.0, tax=0.03, capex_q=15.0, r_int=0.075, payout=0.75,
        # backlog EBITDA ($m, ex Maximus) and firm days, from the Q3-26 chart [B]; mid-dates for PV
        backlog=[(D(2026, 12, 15), 22.8, 606, "Dec-26"),   # December third of Q4 (Oct-Nov is in NIBD)
                 (D(2027, 7, 1), 279.0, 7307, "2027"), (D(2028, 7, 1), 152.0, 4526, "2028"),
                 (D(2029, 7, 1), 83.6, 2420, "2029"), (D(2030, 10, 1), 68.4, 1980, "2030+")],
        re=0.95,
        signed_vy=8.0, signed_spec=0.8,   # vessel-years signed in the scenario running past T (cap 2 yrs) [A]
        max_recv_bb=25.7, max_recv_t=D(2027, 10, 7),
        bah_rev=120.0,  # revenue of the 7 term AHTS ($m/yr) for the Brazil AHTS exit tail [A]
    ),
    # SOMA fleet: (name, type, built, spec)  spec = earning power vs the BBB row class [A]
    soma_fleet=[
        ("Normand Ranger", "A", 2010, 1.0), ("Normand Ferking", "A", 2007, 1.0), ("Normand Prosper", "A", 2010, 1.0),
        ("Normand Drott", "A", 2010, 1.0), ("Normand Sigma", "A", 2014, 1.0), ("Normand Sirius", "A", 2014, 1.0),
        ("Normand Saracen", "A", 2010, 1.0), ("Normand Sagaris", "A", 2009, 1.0), ("Normand Scorpion", "A", 2009, 1.0),
        ("Normand Sapphire", "A", 2008, 1.0),
        ("Normand Energy", "C", 2007, 1.0), ("Normand Jarstein", "C", 2014, 1.0), ("Normand Navigator", "C", 2015, 1.0),
        ("Normand Frontier", "C", 2014, 1.0), ("Normand Sentinel", "C", 2015, 1.0), ("Normand Samson", "C", 2009, 1.0),
        ("Normand Vision", "C", 2014, 1.0), ("Normand Ocean", "C", 2014, 0.85), ("Normand Pacific", "C", 2010, 0.85),
        ("Normand Subsea", "C", 2009, 0.85), ("Normand Cutter", "C", 2001, 0.85), ("Normand Flower", "C", 2002, 0.85),
        ("Normand Mermaid", "C", 2002, 0.5), ("Normand Valiant", "C", 2008, 0.5), ("Normand Australis", "C", 2009, 0.5),
        ("Normand Baltic", "C", 2010, 0.5), ("Normand Commander", "C", 2006, 0.5), ("Normand Fortress", "C", 2006, 0.5),
        ("Normand Pioneer", "C", 1999, 0.5), ("Normand Poseidon", "C", 2009, 0.5)],
    # ---- SOFF own
    soff=dict(
        nibd0=-34.0,            # adjusted NIBD at 2 Dec (30 Sep -39 + Q3 div 24.7 - SOMA div 15.2 - Oct-Nov ops 9 + NI2 3 + int 1.5)
        cash0=150.0, debt_term=70.0, debt_bndes=40.0, amort_term_q=3.5, amort_bndes_q=1.75,
        nci=17.0, nci_pay="Q1-27",
        q4_opebitda=14.0,       # guide mid 65 - YTD 51
        ahts=12.0,              # contracted AHTS block EBITDA a year (all scenarios) [A]
        sup_jf=1.8, sup_spec=0.85, sup_built=2017.5,
        car_27=8.0, car_spec=1.3, car_built=2012.5,
        max_day=130.0, max_re=0.97, max_bb_day=83.3, max_spec=2.82, max_built=2016.5,
        max_class_capex=15.0, max_offhire_cost=2.4, max_loan=125.0, max_amort_yr=125.0 / 7,
        plat={"Bear": [16, 12, 10, 10], "Base": [20, 18, 16, 15], "Bull": [22, 22, 22, 20]},
        plat_mult={"Bear": 3, "Base": 4, "Bull": 5},
        ahts_nav0=38.0, ahts_T={"Bear": 8.0, "Base": 10.0, "Bull": 12.0},
        nisa0=23.0, nisa_T={"Bear": 10.0, "Base": 15.0, "Bull": 20.0},
        omega0=20.0, omega_T={"Bear": 14.0, "Base": 20.0, "Bull": 30.0},
        ni2_paid0=4.5, ni2={"Q4-26": 1.0, "Q1-27": 2.0, "Q2-27": 2.0, "Q3-27": 2.0, "Q4-27": 2.0, "2028": 10.0, "2029": 15.0},
        ni2_T={"Bear": 0.8, "Base": 1.0, "Bull": 1.2},
        maint_q=2.0, max_maint_yr=3.0, tax_q=0.25, r_debt=0.075, r_cash=0.03,
        own_payout=0.5,
    ),
    # Equity BBB NOK path (relative to spot), Bear and Bull
    fxpath={"Bear": {2027: 1.12, 2028: 1.09, 2029: 1.09}, "Base": {}, "Bull": {2027: 0.97, 2028: 0.97, 2029: 0.97}},
)

# payment dates
SOMA_PAY = {"Q3-26": D(2026, 11, 17), "Q4-26": D(2027, 2, 25), "Q1-27": D(2027, 5, 18), "Q2-27": D(2027, 7, 28),
            "Q3-27": D(2027, 11, 12)}
SOFF_PAY = {"Q4-26": D(2027, 2, 26), "Q1-27": D(2027, 5, 20), "Q2-27": D(2027, 7, 29), "Q3-27": D(2027, 11, 13),
            "Q4-27": D(2028, 2, 25)}
YIDX = {"Q4-26": 0, "Q1-27": 1, "Q2-27": 1, "Q3-27": 1, "Q4-27": 1, "2028": 2, "2029": 3}
QI = {"Q1-27": 0, "Q2-27": 1, "Q3-27": 2, "Q4-27": 3}


def age_left(built, when):
    """Years of the 25-year life left at date `when`; built = mid-year of build."""
    return 25.0 - (when.year + (when.timetuple().tm_yday - 1) / 365.0 - built)


def margins(I, s):
    """Annual mid-cycle margin per row-spec vessel ($m) from the BBB anchors."""
    ra = I["r_anchor"]
    return dict(C=I["anc_csv"][s] / ann(ra, I["anc_csv_left"]),
                A=I["anc_ahts"][s] / ann(ra, I["anc_ahts_left"]),
                P=I["anc_bpsv"][s] / ann(ra, I["anc_bpsv_left"]))


def lam(I):
    """Scale from the row's (rate x util x fx - opex) to the anchor margin (Base mid-cycle), per row."""
    mc = margins(I, "Base")   # anchors at r_anchor
    c = (I["csv"]["Base"][4][0] * I["csv"]["Base"][4][1] * GBPUSD - I["opex_csv"]) * 365 / 1000
    a = (I["ahts"]["Base"][4][0] * I["ahts"]["Base"][4][1] * GBPUSD - I["opex_ahts"]) * 365 / 1000
    p = (I["bpsv"]["Base"][4][0] * I["bpsv"]["Base"][4][1] - I["opex_bpsv"]) * 365 / 1000
    return dict(C=mc["C"] / c, A=mc["A"] / a, P=mc["P"] / p)


def row_margin_day(I, row, s, yi):
    """$k a day, row-spec vessel, anchor-consistent (lambda-scaled), for year index yi (0 stub .. 3 = 2029, 4 = mc)."""
    L = lam(I)
    if row == "C":
        r, u = I["csv"][s][yi]; return (r * u * GBPUSD - I["opex_csv"]) * L["C"]
    if row == "A":
        r, u = I["ahts"][s][yi]; return (r * u * GBPUSD - I["opex_ahts"]) * L["A"]
    if row == "P":
        r, u = I["bpsv"][s][yi]; return (r * u - I["opex_bpsv"]) * L["P"]


def soma_fleet_value(I, s, when, factor=1.0, life=None):
    m = margins(I, s)
    lf = life or I["life"]
    v = 0.0
    for name, t, built, spec in I["soma_fleet"]:
        left = lf - (25.0 - age_left(built + 0.5, when))
        v += spec * m[t] * ann(I["r_asset"], left)
    return v * factor


def blend_ratio(I, s, yi, ref):
    """Blended rate x util ratio (CSV / Brazil AHTS by revenue weight) of year yi vs reference index ref."""
    S = I["soma"]
    rc = I["csv"][s][yi][0] * I["csv"][s][yi][1] / (I["csv"][s][ref][0] * I["csv"][s][ref][1]) if ref != "stub" else \
        I["csv"][s][yi][0] * I["csv"][s][yi][1] / (I["csv"][s][0][0] * I["csv"][s][0][1])
    ra = I["bah"][s][yi][0] * I["bah"][s][yi][1] / (I["bah"][s][0][0] * I["bah"][s][0][1])
    return S["w_csv"] * rc + (1 - S["w_csv"]) * ra


# ---------------------------------------------------------------- SOMA
def soma_run(I, s, structural=False):
    S = I["soma"]
    eb, rows = {}, {}
    for p in PER:
        if p == "Q4-26":
            eb[p] = dict(core=None, spot=None, maxbb=S["maxbb"]["Q4-26"], tot=S["q4_ebitda"])
            continue
        yi = YIDX[p]; y = YRS[p]
        op = S["open_"][p]
        ratio = blend_ratio(I, s, yi, "stub")
        if structural:
            ratio = (S["w_csv"] * I["csv"][s][4][0] * I["csv"][s][4][1] / (I["csv"][s][0][0] * I["csv"][s][0][1])
                     + (1 - S["w_csv"]) * I["bah"][s][4][0] * I["bah"][s][4][1] / (I["bah"][s][0][0] * I["bah"][s][0][1]))
        core = (S["core26"] * (1 + S["roll"]) + S["rev_core"] * op * (ratio - 1)) * y - S["infl"][p]
        # spot AHTS
        if p in QI and not structural:
            rq, uq = I["ahts_q27"][s]
            rate, util = rq[QI[p]], uq[QI[p]]
        elif structural:
            rate, util = I["ahts"][s][4]
        else:
            rate, util = I["ahts"][s][yi]
        spot = S["spot_n"] * ((rate * util * GBPUSD * S["pi"] - I["opex_ahts"]) * 365 / 1000) * y
        mbb = S["maxbb"].get(p, 0.0)
        eb[p] = dict(core=core, spot=spot, maxbb=mbb, tot=core + spot + mbb)
    # flows
    nibd = S["nibd_30sep"]
    decl = {"Q3-26": S["q3_div"]}
    for p in PER:
        y = YRS[p]
        e = eb[p]["tot"]
        tax = S["tax"] * e
        capex = S["q4_capex"] if p == "Q4-26" else S["capex_q"] * 4 * y
        sale = S["max_sale"] if p == "Q4-27" else 0.0
        if p == "Q4-26":
            paid = decl["Q3-26"]
        elif p in QI:
            prev = PER[PER.index(p) - 1]; paid = decl[prev]
        intr = S["q4_int"] if p == "Q4-26" else S["r_int"] * nibd * y
        for _ in range(20):
            fcf = e - tax - capex - intr
            d = max(S["payout"] * fcf, 0.0)
            if p in ("2028", "2029"):
                carry = decl["Q4-27"] if p == "2028" else decl["2028"] * 0.25
                paid = carry + 0.75 * d
            n_end = nibd - fcf - sale + paid
            if p != "Q4-26":
                intr = S["r_int"] * (nibd + n_end) / 2 * y
        if p == "Q4-26":
            d = S["q4_div"]   # Q4-26 SOMA dividend [A]: between the quarter rule (~$28m) and the annual-policy reading (~$57m)
            n_end = nibd - fcf - sale + paid
        decl[p] = d
        rows[p] = dict(ebitda=e, core=eb[p]["core"], spot=eb[p]["spot"], maxbb=eb[p]["maxbb"], tax=tax, capex=capex,
                       interest=intr, fcf=fcf, sale=sale, div_decl=d, div_paid=paid, nibd=n_end)
        nibd = n_end
    return dict(rows=rows, decl=decl, nibd_T=nibd)


def soma_premium(I, s, after_T_only=False, pv_date=None):
    """PV of the margin above the scenario mid-cycle day on firm backlog (contracts firm today)."""
    S = I["soma"]; m = margins(I, s)
    n_c = sum(sp for _, t, _, sp in I["soma_fleet"] if t == "C"); n_a = sum(sp for _, t, _, sp in I["soma_fleet"] if t == "A")
    mc_day = (n_c * m["C"] + n_a * m["A"]) / (len(I["soma_fleet"]) * 365) * 1000  # $k a vessel-day
    tot = 0.0
    d0 = pv_date or I["val_date"]
    for d, ebt, days, lab in S["backlog"]:
        if after_T_only and lab != "2030+":
            continue
        prem = (ebt * 1000 / days * S["re"] - mc_day) * days / 1000
        tot += prem / (1 + I["r_asset"]) ** max(yf(d0, d), 0)
    return tot, mc_day


def soma_signed(I, s):
    S = I["soma"]
    c29 = I["csv"][s][3]; cmc = I["csv"][s][4]
    prem_day = (c29[0] * c29[1] - cmc[0] * cmc[1]) * GBPUSD * lam(I)["C"]
    return S["signed_vy"] * 365 * prem_day * S["signed_spec"] * S["re"] / 1000 / (1 + I["r_asset"]) ** 0.5


def tail_w():
    return 2 / 3 / 1.08 + 1 / 3 / 1.08 ** 2


def soma_tail(I, s):
    """Exit-consistency tails (SOMA level, $m): NS AHTS spot pool (Bear only: asset-implied > Bear mc) and the
    Brazil AHTS share of the term fleet (no BBB asset anchor -> tail in every material case)."""
    S = I["soma"]
    out = {}
    a29, amc = I["ahts"][s][3], I["ahts"][s][4]
    gap = (a29[0] * a29[1] - amc[0] * amc[1]) / (amc[0] * amc[1])
    t_spot = 0.0
    if abs(gap) > 0.10 and (s == "Bear" or I.get("all_tails")):
        t_spot = S["spot_n"] * (a29[0] * a29[1] - amc[0] * amc[1]) * GBPUSD * S["pi"] * 365 / 1000 * tail_w()
    out["spot"] = (gap, t_spot)
    b29, bmc = I["bah"][s][3], I["bah"][s][4]
    gb = (b29[0] * b29[1] - bmc[0] * bmc[1]) / (bmc[0] * bmc[1])
    t_b = 0.0
    if abs(gb) > 0.10:
        t_b = S["bah_rev"] * S["open_"]["2029"] * gb * tail_w()
    out["bah"] = (gb, t_b)
    c29, cmc = I["csv"][s][3], I["csv"][s][4]
    gc = (c29[0] * c29[1] - cmc[0] * cmc[1]) / (cmc[0] * cmc[1])
    t_c = 0.0
    if abs(gc) > 0.10 and I.get("all_tails"):
        n_c = sum(sp for _, t, _, sp in I["soma_fleet"] if t == "C")
        t_c = n_c * S["open_"]["2029"] * 365 * (c29[0] * c29[1] - cmc[0] * cmc[1]) * GBPUSD * lam(I)["C"] / 1000 * tail_w()
    out["csv"] = (gc, t_c)
    return out


def soma_nav(I, s, when, nibd, factor=1.0, signed=True, tails=True, life=None, prem_scen=None):
    fleet = soma_fleet_value(I, s, when, factor, life)
    S = I["soma"]
    ps = prem_scen or s
    if when == I["val_date"]:
        prem, _ = soma_premium(I, ps)
        recv = S["max_recv_bb"] / (1 + I["r_asset"]) ** (yf(when, D(2027, 5, 1))) + \
            S["max_sale"] / (1 + I["r_asset"]) ** yf(when, S["max_recv_t"])
        sig = 0.0; tl = 0.0
    else:
        prem, _ = soma_premium(I, ps, after_T_only=True, pv_date=EXIT)
        recv = 0.0
        sig = soma_signed(I, s) if signed else 0.0
        tl = sum(v[1] for v in soma_tail(I, s).values()) if tails else 0.0
    return dict(fleet=fleet, prem=prem, recv=recv, signed=sig, tail=tl, nibd=nibd,
                nav=fleet + prem + recv + sig + tl - nibd)


def soma_nibd_at_val(I):
    S = I["soma"]
    q4fcf = S["q4_ebitda"] * (1 - S["tax"]) - S["q4_capex"] - S["q4_int"]
    return S["nibd_30sep"] + S["q3_div"] - q4fcf * 2 / 3


# ---------------------------------------------------------------- SOFF
def soff_blocks(I, s, structural=False):
    """Operational adjusted EBITDA (after leases) by block and period."""
    O = I["soff"]
    out = {}
    for p in PER:
        if p == "Q4-26":
            out[p] = dict(ahts=None, sup=None, car=None, maxg=None, maxbb=None, plat=None, tot=O["q4_opebitda"]); continue
        yi = YIDX[p]; y = YRS[p]
        yi_eff = 4 if structural else yi
        ahts = O["ahts"] * y
        # Superior: Jan-Feb 2027 at current contract, then the CSV row x spec
        md = row_margin_day(I, "C", s, yi_eff) * O["sup_spec"]
        if p == "Q1-27":
            sup = O["sup_jf"] + md * 31 / 1000
        else:
            sup = md * 365 * y / 1000
        # Carioca: Equinor contract to Dec 2027, then the Brazil PSV row x WSV spec
        if p in QI:
            car = O["car_27"] / 4
        else:
            car = row_margin_day(I, "P", s, yi_eff) * O["car_spec"] * 365 / 1000
        # Maximus gross margin: class renewal Jan-Feb 2027, Saipem from 1 Mar 2027 (firm to May 2029), option to Apr 2030
        mday = O["max_day"] * O["max_re"]
        if p == "Q1-27":
            maxg = mday * 31 / 1000 - O["max_offhire_cost"]
        elif p in QI or p == "2028":
            maxg = mday * 365 * y / 1000
        else:  # 2029: firm Jan-May (151 d); option Jun-Dec (214 d): Base/Bull declared at the contract day, Bear open
            if s == "Bear" or structural:
                od = O["max_spec"] * row_margin_day(I, "C", s, 4 if structural else 3)
            else:
                od = mday
            maxg = (mday * 151 + od * 214) / 1000
        bbdays = {"Q1-27": 90, "Q2-27": 91, "Q3-27": 92, "Q4-27": 7}.get(p, 0)
        maxbb = O["max_bb_day"] * bbdays / 1000
        pl = O["plat"][s][yi - 1] if not structural else O["plat"][s][3]
        plat = pl * y
        out[p] = dict(ahts=ahts, sup=sup, car=car, maxg=maxg, maxbb=maxbb, plat=plat,
                      tot=ahts + sup + car + maxg - maxbb + plat)
    return out


def soff_assets_T(I, s, factor=1.0, signed=True, tails=True, life=None):
    O = I["soff"]; m = margins(I, s); lf = life or I["life"]
    left = lambda built: lf - (25.0 - age_left(built, EXIT))
    sup = O["sup_spec"] * m["C"] * ann(I["r_asset"], left(O["sup_built"])) * factor
    car = O["car_spec"] * m["P"] * ann(I["r_asset"], left(O["car_built"])) * factor
    mx = O["max_spec"] * m["C"] * ann(I["r_asset"], left(O["max_built"])) * factor
    # option period after T (Jan-Apr 2030, ~110 d) signed in Base/Bull
    mx_sig = 0.0
    if s != "Bear" and signed:
        mx_sig = (O["max_day"] * O["max_re"] - O["max_spec"] * m["C"] / 365 * 1000) * 110 / 1000 / 1.08 ** 0.15
    # Carioca exit tail (Brazil PSV row, no asset-implied reason in the BBB)
    p29, pmc = I["bpsv"][s][3], I["bpsv"][s][4]
    g = (p29[0] * p29[1] - pmc[0] * pmc[1]) / (pmc[0] * pmc[1])
    car_tail = (p29[0] * p29[1] - pmc[0] * pmc[1]) * lam(I)["P"] * O["car_spec"] * 365 / 1000 * tail_w() if (abs(g) > 0.10 and tails) else 0.0
    c29, cmc = I["csv"][s][3], I["csv"][s][4]
    gs = (c29[0] * c29[1] - cmc[0] * cmc[1]) / (cmc[0] * cmc[1])
    if I.get("all_tails") and abs(gs) > 0.10 and tails:
        car_tail += O["sup_spec"] * 365 * (c29[0] * c29[1] - cmc[0] * cmc[1]) * GBPUSD * lam(I)["C"] / 1000 * tail_w()
    return dict(sup=sup, car=car, mx=mx, mx_sig=mx_sig, car_tail=car_tail, car_gap=g,
                plat=O["plat"][s][3] * O["plat_mult"][s], ahts=O["ahts_T"][s], nisa=O["nisa_T"][s],
                omega=O["omega_T"][s])


def soff_nav0(I, s, factor=1.0, soma_mode="look", life=None):
    """NAV at the valuation date at scenario s mid-cycle marks (firm-today premium only)."""
    O = I["soff"]; m = margins(I, s); lf = life or I["life"]
    vd = I["val_date"]
    left = lambda built: lf - (25.0 - age_left(built, vd))
    sn = soma_nav(I, s, vd, soma_nibd_at_val(I), factor, life=life)
    soma_look = I["stake"] * sn["nav"]
    soma_mkt = I["stake"] * I["soma_sh"] * I["soma_px"] / I["fx"]
    soma_v = soma_look if soma_mode == "look" else soma_mkt
    sup = O["sup_spec"] * m["C"] * ann(I["r_asset"], left(O["sup_built"])) * factor
    car = O["car_spec"] * m["P"] * ann(I["r_asset"], left(O["car_built"])) * factor
    mx = O["max_spec"] * m["C"] * ann(I["r_asset"], left(O["max_built"])) * factor
    # Saipem firm Mar-27 to May-29: premium over the scenario mid-cycle day
    mc_day = O["max_spec"] * m["C"] / 365 * 1000
    mx_prem = (O["max_day"] * O["max_re"] - mc_day) * 790 / 1000 / 1.08 ** 1.2
    # lease liability: remaining bareboat to 7 Oct 2027 + option 125, PV at the asset rate
    bb = O["max_bb_day"] * 309 / 1000 / 1.08 ** 0.45
    opt = O["max_loan"] / 1.08 ** yf(vd, D(2027, 10, 7))
    plat = O["plat"][s][3] * O["plat_mult"][s]
    nav = (soma_v + mx + mx_prem - bb - opt + sup + car + O["ahts_nav0"] + plat + O["nisa0"] + O["omega0"]
           + O["ni2_paid0"] - O["nibd0"] - O["nci"])
    return dict(nav=nav, soma=soma_v, soma_look=soma_look, soma_mkt=soma_mkt, soma_nav=sn, mx=mx, mx_prem=mx_prem,
                lease=bb + opt, sup=sup, car=car, ahts=O["ahts_nav0"], plat=plat, nisa=O["nisa0"],
                omega=O["omega0"], ni2=O["ni2_paid0"], nibd=O["nibd0"], nci=O["nci"])


def run(I0, s, structural=False, overrides=None, factor=1.0, signed=True, tails=True, life=None,
        soma_exit="look", use_fxpath=False, soma_path=None, own_path=None, exit_scen=None, other_scen=None):
    """Full SOFF run for scenario s. soma_path/own_path/exit_scen/other_scen allow the driver breakdown."""
    I = copy.deepcopy(I0)
    if overrides:
        for k, v in overrides.items():
            if "." in k:
                a, b = k.split("."); I[a][b] = v
            else:
                I[k] = v
    O = I["soff"]
    sp = soma_path or s; op = own_path or s; es = exit_scen or s; os_ = other_scen or s
    SM = soma_run(I, sp, structural)
    BL = soff_blocks(I, op, structural)
    stake_sh = I["stake"] * I["soma_sh"]
    nibd = O["nibd0"]; debt = O["debt_term"] + O["debt_bndes"]; cash = debt - nibd
    decl, paid_soff, rows = {}, {}, {}
    soma_ps = {p: SM["decl"][p] / I["soma_sh"] for p in SM["decl"]}  # $ per SOMA share declared
    for p in PER:
        y = YRS[p] if p != "Q4-26" else 1 / 12   # stub: December only (Oct-Nov cash is in nibd0)
        e = BL[p]["tot"] * (1 / 3 if p == "Q4-26" else 1.0)
        tax = O["tax_q"] * 4 * y
        maint = O["maint_q"] * 4 * y + (O["max_class_capex"] if p == "Q1-27" else 0.0) + \
            (O["max_maint_yr"] * y if p in ("2028", "2029") else (O["max_maint_yr"] / 4 if p == "Q4-27" else 0.0))
        ni2 = O["ni2"][p]
        nci = O["nci"] if p == O["nci_pay"] else 0.0
        # SOMA dividends received in the period (cash)
        if p == "Q4-26":
            soma_in = 0.0  # Q3 SOMA dividend (17 Nov) is already in nibd0
        elif p in QI:
            prev = PER[PER.index(p) - 1]; soma_in = soma_ps[prev] * stake_sh
        elif p == "2028":
            soma_in = (soma_ps["Q4-27"] + 0.75 * soma_ps["2028"]) * stake_sh
        else:
            soma_in = (0.25 * soma_ps["2028"] + 0.75 * soma_ps["2029"]) * stake_sh
        # debt schedule
        am = (O["amort_term_q"] + O["amort_bndes_q"]) * 4 * y if p != "Q4-26" else 0.0
        new_debt = O["max_loan"] if p == "Q4-27" else 0.0
        purchase = O["max_loan"] if p == "Q4-27" else 0.0
        if p == "Q4-27":
            am += O["max_amort_yr"] * 0.25
        elif p in ("2028", "2029"):
            am += O["max_amort_yr"]
        debt_end = debt - am + new_debt
        # dividends paid in the period (SOFF)
        if p == "Q4-26":
            dpaid = 0.0  # Q3 dividend paid 20 Nov: in nibd0
        elif p in QI:
            dpaid = decl[PER[PER.index(p) - 1]]
        intr = (O["r_debt"] * debt - O["r_cash"] * max(cash, 0)) * y
        for _ in range(25):
            mf = e - tax - intr - maint
            own_ads = mf - am - ni2 - nci  # own cash after debt service, growth equity and NCI
            soma_decl = soma_ps[p] * stake_sh
            d = soma_decl + O["own_payout"] * max(own_ads * (3 if p == "Q4-26" else 1), 0.0)
            if p in ("2028", "2029"):
                carry = decl["Q4-27"] if p == "2028" else decl["2028"] * 0.25
                dpaid = carry + 0.75 * d
            n_end = nibd - mf + ni2 + nci + purchase - soma_in + dpaid
            c_end = debt_end - n_end
            intr = (O["r_debt"] * (debt + debt_end) / 2 - O["r_cash"] * max((cash + c_end) / 2, 0)) * y
        decl[p] = d; paid_soff[p] = dpaid
        rows[p] = dict(ebitda=e, blocks=BL[p], tax=tax, interest=intr, maint=maint, mfcf=mf, amort=am,
                       fcf_ads=mf - am, ni2=ni2, nci=nci, soma_in=soma_in, purchase=purchase, div_decl=d,
                       div_paid=dpaid, nibd=n_end, debt=debt_end, cash=c_end, soma_decl=soma_decl)
        nibd, debt, cash = n_end, debt_end, c_end
    # D_t to a buyer today (declared Q4-26 onward), at payment dates
    divs = [(SOFF_PAY[q], decl[q]) for q in ["Q4-26", "Q1-27", "Q2-27", "Q3-27", "Q4-27"]]
    for yname, yr in (("2028", 2028), ("2029", 2029)):
        dq = decl[yname] / 4
        divs += [(D(yr, 5, 20), dq), (D(yr, 7, 29), dq), (D(yr, 11, 13), dq)]
        if yr == 2028:
            divs.append((D(2029, 2, 25), dq))
    divs = [(d, v) for d, v in divs if I["val_date"] < d <= EXIT]
    # exit values
    sn_T = soma_nav(I, es, EXIT, SM["nibd_T"], factor, signed, tails and not structural, life, prem_scen=es)
    soma_T = I["stake"] * sn_T["nav"]
    A = soff_assets_T(I, es, factor, signed and not structural, tails and not structural, life)
    Ao = soff_assets_T(I, os_, factor, signed and not structural, tails and not structural, life)
    ni2_T = (O["ni2_paid0"] + sum(O["ni2"].values())) * O["ni2_T"][os_]
    assets = dict(soma=soma_T, mx=A["mx"], mx_sig=A["mx_sig"], sup=A["sup"], car=A["car"], car_tail=A["car_tail"],
                  ahts=Ao["ahts"], plat=Ao["plat"], nisa=Ao["nisa"], omega=Ao["omega"], ni2=ni2_T)
    if soma_exit == "mkt":   # sensitivity: SOMA at today's P/NAV_0 (Base) applied to its NAV at T
        n0 = soma_nav(I, "Base", I["val_date"], soma_nibd_at_val(I))["nav"]
        ratio = I["soma_sh"] * I["soma_px"] / I["fx"] / n0
        assets["soma"] = soma_T * ratio
    VT = sum(assets.values()) - nibd
    fxp = I["fxpath"][s] if use_fxpath else {}
    fx = I["fx"]
    nok = lambda v, d: v * fx * fxp.get(d.year, 1.0) / I["sh"]
    cfs = [(d, nok(v, d)) for d, v in divs]
    vt_nok = VT * fx * fxp.get(2029, 1.0) / I["sh"]
    P = I["P"]; vd = I["val_date"]
    irr = xirr([(vd, -P)] + cfs + [(EXIT, vt_nok)], vd)
    k = I["k"]
    Pk = sum(v / (1 + k) ** yf(vd, d) for d, v in cfs) + vt_nok / (1 + k) ** yf(vd, EXIT)
    T = yf(vd, EXIT)
    return dict(I=I, soma=SM, rows=rows, decl=decl, paid=paid_soff, divs=divs, cfs=cfs, assets=assets, soma_T=sn_T,
                VT=VT, VT_nok=vt_nok, nibd_T=nibd, debt_T=debt, cash_T=cash, irr=irr, Pk=Pk, T=T,
                sumD=sum(v for _, v in cfs), P=P)


def nokps(x, I):
    return x * I["fx"] / I["sh"]


def soma_irr(I0, s, px=None):
    """SOMA alone at its market price on our scenario: dividends declared Q4-26 onward at SOMA pay dates, NAV at T."""
    I = copy.deepcopy(I0)
    SM = soma_run(I, s)
    fx = I["fx"]; n = I["soma_sh"]
    ps = lambda v: v * fx / n
    divs = [(SOMA_PAY[q], ps(SM["decl"][q])) for q in ["Q4-26", "Q1-27", "Q2-27", "Q3-27"]]
    divs.append((D(2028, 2, 25), ps(SM["decl"]["Q4-27"])))
    for yname, yr in (("2028", 2028), ("2029", 2029)):
        dq = ps(SM["decl"][yname] / 4)
        divs += [(D(yr, 5, 18), dq), (D(yr, 7, 28), dq), (D(yr, 11, 12), dq)]
        if yr == 2028:
            divs.append((D(2029, 2, 25), dq))
    nav_T = soma_nav(I, s, EXIT, SM["nibd_T"])["nav"]
    vt = ps(nav_T)
    P = px or I["soma_px"]
    vd = I["val_date"]
    irr = xirr([(vd, -P)] + divs + [(EXIT, vt)], vd)
    pk = sum(v / 1.12 ** yf(vd, d) for d, v in divs) + vt / 1.12 ** yf(vd, EXIT)
    return dict(irr=irr, Pk=pk, VT=vt, sumD=sum(v for _, v in divs))
