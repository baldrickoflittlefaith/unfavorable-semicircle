"""The two lists as points: DUAL two frames a point, FEND one. Three points a group."""
import numpy as np
from decode import rgb
def dual(W, e="webm", vs=range(10)): return np.concatenate([rgb(np.load(f"{W}/dual-{v}-{e}.npy")) for v in vs]).reshape(-1,2,3).mean(1)
def fend(W): return np.concatenate([rgb(np.load(f"{W}/fend-{v}-webm.npy"))[:50000] for v in range(20)])
