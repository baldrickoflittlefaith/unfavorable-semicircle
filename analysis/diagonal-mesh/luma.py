"""How exactly the video keeps brightness (Y) and colour (U, V), on our own lists. WORK=... PYTHON -B analysis/diagonal-mesh/luma.py"""
import os, sys, numpy as np; W = os.environ["WORK"]; sys.path.insert(0, "analysis/diagonal-shape"); from common import video, yuv
for n in ("QA", "QB", "QC", "T", "I"):
    s = np.rint(yuv(np.clip(np.load(f"{W}/made-{n}.npy")[:14700].reshape(-1, 3), 0, 255))); r = video("v-" + n); np.save(f"{W}/yuv-v-{n}.npy", r); d = np.abs(r - s); print(n, "share within 0.5, 1, 2 of what was sent: Y", [(d[:, 0] <= t).mean().round(3) for t in (.5, 1, 2)], "U", [(d[:, 1] <= t).mean().round(3) for t in (.5, 1, 2)], "V", [(d[:, 2] <= t).mean().round(3) for t in (.5, 1, 2)], "90th in 100:", np.percentile(d, 90, 0).round(1))
np.save(f"{W}/yuv-diagonal.npy", video("v"))
