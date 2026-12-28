"""python -B clean.py > clean.txt : mark 3 of CHECKS.txt, pictures that stand still. Writes SCRATCH/clean.npz."""
from lib import *
from scipy.ndimage import uniform_filter
O = "one-offs/second-channel/"; A2 = "packed/Second YouTube/♐%s.mp4"
F = {"LIMIT": (O + "LIMIT-lWOQ1qEzM0c.webm", A2 % "LIMIT"), "RESQEN": (O + "RESQEN-GG5xjCIIaEE.webm", A2 % "RESQEN"), "WINGSET": (O + "WINGSET-AFsdkATR-Jk.webm", A2 % "WINGSET"), "RETIO": (O + "RETIO-80pIrtSdFsU.webm", A2 % "RETIO"), "LONE": (O + "LONE-k_HC_6gdnxk.webm", A2 % "LONE"),
     "UPRIGHT": (O + "♐UPRIGHT-9Uscgl8hMqI.webm", A2 % "UPRIGHT"), "HULL": (O + "♐HULL-td2T8X1V8P4.webm", A2 % "HULL"), "CRIMP": (O + "♐CRIMP-Oh5MZWl2S8o.webm", A2 % "CRIMP"), "REDLOC": (O + "REDLOC-xYmtkMeqjxk.webm", A2 % "REDLOC")}
def like(x, y): x = x - x.mean(); y = y - y.mean(); return float((x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum() + 1e-9))
fine = lambda x: x - uniform_filter(x, (3, 3, 0))
rng = np.random.default_rng(1); keep = {}
def judge(name, a, b, ia, ib):
    A, B = a[ia].mean(0), b[ib].mean(0); k = min(len(ia), len(ib)); j = rng.integers(0, k, 200); one = [like(fine(a[ia[t]].astype(float)), fine(b[ib[t]].astype(float))) for t in j]; al = like(fine(A), fine(B)); d1 = np.mean([np.abs(a[ia[t]].astype(float) - b[ib[t]]).mean() for t in j])
    print(f"{name}: {len(ia)} and {len(ib)} frames; fine detail alike: single frames {np.median(one):.3f}, averages {al:.3f}; difference single {d1:.2f}, averages {np.abs(A - B).mean():.2f} levels -> {'CLEARER' if al >= np.median(one) + .05 else 'not clearer'}"); keep[name] = (A + B) / 2; keep[name + " one"] = a[ia[len(ia) // 2]]
for n, (p, q) in F.items():
    a, b = load(p), load(q); m = min(len(a), len(b)); al = np.arange(m)
    if n == "WINGSET":
        s, t = (x[:, 9:12, 3:6].mean((1, 2, 3)) for x in (a, b))
        for nm, g in (("dim", lambda z: np.flatnonzero(z[:m] < 224)), ("bright", lambda z: np.flatnonzero(z[:m] >= 224))): judge(f"WINGSET, patch {nm}", a, b, g(s), g(t))
        continue
    if n == "RETIO":
        d = np.abs(np.diff(b.astype(np.int16), axis=0)).mean((1, 2, 3)); c = np.r_[0, np.flatnonzero(d >= 25) + 1, m]; j = np.diff(c).argmax(); i = np.arange(c[j], c[j + 1]); judge(f"RETIO, frames {c[j]}-{c[j + 1] - 1}", a, b, i, i); continue
    if n == "HULL":
        d = np.maximum(*(np.abs(np.diff(x[:m].astype(np.int16), axis=0)).mean((1, 2, 3)) for x in (a, b))); lit = np.abs(b[:m].astype(int)).mean((1, 2, 3)) > 8; c = np.r_[0, np.flatnonzero(d > 1) + 1, m]; L = [(y - x, x, y) for x, y in zip(c[:-1], c[1:]) if lit[x:y].all()]; _, x, y = max(L); i = np.arange(x, y); judge(f"HULL, frames {x}-{y - 1}", a, b, i, i); continue
    i = np.arange(166, 236) if n == "UPRIGHT" else al; judge(n, a, b, i, i)
x = load(O + "SQEN.mp4"); keep["SQEN"] = x.mean(0); keep["SQEN one"] = x[600]; print(f"SQEN: one copy only; its frames differ by {np.abs(np.diff(x.astype(int), axis=0)).mean((1, 2, 3)).max():.2f} levels at most from one to the next")
np.savez(S / "clean.npz", **keep)
