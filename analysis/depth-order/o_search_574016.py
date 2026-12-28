"""C, the known case: 574016 stops inside file 9, so a run of files 0 to 9 cannot fit it; files 0 to 8 are used here.  PYTHON -B o_search_574016.py > o_search_574016.txt"""
import os; os.environ["DEV"] = "cpu"
import o_search as s; s.RUN[0] = (0, 8); s.base[0] = s.clip(0, 8); s.TB[0] = s.tmpl(s.base[0]); s.BANK.clear()
import numpy as np, torch
for v in s.SP:
    g = [s.make(k, v, bk) for k in (0,)*5 for bk in (0, 1)]; a, b = g[0][1:]; L = min(len(z) for z, _, _ in g)
    if L >= 25 and b-a >= 8: g = [(s.sm(z), a, b) for z, a, b in g]; t = np.stack([z[:L]-z[:L].mean(0) for z, _, _ in g]).transpose(0, 2, 1); s.BANK.append((float(v), torch.tensor(t.copy(), dtype=torch.float32), a, b))
r = s.search(np.load(s.W/"feat/eef381a0.npy"))
for (k, bk), v in sorted(r.items()): print("574016 with files 0 to 8:", k, "backwards" if bk else "forwards", f"score {v[0]:.3f} at {v[2]:.1f} s, speed {v[4]:.3f}")
