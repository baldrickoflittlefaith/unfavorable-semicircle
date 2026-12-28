"""Which other soundtracks have LANYARD's band at 2,733 Hz, or its pair of bands at another speed? python -B others.py ; marks: CHECKS.txt, test 5 (mark 20) and change 2."""
from whistle import *; import csv
L = [q["path"] for q in csv.DictReader(open(P + "/analysis/inputs/voice-in-long-videos.tsv"), delimiter="\t")]; T = [P + "/" + q for q in L] + sorted(glob.glob(P + "/one-offs/*/*")); seen = set(); F = []
for f in T:
    n = os.path.basename(f)
    if not os.path.exists(f): f = next(iter(glob.glob(P + "/archive-org/unfavorablesemicircle_201912/youtube2/" + glob.escape(n))), None)
    if f and n not in seen: seen.add(n); F.append(f)
print(len(F), "soundtracks of", len(T)); R0 = 2733 / 2494; PK = {}; hits = []
for f in F:
    r, x = sound(f, 600)
    if x is None or len(x) < 2 * r: continue
    for c in range(x.shape[1]) if x.shape[1] == 1 or np.abs(x[:, 0] - x[:, -1]).max() > 1e-3 else (0,):
        if x[:, c].std() < 1e-6: continue
        fr, p = spec(x[:, c], r); n = os.path.basename(f)[:40] + " " + "LR"[c]; a, h, w = peak(fr, p, 2725, 2745)
        if h >= 10 and 2725 < a < 2745: hits.append((n, a, round(h, 1), w, "band" if 8 <= w <= 80 else "tone" if w < 8 else "wide"))
        q = np.convolve(p, np.ones(5) / 5, "same"); PK[n] = [fr[k] for k in range(150, min(len(q) - 200, 11000)) if q[k] == q[k - 15:k + 16].max() and q[k] - np.median(np.r_[p[k - 150:k - 59], p[k + 60:k + 151]]) >= 8]
print("10 dB or more within 2,725 to 2,745 Hz:", *hits, sep="\n   ")
def pairs(rat): return {n: [(round(float(a)), round(float(b))) for a in v for b in v if abs(b / a / rat - 1) < .005 and 2494 / 4 < a < 2494 * 4 and "LANYARD" not in n] for n, v in PK.items()}
for s in (1, .92, .95, .98, 1.03, 1.07): q = {n: v for n, v in pairs(R0 * s).items() if v}; print(f"pairs with the proportion {R0 * s:.4f}{' (LANYARD)' if s == 1 else ' (chance)'}: {len(q)} soundtracks of {len(PK)}, {sum(map(len, q.values()))} pairs", {n: v[:3] for n, v in q.items()} if s == 1 else "")
