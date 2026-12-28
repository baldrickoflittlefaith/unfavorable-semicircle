"""The look at HOLDOUT's strengths, see CHECKS.txt.   python -B holdout.py OUTFOLDER > holdout.txt"""
import sys, json, numpy as np
from search import *; from judge import wave, like
B = json.load(open(sys.argv[1] + "/bounds.json")); l = lib(sys.argv[1]); T = template(); f = next(q.rstrip("\n").split("\t")[4] for q in open(P / "analysis/side-difference/list.tsv", encoding="utf-8") if q.rstrip().endswith("HOLDOUT.webm")); N = 4096; s0 = B["4096_0"][2]; V = []
for t0, a in blocks(P / f, channels(P / f)):
    o = look(l, a[0], N, T); i = np.flatnonzero(o[:, 6] >= s0); V += [((t0 + j * N) / SR, o[j, 7] * SR / N, o[j, 6], o[j, 0], o[j, 9]) for j in i]
V = np.array(V); h, e = np.histogram(np.log2(V[:, 1]) * 12, np.arange(60, 134)); print(len(V), "windows over s*; most at rates of about", [(round(2 ** ((e[i] + .5) / 12), 1), int(h[i])) for i in np.argsort(-h)[:6]]); print("best W in these windows forwards %.3f, middle %.3f; backwards %.3f, middle %.3f" % (V[:, 3].max(), np.median(V[:, 3]), V[:, 4].max(), np.median(V[:, 4])))
rng = np.random.default_rng(2)
for r in V[np.argsort(-V[:, 2])][:12]:
    q, v = wave(f, 0, r[0], N, r[1]); L = like(T, v)[0]; Lb = like(T, v, True)[0]; R = np.array([like(T, abs(v) * np.exp(2j * np.pi * rng.random(18)))[0] for _ in range(500)]); print("%8.2f s rate %7.2f S %.3f | likeness forwards %.3f backwards %.3f | random phases middle %.3f, as high forwards %.1f%%" % (r[0], q, r[2], L, Lb, np.median(R), 100 * (R >= L).mean()))
