"""place.py OUT : at which distance after a head do public names and the 16-byte number of a source stand? Prints distances, scores, counts."""
import sys, os, glob, uuid; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np; from head import *; from collections import Counter
u = lambda s: np.array([b for c in s for b in (ord(c), 0)], "f8"); M = "Microsoft-Windows-"
T = {"name AppReadiness": u(M+"AppReadiness"), "name SettingSync": u(M+"SettingSync"), "name ParentalControls": u(M+"ParentalControls"), "number AppReadiness": np.frombuffer(uuid.UUID("f0be35f8-237b-4814-86b5-ade51192e503").bytes_le, "u1").astype("f8"),
     "channel AppReadiness/Operational": u(M+"AppReadiness/Operational"), "channel AppReadiness/Admin": u(M+"AppReadiness/Admin"), "channel AppReadiness/Debug": u(M+"AppReadiness/Debug"), "channel SettingSync/Debug": u(M+"SettingSync/Debug"), "channel SettingSync/Operational": u(M+"SettingSync/Operational"), "channel ParentalControls/Operational": u(M+"ParentalControls/Operational"), "channel Application": u("Application"), "channel System": u("System")}
C = {k: [] for k in T}; n = 0
for f in sorted(glob.glob(sys.argv[1]+"/fit_*.npz")):
    v = np.nan_to_num(np.load(f)["v"], nan=300.)
    for k, _ in find(v):
        if k+430 > len(v): continue
        n += 1; w = v[k+114:k+430]
        for a, t in T.items(): e = np.sqrt(((np.lib.stride_tricks.sliding_window_view(w, len(t))-t)**2).mean(1)); i = int(e.argmin()); C[a].append((i+114, e[i]))
print("heads with 430 values after them:", n)
for a in T: q = [i for i, e in C[a] if e < (9 if "number" in a else 4)]; print("%-36s under %d at %3d heads; distances %s; best %.2f" % (a, 9 if "number" in a else 4, len(q), Counter(q).most_common(8), min(e for _, e in C[a])))
