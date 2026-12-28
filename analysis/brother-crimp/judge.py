"""Marks A to D of CHECKS.txt on the saved searches. PY -B judge.py "SNB 2" CRIMP [late]     (after wave.py. late: only pieces from 2:20 on and speeds of 1 and up)
For the best pieces: finer speeds, 1% faster and slower at the same place, then whether other pieces lie on one line."""
from wave import *
def load(bn, an): z = np.load(f"{W}/wave-{bn}-{an}.npz".replace(" ", "")); return z["R"], z["qs"], z["ts"]
if __name__ == "__main__":
    bn, an = sys.argv[1:3]; R, qs, ts = load(bn, an); B = read(bn); A, mp = slowside(an, None if an == "CRIMP" else crimp); s = abs(R[:, :, 0]); 
    if "late" in sys.argv: k = ts[:, 1] >= 140; R, ts, s = R[:, k], ts[k], s[:, k]; k = qs >= 1; R, qs, s = R[k], qs[k], s[k]
    top = s.max(0); print(f"{bn} with {an}: {len(ts)} pieces; best score middle {np.median(top):.3f}, 90% under {np.quantile(top, .9):.3f}, highest {top.max():.3f}; {int((top >= .5).sum())} pieces at 0.5 or more")
    good = []
    for i in np.argsort(-top)[:40]:
        if top[i] < .4: break
        c, t = int(ts[i][0]), ts[i][1]; q0 = qs[s[:, i].argmax()]; ca = int(R[s[:, i].argmax(), i, 2]); back = int(R[s[:, i].argmax(), i, 3]); w = Wave(B, A, [t], chB=(c,), chA=(ca,)); st = w.step(q0); f = [(q0*np.exp(z*st),)+tuple(w.run(q0*np.exp(z*st))[0]) for z in np.linspace(-1.5, 1.5, 31)]; b = max(f, key=lambda r: abs(r[1])); q, sc, p = b[0], abs(b[1]), b[2]
        off = []
        for z in (.99, 1.01):
            o, rate = w.run(q*z, full=True)[0]; o = o[0, back].abs(); d = w.d(q); j = int((p+(d/q-d/(q*z))/2)*q*z*rate); k = int(.03*d*rate)+3; o = o[max(0, j-k):j+k+1]; off.append(float(o.max()) if len(o) else 0.)
        an_ = next((n, p-a+b_, a) for a, n, b_, l in mp[::-1] if p >= a); ok = sc >= .5 and max(off) < sc/2; good.append((t, c, sc, q, p, ca, back, ok)); print("   %7.2f s %s  %.3f at %.4f times slower (%+.2f semitones), %s %.4f s %s%s; 1%% off %.2f %.2f%s" % (t, "LR"[c], sc, q, 12*np.log2(q), *an_[:2], "LR"[ca], " backwards" if back else "", *off, "   A and C met" if ok else ""))
    for g in good:                                                                      # D: others with the same speed and direction, on one line
        if not g[7]: continue
        on = [h for h in good if h[7] and h[6] == g[6] and h[5] == g[5] and abs(h[3]/g[3]-1) < .003 and abs((h[4]-g[4])*g[3]-(h[0]-g[0])*(-1 if g[6] else 1)) < .01*g[3]]
        same = [h for h in good if h[7] and abs(h[3]/g[3]-1) < .003]; print("   piece at %.2f s: %d pieces on its line, %d at its speed" % (g[0], len({h[0] for h in on}), len({h[0] for h in same})))
