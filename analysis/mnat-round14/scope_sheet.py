"""Test 1, step 3: 40 real seconds and 20 planted drawings, mixed. Writes scope_sheet.png and scope_key.tsv (open the key last). Run: python3 -B scope_sheet.py"""
import sys, subprocess, numpy as np, csv
sys.path.insert(0, "analysis/mnat-round14"); from scope_scan import score, SR
from PIL import Image, ImageDraw
rng = np.random.default_rng(1414); D = "analysis/mnat-round14/"
G = {"A": [[(0, 0), (.5, 1), (1, 0)], [(.2, .4), (.8, .4)]], "E": [[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, .5), (.8, .5)]], "H": [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, .5), (1, .5)]], "I": [[(.5, 0), (.5, 1)]], "K": [[(0, 0), (0, 1)], [(1, 1), (0, .5), (1, 0)]], "L": [[(0, 1), (0, 0), (1, 0)]], "N": [[(0, 0), (0, 1), (1, 0), (1, 1)]], "O": [[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)]], "R": [[(0, 0), (0, 1), (1, 1), (1, .5), (0, .5), (1, 0)]], "S": [[(0, 0), (1, 0), (1, .5), (0, .5), (0, 1), (1, 1)]], "T": [[(.5, 0), (.5, 1)], [(0, 1), (1, 1)]], "V": [[(0, 1), (.5, 0), (1, 1)]]}
circ = lambda x, y, r, n=24: [(x + r * np.cos(a), y + r * np.sin(a)) for a in np.linspace(0, 2 * np.pi, n)]
FIG = {"face": [circ(.5, .5, .5), circ(.32, .65, .07), circ(.68, .65, .07), [(.3, .3), (.5, .2), (.7, .3)]], "house": [[(0, 0), (0, .6), (.5, 1), (1, .6), (1, 0), (0, 0)], [(.4, 0), (.4, .35), (.6, .35), (.6, 0)]], "star": [[(.5 + .5 * np.sin(a), .5 + .5 * np.cos(a)) for a in np.arange(6) * 4 * np.pi / 5]], "ship": [[(0, .3), (.2, 0), (.8, 0), (1, .3), (0, .3)], [(.5, .3), (.5, 1), (.9, .45), (.5, .45)]]}
def word(w): return [[((i * 1.4 + x) / (len(w) * 1.4 - .4), .3 + .4 * y) for x, y in s] for i, c in enumerate(w) for s in G[c]]
def plant(strokes, rate, noise):
    P = []
    for s in strokes:
        s = np.array(s, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(s, axis=0).T))]; u = np.linspace(0, L[-1], 400 if L[-1] > 0 else 2)[: max(4, int(L[-1] * 200))] if L[-1] else [0]; u = np.linspace(0, L[-1], max(4, int(L[-1] * 200))); P.append(np.stack([np.interp(u, L, s[:, 0]), np.interp(u, L, s[:, 1])], 1))
    P = np.concatenate(P) * 2 - 1; t = (np.arange(3 * SR) * rate / SR % 1) * (len(P) - 1); y = np.stack([np.interp(t, np.arange(len(P)), P[:, k]) for k in (0, 1)], 1) * .6; y += rng.standard_normal(y.shape) * y.std() * noise
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "aac", "-b:a", "96k", "-f", "adts", "-"], input=y.astype("<f4").tobytes(), capture_output=True).stdout
    z = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "aac", "-i", "-", "-f", "f32le", "-ar", str(SR), "-"], input=b, capture_output=True).stdout; return np.frombuffer(z, "<f4").reshape(-1, 2)[SR:2 * SR]
W = ["TEN", "SAIL", "LINE", "ROOT", "VEIN", "KILN", "HAT", "NOSE", "STAR", "IVORY"[:0] + "OAK", "HELIOS"[:4], "LOVE", "TIN", "RISK", "SHORE", "NEST"]; items = []
for i in range(20):
    n = list(FIG)[i] if i < 4 else W[i - 4]; r = float(rng.uniform(30, 80)); no = .1 if i % 2 else 0.; items.append(("PLANT", f"{n}, {r:.0f} a second, noise {no}", plant(FIG[n] if n in FIG else word(n), r, no)))
for a, b, c in items: print(f"plant {b}: {score(c.astype(np.float64)):.3f}")
F = {l.split("\t")[0]: l.rstrip("\n").split("\t")[3] for l in open(D + "scope_list.tsv")}; R = sorted((float(r["lowest"]), r["title"], int(r["at second"])) for r in csv.DictReader(open(D + "scope_scan.tsv"), delimiter="\t") if r["lowest"]); seen = []; real = []
for v, t, s in R:
    if t == "BERING" or any(abs(v - a) < .012 and abs(s - b) <= 1 for a, b in seen): continue
    seen.append((v, s)); real.append((v, t, s))
print(f"soundtracks with two different channels: {len(R)}; different sounds: {len(real)}; the 40th has {real[39][0]:.3f}")
ps = [score(c.astype(np.float64)) for _, _, c in items]; print("plants lower than the 40th:", sum(p < real[39][0] for p in ps), "of 20")
for v, t, s in real[:40]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(s), "-t", "1", "-i", F[t], "-vn", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2); items.append(("REAL", f"{t} at {s} s, {v:.3f}", x))
o = rng.permutation(len(items)); S = 190; im = Image.new("L", (10 * S, 6 * (S + 14)), 40); dr = ImageDraw.Draw(im); key = open(D + "scope_key.tsv", "w")
for n, i in enumerate(o):
    k, name, x = items[i]; x = x - x.mean(0); q = np.quantile(np.abs(x), .998, axis=0) + 1e-9; u = np.clip((x[:, 0] / q[0] + 1.1) / 2.2 * S, 0, S - 1).astype(int); w = np.clip((1.1 - x[:, 1] / q[1]) / 2.2 * S, 0, S - 1).astype(int)
    h = np.bincount(w * S + u, minlength=S * S).reshape(S, S).astype(float); h = (np.minimum(h / max(np.quantile(h[h > 0], .97), 1), 1) ** .5 * 255).astype(np.uint8); X, Y = n % 10 * S, n // 10 * (S + 14); im.paste(Image.fromarray(h[:S - 2, :S - 2]), (X, Y + 14)); dr.text((X + 3, Y + 1), str(n + 1), fill=255); key.write(f"{n+1}\t{k}\t{name}\n")
im.save(D + "scope_sheet.png")
