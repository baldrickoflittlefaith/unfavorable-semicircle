"""Test 3b of CHECKS.txt: pauses of NIL by character. nice PY -B analysis/mnat-round13/seven_twitter.py > analysis/mnat-round13/seven_twitter.txt   (from the project folder)
Two numbers of each clip hold a time in milliseconds: that of the uploaded film and that of the tweet."""
import re, numpy as np
C7 = "1489FVX"; L = {a: float(b) for a, b in (l.split("\t")[:2] for l in open("analysis/mnat-repo/first/voice_lengths.tsv"))}; rng = np.random.default_rng(3); G = open("transcripts/generated/nil.txt").read().strip()
R = sorted({int(n): (int(v) >> 22, int(t) >> 22) for v, n, t in re.findall(r"ext_tw_video/(\d+)/.*?</td><td>(\d+)</td>.*?status/(\d+)'", open("analysis/tweets/nil.html", encoding="utf-8", errors="replace").read())}.items())
n = np.array([r[0] for r in R]); v = np.array([r[1][0] for r in R], float); t = np.array([r[1][1] for r in R], float); print("clips with both times", len(n), "numbers", n.min(), "to", n.max())
i = np.flatnonzero(np.diff(n) == 1) + 1; names = np.array(sorted(L)); ll = np.array([L[q] for q in names])
W = {"last tweet to this film (before the upload)": (v[i] - t[i - 1], n[i]), "film to its tweet (upload and posting)": (t[i] - v[i], n[i]), "tweet to tweet": (t[i] - t[i - 1], n[i]), "this tweet to the next film, by the earlier clip": (v[i] - t[i - 1], n[i - 1])}
for lab, (d, k) in W.items():
    med = np.array([np.median(d[max(0, j - 15):j + 16]) for j in range(len(d))]); x = d - med; u = np.abs(x) <= np.quantile(np.abs(x), .9); c = np.array([G[q] for q in k]); s = np.isin(c, list(C7)); w = np.array([(c[u] == q).sum() for q in names]); m = np.array([x[u][c[u] == q].mean() for q in names]); z = np.isin(names, list(C7))
    f = lambda z: (m[z] * w[z]).sum() / w[z].sum() - (m[~z] * w[~z]).sum() / w[~z].sum(); g = f(z); ch = np.array([f(rng.permutation(z)) for _ in range(20000)]); r = np.corrcoef(ll, m)[0, 1]; A = np.array([d[(c == q)].mean() for q in names])
    print(f"{lab}: middle {np.median(d):.0f} ms, scatter {x[u].std():.0f} ms (n {u.sum()}); the seven {g:+.0f} ms against the others (one part in {1/max(1/20000, (np.abs(ch) >= abs(g)).mean()):.0f} of random sets of seven as far off); against length r = {r:+.3f}; without the seven {np.corrcoef(ll[~z], m[~z])[0,1]:+.3f}; all pauses kept: {A[z].mean()-A[~z].mean():+.0f} ms")
    print("      by character:", " ".join(f"{names[j]}{m[j]:+.0f}" for j in np.argsort(m)))
