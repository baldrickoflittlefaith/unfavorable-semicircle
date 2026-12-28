"""The lead's check of the 16 surplus colours of BROTHER. 32 videos x 8,192 colours = 262,144 = 512 x 512. Prediction before running: every video holds 8,192 colours, and the surplus is in videos counted as 8,193.
For each video: frames, colours counted, frames the first and last colour are shown. Then the picture is joined with exactly 8,192 colours from each video, dropping the surplus at the end or at the start, and the four edges are compared, against the agent's even correction.
Run in the project folder: python3 -B analysis/brother-texture/lead_check.py"""
import re, sys, numpy as np; from pathlib import Path
P = Path("."); sys.path[:0] = ["analysis/pictures-study", "analysis/brother-texture"]
from pic import load; from unrate import fit, source_index; from layout import even
F = sorted((f for f in (P / "viewer/composites/series").glob("brother-*.rgb") if f.stem != "brother-2b"), key=lambda f: int(re.search(r"\d+", f.stem)[0])); V = []; print(len(F), "videos: name, frames, colours, frames of the first and last colour, phase")
for f in F:
    x = load([f]); w, ph, _ = fit(x, 23); s = source_index(len(x), 23, ph); s -= s[0]; m = np.bincount(s); V.append(np.stack([np.bincount(s, x[:, c]) / m for c in range(3)], 1)); print(f.stem, len(x), len(m), m[0], m[-1], np.round(ph, 3), "| last two frames", x[-2].astype(int), x[-1].astype(int), "| second colour from the end", np.rint(V[-1][-2]).astype(int))
c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
def edges(n, x):
    if len(x) < 262144: print(n, "only", len(x)); return
    g = np.log1p(x[:262144].reshape(512, 512, 3).sum(2)); r = []
    for a in (g, g.T): s = np.array([c(a[-1], np.roll(a[0], k)) for k in range(512)]); r.append([int((s.argmax() + 256) % 512 - 256), round(float(s.max()), 3), round(float(np.median([c(a[i], a[i + 1]) for i in range(511)])), 3)])
    d = np.mean([c(g[k * 16 - 1], g[k * 16]) for k in range(1, 32)]); print(f"{n:34} top-bottom best shift, likeness, inside {r[0]} | left-right {r[1]} | across the 31 joins {d:.3f}")
edges("as held", np.concatenate(V)); edges("agent: every second join", even(V)); edges("8,192 each, surplus off the end", np.concatenate([v[:8192] for v in V])); edges("8,192 each, surplus off the start", np.concatenate([v[-8192:] for v in V]))
print("""
SECOND FORM, after the prediction of 8,192 failed. Counts: 16 videos of 8,196, 15 of 8,197, the last 8,069. 31 x 8,196 + 8,068 = 262,144. So the surplus should be one colour in each of videos 16 to 31, at its start or its end.
Fixed before running: with the right one dropped, top meets bottom and left meets right with NO shift, and more alike than in the agent's layout. Rival: the surplus lies at other videos; 300 random choices of 16 of the 32 videos (start or end) are given for comparison.""")
late = [v[1:] if i > 15 else v for i, v in enumerate(V)]; end = [v[:-1] if i > 15 else v for i, v in enumerate(V)]
A, B = np.concatenate(late), np.concatenate(end); print(len(A), len(B)); edges("16 to 31, first colour dropped", A); edges("16 to 31, last colour dropped", B); edges("0 to 15, first colour dropped", np.concatenate([v[1:] if i < 16 else v for i, v in enumerate(V)])); edges("0 to 15, last colour dropped", np.concatenate([v[:-1] if i < 16 else v for i, v in enumerate(V)]))
def rows(x):   # likeness of each row with the next, only at rows that hold a join
    g = np.log1p(x.reshape(512, 512, 3).sum(2)); return g
def join(i, a, b):   # likeness of the 512 colours before with the 512 after a join, when a colours are dropped from the end of video i and b from the start of the next
    p = np.log1p(V[i][:len(V[i]) - a].sum(1)); q = np.log1p(V[i + 1][b:].sum(1)); h = np.concatenate([p[-4096:], q[:4096]]); k = len(p[-4096:]); return c(h[k - 512:k], h[k:k + 512]) 
print("each join: likeness of 512 colours before and after, with 0 or 1 dropped at the join"); T = np.array([[join(i, 0, 0), join(i, 1, 0), join(i, 0, 1)] for i in range(31)]); print("joins inside 0 to 15 (15 joins)", T[:15].mean(0).round(3)); print("join 15 to 16", T[15].round(3)); print("joins inside 16 to 31 (15 joins)", T[16:].mean(0).round(3))
r = np.random.default_rng(1); z = []
for t in range(300):
    j = set(r.choice(32, 16, replace=False)); s = r.integers(2); x = np.concatenate([(v[1:] if s else v[:-1]) if i in j else v for i, v in enumerate(V)])[:262144]; g = np.log1p(x.reshape(512, 512, 3).sum(2)); z.append(c(g[-1], g[0]))
print("top against bottom with no shift, random choices: middle %.3f highest %.3f" % (np.median(z), max(z)))
print("joins better with one dropped at the end: inside 0 to 15:", int((T[:15, 1] > T[:15, 0]).sum()), "of 15 | inside 16 to 31:", int((T[16:, 1] > T[16:, 0]).sum()), "of 15 | join 15 to 16:", bool(T[15, 1] > T[15, 0]))
def score(j): x = np.concatenate([v[:-1] if i in j else v for i, v in enumerate(V)])[:262144]; g = np.log1p(x.reshape(512, 512, 3).sum(2)); return np.mean([c(g[k * 16 - 1], g[k * 16]) for k in range(1, 32)] )
own = score(set(range(16, 32))); z = [score(set(r.choice(32, 16, replace=False))) for _ in range(300)]; print("mean likeness of the rows at the joins: one from each of 16 to 31 %.3f | 300 random choices: middle %.3f highest %.3f" % (own, np.median(z), max(z)))
from PIL import Image
x = A.reshape(512, 512, 3); im = np.clip(x * 1.6, 0, 255).astype(np.uint8); Image.fromarray(im).resize((1024, 1024), 0).save("analysis/brother-texture/brother-exact.png"); t = np.tile(im, (2, 2, 1)); Image.fromarray(t).save("analysis/brother-texture/brother-exact-tiled.png")
