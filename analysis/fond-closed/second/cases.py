"""Second check, questions 2 to 4: lists with a planted fault or with colors taken out, for the programs start.py and closed.py of the folder above. Writes WORK/NAME/list.npz.
Run: python3 cases.py WORK NAME ...      WORK holds fond-place.npz and fond-fill.npz"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from lists import *
W = pathlib.Path(sys.argv[1])
def case(name):
    rng = np.random.default_rng(20261226)
    if name in ("mix", "mixrun"):
        a, x = planted("planted1"); b, y = planted("planted4"); f = np.sort(rng.permutation(7600)[:1520]) if name == "mix" else np.arange(3000, 4520)
        c = a.reshape(-1, 6, 3).copy(); c[f] = b.reshape(-1, 6, 3)[f]; return c.reshape(-1, 3), dict(foreign=f, true1=x["truth"], in1=x["inside"], true4=y["truth"])
    c = colours(); g = c.reshape(-1, 6, 3)
    if name == "video": f = np.arange(2850, 3800); g[f] = g[rng.permutation(f)]; return c, dict(foreign=f)
    if name == "gaps": h = np.concatenate([np.arange(a, a + (10 if j % 2 else 30)) for j, a in enumerate(range(200, 7600, 370))][:20]); g[h] = 0; return c, dict(blank=h)
    h = dict(scattered=np.sort(rng.permutation(7600)[:760]), runa=np.arange(1000, 1300), runb=np.arange(3500, 3800), runc=np.arange(6300, 6600), first=np.arange(3800, 7600), last=np.arange(3800))[name]      # first: FOND 0 to 3 keep their colors
    g[h] = 0; return c, dict(blank=h)
for name in sys.argv[2:]: c, x = case(name); (W / name).mkdir(exist_ok=True); np.savez(W / name / "list.npz", c=c, **x); print(name, "usable colors", int((c >= 12).all(1).sum()), flush=True)
