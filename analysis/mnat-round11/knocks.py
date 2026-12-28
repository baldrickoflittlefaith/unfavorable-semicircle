"""Season 12 (12 June 2015): have the knocks the voice's gap, and is speech under them? Marks: CHECKS.txt, test 2.
   nice PY -B analysis/mnat-round11/knocks.py > analysis/mnat-round11/knocks.txt        (from the project folder)"""
import collections, csv, glob, os, subprocess, numpy as np; from scipy.signal import welch, sosfiltfilt, butter
D = "archive-org/first-channel-clips/original/"; R = 48000; rng = np.random.default_rng(12); db = lambda v: 10 * np.log10(v + 1e-20)
def dec(f, r=R, t=None):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error"] + (["-t", str(t)] if t else []) + ["-i", f, "-map", "0:a:0", "-af", "pan=stereo|c0=c0|c1=c1", "-ar", str(r), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, 2).astype("f8"); return x[:, 0]
rows = [r for r in csv.reader(l for l in open("transcripts/original-unnamed-series.csv") if not l.startswith("#")) if len(r) >= 8]; md = {r["youtube_id"]: r for r in csv.DictReader(open("transcripts/retranscribed.csv"))}; S = collections.defaultdict(dict)
for r in rows:
    m = md.get(r[7].rsplit(".", 1)[0][-11:])
    if m: S[r[1]].setdefault(m["audio_md5"], (r[7], m["transcript"]))
CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; K = [(f, t) for f, t in S["12"].values()]
def gap(x):
    f, p = welch(x, R, nperseg=2048); d = db(p); b = lambda a, z: float(db(p[(f >= a) & (f <= z)].mean())); lo, up, mid = b(1000, 1500), b(5200, 6500), b(2200, 4400); s = np.convolve(d, np.ones(3) / 3, "same"); i = (f >= 1000) & (f <= 6500); ff, ss = f[i], s[i]
    a = ff[(ss < (lo + mid) / 2) & (ff < 3300)]; z = ff[(ss < (up + mid) / 2) & (ff > 3300)]; return lo, up, mid, float(a[0]) if len(a) else np.nan, float(z[-1]) if len(z) else np.nan
def table(name, files, show=False):
    G = [(f, gap(dec(D + f if "/" not in f else f, t=600))) for f in files]; FL = floor + 12; can = [g for g in G if g[1][0] > FL and g[1][1] > FL]; ok = [g for g in can if g[1][0] - g[1][2] >= 12 and g[1][1] - g[1][2] >= 12]; low = [g for g in G if g[1][0] > FL and g[1][0] - g[1][2] >= 12]
    if show: [print(f"   {f[-15:-4]} {t[:24]:24s} low side {g[0]-g[2]:6.1f} dB, high side {g[1]-g[2]:6.1f} dB, edges {g[3]:.0f} and {g[4]:.0f} Hz, levels {g[0]:.0f} {g[2]:.0f} {g[1]:.0f}") for (f, g), t in zip(G, show)]
    e = np.array([g[1][3:] for g in ok]) if ok else np.full((1, 2), np.nan); print(f"{name}: {len(G)} sounds, {len(can)} with sound enough on both sides, {len(ok)} of these have the gap (12 dB both sides); against the low side alone {len(low)}; median drop {np.median([g[1][0]-g[1][2] for g in G]):.1f} and {np.median([g[1][1]-g[1][2] for g in G]):.1f} dB; median edges of those with the gap {np.median(e[:, 0]):.0f} and {np.median(e[:, 1]):.0f} Hz", flush=True); return e
if __name__ == "__main__":
    sil = gap(dec(D + list(S["01"].values())[0][0])); floor = max(sil[:3]); print("floor from a silent video of season 1: %.0f dB" % floor)
    print("KNOCKS"); table("season 12", [f for f, _ in K], [t for _, t in K])
    full = [f for v in S.values() for f, t in v.values() if t.startswith("*") or "100453" in f][:1]; print("reading:", full); table("the reading of the alphabet", full or [os.path.relpath(glob.glob("viewer/review/source/*100453-*")[0])])
    V = [f for s, v in S.items() if s != "12" for f, t in v.values() if len(t) == 1 and t in CH]; table("voice clips", [V[i] for i in rng.choice(len(V), 100, replace=False)])
    table("season 15 noises", [f for f, _ in S["15"].values()]); table("season 20", [f for f, t in S["20"].values() if t == "odd music"]); table("season 21", [f for f, _ in S["21"].values()])
    # speech
    r = 8000; sos = butter(4, [200, 1600], "bandpass", fs=r, output="sos"); fl = lambda x: sosfiltfilt(sos, x); first = {}
    for s in ("05", "07", "11", "13", "03"):
        for f, t in S[s].values():
            if t in CH and len(t) == 1: first.setdefault(t, f)
    T = {c: fl(dec(D + first[c], r)) for c in CH if c in first}
    def trim(x): e = np.convolve(x ** 2, np.ones(400) / 400, "same"); i = np.flatnonzero(e > e.max() * .01); return x[i[0]:i[-1] + 1]
    T = {c: trim(x) for c, x in T.items()}; print("characters used:", len(T), "lengths", round(min(map(len, T.values())) / r, 2), "to", round(max(map(len, T.values())) / r, 2), "s")
    def even(x): e = np.sqrt(np.convolve(x ** 2, np.ones(400) / 400, "same")); return x / (e + 1e-3 * np.sqrt((x ** 2).mean()) + 1e-9)
    def score(cl, t):
        y = even(cl); t = even(t); N = 1 << int(np.ceil(np.log2(len(y) + len(t)))); c = np.fft.irfft(np.fft.rfft(y, N) * np.conj(np.fft.rfft(t, N)), N); en = np.concatenate([[0], np.cumsum(y ** 2)]); k = np.arange(0, len(y) - len(t) + 1)
        if not len(k): return 0
        return float((np.abs(c[k]) / np.sqrt((en[k + len(t)] - en[k]) * (t ** 2).sum() + 1e-6 * (t ** 2).sum() * (y ** 2).sum() + 1e-12)).max())
    X = [fl(dec(D + f, r)) for f, _ in K]; names = list(T); back = [T[names[i % len(T)]][::-1] if i < len(T) else (lambda q: np.interp(np.arange(0, len(q) - 1, v), np.arange(len(q)), q))(T[names[i % len(T)]][::-1]) for i, v in ((i, rng.uniform(.8, 1.25)) for i in range(200))]
    Bk = [max(score(x, b) for b in back) for x in X]; limit = max(Bk); Re = [max((score(x, t), c) for c, t in T.items()) for x in X]
    print(f"SPEECH, the known voice: highest score of 200 backwards characters on any clip {limit:.3f}; highest of the {len(T)} characters {max(Re)[0]:.3f} ({max(Re)[1]}); clips over their own limit: {sum(a[0] > b for a, b in zip(Re, Bk))} of {len(X)}; clips over the common limit: {sum(a[0] > limit for a in Re)}")
    for lev in (0, -10, -20, -30):
        h = 0
        for i in range(40): x = X[rng.integers(len(X))]; t = T[names[rng.integers(len(T))]]; a = rng.integers(0, len(x) - len(t)); y = x.copy(); y[a:a + len(t)] += t / np.sqrt((t ** 2).mean()) * np.sqrt((x ** 2).mean()) * 10 ** (lev / 20); h += score(y, t) > limit
        print(f"   planted at {lev} dB: {h} of 40 over the limit", flush=True)
    def voiced(x):
        n = 320; e = np.array([(x[i:i + n] ** 2).mean() for i in range(0, len(x) - 2 * n, n // 2)]); fr = [i for i in range(len(e)) if e[i] < np.median(e) * 4 and e[i] > 1e-11]; g = 0
        for i in fr:
            q = x[i * n // 2:i * n // 2 + 2 * n]; a = q[:n] - q[:n].mean(); g += max(np.corrcoef(a, q[k:k + n])[0, 1] for k in range(r // 350, r // 75 + 1, 2)) >= .5
        return g / max(1, len(fr)), len(fr)
    def shuffled(x): F = np.fft.rfft(x); return np.fft.irfft(np.abs(F) * np.exp(2j * np.pi * rng.random(len(F))), len(x))
    Xw = [dec(D + f, r) for f, _ in K]; Xw = [sosfiltfilt(butter(4, [70, 1500], "bandpass", fs=r, output="sos"), x) for x in Xw]; v = [voiced(x) for x in Xw]; sh = [max(voiced(shuffled(x))[0] for _ in range(5)) for x in Xw]; print("VOICING: share of quiet frames with a pitch:", [round(a[0], 2) for a in v], "| highest of 5 shuffled versions:", [round(a, 2) for a in sh]); p95 = [float(np.percentile([v[j][0] for j in range(len(v)) if j != i], 95)) for i in range(len(v))]; print("clips over both:", [(K[i][0][-15:-4], K[i][1], round(v[i][0], 2)) for i in range(len(v)) if v[i][0] > sh[i] and v[i][0] > p95[i]])
    for lev in (0, -10, -20, -30):
        h = 0
        for i in range(40): j = rng.integers(len(X)); x = Xw[j]; t = T[names[rng.integers(len(T))]]; a = rng.integers(0, len(x) - len(t)); y = x.copy(); y[a:a + len(t)] += t / np.sqrt((t ** 2).mean()) * np.sqrt((x ** 2).mean()) * 10 ** (lev / 20); w = voiced(y)[0]; h += w > sh[j] and w > p95[j]
        print(f"   voicing, planted at {lev} dB: {h} of 40", flush=True)
