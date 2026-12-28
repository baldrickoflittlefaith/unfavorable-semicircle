"""Shared by the scripts of analysis/brother-notes. torch with a graphics card, scipy, ffmpeg. The functions for reading, evening and resampling are those of analysis/rate-parts/lib.py."""
import os, sys, csv, time, collections, importlib.util, numpy as np, torch
from pathlib import Path
D = Path(__file__).resolve().parent; P = D.parents[1]; W = Path(os.environ.get("WORK", "work"))
s_ = importlib.util.spec_from_file_location("ratelib", P / "analysis/rate-parts/lib.py"); RL = importlib.util.module_from_spec(s_); s_.loader.exec_module(RL); SR = 6000; RL.SR = SR; RL.LO, RL.HI = 60., 2300.; G = "cuda"
from_ = RL.dec; dec = lambda f: from_(f, SR); even, level, resample = RL.even, RL.level, RL.resample
VID = [0, 1, 2, 4, 5, 13, 15, 16, 32, 45, 48]
def path(v): return next((P / "stabilitory-newing-BROTHER").glob("⊕ BROTHER %d-*.webm" % v)) if v != "RATE" else RL.RATEF
def ready(v, cut=None):
    f = W / ("ready-%s.npy" % v)
    if f.exists(): return np.load(f)
    A = dec(path(v))[:, :int((cut or 1e9) * SR)]; Y = np.stack([RL.ready(A[c]) for c in (0, 1)]); np.save(f, Y); return Y
