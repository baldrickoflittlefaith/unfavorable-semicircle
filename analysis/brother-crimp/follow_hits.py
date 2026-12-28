"""Neighbours of the lone pieces that pass A and C. PY -B follow_hits.py > follow_hits.txt   (after wave.py and judge.py, needs WORK)"""
import re; from wave import *
def follow(name, B, A, c, t, q, p, ca, back):
    w = Wave(B, A, [t], chB=(c,), chA=(ca,)); st = w.step(q); f = [(q*np.exp(z*st),)+tuple(w.run(q*np.exp(z*st))[0]) for z in np.linspace(-1.5, 1.5, 31)]; b = max(f, key=lambda r: abs(r[1])); q, p = b[0], b[2]; back = int(b[4]); d = w.d(q); k = [k for k in range(-6, 7) if 0 < t+k*d/4 and t+(k/4+1)*d < len(B)/SR]
    v = Wave(B, A, [t+x*d/4 for x in k], chB=(c,), chA=(ca,)); o = []
    for z, rate in v.run(q, full=True):
        for r in z: o.append(r[back].abs())
    out = []
    for x, r in zip(k, o): j = int((p+(-1 if back else 1)*x*d/4/q)*q*rate); n = int(.03*d*rate)+3; s = r[max(0, j-n):j+n+1]; out.append(float(s.max()) if j+n > 0 and len(s) else float("nan"))
    e = max([s for x, s in zip(k, out) if abs(x) >= 4 and s == s]+[0]); print("%s %.2f s %s, %.2f times: %s | not overlapping: best %.2f%s" % (name, t, "LR"[c], q, " ".join("%.2f" % s for s in out), e, "  GOES ON" if e >= .5 else ""), flush=True)
b = read("BELT 2"); follow("known: ⊕BELT 2 note, 1.9 s", b[int(325*SR):int(330*SR)], b[int(327.9*SR):int(328.9*SR)], 1, 1.9, 2.2449, 0, 0, 0)
A, _ = slowside("CRIMP", None)
for bn, f in [("SNB 2", "judge_brother2_crimp.txt"), ("SNB 2", "judge_brother2_crimp_late.txt")]+[(f"SNB {n}", f"judge_sn_brother{n}_crimp.txt") for n in (0, 1, 12, 13, 15, 16, 18, 32, 45, 48)]+[("BRO 2", "judge_second_channel_brother2_crimp.txt")]:
    B = read(bn); z = np.load(f"{W}/wave-{bn}-CRIMP.npz".replace(" ", "")); R, qs, ts = z["R"], z["qs"], z["ts"]
    for l in open(H+"/"+f):
        if "A and C met" not in l: continue
        t, c = float(l.split()[0]), "LR".index(l.split()[2]); i = np.flatnonzero((ts[:, 0] == c) & (abs(ts[:, 1]-t) < .006))[0]; q0 = float(re.search(r"at ([\d.]+) times", l)[1]); r = R[abs(qs-q0).argmin(), i]; follow(bn, B, A, c, float(ts[i, 1]), q0, 0, int(r[2]), int(r[3]))
