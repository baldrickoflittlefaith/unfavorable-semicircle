"""Pictures and numbers for the wiki page "Do the letters mean anything?".
Run from the project folder: nice python3 -B analysis/letters-page/draw.py > analysis/letters-page/numbers.txt
Reads analysis/videos.csv, transcripts/nil.txt, transcripts/point.txt, analysis/tweets/nil.html, and for comparison the public
text of Pride and Prejudice (analysis/widths-and-delock/public/1342-0.txt). Makes counts.png, pairs-clips.png, pairs-english.png, brill-nil.png."""
import csv, re, math, pathlib, collections as C, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
OUT = pathlib.Path("analysis/letters-page"); A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; L = A[:26]; rng = np.random.default_rng(1)
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#338ced", "#e76624"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 21, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": DIM, "axes.edgecolor": BG})
sym = lambda c: c if len(c) == 1 and c in A else "*" if c.startswith("ABC") else None   # * is the 37th sound: the whole recording, or "A, B, C" in BRILL
seq = C.defaultdict(list); brill = {}
for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")):
    if r["series"] == "brill": brill[int(r["number"])] = (sym(r["char"]))
    else: seq[r["season"]].append(sym(r["char"]))
seq["7b"] = seq.pop("7")[270:]   # the first 270, season 7a, say only 0 and 1
S = "2 3 4 5 7b 8 11 13 14 16".split()   # the seasons that use every character
text = lambda f: re.sub(r"\s", "", open(f"transcripts/{f}.txt").read()); nil, point = text("nil"), text("point")

print("1. HOW EVEN. Unevenness is chi-square; luck gives about one less than the number of sounds. P is how often even picking is at least as uneven.")
def even(name, x):
    x = [c for c in x if c]; c = C.Counter(x); n, m = len(x), len(c); v = np.array(list(c.values())); chi = ((v - n / m) ** 2 / (n / m)).sum()
    sim = rng.multinomial(n, [1 / m] * m, 20000); lo, hi = np.percentile(sim.min(1), 2.5), np.percentile(sim.max(1), 97.5); cs = ((sim - n / m) ** 2 / (n / m)).sum(1)
    top, low = c.most_common()[0], c.most_common()[-1]
    print(f"   {name}: {n} read, {m} sounds, {n/m:.0f} each if even; commonest {top}, rarest {low}; luck keeps 95% of commonest under {hi:.0f}, of rarest over {lo:.0f}; unevenness {chi:.1f}, P {np.mean(cs >= chi):.2f}")
even("original series, seasons with every character", sum((seq[s] for s in S), [])); even("BRILL", brill.values())
even("NIL", [c if c in A else None for c in nil]); even("POINT", [c if c in A else None for c in point])
for s in ("17", "6", "9", "10"): even("season " + s, seq[s])

book = open("analysis/widths-and-delock/public/1342-0.txt", encoding="utf-8").read(); book = re.sub("[^A-Z]", "", book[book.index("It is a truth universally"):].upper())
clips = C.Counter(c for s in S for c in seq[s] if c and c in L); n = sum(clips.values()); eng = C.Counter(book[:n])
print(f"   chart: {n} letters each. English: commonest {eng.most_common(1)}, rarest {eng.most_common()[-1]}")
fig, ax = plt.subplots(2, 1, figsize=(10, 7.6), sharey=True, layout="constrained")
for a, c, col, t in ((ax[0], clips, BLUE, f"What the voice says ({n:,} letters)"), (ax[1], eng, ORANGE, "The same number of letters from Pride and Prejudice")):
    a.bar(range(26), [c[x] for x in L], color=col, width=.8); a.set_xticks(range(26), L); a.set_title(t, loc="left", fontsize=24, color=INK)
    a.set_yticks([0, 1000, 2000], ["0", "1,000", "2,000"]); a.tick_params(length=0); a.grid(axis="y", color="#2b2b2e"); a.set_axisbelow(True); a.set_xlim(-.6, 25.6)
fig.savefig(OUT / "counts.png", dpi=100); plt.close()

print("2. NEIGHBOURS. How often each sound follows each other sound, seasons with every character.")
P = C.Counter((a, b) for s in S for a, b in zip(seq[s], seq[s][1:]) if a and b); K = A + "*"
M = np.array([[P[a, b] for b in K] for a in K], float); e = M.sum(1, keepdims=True) * M.sum(0) / M.sum(); chi = ((M - e) ** 2 / e).sum(); same = np.trace(M)
z = (chi - 1296) / math.sqrt(2592); print(f"   all 37 sounds: {M.sum():.0f} pairs, unevenness {chi:.0f} where luck gives about 1296 (P about {math.erfc(z/2**.5)/2:.2f}). A sound follows itself {same:.0f} times; luck {M.sum()/37:.0f}, give or take {math.sqrt(M.sum()/37):.0f}")
listed = {r["youtube_id"]: r["upload_time_as_listed"] for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", encoding="utf-8"), delimiter="\t")}
rows = [r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed"]
for name, key in (("file times, as used everywhere here", lambda r: int(r["order"])), ("upload times as YouTube listed them", lambda r: (listed.get(r["youtube_id"], ""), int(r["order"])))):
    X = [[sym(r["char"]) for r in sorted((r for r in rows if r["season"] == s[0:2].strip("b")), key=key)][270 if s == "7b" else 0:] for s in S]
    print(f"   in order of {name}: a sound follows itself {sum(u == v and u is not None for x in X for u, v in zip(x, x[1:]))} times, the whole recording {sum(u == v == '*' for x in X for u, v in zip(x, x[1:]))} (luck about 20)")
b = [brill.get(i) for i in range(29274)]
for name, x, k in (("BRILL", b, 37), ("NIL", [c if c in A else None for c in nil], 36), ("POINT", [c if c in A else None for c in point], 36)):
    p = [(u, v) for u, v in zip(x, x[1:]) if u and v]; print(f"   {name}: a sound follows itself {sum(u == v for u, v in p)} times in {len(p)}; luck {len(p)/k:.0f}, give or take {math.sqrt(len(p)/k):.0f}")
V = M[:26, :26]; n = int(V.sum()); E = np.zeros((26, 26))
for a, c in zip(book[:n], book[1:n + 1]): E[ord(a) - 65, ord(c) - 65] += 1
print(f"   grids: {n} pairs each, {n/676:.0f} a square if even. Clips: every pair happens, {V.min():.0f} to {V.max():.0f} times. Novel: {(E == 0).sum()} of 676 pairs never happen, TH {E[19,7]:.0f} times")
print("   after Q, clips:", dict(zip(L, V[16].astype(int).tolist())), "| novel:", {L[i]: int(x) for i, x in enumerate(E[16]) if x})
cmap = LinearSegmentedColormap.from_list("b", ["#101a26", "#1757ac", "#338ced", "#9dc8f7", "#ffffff"])
for f, m in (("clips", V), ("english", E)):
    fig, a = plt.subplots(figsize=(8, 8.8), layout="constrained"); im = a.imshow(m, cmap=cmap, vmin=0, vmax=100)
    a.set_xticks(range(26), L, fontsize=17); a.set_yticks(range(26), L, fontsize=17, color=INK); a.tick_params(length=0); a.xaxis.tick_top(); a.xaxis.set_label_position("top")
    a.set_xlabel("next letter"); a.set_ylabel("this letter"); c = fig.colorbar(im, ax=a, location="bottom", fraction=.04, pad=.02); c.set_ticks([0, 50, 100], labels=["never", "50 times", "100+"]); c.outline.set_visible(False); c.ax.tick_params(length=0, colors=INK)
    fig.savefig(OUT / f"pairs-{f}.png", dpi=100); plt.close()

print("3. SAME PICTURE. BRILL and NIL, by number.")
col = {int(i): tuple(int(h[k:k + 2], 16) for k in (0, 2, 4)) for i, h in re.findall(r"<td>(\d+)</td><td>#([0-9a-f]{6})</td>", open("analysis/tweets/nil.html").read())}
z = np.load("analysis/layout/tab.npz", allow_pickle=True); se, num, rgb = z["season"], z["num"], z["rgb"]; bc = {int(num[i]): rgb[i] for i in np.flatnonzero(se == 99)}
both = [i for i in col if i in brill and brill[i] and brill[i] != "*" and nil[i] in A]; hit = sum(brill[i] == nil[i] for i in both)
T = np.zeros((36, 36)); [T.__setitem__((A.index(brill[i]), A.index(nil[i])), T[A.index(brill[i]), A.index(nil[i])] + 1) for i in both]
e = T.sum(1, keepdims=True) * T.sum(0) / T.sum(); chi = ((T - e) ** 2 / e).sum()
print(f"   {len(both)} numbers with a letter in both: {hit} agree, luck {len(both)/36:.0f}. Does a BRILL letter go with any particular NIL letter? Unevenness {chi:.0f}, luck about 1225, give or take 49")
N = [i for i in range(1000, 1040) if i in col and i in bc and brill.get(i) and nil[i] in A][:10]; print("   drawn:", N, "".join(brill[i] for i in N), "".join(nil[i] for i in N))
fig, a = plt.subplots(figsize=(10, 3.3)); a.set_xlim(-1.75, 10); a.set_ylim(2.55, -.55); a.axis("off"); fig.subplots_adjust(0, 0, 1, 1)
for x, i in enumerate(N):
    a.text(x + .5, -.2, str(i), ha="center", va="center", fontsize=17, color=DIM)
    for y, (rgbs, ch) in enumerate(((np.clip(bc[i], 0, 255), brill[i]), (col[i], nil[i]))):
        c = np.array(rgbs) / 255; a.add_patch(plt.Rectangle((x + .04, y * 1.25 + .05), .92, 1.1, color=c)); a.text(x + .5, y * 1.25 + .6, ch, ha="center", va="center", fontsize=34, color="#0c0c0c" if c.mean() > .5 else INK)
for y, t in enumerate(("BRILL", "NIL")): a.text(-.15, y * 1.25 + .6, t, ha="right", va="center", fontsize=24)
fig.savefig(OUT / "brill-nil.png", dpi=100)

print("4. THE BLACK VIDEOS.")
print(f"   chance that 35 random picks from 37 have no repeat: {math.exp(sum(math.log((37-i)/37) for i in range(35))):.1e}; usual number of different sounds in 35 picks: {37*(1-(36/37)**35):.0f}")
for n in (35, 60, 80, 100, 120, 150, 200, 250): print(f"   after {n} picks, the chance of having all 35 (everything but 0 and 1): {np.mean([len(set(x[x < 35])) == 35 for x in rng.integers(0, 37, (20000, n))]):.4f}")
