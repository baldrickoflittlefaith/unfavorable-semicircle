"""Read the scores against the marks. python -B -I judge.py BROTHER.npy STORE LIST.tsv CONTROL_DIR A.tsv B.tsv CONTROLS.tsv exact|even|drift > result.txt"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import numpy as np, collections; from verify import verify, passes; from layout import remake
bro, store, lst, cdir, fa, fb, fc = sys.argv[1:8]; HOW = sys.argv[8]; L = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(lst)}; I = np.load(bro); clip = lambda I: np.minimum(I.mean(2), np.quantile(I.mean(2), .97)); g = clip(I); LINE = {}
F = ["plain", "Sobel", "Laplacian size", "Laplacian +", "Laplacian -", "blur1-blur2 size", "local range"]
def check(g, n, b, st):
    z, a, sg, res, k, ch, fi, tu, dy, dx = b; o = verify(g, f"{store}/{n}.npy", ch, int(fi), int(k) if st == "A" else None, int(k), int(tu), res, (int(dy), int(dx)), int(sg)); fac = 1 / int(k) if st == "A" else min(1, int(k) / 512)
    p = o["place of the search"]; near = all(min(abs(u - v) % 512, 512 - abs(u - v) % 512) <= 2 for u, v in zip(o["own best place"][0], p[0])); return p, passes(p[1], p[2], res, fac), near
for st, f in (("A", fa), ("B", fb)):
    R = collections.defaultdict(dict)
    for l in open(f): l = l.rstrip("\n").split("\t"); R[l[0]][int(l[1])] = (float(l[2]), float(l[3])) + tuple(l[4:])
    T = np.array([[r[t][0] for t in sorted(r)] for r in R.values()]); N = list(R); nt = T.shape[1] - 1; line = T[:, 1:].max(); LINE[st] = line; o = np.argsort(-T[:, 0])
    print(f"\nSTAGE {st}: {len(N)} textures, {nt} cut-up BROTHERs. Score 1 = usual luck at one place")
    print("  BROTHER: median best score %.2f, 95%% %.2f, 99%% %.2f, highest %.2f" % (*np.quantile(T[:, 0], [.5, .95, .99]), T[:, 0].max())); print("  cut-ups: median %.2f, 95%% %.2f, 99%% %.2f, highest each" % tuple(np.quantile(T[:, 1:], [.5, .95, .99])), T[:, 1:].max(0).round(2)); print("  THE LINE (strongest of any texture with any cut-up): %.2f  textures above it with BROTHER: %d" % (line, (T[:, 0] > line).sum()))
    print("  textures in which BROTHER beats every cut-up: %d of %d (luck %.0f)" % ((T[:, 0] > T[:, 1:].max(1)).sum(), len(N), len(N) / (nt + 1))); rat = T[:, 0] / T[:, 1:].max(1); lead = [i for i in range(len(N)) if rat[i] >= 1.5]; print("  highest ratio to own cut-ups %.2f; leads (1.5 or more): %d. The same count with each cut-up in BROTHER's place: %s" % (rat.max(), len(lead), [int((T[:, j] / np.delete(T, [0, j], 1).max(1) >= 1.5).sum()) for j in range(1, nt + 1)] if nt > 1 else "-"))
    print("  ten strongest, and leads: score, likeness, sign, resolution, repeats or size, channel, filter | second script: likeness, halves (left right top bottom), mark 2, same place")
    for i in list(o[:10]) + [i for i in lead if i not in o[:10]]:
        b = R[N[i]][0]; p, ok, near = check(g, N[i], b, st); l = L[N[i]]; print("   %-6s %5.2f (own cut-ups %5.2f) %s %s %s %s %s %s | %.4f %s %s %s | %s: %s" % (N[i], b[0], T[i, 1:].max(), b[1], b[2], b[3], b[4], b[5], F[int(b[6])], p[1], p[2], "PASS" if ok else "fail", "same" if near else "elsewhere", l[1], l[2][-70:]))
    src = collections.defaultdict(list)
    for i, n in enumerate(N): src[L[n][1]].append(i)
    print("  by source: textures, highest with BROTHER, highest with a cut-up"); [print("   %-45s %5d %6.2f %6.2f" % (s, len(v), T[v, 0].max(), T[v, 1:].max())) for s, v in sorted(src.items())]
C = collections.defaultdict(list)
for l in open(fc): l = l.rstrip("\n").split("\t"); C[l[0], int(l[1])].append((l[2], int(l[3]), float(l[4]), float(l[5])) + tuple(l[6:]))
M = {(m[0], int(m[1])): m for m in (l.rstrip("\n").split("\t") for l in open(cdir + "/made.tsv"))}; rec = collections.defaultdict(list); print("\nCONTROLS (made by this project). number, edge program 0 Pillow 1 ffmpeg prewitt 2 ffmpeg edgedetect, true size | own score, best other | place found | mark 2")
for (kind, i), v in sorted(C.items()):
    st = "B" if kind == "resized" else "A"; own = [r for r in v if r[1]][0] if any(r[1] for r in v) else None; oth = max([r[2] for r in v if not r[1]]); m = M[kind, i]
    if own is None: rec[kind].append(0); print("   %-8s %2d blank, the edge program found no edge in it: lost" % (kind, i)); continue
    p, ok, near = check(clip(remake(np.load(f"{cdir}/{kind}-{i:02d}.npy").reshape(-1, 3), HOW, 500 + i)), own[0], own[2:], st); good = own[2] > LINE[st] and ok and own[2] > oth; rec[kind].append(int(good)); print("   %-8s %2d %s %s | %6.1f %6.1f | %s size %s %s %s | %s %s" % (kind, i, m[4], m[8], own[2], oth, own[5], own[6], own[7], F[int(own[8])], "pass" if ok else "fail", "RECOVERED" if good else "lost"))
for k, v in rec.items(): print("recovered, %s: %d of %d" % (k, sum(v), len(v)))
