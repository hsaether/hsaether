import sys, os
sys.path.insert(0, os.getcwd())
import world4 as W
import osl5 as O
for ref in (0.196, 0.17):
    p = W.solve(lambda q: W.er(W.world(dp=q)[0])[2], ref); po = O.solve(lambda q: O.er(O.run(dp=q))[2], ref)
    print(f"ref {ref}: World {p*100:+.1f}% URTH NOK {W.URTH_NOK*(1+p):.0f} USD {197.66*(1+p):.1f} fwdPE {W.FPE0*(1+p):.1f} | Oslo {po*100:+.1f}% {O.LEV*(1+po):.0f} fwdPE {O.FPE0*(1+po):.1f}")
o = O.run(); print('Oslo r27 Bear/Base/Bull', [round(o[s]['r'][0]*100,1) for s in O.SC])
