"""Loaders shared by the checks. Run from the project folder; set CM_WORK to an empty temporary folder."""
import os, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TMP = os.environ["CM_WORK"]; os.environ["RAMPS_WORK"] = TMP; os.environ.setdefault("OMP_NUM_THREADS", "2")
sys.path.insert(0, ROOT + "/analysis/ramps")
from common import *; from model import place, start, PERIOD
def unrepeat(P):
    """Take out one frame in six, at the place where the steps are smallest (as analysis/true-sizes-page/lead_check.py)."""
    d = np.abs(np.diff(P, axis=0)).max(1); n = len(d) // 6 * 6; k = int((d[:n] > 3).reshape(-1, 6).mean(0).argmin()); return P[np.r_[True, np.arange(len(d)) % 6 != k]]
def target(n):
    if n == "CULLET": return unrepeat(load([ONE + "/cullet.rgb"]))
    if n == "STEM": return unrepeat(load([ONE + "/stem.rgb"]))
    if n == "DUAL": return load([f"{SERIES}/dual-{k}.rgb" for k in range(10)])
    if n == "LOCUS": return load([f"{DATA}/locus-{k}.s2.rgb" for k in range(16)])
    if n == "HARVEST": return load([ONE + "/harvest.rgb"])
    if n == "BERING": return load([ONE + "/bering.rgb"])
    if n == "MOTH20": return moth(20)
def moth_uv(): p, _ = place(np.arange(PERIOD)); return np.stack([p // 99, p % 99], 1).astype(np.float32) / 49 - 1
def pca2(X): X = X - X.mean(0); w, V = np.linalg.eigh(X.T @ X / len(X)); Y = X @ V[:, 1:]; return (Y / Y.std(0)).astype(np.float32)
