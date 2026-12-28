"""L5: how well do BRILL 49999's frames give the dots of a video, tested on saved videos treated as lost?  Then the table for all numbers that are not held.
nice PYTHON -B analysis/lost-frames/recover.py > analysis/lost-frames/recover.txt   Writes lost-frames.tsv.gz and lost-frames.png"""
from lib import *
import gzip
from PIL import Image
B = brill(); f = glob.glob("one-offs/second-channel/*BRILL 49999-D9X9*.webm")[0]
v = np.concatenate(list(pieces(f))); num = np.array([int(38 * k / 30 + .35) for k in range(len(v))]); at = {int(n): k for k, n in enumerate(num)}
C, P, V = [np.concatenate(x) for x in zip(*[reduce(v[i:i + 2000]) for i in range(0, len(v), 2000)])]; col = rgb(C)
good = [n for n in range(21002, 29274) if n in B and n in at]; pick = [good[i] for i in np.linspace(0, len(good) - 1, 400).astype(int)]; A, T = pick[::2], pick[1::2]
def saved(n):
    for x in pieces(B[n], 1, 1): c, p, l = reduce(x, 14); return rgb(c)[0], {(int(a), int(np.sign(b))): int(b) for a, b in zip(p[0], l[0]) if b}
S = {n: saved(n) for n in pick}
def rows(L, low):
    """dots given at a lowest level, and whether each is in the saved video (at 10 levels or more there, so that a faint true dot is not called false)"""
    r = []
    for n in L:
        for a, b in zip(P[at[n]], V[at[n]]):
            if abs(b) >= low: r.append((abs(int(b)), (int(a), int(np.sign(b))) in S[n][1]))
    return np.array(r)
def score(L, low):
    r = rows(L, low); true = [(n, k) for n in L for k, s in S[n][1].items() if abs(s) >= 20]; have = {(n, (int(a), int(np.sign(b)))) for n in L for a, b in zip(P[at[n]], V[at[n]]) if abs(b) >= low}
    return len(true), sum(t in have for t in true), len(r), int((r[:, 1] == 0).sum())
print("A: lowest level, share of true dots found, share of the given that are false"); low = None
for t in range(10, 81, 2):
    a, b, c, d = score(A, t); 
    if t % 10 == 0 or (low is None and d / c <= .1): print(f"  {t}: {b / a:.3f} {d / c:.3f}")
    if low is None and d / c <= .1: low = t
if low is None: low = 80
for name, L in (("A", A), ("B, not used for the rule", T)):
    a, b, c, d = score(L, low); print(f"rule {low} levels, {name}: {len(L)} videos, {a} true dots, {b} found ({b / a:.3f}); {c} given, {d} false ({d / c:.3f})")
a, b, c, d = score(T, low); print("L5 dots:", "GOOD" if b / a >= .7 and d / c <= .15 else "MARK MISSED")
for s in (20, 40, 60, 100, 150):
    q = [(n, k) for n in T for k, x in S[n][1].items() if abs(x) >= s]; h = sum(any((int(p), int(np.sign(l))) == k and abs(l) >= low for p, l in zip(P[at[n]], V[at[n]])) for n, k in q); print(f"  B, dots of {s} levels or more in the saved video: {h} of {len(q)} found ({h / len(q):.3f})")
D = np.array([col[at[n]] - S[n][0] for n in T]); print(f"main colour, B: all three channels within 4 levels {(np.abs(D).max(1) <= 4).mean():.3f}, within 8 {(np.abs(D).max(1) <= 8).mean():.3f}; middle difference {np.median(np.abs(D), 0).tolist()}; L5 colour:", "GOOD" if (np.abs(D).max(1) <= 4).mean() >= .95 else "MARK MISSED")
r = rows(pick, 10); edges = [10, 15, 20, 25, 30, 40, 50, 60, 80, 100, 256]; sure = [float(r[(r[:, 0] >= a) & (r[:, 0] < b), 1].mean()) for a, b in zip(edges, edges[1:])]; print("share of true dots by strength in the long video:", [(a, round(s, 2)) for a, s in zip(edges, sure)])
other = np.mean([(int(p), int(np.sign(l))) in S[m][1] for n, m in zip(pick, pick[1:] + pick[:1]) for p, l in zip(P[at[n]], V[at[n]]) if abs(l) >= low]); print(f"control: the same dots against the saved video of another number: {other:.4f} true")
# the 18 missing numbers below 5000 are also in N* BRILL, 125 frames each, and clearer there. Its quality is tested in the same way on 100 saved numbers
NB = glob.glob("one-offs/second-channel/*N_ BRILL*.webm")[0]
def star(n):
    for x in pieces(NB, 5 * n + 2.5, 1): c, p, l = reduce(x); return c[0], p[0], l[0]
u = [n for n in range(3, 5000, 49) if n in B][:100]; a = b = c = d = 0
for n in u:
    s = saved(n)[1]; _, p, l = star(n); g = {(int(x), int(np.sign(y))) for x, y in zip(p, l) if abs(y) >= low}; t = {k for k, x in s.items() if abs(x) >= 20}; a += len(t); b += len(t & g); c += len(g); d += len(g - set(s))
print(f"N* BRILL, {len(u)} saved numbers, the same rule: {b} of {a} true dots found ({b / a:.3f}); {c} given, {d} false ({d / c:.3f})")
held = set(B) | {37067}; stars = [n for n in range(5000) if n not in held]; print("missing below 5000:", len(stars)); w = []; cnt = {}; extra = []
for n in stars:
    x = star(n)
    if n in at: C[at[n]], P[at[n]], V[at[n]] = x; col[at[n]] = rgb(x[0])
    else: extra.append((n, x))
C, P, V = np.concatenate([C, [x[0] for _, x in extra]]), np.concatenate([P, [x[1] for _, x in extra]]), np.concatenate([V, [x[2] for _, x in extra]]); col = rgb(C); num = np.concatenate([num, [n for n, _ in extra]]); at = {int(n): k for k, n in enumerate(num)}
# the table
for n, k in sorted(at.items()):
    if n in held or n == 49999: continue
    kind = "gap" if n <= 29273 else "lost" if n <= 40220 else "never"
    q = sorted([(-abs(int(l)), int(p), int(l)) for p, l in zip(P[k], V[k]) if abs(l) >= 15]); s = " ".join(f"{p % 50},{p // 50},{l:+d},{round(100 * sure[np.searchsorted(edges, abs(l), 'right') - 1])}" for _, p, l in q)
    w.append(f"{n}\t{kind}\t{'N* BRILL' if n in stars else 'BRILL 49999'}\t" + "\t".join(map(str, col[k])) + f"\t{s}\n"); c = cnt.setdefault(kind, [0, 0, 0]); c[0] += 1; c[1] += sum(-a >= low for a, _, _ in q); c[2] += any(-a >= low for a, _, _ in q)
# colours only, from BRINE, for numbers that neither video shows (BRINE has other dots: brine.txt). Frame k of BRINE b shows pixel 10000 b + 1.85 k - 2.9, rounded down
br = {}; dev = []
for b in range(6):
    x = np.concatenate(list(pieces(glob.glob(f"brine/BRINE {b}-*.webm")[0]))); q = rgb(np.median(x.reshape(len(x), 3, -1), 2).astype(np.uint8)); m = 10000 * b + np.floor(1.85 * np.arange(len(x)) - 2.9).astype(int)
    for n, c in zip(m.tolist(), q): 
        if n >= 10000 * b: br[n] = c
dev = np.array([np.abs(br[n] - col[at[n]]).max() for n in range(30000, 49999) if n in at and n in br]); print(f"BRINE's colour against BRILL 49999's, 30000 to 49998: {len(dev)} numbers, within 4 levels {(dev <= 4).mean():.3f}, within 8 {(dev <= 8).mean():.3f}")
bc = {}
for n in sorted(br):
    if n in held or n in at or n > 49998 and n != 50088: continue
    kind = "gap" if n <= 29273 or n == 50088 else "lost" if n <= 40220 else "never"; bc[kind] = bc.get(kind, 0) + 1; w.append(f"{n}\t{kind}\tBRINE, colour only\t" + "\t".join(map(str, br[n])) + "\t\n")
print("colour only, from BRINE:", bc, "; 50088:", br.get(50088)); w.sort(key=lambda r: int(r.split("\t")[0]))
with gzip.GzipFile("analysis/lost-frames/lost-frames.tsv.gz", "wb", mtime=0) as g:
    g.write(("# Reconstructed by this project from the long videos BRILL 49999 and N* BRILL, and colours from BRINE, 25 December 2026. Not copies of the lost files: sound and character are not recovered.\n# kind: gap = a missing number up to 29273 (the 18 below 5000 from N* BRILL); lost = posted, but no copy is known (29274 to 40220; about a hundred of these were never online); never = 40221 to 49998, never posted singly\n"
             f"# dots: column,row,level above or below the main colour (0 to 255),chance in per cent that the dot is real; {low} levels and more is this project's rule\nnumber\tkind\tsource\tred\tgreen\tblue\tdots\n" + "".join(w)).encode())
for k, c in cnt.items(): print(f"{k}: {c[0]} numbers, {c[1]} dots by the rule, {c[1] / c[0]:.1f} a number; {c[2]} numbers with at least one")
print("numbers in neither video:", {k: sum(1 for n in range(a, b) if n not in held and n not in at) for k, a, b in (("gap", 0, 29274), ("lost", 29274, 40221), ("never", 40221, 49999))})
print("gaps shown:", [n for n in range(29274) if n not in held and n in at])
L = [n for n in range(29274, 40221) if n in at][::21][:400]; H = np.zeros((16 * 53 + 3, 25 * 53 + 3, 3), np.uint8) + 90
for i, n in enumerate(L):
    k = at[n]; t = np.tile(col[k].astype(np.int16), (2500, 1))
    for p, l in zip(P[k], V[k]):
        if abs(l) >= low: t[p] = np.clip(t[p] + l, 0, 255)
    y, x = 3 + i // 25 * 53, 3 + i % 25 * 53; H[y:y + 50, x:x + 50] = t.reshape(50, 50, 3)
Image.fromarray(H).resize((H.shape[1] * 2, H.shape[0] * 2), 0).save("analysis/lost-frames/lost-frames.png"); print("sheet:", len(L), "numbers from", L[0], "to", L[-1], "in steps of about", L[1] - L[0])
