"""Vår Energi (VAR) - attribution v1.0 (25 Nov 2026) -> v1.1 (29 Nov) -> v1.2 (3 Dec) -> v1.3 (3 Dec 2026),
docs/var-analysis.md change log. Run from this folder:  py var_attrib.py
Step 0 rebuilds v1.0 with the v1.3 engine (switches set to v1.0 values) and must give Base -22.1%, P_k 19.84;
step 6 must give v1.1 (Base -27.0%, P_k 17.56); step 7 gives v1.2 (Base -29.4%, P_k 16.54); step 8 switches the exit
to market pricing on the v1.2 cross-check definition (Base -9.3%, P_k 26.39); step 9 is the v1.3 FCF_norm
(COP synergy run-rate in the flow; Bull reversion tail added as a value) = v1.3.
"""
import datetime as dt
import var_model as vm

V10 = dict(
    VAL=dt.date(2026, 11, 25), P_NOK=44.65, USDNOK=9.792, EURUSD=10.735 / 9.792, Q3DIV=364.0,
    PP_NET=249.0 * 42 / 9.792 * .985, BN_CASH=235.0, FLOOR_ALL=False, INT_ACTUAL=False,
    BRENT={"Base": [97.1, 85, 82, 77, 76, 73, 72], "Bear": [97.1, 65, 65, 65, 65, 60, 60],
           "Bull": [97.1, 118, 118, 118, 118, 102, 90]},
    TTF={"Base": [93, 90.0, 68.9, 63.4, 59.9, 39.6, 28.7], "Bear": [93, 75, 45, 40, 38, 28, 24],
         "Bull": [93, 110, 95, 90, 90, 60, 40]},
    TTF_MID={"Base": 28, "Bear": 22, "Bull": 36}, VT_METHOD="nav", FCFN_XCHECK=True)
V11 = dict(
    VAL=vm.VAL, P_NOK=vm.P_NOK, USDNOK=vm.USDNOK, EURUSD=vm.EURUSD, Q3DIV=vm.Q3DIV, PP_NET=vm.PP_NET,
    BN_CASH=vm.BN_CASH, FLOOR_ALL=True, BRENT={k: list(v) for k, v in vm.BRENT.items()},
    TTF={k: list(v) for k, v in vm.TTF.items()}, TTF_MID=dict(vm.TTF_MID))


def setstate(st):
    for k, v in st.items():
        if isinstance(v, dict):
            getattr(vm, k).clear(); getattr(vm, k).update({a: (list(b) if isinstance(b, list) else b) for a, b in v.items()})
        else:
            setattr(vm, k, v)


def res():
    out = {}
    for sc in ("Bear", "Base", "Bull"):
        i, p, _ = vm.irr_pk(vm.run(sc), p=vm.P_NOK)
        out[sc] = (i, p)
    return out


steps = [
    ("0 v1.0 rebuilt", {}),
    ("1 price 44.01, FX 27 Nov, valuation 29 Nov (placement and BlueNord cash at the new fixing)",
     dict(VAL=V11["VAL"], P_NOK=V11["P_NOK"], USDNOK=V11["USDNOK"], EURUSD=V11["EURUSD"],
          PP_NET=V11["PP_NET"], BN_CASH=V11["BN_CASH"])),
    ("2 Q3-26 dividend to Var holders $364m -> $346m (NOK 3,415m at 9.8562)", dict(Q3DIV=V11["Q3DIV"])),
    ("3 Brent: oil BBB 28 Nov (stub 98.0, Base Q2/Q3 81/78, Bear/Bull Year-1 quarters)", dict(BRENT=V11["BRENT"])),
    ("4 TTF window paths: oil BBB 28 Nov (stub 85.7, Base 82/62/57/55, 37, 28; Bear, Bull)", dict(TTF=V11["TTF"])),
    ("5 TTF mid-cycle 28/22/36 -> 26/20/32 (oil BBB)", dict(TTF_MID=V11["TTF_MID"])),
    ("6 COP gas floor in every scenario (in the money in Base)  [= v1.1]", dict(FLOOR_ALL=True)),
    ("7 v1.2: interest on each period's average NIBD (not the opening $3.1bn)", dict(INT_ACTUAL=True)),
    ("8 v1.3: exit at market pricing, Oslo exit P/E x FCF_norm (v1.2 cross-check definition)", dict(VT_METHOD="pe")),
    ("9 v1.3: FCF_norm with the COP synergy run-rate; Bull tail as a value, not capitalised  [= v1.3]",
     dict(FCFN_XCHECK=False)),
]
setstate(V10)
prev = None
for lab, ch in steps:
    setstate(ch)
    r = res()
    line = " | ".join(f"{sc} {r[sc][0]*100:6.1f}% P_k {r[sc][1]:5.2f}" for sc in r)
    if prev:
        d = " | ".join(f"d{sc} {(r[sc][0]-prev[sc][0])*100:+5.1f} pp {r[sc][1]-prev[sc][1]:+5.2f}" for sc in r)
    else:
        d = ""
    print(f"{lab}\n   {line}\n   {d}")
    prev = r
print(f"MoS at P {vm.P_NOK}: " + ", ".join(f"{sc} {(prev[sc][1]/vm.P_NOK-1)*100:+.1f}%" for sc in prev))
