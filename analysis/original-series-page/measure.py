"""Measures the main figures of the page on the original series again, from the saved lists and the saved clips.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 -B analysis/original-series-page/measure.py > analysis/original-series-page/measure.txt
Needs numpy, analysis/videos.csv, analysis/layout/tab.npz (one frame of each clip, read before), the community's list of
upload times, and the clips of the first channel for part 4 (left out if they are absent)."""
import csv, datetime as dt, pathlib, re, struct
from collections import Counter, defaultdict
import numpy as np
rows = sorted((r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed"), key=lambda r: int(r["order"]))
seven = 0
for r in rows:
    r["s"] = r["season"]
    if r["s"] == "7": seven += 1; r["s"] = "7a" if seven <= 270 else "7b"
names = list(dict.fromkeys(r["s"] for r in rows)); S = {n: [r for r in rows if r["s"] == n] for n in names}
up = {r["youtube_id"]: dt.datetime.fromisoformat(r["upload_time_as_listed"]) for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", encoding="utf-8"), delimiter="\t") if r["upload_time_as_listed"]}
rgb = lambda L: np.array([[int(r[c]) for c in "rgb"] for r in L], float)
one = lambda c: len(c) == 1

print("1. COUNTS AND SOUNDS"); print(len(rows), "videos in", len(names), "series; YouTube addresses:", len({r["youtube_id"] for r in rows}))
kinds = Counter()
for n in names:
    c = Counter(r["char"] for r in S[n]); t = sorted(up[r["youtube_id"]] for r in S[n] if r["youtube_id"] in up); single = {k for k in c if one(k)}
    kinds.update({("character" if one(k) else k): v for k, v in c.items()})
    print(f"  {n:>3} {len(S[n]):5} {t[0]} to {t[-1]}; {len(single)} characters", ("absent: " + "".join(sorted(set("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") - single))) if 29 < len(single) < 36 else "", "; other:", {k: v for k, v in c.items() if not one(k)} if len(single) < 40 and len(c) - len(single) < 6 else f"{len(c) - len(single)} other labels")
print("  characters", kinds["character"], "; labels of the rest", kinds.most_common(8)[1:])
print("  only 0 and 1:", sum(len(S[n]) for n in ("6", "7a", "9", "10")), "; seasons 1 to 8:", sum(len(S[n]) for n in names[:9]))
print("  not in the list of upload times:", sum(r["youtube_id"] not in up for r in rows))

print("2. TITLES"); num = [int(r["number"]) for r in rows]; c = Counter(num); N = len(num)
print("  from", min(num), "to", max(num), "; equal pairs", sum(v * (v - 1) // 2 for v in c.values()), "; even draws from a million:", round(N * (N - 1) / 2 / 1e6))
a = np.array(num, float); print("  each tenth of the range holds", np.histogram(a, 10, (0, 1e6))[0].tolist(), "; next title larger than the last in", round(100 * (np.diff(a) > 0).mean(), 1), "%; correlation of neighbours", round(np.corrcoef(a[1:], a[:-1])[0, 1], 4))

print("3. DOTS, from one frame of each clip"); T = np.load("analysis/layout/tab.npz"); m = (T["season"] < 99) & T["ok"]
d = T["depth"][m]; seen = d > 4; y = T["y"][m]; k = (T["dy"][m] * 50 + T["dx"][m])[seen]; h = np.bincount(k, minlength=2500); e = h.mean()
print("  clips read", m.sum(), "; darkest pixel more than 4 levels below the ground in", seen.sum(), f"({100 * seen.mean():.1f}%)")
print("  brightness runs from 16 (black) to 235 (white). Without a dot at 40 or less:", (~seen & (y <= 40)).sum(), "of", (y <= 40).sum(), "; above 40:", (~seen & (y > 40)).sum(), "of", (y > 40).sum())
strong = d > 20; h2 = np.bincount((T["dy"][m] * 50 + T["dx"][m])[strong], minlength=2500)
rng = np.random.default_rng(1)
for name, H in (("more than 4 levels", h), ("more than 20 levels", h2)):
    chi = ((H - H.mean()) ** 2 / H.mean()).sum(); sim = [((q - H.mean()) ** 2 / H.mean()).sum() for q in rng.multinomial(H.sum(), [1 / 2500] * 2500, 1000)]
    print(f"  {name}: {H.sum()} dots, places never used {(H == 0).sum()} of 2500, {H.min()} to {H.max()} dots at a place, mean {H.mean():.1f}; unevenness {chi:.0f}, random dots {np.mean(sim):.0f} on average, as uneven in {np.mean(np.array(sim) >= chi):.3f} of 1000")
diff = np.abs(T["rgb"][m] - T["mrgb"][m]); print("  colour read from that frame against the community's list: median difference", np.median(diff).round(1), "of 255, 95% within", np.percentile(diff, 95).round(1))

print("4. LENGTH AND SIZE, from the headers of the clips"); D = pathlib.Path("archive-org/first-channel-clips/original")
if D.is_dir():
    L, Z = {}, Counter()
    for f in sorted(D.glob("*.mp4")):
        b = f.read_bytes(); i = b.find(b"mvhd"); v = b[i + 4]
        ts, du = struct.unpack(">IQ", b[i + 24:i + 36]) if v else struct.unpack(">II", b[i + 16:i + 24]); L[f.stem[-11:]] = du / ts
        for q in re.finditer(b"avc1", b):
            w = struct.unpack(">HH", b[q.start() + 28:q.start() + 32])
            if 0 < w[0] < 5000 and 0 < w[1] < 5000: Z[w] += 1; break
    ids = {r["youtube_id"]: r for r in rows}; got = {k: v for k, v in L.items() if k in ids}; v = np.array(list(got.values()))
    print("  clips", len(got), "; picture sizes", Z.most_common(5), "; 3.9 to 4.2 s:", ((v > 3.9) & (v < 4.2)).sum(), "; 66 to 68 s:", ((v > 66) & (v < 68)).sum())
    o = [(round(x, 1), ids[k]["s"]) for k, x in got.items() if not (3.9 < x < 4.2 or 66 < x < 68)]; print("  others:", len(o), "from", min(o), "to", max(o), "; by season", Counter(s for _, s in o))
    print("  whole readings with another length:", sum(1 for k, x in got.items() if ids[k]["char"] not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789" and ids[k]["s"] in ("2", "3", "4", "5", "7b", "8", "11", "13", "14", "16") and x < 60))

print("5. PAUSES of 20 minutes or more inside a season, by the listed upload times. Videos whose file is dated more than 10 hours from the listed time are left out")
tot = 0; file = lambda r: dt.datetime.fromtimestamp(int(r["time_utc_epoch"]), dt.timezone.utc).replace(tzinfo=None); far = {r["youtube_id"] for r in rows if abs((file(r) - up[r["youtube_id"]]).total_seconds()) > 36000}
print("  left out", len(far), Counter(r["s"] for r in rows if r["youtube_id"] in far))
for n in names:
    t = sorted(up[r["youtube_id"]] for r in S[n] if r["youtube_id"] not in far); p = [(b - a).total_seconds() / 60 for a, b in zip(t, t[1:])]; q = [x for x in p if x >= 20]; tot += len(q)
    if q: print("  season", n, len(q), "from", round(min(q)), "to", round(max(q)), "minutes")
print("  together", tot)
B = [l.split("\t") for l in open("analysis/original-series/parts/breaks.txt", encoding="utf-8") if re.match(r"\d+\t\S+>\S+\t", l)]
pal = lambda l: next((int(m.group(1)) for x in l for m in [re.match(r"(?:new|reused|unclear): (\d+)%", x)] if m), None)
j = [l for l in B if l[-1].strip() == "break"]; ins = [l for l in B if l[-1].strip() == "no break" and "*" in "".join(l[5:7])]
print("  breaks.txt: joins", len(j), "shares of colours used before", sorted(pal(l) for l in j), "; pauses inside", len(ins), sorted(Counter(pal(l) for l in ins).items()))

print("6. ROWS. For each distance from 12 to 250, the average colour difference of videos that far apart. A dip is the depth below the middle of the 10 distances around it (the 2 nearest left out), over the usual size of such differences. 200 shuffled copies")
def dips(x, lo=12, hi=250):
    hi = min(hi, len(x) // 2); f = np.array([np.abs(x[g:] - x[:-g]).sum(1).mean() for g in range(1, hi + 8)]); g = np.arange(lo, hi + 1); r = np.array([np.median([f[a - 1 + s] for s in (-7, -6, -5, -4, -3, 3, 4, 5, 6, 7)]) - f[a - 1] for a in g]); return g, r / (1.4826 * np.median(np.abs(r - np.median(r))) + 1e-9)
for n in names:
    if len(S[n]) < 100: continue
    x = rgb(S[n]); g, z = dips(x); rng = np.random.default_rng(7); best = np.array([dips(x[rng.permutation(len(x))])[1].max() for _ in range(200 if len(x) < 2000 else 60)]); t = np.argsort(-z)[:4]
    print(f"  season {n:>3}: best", ", ".join(f"{g[i]} ({z[i]:.1f})" for i in t), f"; shuffled: middle {np.median(best):.1f}, highest {best.max():.1f}, as high {np.mean(best >= z.max()):.3f}", flush=True)

print("7. SMALL SEASONS"); key = lambda r: (r["r"], r["g"], r["b"])
for a, b in (("24", "25"), ("19", "2")):
    A, Bc = {key(r): r["char"] for r in S[a]}, defaultdict(list); [Bc[key(r)].append(r["char"]) for r in S[b]]
    print(f"  colours of {a} in {b}: {sum(k in Bc for k in A)} of {len(A)}; letters", [(c, Bc.get(k)) for k, c in A.items()])
red = [r["s"] for r in rows if key(r) == ("236", "27", "34")]; print("  (236, 27, 34):", Counter(red))

print("8. ROWS OR A REPEATED LIST. Average colour difference of videos k rows apart, over that of random pairs. A list repeated over and over would stay equally alike and use the same colours throughout")
for n, w in (("17", 95), ("16", 99), ("4", 68), ("5", 70), ("7b", 78)):
    x = rgb(S[n]); base = np.abs(x[np.random.default_rng(1).permutation(len(x))] - x).sum(1).mean(); t = len(x) // 10
    print(f"  season {n}, rows of {w}:", ", ".join(f"{k}: {np.abs(x[k * w:] - x[:-k * w]).sum(1).mean() / base:.2f}" for k in (1, 2, 3, 5, 8, 12, 20, 40)), "; average colour of each tenth, brightness", [round(float(v)) for v in (x[:t * 10].reshape(10, t, 3).mean((1, 2)))])

print("9. DIFFERENT COLOURS. A list of about 100 colours played over and over would hold about 100. Colours are counted as one if they fall in the same cell of 16 levels a channel; cells with one video only are left out in the second count")
for n, w in (("4", 68), ("5", 70), ("7b", 78), ("15", 15), ("16", 99), ("17", 95)):
    x = rgb([r for r in S[n] if r["r"] != "-1"]); c = Counter(map(tuple, (x // 16).astype(int))); e = Counter(map(tuple, x.astype(int))); print(f"  season {n}: {len(x)} videos, {len(e)} exact colours, {len(c)} cells, {sum(v > 1 for v in c.values())} with two or more")
i = np.flatnonzero((T["season"] < 99) & T["ok"] & (T["depth"] <= 4) & (T["y"] > 40)); print("10. THE ONE WITHOUT A DOT ABOVE BRIGHTNESS 40:", [(int(T["season"][k]), int(T["num"][k]), float(T["y"][k]), T["rgb"][k].round().tolist(), float(T["depth"][k])) for k in i])
