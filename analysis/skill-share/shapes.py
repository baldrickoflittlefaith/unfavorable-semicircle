"""Claim 1: row length left free (1B) and shapes like characters (1C) in season 11; makes the sheets for the blind test (1D). Marks in CHECKS.txt.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 -B analysis/skill-share/shapes.py > analysis/skill-share/shapes.txt      (numpy, matplotlib)"""
import csv, subprocess, sys, tempfile, pathlib
import numpy as np
sys.path.insert(0, "tools")
HERE = pathlib.Path("analysis/skill-share"); rng = np.random.default_rng(20151206)
V = [r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed" and r["r"] != "-1"]
up = {r["youtube_id"]: r["upload_time_as_listed"] for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", encoding="utf-8"), delimiter="\t")}
rgb = lambda L: np.array([[int(r[c]) for c in "rgb"] for r in L], float)
S11 = [r for r in V if r["season"] == "11"]; FILE = rgb(S11); UPLOAD = rgb(sorted(S11, key=lambda r: up[r["youtube_id"]])); N = len(FILE)
BIG = dict(zip("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ", """3E5149453E 00427F4000 4261514946 2141454B31 1814127F10 2745454539 3C4A494930 0171090503 3649494936 064949291E
7E1111117E 7F49494936 3E41414122 7F4141221C 7F49494941 7F09090901 3E4149497A 7F0808087F 00417F4100 2040413F01 7F08142241 7F40404040 7F020C027F 7F0408107F 3E4141413E 7F09090906
3E4151215E 7F09192946 4649494931 01017F0101 3F4040403F 1F2040201F 3F4038403F 6314081463 0708700807 6151494543""".split()))
FULL3 = {"0": "75557", "1": "26227", "2": "71747", "3": "71717", "4": "55711", "5": "74717", "6": "74757", "7": "71111", "8": "75757", "9": "75717", "A": "75755", "B": "65656", "C": "74447", "D": "65556", "E": "74647", "F": "74644", "G": "74557",
         "H": "55755", "I": "72227", "J": "11157", "K": "55655", "L": "44447", "M": "57755", "N": "65555", "O": "75557", "P": "75744", "Q": "75571", "R": "75655", "S": "74717", "T": "72222", "U": "55557", "V": "55552", "W": "55775", "X": "55255", "Y": "55222", "Z": "71247"}
glyph5 = {c: np.array([[int(h[2 * x:2 * x + 2], 16) >> y & 1 for x in range(5)] for y in range(7)], float) for c, h in BIG.items()}
glyph3 = {c: np.array([[int(d) >> (2 - x) & 1 for x in range(3)] for d in h], float) for c, h in FULL3.items()}
def pieces(n):
    """An order in which pieces of 5 to 20 places are shuffled: the likeness of neighbors stays, rows do not."""
    cut = [0]
    while cut[-1] < n: cut.append(min(n, cut[-1] + int(rng.integers(5, 21))))
    p = [np.arange(a, b) for a, b in zip(cut, cut[1:])]
    return np.concatenate([p[i] for i in rng.permutation(len(p))])
def dips(x, lo=12, hi=205):
    hi = min(hi, len(x) // 2); f = np.array([np.abs(x[g:] - x[:-g]).sum(1).mean() for g in range(1, hi + 8)]); g = np.arange(lo, hi + 1)
    r = np.array([np.median([f[a - 1 + s] for s in (-7, -6, -5, -4, -3, 3, 4, 5, 6, 7)]) - f[a - 1] for a in g]); return g, r / (1.4826 * np.median(np.abs(r - np.median(r))) + 1e-9)
def bright(x, k=100):
    o = np.argsort(-x.sum(1), kind="stable"); m = np.zeros(len(x)); m[o[:k]] = 1; return m
def grid(m, w):
    h = 7 if w == 58 else 5; g = np.zeros(h * w); q = m[:h * w]; g[:len(q)] = q; return g.reshape(h, w)
def score(g, glyphs, read=False):
    """Mean likeness (correlation of cells) of the best eight places that do not overlap, over all characters."""
    h, w = next(iter(glyphs.values())).shape; names = list(glyphs)
    T = np.array([(q - q.mean()).ravel() / np.linalg.norm(q - q.mean()) for q in glyphs.values()])
    P = np.array([g[y:y + h, x:x + w].ravel() for y in range(g.shape[0] - h + 1) for x in range(g.shape[1] - w + 1)]); P = P - P.mean(1, keepdims=True)
    c = P @ T.T / (np.linalg.norm(P, axis=1, keepdims=True) + 1e-9); b = c.max(1); k = c.argmax(1); taken = np.zeros(len(b), bool); out = []
    for i in np.argsort(-b):
        if not taken[i]:
            out.append((i, names[k[i]], b[i])); taken[max(0, i - w + 1):i + w] = True
            if len(out) == 8: break
    s = np.mean([o[2] for o in out]); return (s, sorted(out)) if read else s
def word(w, text, k=0):
    gl, step = (glyph5, 6) if w == 58 else (glyph3, 4); h = 7 if w == 58 else 5; g = np.zeros((h, w)); x = int(rng.integers(0, max(1, (w if w == 58 else 51) - step * len(text) + 1)))
    for c in text: g[:, x:x + step - 1] = gl[c]; x += step
    f = g.ravel(); i = rng.choice(len(f), int(k * len(f)), False); f[i] = 1 - f[i]; return f.reshape(h, w)
letters = lambda n: "".join(rng.choice(list(glyph5), n))
NEAR = [(s, a, rgb(L[a:a + N])) for s in ("9", "10", "12", "13", "14") for L in [[r for r in V if r["season"] == s]] for a in range(0, max(1, len(L) - N + 1), 50)]
if __name__ == "__main__":
    print("1B. ROW LENGTH, 12 to 205. Depth of the dip; copies: 1,000 with pieces of 5 to 20 videos shuffled")
    for name, x in (("file order", FILE), ("upload order", UPLOAD)):
        g, z = dips(x); b = np.array([dips(x[pieces(N)])[1].max() for _ in range(1000)]); t = np.argsort(-z)[:6]
        print(f"  {name}: best", ", ".join(f"{g[i]} ({z[i]:.2f})" for i in t), f"; 58: {z[g == 58][0]:.2f}, 59: {z[g == 59][0]:.2f}, 90: {z[g == 90][0]:.2f}; copies' best: middle {np.median(b):.2f}, 95% {np.quantile(b, .95):.2f}; as high in {np.mean(b >= z.max()):.3f}", flush=True)
    for name, x in (("file order", FILE), ("upload order", UPLOAD)):
        with tempfile.NamedTemporaryFile(suffix=".rgb") as t: x.astype(np.uint8).tofile(t.name); print("  tools/best_width.py,", name + ":", subprocess.run([sys.executable, "-B", "tools/best_width.py", t.name], capture_output=True, text=True).stdout.replace(t.name, "season 11").strip()[:700])
    for lost in (0, .21):
        hit = top = 0
        for _ in range(200):
            m = np.vstack([word(58, letters(9)), np.zeros((3, 58)), word(58, letters(9))]).ravel(); m = m[rng.random(len(m)) >= lost][:N]; g, z = dips(np.repeat(m[:, None] * 255, 3, 1)); w = 58 * (1 - lost); i = np.argmax(z); hit += abs(g[i] - w) <= 1; top += any(abs(g[j] - w) <= 1 for j in np.argsort(-z)[:3])
        print(f"  CONTROL, letters in rows of 58, {100 * lost:.0f}% of the cells lost (row {58 * (1 - lost):.1f}): found in {hit} of 200, among the best three in {top}")
    print("1C. SHAPES LIKE CHARACTERS: brightest 100 of 411, mean likeness of the best eight places")
    print("  neighboring stretches:", len(NEAR), "; marked cells of season 11 at the border:", sorted(FILE.sum(1))[::-1][98:102])
    for w, gl in ((58, glyph5), (90, glyph3)):
        s, read = score(grid(bright(FILE), w), gl, True); c = np.array([score(grid(bright(FILE)[pieces(N)], w), gl) for _ in range(1000)]); n = np.array([score(grid(bright(x), w), gl) for _, _, x in NEAR])
        print(f"  rows of {w}: season 11 {s:.3f}; shuffled copies middle {np.median(c):.3f}, 97.5% {np.quantile(c, .975):.3f}, season 11 above {np.mean(c < s):.3f}; neighboring stretches middle {np.median(n):.3f}, 97.5% {np.quantile(n, .975):.3f}, above {np.mean(n < s):.3f}")
        print("     best eight:", " ".join(f"{q[1]}@{q[0]}({q[2]:.2f})" for q in read), "; upload order", round(score(grid(bright(UPLOAD), w), gl), 3))
        for name, m in (("red", (FILE == (236, 27, 34)).all(1) * 1.), ("black", (FILE.max(1) < 8) * 1.)):
            s2 = score(grid(m, w), gl); c2 = np.array([score(grid(m[pieces(N)], w), gl) for _ in range(300)]); print(f"     {name} ({int(m.sum())} cells), reported only: {s2:.3f}, above {np.mean(c2 < s2):.3f} of 300 copies")
        for k in (0, .1, .2, .3): print(f"     CONTROL, six written characters, {100 * k:.0f}% of the cells changed: above the 97.5% of the copies in", sum(score(word(w, letters(6), k), gl) > np.quantile(c, .975) for _ in range(200)), "of 200")
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    key = []
    for sheet, w, kind in (("a", 58, "season"), ("b", 90, "season"), ("c", 58, "word")):
        d = [("shuffled copy", grid(bright(FILE)[pieces(N)], w)) for _ in range(12)] + [(f"season {s} from {a}", grid(bright(x), w)) for s, a, x in [NEAR[i] for i in rng.choice(len(NEAR), 12, False)]]
        t = letters(6); d.append(("SEASON 11", grid(bright(FILE), w)) if kind == "season" else (f"WORD {t}", word(w, t, .1))); o = rng.permutation(25)
        fig, ax = plt.subplots(9, 3, figsize=(18, 11 if w == 58 else 8), facecolor="white")
        for a in ax.flat: a.axis("off")
        for i, j in enumerate(o):
            a = ax.flat[i]; a.axis("on"); a.imshow(1 - d[j][1], cmap="gray", vmin=0, vmax=1, interpolation="nearest"); a.set_xticks([]); a.set_yticks([]); a.set_title(str(i + 1), fontsize=10, pad=2); key.append(f"{sheet}\t{i + 1}\t{d[j][0]}")
        fig.tight_layout(pad=.6); fig.savefig(HERE / f"sheet-{sheet}.png", dpi=100); plt.close(fig)
    (HERE / "key.tsv").write_text("\n".join(key) + "\n")
