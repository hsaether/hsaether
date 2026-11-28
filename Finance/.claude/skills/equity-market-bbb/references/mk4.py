s = open('world3.py', encoding='utf-8').read()
R = [
 ("# Equity BBB 20 Nov 2026 leading-view note (skill 2026-11-18.1): world2.py (6 Nov) re-priced",
  "# Equity BBB 28 Nov 2026 weekly update (skill 2026-11-28.1): world3.py re-priced to the 27 Nov close (dl2/recent_1127.json), stub 34 days,\n"
  "# HY BBB 28 Nov NIBOR Base 4.80 / 4.79 / 4.49 / 4.31 and HY market Base 7.3%, company analyses MSFT v3.3 ($484.52), GOOGL v2.3 ($265.29),\n"
  "# NVDA v2.1 ($167.01), AMZN v2.1, MU v4.1; AI BBB 18 Nov rows (unchanged); oil BBB 28 Nov (Brent unchanged; World energy stays oil-only).\n"
  "# Was: Equity BBB 20 Nov 2026 leading-view note (skill 2026-11-18.1): world2.py (6 Nov) re-priced"),
 ("M.STUB = STUB = 41/365", "M.STUB = STUB = 34/365"),
 ("NIB = (4.80, 4.79, 4.78, 4.58)", "NIB = (4.80, 4.79, 4.49, 4.31)"),
 ('RC20 = json.load(open("dl2/recent_1120.json"))', 'RC20 = json.load(open("dl2/recent_1127.json"))'),
 ("EU5 = 1.0974539518356323; D20 = '2026-11-20'", "EU5 = 1.0972130298614502; D20 = '2026-11-27'"),
 (""" "CM": dict(names=["MSFT"], cons=22.11, stub=0.0, p_an=498.30, e27=20.77,
            V=dict(Bear=(337.7, 368.8, 404.3), Base=(561.1, 629.5, 692.1), Bull=(654.0, 790.0, 921.4)),""",
  """ "CM": dict(names=["MSFT"], cons=22.11, stub=0.0, p_an=484.52, e27=20.77,
            V=dict(Bear=(337.5, 368.7, 404.3), Base=(550.8, 623.7, 692.0), Bull=(642.4, 783.3, 921.4)),"""),
 (""" "CG": dict(names=["GOOGL", "GOOG"], cons=14.91, stub=0.22, p_an=272.66, e27=12.64,
            V=dict(Bear=(160.6, 179.5, 203.0), Base=(301.7, 335.8, 372.9), Bull=(367.3, 437.4, 518.9)),""",
  """ "CG": dict(names=["GOOGL", "GOOG"], cons=14.91, stub=0.22, p_an=265.29, e27=12.64,
            V=dict(Bear=(159.9, 178.9, 202.4), Base=(295.8, 331.9, 371.6), Bull=(360.5, 432.7, 517.0)),"""),
 (""" "CN": dict(names=["NVDA"], cons=15.21, stub=0.81, p_an=125.53, e27=13.99,
            V=dict(Bear=(103.9, 111.4, 119.9), Base=(147.5, 171.8, 196.4), Bull=(219.8, 308.0, 392.6)),""",
  """ "CN": dict(names=["NVDA"], cons=15.21, stub=0.81, p_an=167.01, e27=13.99,
            V=dict(Bear=(103.9, 111.4, 119.9), Base=(173.1, 184.2, 196.4), Bull=(254.4, 326.8, 392.6)),"""),
 ('print(f"World 20 Nov:', 'print(f"World 27 Nov:'),
 ("(\"Base=7.5% (HY market Base)\", lambda p: world(dp=p)[0]['Base']['irr'], 0.075)", "(\"Base=7.3% (HY market Base)\", lambda p: world(dp=p)[0]['Base']['irr'], 0.073)"),
]
bad = []
for a, b in R:
    n = s.count(a)
    if n != 1: bad.append((n, a[:70])); continue
    s = s.replace(a, b)
open('world4.py', 'w', encoding='utf-8').write(s)
print('bad', bad)
