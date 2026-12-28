"""own.py WORK NAMES.tsv : step 2 judged by the marks of CHECKS.txt. NAMES: SHA-1 of a public file, size, public address (analysis/season15/files/genuine-files.tsv). A file's name = the last part of its public address: versions of one asset count as one."""
import sys, pickle, os, numpy as np
from collections import defaultdict
W = sys.argv[1]; U = {}
for f in sys.argv[2:]:
    for l in open(f):
        q = l.split(); u = [x for x in q if x.startswith("http")]
        if u: U.setdefault(q[0], u[0].rsplit("/", 1)[1])
I = [l.rstrip("\n").split("\t") for l in open(W+"/u.tsv")]; S0 = np.array([int(r[0]) for r in I]); SZ = np.array([int(r[1]) for r in I]); base = [os.path.basename(r[4]) for r in I]; NM = [U.get(b, b) for b in base]
ST = pickle.load(open(W+"/two/streams.pkl", "rb")); M = np.load(W+"/two/pieces.npz")["M"]; R = dict(np.load(W+"/two/r.npz")); fi = np.searchsorted(S0, R["a"], "right")-1; off = R["a"]-S0[fi]
print("pieces", len(M), "best forward over .9:", int((R["top"][:, 0] > .9).sum()), "over .8:", int((R["top"][:, 0] > .8).sum()), "| backwards, of", int(M[:, 3].sum()), ": over .9", int((R["top"][:, 1] > .9).sum()), "over .8", int((R["top"][:, 1] > .8).sum()), "; the same pieces forward over .9", int((R["top"][M[:, 3] == 1, 0] > .9).sum()), "over .8", int((R["top"][M[:, 3] == 1, 0] > .8).sum()))
H = defaultdict(dict); npk = defaultdict(int)
for j, m in enumerate(M): npk[int(m[0])] += 1
F = defaultdict(lambda: defaultdict(list))
for j, d, v, f, o in zip(R["j"], R["d"], R["v"], fi, off):
    if d == 0: h = H[int(j)]; h[NM[f]] = max(h.get(NM[f], (0, 0, 0)), (float(v), int(f), int(o)))
own = 0
for j, h in H.items():
    L = sorted(h.items(), key=lambda t: -t[1][0]); nm, (v, f, o) = L[0]; nx = L[1][1][0] if len(L) > 1 else .5
    if v > .9 and nx < .75: own += 1; F[nm][int(M[j][0])].append((int(M[j][1]), round(v, 3), round(nx, 2), int(o), int(f)))
print("OWN pieces", own, "in", len(F), "names")
for nm, q in sorted(F.items(), key=lambda t: -sum(map(len, t[1].values())))[:40]:
    print(nm, "| sounds", len(q), "pieces", sum(map(len, q.values())))
    for s, L in list(q.items())[:12]: print("     %-24s %d of %d pieces: " % (ST[s]["name"], len(L), npk[s])+", ".join("value %d %.3f (next name %.2f) byte %d of %d" % (a, v, n, o, SZ[f]) for a, v, n, o, f in L[:5]))
pickle.dump({k: dict(v) for k, v in F.items()}, open(W+"/two/own.pkl", "wb"))
SHOW = {"VRPlayerController.uasset", "ContextMenu.uasset", "Minimal_Default.umap", "Advanced_Lighting.umap", "FirstPerson_AnimBlueprint.uasset", "BP_BrickSkySphere.uasset", "BrickGrid.uasset", "BrickGameMode.uasset", "HMDWarpChanger.uasset", "Blueprint_Effect_Fire.uasset", "FirstPersonCharacter.uasset"}; show = lambda n: n if n in SHOW else "another"     # names of other people's files are not written out
print("\nEvery sound: names that explain it. pieces over .9 / all; names with a piece over .9; the names holding most of its pieces over .85")
c = defaultdict(set); T = defaultdict(lambda: defaultdict(set)); G9 = defaultdict(set)
for j, h in H.items():
    for nm, (v, f, o) in h.items():
        if v > .85: T[int(M[j][0])][nm].add(j)
        if v > .9: G9[int(M[j][0])].add(j)
for s, q in sorted(T.items(), key=lambda t: -len(G9[t[0]])):
    L = sorted(q.items(), key=lambda t: -len(t[1])); print("%-24s over .9: %d of %d | %d names over .85 | best names: %s" % (ST[s]["name"], len(G9[s]), npk[s], len(q), "; ".join(f"{show(n)} {len(x)}" for n, x in L[:4])))
