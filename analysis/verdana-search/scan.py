"""Every picture searched, against its own copies.   PY -B analysis/verdana-search/scan.py > analysis/verdana-search/scan.txt     (writes scan.tsv; WORK/limits.json keeps the limits, WORK/scan.pkl the places)"""
import sys, time, json, glob, pickle; sys.path.insert(0, "analysis/verdana-search")
from lib import *
def ncopies(a): n = a.shape[0] * a.shape[1]; return 12 if n < 1.5e5 else 8 if n < 9e5 else 5 if n < 5e6 else 4
def copy(a, k, g): t = torch.as_tensor(a, device=dev).float(); return (tiles(t, g) if k % 2 == 0 else scramble(t, g)).cpu().numpy()
def gumbel(v, times, p=.95):
    v = np.array(v); b = max(1.5, v.std(ddof=1) * 6 ** .5 / np.pi); m = v.mean() - .5772 * b; return m + b * (np.log(times) - np.log(-np.log(p)))
GROUPS = [(s, st) for s in SIZES for st in STYLES if not (st == "filled" and s < 5)]
def limit_of(a, n):
    "limit of each size and style: {(size, style): limit}"
    J = WORK + "/limits.json"; D = json.load(open(J)) if os.path.exists(J) else {}
    if n not in D:
        g = torch.Generator(dev); g.manual_seed(11); r = np.random.default_rng(12); v = {f"{s} {st}": [] for s, st in GROUPS}
        for k in range(ncopies(a)):
            t = [int(x) for x in r.choice(8, 2, replace=False)]; m = {}
            for q in search(copy(a, k, g), turns=t): i = f"{q['size']} {q['style']}", q["turn"]; m[i] = max(m.get(i, 0), q["S"])
            for i in v: v[i] += [m.get((i, x), 0) for x in t]
        D[n] = v; json.dump(D, open(J, "w"))
    return {k: max(max(D[n][f"{k[0]} {k[1]}"]), gumbel(D[n][f"{k[0]} {k[1]}"], 8 * len(GROUPS))) for k in GROUPS}
def judge(R, L):
    "places by their score as a share of the limit of their size and style"
    for q in R: q["share"] = q["S"] / L[q["size"], q["style"]]
    return sorted(R, key=lambda q: -q["share"])
def phrases(g, n):
    t = clean(corpus()["136"]); t = t[3000:-20000]; out = []
    while len(out) < n:
        i = int(g.integers(len(t) - 60)); s = t[i:i + 60].split(" ")[1:-1]; k = int(g.integers(12, 41)); q = " ".join(s)[:k].rsplit(" ", 1)[0].strip()
        if len(q) >= 12: out.append(q.upper() if g.random() < .3 else q)
    return out
def plant(a, p, s, style, strength, g, avoid=None):
    "OUR OWN TEXT, a control: the marks go the share `strength` of the way to white, or to black where the picture is light"
    m = drawing(p, s, style, 2); h, w = m.shape; H, W = a.shape[:2]; m = m[:, :min(w, W)]; w = m.shape[1]; b = a.copy()
    for _ in range(200):
        y, x = int(g.integers(0, H - h + 1)), int(g.integers(0, W - w + 1))
        if avoid is None or not any(y < v and y + h > u for u, v in avoid): break
    else: return a, None
    q = b[y:y + h, x:x + w]; to = 255. if np.nan_to_num(np.nanmean(q)) < 128 else 0.; q += (to - q) * (m * strength)[..., None]; return b, (y, x, y + h, x + w)
if __name__ == "__main__":
    L = [l.split("\t") for l in open(HERE + "pictures.tsv").read().split("\n")[1:] if l]; f = WORK + "/scan.pkl"; done = pickle.load(open(f, "rb")) if os.path.exists(f) else {}
    for n, grp, w, h, _ in sorted(L, key=lambda l: int(l[2]) * int(l[3])):
        n = n.replace("/", "-")
        if n in done: continue
        t = time.time(); a = np.load(f"{WORK}/pics/{n}.npy"); lim = limit_of(a, n); R = judge(search(a), lim); done[n] = R[:400]; pickle.dump(done, open(f, "wb")); by = [max([q["share"] for q in R if q["turn"] == r] or [0]) for r in range(8)]
        if not R: print(f"{n}\t{grp}\t{w}x{h}\ttoo small for 24 columns", flush=True); continue
        q = R[0]; l = lim[q["size"], q["style"]]; print(f"{n}\t{grp}\t{w}x{h}\t{q['S']:.1f}\t{l:.1f}\t{q['share']:.2f}\t{'CANDIDATE' if q['share'] > 1 else '-'}\tposition {q['turn']}, {q['size']} {q['style']}, {'dark' if q['dark'] else 'light'}, {q['view']}, rows {q['box'][0]}-{q['box'][2]}, columns {q['box'][1]}-{q['box'][3]}\tshares by position {' '.join('%.2f' % x for x in by)}\tlimits outline {' '.join('%.0f' % lim[g] for g in GROUPS if g[1] == 'outline')}, filled {' '.join('%.0f' % lim[g] for g in GROUPS if g[1] == 'filled')}\t{time.time() - t:.0f} s", flush=True)
