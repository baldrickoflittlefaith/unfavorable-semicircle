"""rate.py DIR RATE [RATE ...] : rate of the source by the drift of the best start (drift.py of resting-low), on the undone runs."""
import sys, os, glob; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../resting-low"); sys.dont_write_bytecode = True
import floor, numpy as np; floor.FS = 4410; import drift as dr; dr.FS = 4410
if __name__ == "__main__":
    f = sorted(glob.glob(sys.argv[1]+"/run_*.npy"), key=lambda q: -os.path.getsize(q))[:8]
    for R in map(float, sys.argv[2:]):
        for g in f:
            x = np.load(g).astype("f8"); a, z, o, m, q = dr.drift(x, R, t0=2., J=60); print("run %s assumed %7.2f: rate %9.4f strength %.2f (next %.2f) misfit %.2f, worst/best %.2f" % (g[-9:-4], R, a, z, o, m, q), flush=True)
