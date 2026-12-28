"""depth_order.py LONG_CLIPS.npz LONG_SND.npz : has the order of DEPTH's 100 sounds a text or a rule in it?  (tests in CHECKS.txt). The two inputs come from analysis/depth/run.sh."""
import sys, re, glob, numpy as np
from PIL import Image
z, s = np.load(sys.argv[1]), np.load(sys.argv[2]); rng = np.random.default_rng(24)
t = np.asarray(Image.open('sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png').convert('RGBA')).reshape(-1, 4, 4); num = np.flatnonzero(t[..., 3].min(1) > 0)[:len(z["start"])]; ok = s["label"] >= 0; num, lab = num[ok], s["label"][ok].astype(int); S = 100; n = len(lab)
def full(l): f = np.full(num.max()+1, -1); f[num] = l; return f
def pm(f, d): a, b = f[:-d], f[d:]; g = (a >= 0) & (b >= 0); return (np.bincount(a[g]*S+b[g], minlength=S*S).astype(float)**2).sum()
D = list(range(1, int(sys.argv[3])+1)) if len(sys.argv) > 3 else list(range(1, 401)); NS = 100 if len(sys.argv) > 3 else 200
def T1(l, name):
    v = np.array([pm(full(l), d) for d in D]); q = np.array([[pm(f, d) for d in D] for f in (full(rng.permutation(l)) for _ in range(NS))]); m, sd = q.mean(0), q.std(0); zr = (v-m)/sd; best = ((q-m)/sd).max(1)
    print("T1 %s: distance 1: %.0f, shuffled %.0f +/- %.0f, z %.1f | best distance %d, z %.1f; best of all in the shuffles: middle %.1f, highest %.1f" % (name, v[0], m[0], sd[0], zr[0], D[zr.argmax()], zr.max(), np.median(best), best.max()))
def chi(l, g): g = np.unique(g, return_inverse=True)[1]; G = g.max()+1; o = np.bincount(l*G+g, minlength=S*G).reshape(S, G); e = np.outer(np.bincount(l, minlength=S), np.bincount(g))/n; return ((o-e)**2/e).sum()
def test(name, g): v = chi(lab, g); q = np.array([chi(rng.permutation(lab), g) for _ in range(1000)]); print("%s: %.0f, shuffled %.0f +/- %.0f, p = %.3f" % (name, v, q.mean(), q.std(), (1+(q >= v).sum())/1001))
print(n, "clips with sound, numbers", num.min(), "to", num.max()); T1(lab, "DEPTH")
def tri(l): c = np.unique(l[:-2]*S*S+l[1:-1]*S+l[2:], return_counts=True)[1]; return (c > 1).sum(), c.max()
def quad(l): c = np.unique(l[:-3]*S**3+l[1:-2]*S*S+l[2:-1]*S+l[3:], return_counts=True)[1]; return (c > 1).sum()
q = np.array([tri(rng.permutation(lab)) for _ in range(1000)]); print("T2 threes that occur again:", tri(lab), "shuffled %.0f +/- %.0f, 0.1 %% over %.0f" % (q[:, 0].mean(), q[:, 0].std(), np.percentile(q[:, 0], 99.9)), "| fours:", quad(lab), "shuffled", np.mean([quad(rng.permutation(lab)) for _ in range(300)]).round(2))
runs = [[36, 45, 51, 52, 95, 26, 71, 48, 6, 1], [18, 82, 30, 97, 13, 68], [76, 54, 39, 34], [56, 64, 38, 60, 50], [11, 47]]; J = [(a-1, b-1) for r in runs for a, b in zip(r, r[1:])]; nx = full(lab)
def follow(f, P): a, b = f[:-1], f[1:]; k = np.bincount(a[(a >= 0) & (b >= 0)]*S+b[(a >= 0) & (b >= 0)], minlength=S*S); return sum(k[x*S+y] for x, y in P)
B = [(b, a) for a, b in J]; q = np.array([(follow(f, J), follow(f, B)) for f in (full(rng.permutation(lab)) for _ in range(1000))]); print("T3 known neighbours (%d) following each other: %d forwards, %d backwards; shuffled %.1f +/- %.1f, highest %d" % (len(J), follow(nx, J), follow(nx, B), q[:, 0].mean(), q[:, 0].std(), q.max()))
for k, nm in enumerate(("units", "tens", "hundreds", "thousands")): test("T4 digit, "+nm, num//10**k % 10)
test("T4 digit sum", np.array([sum(map(int, str(v))) for v in num])); test("T4 binary ones", np.array([bin(v).count("1") for v in num])); test("T5 eighth of the run", np.arange(n)*8//n)
M = np.arange(201, 1001, 1); f = lambda l: np.array([(np.bincount((num % m)*S+l, minlength=m*S).astype(float)**2).sum() for m in M]); v = f(lab); q = np.array([f(rng.permutation(lab)) for _ in range(200)]); zz = (v-q.mean(0))/q.std(0); b = ((q-q.mean(0))/q.std(0)).max(1); print("T4 number modulo 201 to 1,000: best %d, z %.1f; shuffles: middle %.1f, highest %.1f" % (M[zz.argmax()], zz.max(), np.median(b), b.max()))
# controls, ours
txt = "".join(re.sub(r"[^a-z ]", "", re.sub(r"\s+", " ", re.sub(r"(?s)^---.*?---", "", open(p).read()).lower())) for p in sorted(glob.glob("wiki/pages/second-channel/*.md"))[:8]); txt = re.sub(" +", " ", txt)
a = txt[3000:3000+n]; ch = sorted(set(a)); c = np.array([a.count(x) for x in ch]); h = np.maximum(1, np.round(c/n*100).astype(int))
while h.sum() > 100: h[np.argmax(h)] -= 1
while h.sum() < 100: h[np.argmax(c/h)] += 1
st = np.r_[0, np.cumsum(h)]; l1 = np.array([st[ch.index(x)]+rng.integers(h[ch.index(x)]) for x in a]); T1(l1, "OURS, English in 100 numbers of even use (chi-square of use %.0f)" % (((np.bincount(l1, minlength=100)-n/100)**2).sum()/(n/100)))
b = txt[3000:3000+2*n]; pr = [b[i:i+2] for i in range(0, 2*n, 2)]; hsh = {p: rng.integers(100) for p in sorted(set(pr))}; T1(np.array([hsh[p] for p in pr]), "OURS, each number a pair of letters"); T1(rng.integers(0, 100, n), "OURS, random")
k = l1.copy(); w = np.arange(n); T1(l1[np.argsort(w % 7, kind="stable")], "OURS, the first, written in 7 columns")
