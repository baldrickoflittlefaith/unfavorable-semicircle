"""levels.py : part 1 of CHECKS.txt. Level and spectrum of the pauses in LOCK against clips, coded silence and LOCK's own sound."""
from common import *; import json
from scipy.signal import welch
P = json.load(open(W+"place.json")); S = json.load(open(W+"splice.json")); L = dec(LOCK, 2, 0, 62); x = dec(READ, 1)
def lev(v):
    "level in each band, dB; v one channel"
    f, a = welch(v, SR, nperseg=min(4800, len(v)), noverlap=None); d = f[1]-f[0]; return np.array([10*np.log10(a[(f >= u) & (f < w)].sum()*d+1e-20) for u, w in BANDS])
three = lambda a: [lev(a[:, 0]), lev(a[:, 1]), lev(a[:, 0]-a[:, 1])]
PA = [("before L", *P["pauses"][0][1:])]+[(n, *max([q[1:] for q in P["pauses"] if q[0] == c], key=lambda z: z[1]-z[0])) for n, c in (("L to O", "O"), ("O to C", "C"), ("C to K", "K"))]+[("after K", *P["pauses"][-1][1:])]
PA = [(n, max(p, int(26.26*SR)), min(q, int(33.74*SR))) for n, p, q in PA]; PA = [z for z in PA if z[2]-z[1] > 2400]
print("bands, Hz:", BANDS); print("LOCK's pauses, level in dB, left / right / left minus right"); M = {}
for n, p, q in PA: M[n] = np.array(three(L[p:q])); print(f"  {n:9}{p/SR:6.2f}-{q/SR:5.2f}", " / ".join(str(np.round(v, 0).astype(int).tolist()) for v in M[n]))
print("LOCK's own sound, 20 windows of 1 s each: middle (lowest to highest)")
for nm, t0, t1 in (("before", 2, 25.2), ("after", 34.5, 59)):
    B = np.array([three(L[int(t*SR):int((t+1)*SR)]) for t in np.linspace(t0, t1-1, 20)])
    for s, w in enumerate(("left", "right", "l-r")): print(f"  {nm:7}{w:6}", " ".join(f"{np.median(B[:,s,b]):.0f} ({B[:,s,b].min():.0f} to {B[:,s,b].max():.0f})" for b in range(6)))
print("control (a): 36 clips, pause level less the letter's level per band, dB"); K = clips(); A = {}
for c, f in K.items():
    y = dec(f, 1); e = [rms(y[k:k+960]) for k in range(0, len(y)-960, 960)]; nz = np.flatnonzero(np.array(e) > 5e-5); i0, i1 = nz[0]*960, (nz[-1]+1)*960; R = pauses(y, i0, i1)
    if not R: print("  no pause in", c); continue
    p, q = max(R, key=lambda z: z[1]-z[0]); m = np.argmax(e)*960; A[c] = lev(y[p:q])-lev(y[max(0, m-4800):m+4800])
Z = np.array(list(A.values())); print("  clips", len(A), "| highest", Z.max(0).round(0), "| middle", np.median(Z, 0).round(0), "| lowest", Z.min(0).round(0))
print("LOCK: pause less the letter that follows (loudest 0.2 s), left / right"); FO = {"before L": "L", "L to O": "O", "O to C": "C", "C to K": "K"}
for n, c in FO.items():
    o = P["letters"][c]; i, j = o["a"]+o["lag"], o["b"]+o["lag"]; e = [rms(L[k:k+960, 1]) for k in range(i, j, 960)]; m = i+int(np.argmax(e))*960; r = [M[n][s]-lev(L[m-4800:m+4800, s]) for s in (0, 1)]; print(f"  {n:9}", " / ".join(str(v.round(0).astype(int).tolist()) for v in r))
for aac in (0, 1):
    for kind in ("mute", "noise", "clip"):
        V = []
        for k in range(30):
            y = dec(W+f"sp_{kind}_{aac}_{k}.webm", 2)
            for c, i in (("O", 1), ("C", 3), ("K", 5)): p, q = S["pauses"][i][1:]; V.append(three(y[6*SR+p:6*SR+q]))
        V = np.array(V); print(f"control (b): {dict(mute='digital silence', noise='noise at -70 dB', clip='the clips with their own pauses')[kind]}, {'AAC then Opus' if aac else 'Opus'}: highest of 30 splices, inner pauses, left / right / left minus right", " / ".join(str(V[:, s].max(0).round(0).astype(int).tolist()) for s in range(3)))
        if kind == "clip" and not aac: Cc = V.max(0)
        if kind == "mute": Mm = V.max(0) if not aac else np.maximum(Mm, V.max(0))
print("LOCK's inner pauses above the louder of coded silence and clip background, dB, lowest of the three pauses:")
for s, w in enumerate(("left", "right", "l-r")): print("  ", w, (np.min([M[n][s] for n in ("L to O", "O to C", "C to K")], 0)-np.maximum(Cc, Mm)[s]).round(0))
print("the clip's own pause against LOCK's pause as a wave, 100 to 1600 Hz, left and right:")
Lb = bp(L, 100, 1600); xb = bp(x, 100, 1600)
for n, p, q in PA:
    c = {"before L": "L", "L to O": "O", "O to C": "C", "C to K": "K", "after K": "K"}[n]; l = P["letters"][c]["lag"]; print("  ", n, [round(cor(xb[p-l:q-l], Lb[p:q, s]), 3) for s in (0, 1)])
for n, p, q in PA: print("   left against right as a wave,", n, round(cor(L[p:q, 0], L[p:q, 1]), 3))
