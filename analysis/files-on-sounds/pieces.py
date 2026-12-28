"""pieces.py OUTDIR SCRATCH : reads every target sound as a row of values and chooses its pieces. -> OUTDIR/streams.pkl (name, format, cut, step, start-of-reading, values, regions) and OUTDIR/pieces.npz (P, M). Run from the project folder.
cut: how much of the band up to half the rate the sound holds; step 2: two channels, value by value in turn. SCRATCH holds slimv, harvestbytes and sn-clock."""
import sys, pickle, glob, subprocess, numpy as np
O, S = sys.argv[1:3]; A = "archive-org/unfavorablesemicircle_201912/youtube2/"; F = "one-offs/"; ST = []
def audio(f, ch, t0=0, t=None, sr=48000):
    f = glob.glob(glob.escape(f).replace("[*]", "*"))[0]; r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t0)]+(["-t", str(t)] if t else [])+["-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout; r = np.frombuffer(r, "<f4").reshape(-1, 2); return r[:, 0]-.594*r[:, 1] if ch == "brine" else r[:, ch]
def at(y, s): h = np.floor(s).astype(np.int64); q = s-h; f = lambda k: np.asarray(y[np.clip(h+k, 0, len(y)-1)], "f8"); a, b, c, d = f(-1), f(0), f(1), f(2); return b+.5*q*(c-a+q*(2*a-5*b+4*c-d+q*(3*(b-c)+d-a)))
def add(nm, fm, v, cut=.955, step=1, q=0, k=20, n=512): ST.append(dict(name=nm, fmt=fm, v=np.asarray(v, "f4"), cut=cut, step=step, q=q, k=k, n=n))
def rated(nm, fms, y, rate, k=20, sr=48000):
    for q in (0, .5):
        v = at(y, np.arange(0, int((len(y)-4)/sr*rate)-1)*sr/rate+q*sr/rate+1).astype("f4")
        for f in fms: add(nm, f, v, q=q, k=k)
rated("KNOWN BRINE 0", ["u8"], audio("brine/BRINE 0-*.webm", "brine"), 5000.)
rated("KNOWN LOCUS 9", ["alawtop"], audio(A+"♐LOCUS 9-*.webm", 0, 1500, 3000, 2880), 180., sr=2880)
rated("KNOWN BROAD", ["u8"], audio(A+"♐BROAD 0-*.webm", 0, 700, 60), 4419.19)
h = audio(F+"second-channel/♐HULL-*.webm", 0); rated("HULL first", ["u8"], h[int(.8*48000):int(12.1*48000)], 1829.76); rated("HULL second", ["u8"], h[int(15.95*48000):int(20.3*48000)], 1829.725)
b = audio(F+"second-channel/♐BRILL 49999-*.webm", 1); print("BRILL", len(b)/48000)
rated("BRILL first file (known sound)", ["u8"], b[48000:108*48000], 2400.); rated("BRILL second file", ["u8"], b[111*48000:132*48000], 2400.); rated("BRILL rest 5000", ["u8"], b[132*48000:1040*48000], 5000., k=10); rated("BRILL rest 2500", ["u8"], b[132*48000:1040*48000], 2500., k=10); del b
for t in ("PER", "DUAL"):
    y = audio(F+"first-channel/♐PER-*.mp4", 0) if t == "PER" else audio(A+"♐DUAL 9-*.webm", 0, 2, 200); rated(t, ["u8", "s8"], y, 9669.334 if t == "PER" else 5000., k=10)
for k in (0, 1): add(f"SLIM {k} right", "vox", np.load(f"{S}/program-files/slimv/SLIM{k}.npy"), cut=1.)
p = np.memmap(S+"/harvestbytes/p.i16", "<i2", "r"); add("HARVEST layer", "vox", np.concatenate([p[i:i+100000] for i in np.linspace(100000, len(p)-200000, 20).astype(int)]).astype("f4"), cut=1.); add("HARVEST layer, averaged", "vox", np.load(S+"/harvestbytes/clean.npy", mmap_mode="r").reshape(-1), cut=1.)
KNOWN = {"0ab8597b": ["u8"], "8f9439bb": ["u8"], "d66ea459": ["s8"], "fa8ce465": ["alaw"], "d23dbbbe": ["s16a", "s16b"], "ff765913": ["s16a", "s16b"], "caf5ccfe": ["u8"], "d7eb3980": ["alaw"], "06c77a84": ["alaw"], "a77b5c54": ["ulaw"], "425f50ca": ["ulaw"], "58d1586a": ["vox"]}
for k, w in pickle.load(open("analysis/season15/inputs/noise.pkl", "rb")).items():
    if 15 not in w["seasons"] or k[:8] in ("f47ccf3f", "5e1085c4", "6c5ca3fd"): continue
    x = np.asarray(w["a"], "f4"); x = x.reshape(len(x), -1); nm = "S15 "+min(w["ids"])[1]; fms = KNOWN.get(k[:8], ["u8", "s8", "alaw", "ulaw"]+([] if min(w["ids"])[1] == "318834" else ["s16a", "s16b", "vox"])); on = np.flatnonzero(np.abs(x[:, 0]) > .02); x = x[1600:(on[-1] if len(on) > 5000 else len(x))]
    if k[:8] == "0ab8597b":
        for q in np.arange(0, 1, .25): t = (q+np.arange(4300))*8.82; t = t[t < len(x)-2]; add("KNOWN "+nm, "u8", np.stack([at(x[:, c], t) for c in (0, 1)], 1).reshape(-1), step=2, q=q)
        continue
    for f in fms: add(nm, f, x.reshape(-1) if k[:8] == "8f9439bb" else x[:, 0], cut=.71 if k[:8] in ("8f9439bb", "2f4171f0", "c9b009c9") else .775, step=2 if k[:8] == "8f9439bb" else 1, k=20 if k[:8] in KNOWN or nm == "S15 318834" else 8)
for T in ("BE", "RATE"):
    V = pickle.load(open(f"{S}/sn-clock/{T}/values.pkl", "rb")); G = pickle.load(open(f"{S}/sn-clock/{T}/groups.pkl", "rb")); use = set(); cnt = {}
    for g in G: i = max(g, key=lambda j: len(V[j][5])); use.add(i); cnt[V[i][0]] = cnt.get(V[i][0], 0)+1
    for i in sorted(range(len(V)), key=lambda j: -len(V[j][5])):       # at least 20 sounds for each soundtrack where it has them
        if i not in use and cnt.get(V[i][0], 0) < 20: use.add(i); cnt[V[i][0]] = cnt.get(V[i][0], 0)+1
    print(T, len(use), cnt)
    for i in sorted(use):
        t, c, a, d, r, v = V[i]
        for f in ("s8",): add(f"{'BELT '+t[2:] if T == 'BE' else 'RATE'} {c} {a:.2f}", f, v, cut=1. if r < 15000 else 2*15000/r if r > 30000 else 1., k=1, n=512 if len(v) >= 1100 else 256)
# OURS: stretches of held files, played at 44,100 in each format, coded as AAC
if len(sys.argv) > 3:
    sys.path.insert(0, __file__.rsplit("/", 1)[0]); from formats import heights; import os
    B = np.memmap(sys.argv[3]+".bin", "u1", "r"); g = np.random.default_rng(3); R = [l.split("\t") for l in open(sys.argv[3]+".tsv")]; R = [r for r in R if int(r[1]) > 400000]; TR = []
    for f in ("u8", "s8", "alaw", "ulaw", "s16a", "s16b", "vox"):
        L = []
        while len(L) < 12:
            r = R[g.integers(len(R))]; a = int(r[0])+int(g.integers(2000, int(r[1])-30000)); q = np.asarray(B[a:a+20000])
            if np.bincount(q, minlength=256).max() < 6000: L.append(a)
        for j, a in enumerate(L):
            n = {"vox": 10000, "s16a": 40000, "s16b": 40000}.get(f, 20000); w = heights(np.asarray(B[a:a+n]), f)/128; raw = np.clip(w*.95, -1, 1).astype("<f4").tobytes(); e = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-c:a", "aac", "-b:a", "96k", "-f", "adts", "-"], input=raw, capture_output=True, check=True).stdout
            y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "-", "-f", "f32le", "-"], input=e, capture_output=True, check=True).stdout, "<f4"); c = [np.corrcoef(y[l+4000:l+14000], w[4000:14000])[0, 1] for l in range(0, 2200)]; l = int(np.argmax(c)); add(f"OURS {f} {j}", f, y[l:l+len(w)], cut=.775, k=1); TR.append((f"OURS {f} {j}", a, float(max(c))))
    pickle.dump(TR, open(O+"/ours.pkl", "wb"))
def choose(v, n, k):
    """k starts, one from each k-th part: the window least like itself at any distance 1 to 199, spread at least a quarter of the middle spread"""
    sp = max(n//4, len(v)//k//200); s0 = np.arange(0, len(v)-2*n, sp) if len(v) > 3*n else np.arange(0, max(1, len(v)-n+1), max(1, n//8)); W = np.stack([v[i:i+n] for i in s0]); W = W-W.mean(1, keepdims=True); sd = W.std(1); f = np.abs(np.fft.rfft(W, 2*n))**2; c = np.fft.irfft(f, 2*n); m = np.abs(c[:, 1:200]).max(1)/np.maximum(c[:, 0], 1e-12); ok = sd > np.median(sd)/4; o = []
    for q in range(k):
        i = np.flatnonzero((s0 >= q*len(v)/k) & (s0 < (q+1)*len(v)/k) & ok)
        if len(i): j = i[np.argmin(m[i])]; o.append((int(s0[j]), float(m[j])))
    return o
P = []; M = []
last = {}
for j, s in enumerate(ST):
    key = (s["name"], s["n"], s["step"]); C = last.setdefault(key, choose(s["v"], s["n"], s["k"]))
    for a, m in C:
        w = s["v"][a:a+s["n"]]
        if len(w) == s["n"] and w.std() > 0: P.append(np.pad(w, (0, 512-s["n"]))); M.append((j, a, m, int((C.index((a, m)) % 2 == 0 if s["k"] > 1 else j % 2 == 0) and not s["name"].startswith("OURS"))))
pickle.dump(ST, open(O+"/streams.pkl", "wb")); np.savez(O+"/pieces.npz", P=np.stack(P).astype("f4"), M=np.array(M)); from collections import Counter; print(len(ST), "streams,", len(P), "pieces"); c = Counter((ST[int(m[0])]["name"].split(" L ")[0].split(" R ")[0], ST[int(m[0])]["fmt"]) for m in M); print(c)
print("middle self-likeness of the pieces:", {t: round(float(np.median([m[2] for m in M if ST[int(m[0])]["name"].startswith(t)])), 2) for t in ("KNOWN", "S15", "HULL", "BRILL", "BELT", "RATE", "SLIM", "HARVEST", "OURS")})
