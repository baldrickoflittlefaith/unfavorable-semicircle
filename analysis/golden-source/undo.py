"""undo.py DIR : GOLDEN with the repeats taken out, run by run, by the reader's own way. -> DIR/run_AAAAA.npy (bytes, 4,410 a second). Prints what is left over."""
import sys; from track import *
FF = 27.292180; PP = fs/FF; ADV = PP*PP/516
def undo(a, b, W=34.5):
    c = cuts(a, b, FF); E, sd = table(c, PP); o = path(E, sd, ADV, W); s = np.arange(len(o))*ADV+o; N = int(s[-1]+PP)+2; sm = np.zeros(N); ct = np.zeros(N); q2 = np.zeros(N)
    for k in range(len(o)):
        j = np.arange(int(np.ceil(s[k]+.09*PP)), int(s[k]+.95*PP)); v = c[k]*fs+j-s[k]; h = v.astype(int); g = v-h; y = (X[h]*(1-g)+X[h+1]*g)/100; w = np.minimum(1, np.minimum(j-j[0]+1, j[-1]-j+1)/8.); sm[j] += w*y; q2[j] += w*y*y; ct[j] += w
    ok = ct > 0; i0 = np.flatnonzero(ok)[0]; i1 = np.flatnonzero(ok)[-1]+1; m = sm/np.maximum(ct, 1e-9); var = np.maximum(q2/np.maximum(ct, 1e-9)-m*m, 0); return np.interp(np.arange(i0, i1), np.flatnonzero(ok), m[ok]), np.sqrt(var[i0:i1]), o, c, E, sd
if __name__ == "__main__":
    print("run (s)          pieces  source s | left over in the overlaps, bytes: 50%, 90%, 99% | offsets at 0, 160-185, over 335 of 345")
    for a, b in zip(np.r_[0, br], np.r_[br, len(t)]):
        if b-a < 8: continue
        y, e, o, c, E, sd = undo(a, b); np.save(D+"/run_%05d.npy" % t[a], y.astype("f4")); u = o*10
        print("%5d to %5d  %6d  %7.2f | %.2f %.2f %.2f | %.2f %.2f %.2f" % (t[a], t[b-1]+12, len(o), len(y)/fs, *np.percentile(e, [50, 90, 99]), (u <= 5).mean(), ((u >= 160) & (u <= 185)).mean(), (u >= 335).mean()), flush=True)
