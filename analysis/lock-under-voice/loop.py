"""loop.py : the repeat on the right beneath the voice (change 3 of CHECKS.txt). One loop through the whole break, or a new start at each clip? And its likeness to the letters' joins."""
from common import *; import json
P = json.load(open(W+"place.json")); L = dec(LOCK, 2, 0, 62); D = bp(L, 15, 320)[::16]; R = SR//16; Q = [(p//16, q//16) for c, p, q in P["pauses"] if q-p > 40000]; J = [CUT[c][0]+P["letters"][c]["lag"]/SR for c in "LOCK"]
print("starts of the clips, s:", np.round(J, 3))
for s, w in ((1, "right"), (0, "left")):
    print(w); M = {}
    for i in range(4):
        for j in range(i+1, 4):
            a = D[Q[i][0]:Q[i][0]+R*9//10, s]; k = ncc(a, D[Q[j][0]-0:Q[j][1], s]); lag = Q[j][0]-Q[i][0]+int(k.argmax()); print(f"  pause {i+1} in pause {j+1}: best likeness {k.max():.3f} at a distance of {lag*16} samples = {lag*16/35517:.3f} repeats of 35,517; distance of the clip starts {(J[j]-J[i])*SR:.0f}")
    # one loop fitted to all four pauses, any length
    best = []
    for per in np.arange(1500, 3200, .25) if s else np.arange(900, 3200, .25):
        n = int(per); num = np.zeros(n+1); cnt = np.zeros(n+1); E = 0
        for p, q in Q:
            i = np.arange(p, q); b = (i % per).astype(int); np.add.at(num, b, D[p:q, s]); np.add.at(cnt, b, 1); E += (D[p:q, s]**2).sum()
        m = num/np.maximum(cnt, 1); expl = (num*m).sum()/E; dof = (cnt > 0).sum()/cnt.sum(); best.append((expl, dof, per))
    best.sort(key=lambda z: -(z[0]-z[1])/(1-z[1])); print("  one loop through all pauses, share explained (share expected of noise), length in samples:", [(round(a, 3), round(b, 2), c*16) for a, b, c in best[:4]])
