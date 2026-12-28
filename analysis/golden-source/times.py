"""times.py DIR : the time of each record, solved again with the known bytes of a record's head held fixed (42 42 0 0, zeros, 210 1). Prints days only."""
import sys, glob, datetime, numpy as np; from solve import kernel; from final import at, fit, _K, LO, HI, bounded; from records import heads
D = sys.argv[1]; KN = {0: 42, 1: 42, 2: 0, 3: 0, 6: 0, 7: 0, 10: 0, 11: 0, 12: 0, 13: 0, 14: 0, 15: 0, 22: 210, 23: 1, -1: 0, -2: 0}
def again(y, p, k, n=160, pad=40, V=1., shift=0.):
    z = at(y, k-60+p, n)*V+shift; w = np.full(n+2*pad, .03); q, _ = fit(z, n, pad, w)
    aim = np.zeros(n+2*pad); hard = np.zeros(n+2*pad, bool)
    for a, b in KN.items(): aim[pad+60+a] = b; hard[pad+60+a] = True
    A = _K[n, pad]; Z = z-A[:, :-2]@aim
    for i in range(8):
        w = np.where(hard, 30., np.clip(2/(q+30*(1.5/30)**(i/7)), .01, 1.5)); W = np.r_[w, 1, 1]; lo = z < LO; hi = z > HI; use = ~(lo | hi)
        for _ in range(4):
            B = A[use]; H = B.T@B; H[np.diag_indices(len(H))] += W**2; v = bounded(H, B.T@Z[use]); m = A@v+A[:, :-2]@aim; new = ~(lo | hi) | (lo & (m > LO+.3)) | (hi & (m < HI-1))
            if (new == use).all(): break
            use = new
        q = v[:-2]
    e = np.where(use, m-z, 0)[60:-60]; f = q+aim; return f[pad+60:pad+84], np.sqrt((e**2).mean())
if __name__ == "__main__":
    O = []
    for f in sorted(glob.glob(D+"/f_*.npz")):
        q = np.load(f); y = np.load(f.replace("/f_", "/src_"))["y"].astype("f8")
        for k, e in heads(q["v"], 4.):
            if k < 70 or k+110 > len(q["v"]): continue
            b, r = again(y, float(q["p"]), k); O.append((int(f[-9:-4]), k, r, b[8]+256*np.round(b[9]), *b[18:22]))
    O = np.array(O); np.save(D+"/times.npy", O); ok = O[O[:, 2] < 1.2]; ft = (0x01D2 << 48)+(ok[:, 7]*2**40)+(ok[:, 6]*2**32); d = [datetime.datetime(1601, 1, 1)+datetime.timedelta(microseconds=float(q)/10) for q in ft]; print("heads %d, solved well %d" % (len(O), len(ok))); print("byte 21 of the time, percentiles 1 10 50 90 99:", np.percentile(ok[:, 7], [1, 10, 50, 90, 99]).round(1)); c = {}
    for q in d: c[q.date()] = c.get(q.date(), 0)+1
    for q in sorted(c): print(q, c[q])
