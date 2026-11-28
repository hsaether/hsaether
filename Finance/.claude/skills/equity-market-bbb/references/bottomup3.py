# Equity BBB 28 Nov 2026 weekly update: Oslo bottom-up on Yahoo earningsTrend 28 Nov (CY26 / CY27), prices 27 Nov close (valq.py -> data/val.json).
# EPS converted at the Norges Bank 27 Nov fixings (USD 9.7518, EUR 10.685), the model's FX basis. OBX sample weights: DNB OBX ETF top holdings
# (Yahoo look-through of 9 Oct, not refreshed) repriced by each name's price move 9 Oct -> 27 Nov. Gas split (skill 2026-11-28.1): gas share of each
# producer's CY27 consensus earnings [A]; B_cons and G_cons from Aker BP and Equinor jointly.
import json
q = json.load(open("data/val.json"))
FX = {"NOK": 1, "USD": 9.7518, "EUR": 10.685}
W9 = {"EQNR": 16.1, "DNB": 10.4, "KOG": 7.3, "NHY": 6.7, "AKRBP": 6.2, "MOWI": 5.1, "STB": 4.9, "TEL": 4.7, "SUBC": 4.3, "YAR": 4.2,
      "ORK": 3.5, "GJF": 2.5, "FRO": 2.5, "VAR": 1.5}
P9 = {"EQNR": 417.9, "AKRBP": 353.7, "VAR": 53.2, "SUBC": 338.6, "FRO": 543.6, "DNB": 302.4, "STB": 187.9, "GJF": 254.2, "KOG": 295.4,
      "NHY": 78.9, "MOWI": 203.8, "TEL": 124.5, "YAR": 413.6, "ORK": 93.05}
BLK = {"EQNR": "E", "AKRBP": "E", "VAR": "E", "SUBC": "E", "FRO": "E", "DNB": "F", "STB": "F", "GJF": "F"}
# consensus 28 Nov (Yahoo earningsTrend; 0y = CY26, +1y = CY27), currency of EPS, analysts CY27. Yara: Yahoo labels USD, EPS is NOK (P/E check)
C = {"EQNR": (5.95716, 4.90658, "USD", 19), "AKRBP": (4.25805, 3.33673, "USD", 16), "VAR": (0.7491, 0.62034, "USD", 13),
     "SUBC": (2.858, 2.97064, "USD", 14), "FRO": (13.5325, 8.205, "USD", 4), "DNB": (26.65802, 28.75114, "NOK", 16),
     "STB": (11.39269, 13.58767, "NOK", 8), "GJF": (15.599, 17.5073, "NOK", 13), "KOG": (7.29817, 11.44114, "NOK", 10),
     "NHY": (8.24089, 7.42115, "NOK", 11), "MOWI": (1.1918, 1.4606, "EUR", 11), "TEL": (11.29208, 9.17152, "NOK", 14),
     "YAR": (48.03453, 39.65183, "NOK", 18), "ORK": (6.82378, 6.78969, "NOK", 8)}
C6 = {"EQNR": (5.86759, 4.65483), "AKRBP": (4.19978, 3.38032), "VAR": (0.76961, 0.60791), "SUBC": (2.63884, 2.69132), "FRO": (12.49122, 7.30763),
      "DNB": (26.64303, 28.44148), "STB": (11.53158, 13.52433), "GJF": (15.46425, 17.47045), "KOG": (7.31654, 11.41755), "NHY": (8.15768, 7.55935),
      "MOWI": (1.19445, 1.43753), "TEL": (11.73496, 9.19243), "YAR": (46.944, 40.50239), "ORK": (6.6119, 6.85612)}
GAS = {"EQNR": 0.44, "AKRBP": 0.12, "VAR": 0.40}      # European gas share of CY27 consensus earnings [A] (Equinor ~half gas by output; Aker BP ~10%; Var 32% standalone, COP ~50%)
P = {n: q[n+".OL"]["price"] for n in W9}
W = {n: W9[n]*P[n]/P9[n] for n in W9}; tw = sum(W.values()); tw9 = sum(W9.values())
Wn = {n: w*tw9/tw for n, w in W.items()}
tot = {b: [0, 0, 0, 0, 0] for b in "EFO"}; e26 = e27 = dy = e27o = 0; gasE = 0
print("name  blk  wt(27Nov)  P/E26  P/E27  g27   CY27 rev vs 6 Nov  fwd div yld  analysts")
for n, (a, b, c, na) in C.items():
    pe26 = P[n]/(a*FX[c]); pe27 = P[n]/(b*FX[c]); w = Wn[n]; bl = BLK.get(n, "O"); y = q[n+".OL"]["dy"]
    rev = b/C6[n][1]-1
    print(f"{n:6s} {bl}  {w:5.2f}  {pe26:6.1f} {pe27:6.1f} {b/a-1:+6.1%}  {rev:+6.1%}  {y*100:5.2f}%  {na}")
    t = tot[bl]; t[0] += w; t[1] += w/pe26; t[2] += w/pe27; t[3] += w*y; t[4] += w/pe27/(1+rev)
    e26 += w/pe26; e27 += w/pe27; dy += w*y; e27o += w/pe27/(1+rev); gasE += GAS.get(n, 0)*w/pe27
for b, (w, a, c, y, co) in tot.items():
    print(f"{b}: w {w:.1f} ({w/tw9:.0%}) P/E26 {w/a:.1f} P/E27 {w/c:.1f} EPS g {c/a-1:+.1%} share26 {a/e26:.1%} share27 {c/e27:.3f} fwd dy {y/w*100:.2f}% CY27 rev {c/co-1:+.1%}")
print(f"Index sample: P/E26 {tw9/e26:.3f} P/E27 {tw9/e27:.3f} EPS g {e27/e26-1:+.1%} fwd dy {dy/tw9*100:.2f}%  CY27 revision since 6 Nov (same weights) {e27/e27o-1:+.1%}")
print(f"Gas share of E block CY27 earnings {gasE/tot['E'][2]:.3f}; of index {gasE/e27:.3f}")
for n in ("EQNR", "AKRBP", "VAR", "SUBC", "FRO"): print(f"  {n} share of E block CY27 earnings {Wn[n]/(P[n]/(C[n][1]*FX[C[n][2]]))/tot['E'][2]:.3f}")
json.dump({"W": Wn, "P": P}, open("data/obxw.json", "w"))
# B_cons and G_cons: CY26 averages Brent 91.3 (Yahoo BZ=F daily Q1-Q3 78.77 / 96.94 / 91.50 + Q4 oil BBB stub 98.0), TTF 58.9 (TTF=F Q1-Q3 40.38 / 45.77 / 63.83 + Q4 stub 85.7)
B26 = (78.77+96.94+91.50+98.0)/4; G26 = (40.38+45.77+63.83+85.7)/4; CO, CG = 30.0, 16.0   # c = $30/boe for oil and gas (16 EUR/MWh at EUR/USD 1.0957, 1.7 MWh/boe) [A]
sg = {"EQNR": 0.40, "AKRBP": 0.10, "VAR": 0.35}       # gas share of CY26 earnings [A]
rE = C["EQNR"][1]/C["EQNR"][0]; rA = C["AKRBP"][1]/C["AKRBP"][0]; rV = C["VAR"][1]/C["VAR"][0]
# rE = (1-sE) x + sE y ; rA = (1-sA) x + sA y
sE, sA = sg["EQNR"], sg["AKRBP"]; x = (rA*sE - rE*sA)/((1-sA)*sE - (1-sE)*sA); y = (rE - (1-sE)*x)/sE
print(f"B26 {B26:.2f} G26 {G26:.2f}; ratios EQNR {rE:.4f} AKRBP {rA:.4f} VAR {rV:.4f}; x {x:.4f} y {y:.4f} -> B_cons {CO+x*(B26-CO):.1f} G_cons {CG+y*(G26-CG):.1f}; Var check {(1-sg['VAR'])*x+sg['VAR']*y:.3f}")
print(f"pure-oil B_cons: EQNR {CO+rE*(B26-CO):.1f} AKRBP {CO+rA*(B26-CO):.1f} VAR {CO+rV*(B26-CO):.1f}")
for sEq in (0.30, 0.50):
    x2 = (rA*sEq - rE*sA)/((1-sA)*sEq - (1-sEq)*sA); y2 = (rE - (1-sEq)*x2)/sEq
    print(f"  Equinor gas share {sEq}: B_cons {CO+x2*(B26-CO):.1f} G_cons {CG+y2*(G26-CG):.1f}")
