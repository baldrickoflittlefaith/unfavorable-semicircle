"""The second mark of test F: do a sound's two halves, each alone, choose the same line?  python -B halves.py FILE CHANNEL(L|R|S) SOUND back|fwd SECONDS SPEED SEMITONES
Each half is looked for within 1 s of where the lead puts it, at every speed and pitch."""
import sys; from lib import *
f, c, s, way, t, sp, se = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])
S = sounds()[s-1]; S = S[::-1].copy() if way == "back" else S; h = len(S)//2; t0 = max(0, t - 30); z = dec(f, t0, 65)
if c == "S":
    from clean_brine import st, rest, ist
    import clean_brine
    A, B = st(z[0].astype(float)), st(z[1].astype(float)); x = ist(rest(A, B)[0], z.shape[1]).astype(np.float32)
else: x = z["LR".index(c)]
G = feat(torch.tensor(x[None].copy(), device=D)); r = []
for k, a in enumerate((S[:h], S[h:])):
    at = t - t0 + k*h/R/sp; lo, hi = int(max(0, at-1)*20), int((at+1)*20); b = (0,)
    for sem in SPEEDS:
        T, off = make_templates(a[None], sem); L = T.shape[-1]
        g = G[0, :, lo:hi+L]
        if g.shape[-1] <= L: continue
        V, I = shape_scores(T, off, g[None], 2048); V = V[:, 0, 0]; j = int(V.argmax()); 
        if float(V[j]) > b[0]: b = (float(V[j]), lo/20 + int(I[j, 0, 0])/20 + t0, 2**(sem/12), j-12)
    r.append(b); print(f"  half {k+1}: score {b[0]:.2f} at {b[1]:.2f} s (the lead says {t + k*h/R/sp:.2f}), {b[2]:.2f} times as fast, {b[3]:+d} semitones")
d1 = abs(r[0][1]-t); d2 = abs(r[1][1]-(t+h/R/sp)); ok = d1 <= .1 and d2 <= .1 and abs(r[0][2]/r[1][2]-1) <= .035 and abs(r[0][3]-r[1][3]) <= 1; print("  same line:", "YES" if ok else "no", "|", f[-45:], c, "sound", s, way)
