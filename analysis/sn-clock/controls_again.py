"""M6 on the pieces of controls.py that passed M1 (positions are laid out again with the same random numbers)."""
import pickle
from records import *
o = [q for q in pickle.load(open(f"{W}/controls.pkl", "rb")) if q[0] == "belt"]; y = decode(f"{W}/own/belt.m4a", SR)[:, 0].astype(float); pos = pickle.load(open(f"{W}/controls_pos.pkl", "rb")); C = {"rec11": .25, "rec8": 8000/44100}; T = {}
for (kind, nm, st, d, how, a, n) in pos["job"]:
    q = next((q for q in o if q[1:6] == (kind, nm, st, d, how) and q[-1] is not None and not q[-1] == "used"), None)
    s = y[a+pos["lag"]+176:a+pos["lag"]+n-176]
    if s.std() < .003 or how == "smooth" and kind != "tape": continue
    r, sw, u, *g, ok = judge2(s); t = T.setdefault((kind, "all"), [0]*4); t2 = T.setdefault((kind, "over 21,000" if SR*2**(-st/12)*C.get(kind, 1) > 21000 else "under 5,000" if SR*2**(-st/12)*C.get(kind, 1) < 5000 else f"{d} s"), [0]*4); t[0] += 1; t2[0] += 1
    if not ok: continue
    right = abs(r/(SR*2**(-st/12)*C.get(kind, 1))-1) < .0015; f = eighths(values(s, r, 15000)[1])[0][2] < -6
    for q in (t, t2): q[1] += right; q[2] += not right; q[3] += f
for (k, l), t in sorted(T.items(), key=str): print(f"{k}, {l}: {t[0]} pieces | clock found {t[1]} | another rate {t[2]} | also records of 8 {t[3]}")
