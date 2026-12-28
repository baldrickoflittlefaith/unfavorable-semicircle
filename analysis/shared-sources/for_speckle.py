"""Search C: the set in the form that analysis/speckle/pairs.py reads, whole pictures complete, with DUAL as the control.
nice PY -B analysis/shared-sources/for_speckle.py WORK/c.npz ; gcc -O3 -shared -fPIC -o WORK/hits.so analysis/speckle/hits.c ; nice PY -B analysis/speckle/pairs.py WORK/c.npz WORK/hits.so analysis/shared-sources/scattered.tsv > analysis/shared-sources/scattered.txt"""
import numpy as np, sys
Z = dict(np.load("analysis/shared-sources/set.npz")); O = "viewer/composites/one-offs/"; r = lambda n: np.fromfile(n, np.uint8).reshape(-1, 3)
Z["BRILL-49999"] = Z.pop("BRILL 49999"); Z["GOLDEN"] = r(O + "golden.rgb")[:769 ** 2].reshape(769, 769, 3); Z["HARVEST"] = r(O + "harvest.rgb").reshape(700, 750, 3)[:, np.arange(750) % 15 != 8]; Z["JALVINSACH"] = r(O + "jalvinsach.rgb").reshape(500, 500, 3)
d = np.concatenate([r(f"viewer/composites/series/dual-{i}.rgb") for i in range(10)]); N = 769 ** 2; Z["~DUAL"] = d[np.minimum(np.arange(N) * 2 + 1, len(d) - 1)].reshape(769, 769, 3)   # "~": only laid under, as in the older test
for k in ("SECOND", "Season 4", "Season 5", "Season 7b", "Season 9", "Season 15", "Season 16", "Season 17"): del Z[k]     # places of single pixels not known
np.savez(sys.argv[1], **{k.replace(" ", "_"): np.asarray(v).astype(np.int16) for k, v in Z.items()}); print(len(Z), "pictures")
