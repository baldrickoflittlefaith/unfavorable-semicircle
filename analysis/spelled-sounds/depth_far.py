"""depth_far.py LONG_CLIPS.npz LONG_SND.npz : follow-up of depth_order.py at distances up to 3,280 (marks in CHECKS.txt)."""
import sys, re, glob, numpy as np
from PIL import Image
z, s = np.load(sys.argv[1]), np.load(sys.argv[2]); rng = np.random.default_rng(77)
t = np.asarray(Image.open('sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png').convert('RGBA')).reshape(-1, 4, 4); num = np.flatnonzero(t[..., 3].min(1) > 0)[:len(z["start"])]; ok = s["label"] >= 0; num, lab = num[ok], s["label"][ok].astype(int); S = 100; n = len(lab); D = list(range(1, 3281))
def full(l, p): f = np.full(p.max()+1, -1); f[p] = l; return f
G = {}
def allpm(l, p):
    f = full(l, p); o = np.empty(len(D))
    for i, d in enumerate(D):
        k = (d, len(f))
        if k not in G: G[k] = np.flatnonzero((f[:-d] >= 0) & (f[d:] >= 0)).astype("i4")
        g = G[k]; o[i] = (np.bincount(f[g]*S+f[g+d], minlength=S*S)**2).sum()
    return o
def run(l, p, K, name):
    G.clear(); v = allpm(l, p); q = np.array([allpm(rng.permutation(l), p) for _ in range(K)], "f4"); m, sd = q.mean(0), q.std(0); zr = (v-m)/sd; b = ((q-m)/sd).max(1); o = np.argsort(-zr)[:5]; print("%s: best distances %s; best of the %d shuffles: middle %.1f, highest %.1f; p = %.4f" % (name, ", ".join("%d (z %.1f)" % (D[i], zr[i]) for i in o), K, np.median(b), b.max(), (1+(b >= zr.max()).sum())/(K+1)), flush=True)
def half(l, p, d):
    f = full(l, p); g = np.flatnonzero((f[:-d] >= 0) & (f[d:] >= 0)); a = g[:len(g)//2]; b = g[len(g)//2:]; c = lambda g, f: np.bincount(f[g]*S+f[g+d], minlength=S*S); v = (c(a, f)*c(b, f)).sum(); q = []
    for _ in range(1000): e = full(rng.permutation(l), p); q.append((c(a, e)*c(b, e)).sum())
    print("  distance %d, first against second half: %d, shuffled %.0f +/- %.0f, z %.1f" % (d, v, np.mean(q), np.std(q), (v-np.mean(q))/np.std(q)), flush=True)
half(lab, num, 1499); half(lab, num, 1)
txt = "".join(re.sub(r"[^a-z ]", "", re.sub(r"\s+", " ", re.sub(r"(?s)^---.*?---", "", open(p).read()).lower())) for p in sorted(glob.glob("wiki/pages/second-channel/*.md"))[:8]); a = re.sub(" +", " ", txt)[3000:3000+n]
ch = sorted(set(a)); c = np.array([a.count(x) for x in ch]); h = np.maximum(1, np.round(c/n*100).astype(int))
while h.sum() > 100: h[np.argmax(h)] -= 1
while h.sum() < 100: h[np.argmax(c/h)] += 1
st = np.r_[0, np.cumsum(h)]; l1 = np.array([st[ch.index(x)]+rng.integers(h[ch.index(x)]) for x in a]); run(l1[np.argsort(np.arange(n) % 7, kind="stable")], np.arange(n), 20, "OURS, English in 100 numbers, in 7 columns, no gaps"); run(lab, num, 1000, "DEPTH")
