"""reach.py OUT.tsv : plants at measured levels and rates in real soundtracks (plant.py). They state reach and are never results."""
import sys, time; from plant import *
BG = {"DELOCK": ("one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4", 2, 20)}
for l in open(P/"analysis/side-difference/list.tsv", encoding="utf-8"):
    f = l.rstrip("\n").split("\t"); nm = f[4].split("/")[-1]
    for k, at in (("LOVE", 60), ("LONE", 60), ("UPRIGHT", 5)):
        if k+"-" in nm and k not in BG: BG[k] = (f[4], min(int(f[2]), 2), at)
o = open(sys.argv[1], "a"); B = {}
for k, (f, c, at) in BG.items(): x = audio(P/f, c, SR, at, 32); B[k] = np.pad(x, ((0, 0), (0, 32*SR-x.shape[1]))); print(k, B[k].shape, "%.1f dB" % (20*np.log10(B[k].std())), flush=True)
B["silence"] = np.zeros((2, 32*SR)); jobs = []; K = ("vorbis", "opus", "aac"); s = 0
for R in (20, 100, 300, 1000, 3000, 5000, 11025):
    for lv in (-20, -35, -50, -65):
        for b in B: s += 1; jobs.append((b, R, lv, 10**7, K[s % 3], s, {}))
for R in (100, 300):
    for n in (200, 100, 60, 30):
        for lv in (-20, -35):
            for b in B: s += 1; jobs.append((b, R, lv, n, K[s % 3], s, {}))
for kw in (dict(how="S"), dict(how="R"), dict(bits16=True), dict(drift=.02), dict(cut=5.), dict(cut=20.)):
    for lv in (-20, -35):
        for b in B: s += 1; jobs.append((b, 300, lv, 10**7, K[s % 3], s, kw))
print(len(jobs), "plants", flush=True); t0 = time.time()
for b, R, lv, n, k, s, kw in jobs:
    r = trial(B[b], R, lv, n, k, s, **kw); print(b, R, lv, n if n < 10**7 else "28 s", k, " ".join("%s=%s" % q for q in kw.items()) or "-", r["n"], r["g"], r["err"], r["run"], r.get("right", ""), r.get("side", ""), r.get("text", "").replace("\t", " "), sep="\t", file=o, flush=True)
print("done %.0f s" % (time.time()-t0))
