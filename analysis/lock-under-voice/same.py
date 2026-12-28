"""same.py : part 2 of CHECKS.txt. Are LOCK's letters the reading's letters? Free place, free speed; every other character as control; splices as positive control."""
from common import *; import json
from scipy.signal import resample_poly
segs = {s["letter"]: s for s in json.load(open("viewer/review/segments.json"))}; P = json.load(open(W+"place.json"))["letters"]; S = json.load(open(W+"splice.json"))
x = dec(READ, 1); R = 12000; d = lambda v: resample_poly(v, 1, 4, axis=0); F = [(100, 1600), (700, 1600), (300, 700)]
def warp(v, sp): n = int(len(v)/sp); return np.interp(np.arange(n)*sp, np.arange(len(v)), v)
def look(sound, tpl, speeds, full=False):
    "best likeness over place and speed; sound a short stretch, tpl the letter"
    b = (-1, 0, 0)
    for sp in speeds:
        w = warp(tpl, sp); q = ncc(w, sound); k = int(q.argmax())
        if q[k] > b[0]:
            f = .5*(q[k-1]-q[k+1])/(q[k-1]-2*q[k]+q[k+1]) if 0 < k < len(q)-1 else 0; b = (q[k], k+f, sp)
    return b
xs = {f: bp(d(x), *f, R) for f in F}; T = lambda c, f: xs[f][int(segs[c]["start"]*R):int((segs[c]["start"]+segs[c]["length"])*R)]
coarse = np.arange(.98, 1.0201, .002); fine = lambda c0: np.arange(c0-.002, c0+.0021, .0002)
def test(L, places, name, side, show=True):
    "places: start of each letter in L, samples at 48 kHz"
    out = []
    for c, i in places:
        r = {}
        for f in F:
            a = max(0, i//4-3000); z = bp(d(L[:, side]), *f, R)[a:a+len(T(c, f))+6000]; b = look(z, T(c, f), coarse); b = look(z, T(c, f), fine(b[2])); r[f] = (b[0], (b[1]+a)/R, b[2])
        wr = []
        if show:
            for f in F[:2]:
                z0 = bp(d(L[:, side]), *f, R); q = {k: look(z0[max(0, i//4-6000):i//4+len(T(c, f))+6000], T(k, f), coarse[::2])[0] for k in AL if k != c and len(T(k, f)) < len(T(c, f))+12000}; m = max(q, key=q.get); wr.append(f"{m} {q[m]:.2f}")
            # place in two bands at the common speed 1
            print(f"  {name} {'LR'[side]} {c}: "+" | ".join(f"{f[0]}-{f[1]} Hz {r[f][0]:.3f} at speed {r[f][2]:.4f}" for f in F), "| best other character", wr)
        g = []
        for f in F[1:]: a = max(0, i//4-300); z = bp(d(L[:, side]), *f, R)[a:a+len(T(c, f))+600]; g.append((look(z, T(c, f), [1.])[1]+a)/R)
        out.append((r[F[1]][0], r[F[1]][2], (g[0]-g[1])*1000, r[F[0]][0], r[F[0]][2]))
        if show: print(f"      place in 700-1600 less place in 300-700 Hz, speed 1: {out[-1][2]:+.3f} ms")
    return np.array(out)
L = dec(LOCK, 2, 0, 60); pl = [(c, P[c]["a"]+P[c]["lag"]) for c in "LOCK"]
for s in (1, 0): test(L, pl, "LOCK", s)
off = {}; i = 0
for c in "LOCK": a, b = int(CUT[c][0]*SR), int(CUT[c][1]*SR); off[c] = i+P[c]["a"]-a; i += b-a
print("positive control: 10 of the 30 splices of the clips with silence beneath, and the same with LOCK's own sound laid under them 10 dB down")
for under in (0, 10**-.5, 1):
    V = []
    for k in range(0, 30, 3):
        y = dec(W+f"sp_clip_0_{k}.webm", 2)
        if under: u = dec(LOCK, 2, 600+30*k, 20); n = min(len(u), len(y)); y = np.clip(y[:n]+u[:n]*under, -1, 1)
        V.append(test(y, [(c, 6*SR+off[c]) for c in "LOCK"], "", 1, False))
    V = np.array(V); print(f"  LOCK beneath at {db(under):.0f} dB" if under else "  silence beneath", "right, 100-1600 Hz: likeness lowest", V[:, :, 3].min().round(3), "highest", V[:, :, 3].max().round(3), "speed", V[:, :, 4].min().round(4), "to", V[:, :, 4].max().round(4), "| 700-1600 Hz: likeness lowest", V[:, :, 0].min().round(3), "middle", np.median(V[:, :, 0]).round(3), "| speed", V[:, :, 1].min().round(4), "to", V[:, :, 1].max().round(4), "| places apart, ms, largest", abs(V[:, :, 2]).max().round(3))
