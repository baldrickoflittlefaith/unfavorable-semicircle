"Every picture of test 3 as the old script sees it (brightness, NaN = missing).   PY -B analysis/rerun-pictures/t3_views.py GALLERY.npz EL.npz RIA.npz LEE.npz OUT.npz"
import sys, numpy as np
ARG = sys.argv[1:]; sys.argv = ["x", *ARG[:4], "analysis/cab-mul/data/cab_bw.npy", "analysis/cab-mul/data/meta.npz", "none"]; exec(open("analysis/blends/12_similarity.py").read().split("B={k:pads")[0]); np.savez(ARG[4], **{k: v.astype(np.float32) for k, v in P.items()}); print(len(P))
