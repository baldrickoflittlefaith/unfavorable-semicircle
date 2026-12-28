"""Which samples of soundtrack A are in B, and at which pitch?   python -B offsets.py A,B,.. B,C,..   -> lines in FOLDER/offsets-A-B.tsv
The first sample of each of A's voices (the 6 with most notes) is laid on B at every speed from -24 to 24 semitones (60 to 1,250 Hz, 3,000 values a second), forwards and backwards."""
from reader import *; import voices, scipy.signal as ss
import reader; S3 = 3000; ST = np.arange(-24, 24, 12 / np.log(2) * .9 / (1250 * .40))
def low(y): return ss.resample_poly(ss.sosfiltfilt(ss.butter(8, 1250, fs=SR, output="sos"), y), 1, 2).astype("f4")
class Low(Sound): pass
for a in sys.argv[1].split(","):
    V, mem = voices.voices(W / ("notes-%s-0.40.tsv" % a)); lead = sorted(V, key=lambda k: -len(V[k]))[:6]; z = np.load(W / ("dict-%s-0.40.npz" % a))
    for b in sys.argv[2].split(","):
        if a == b or (W / ("offsets-%s-%s.tsv" % (a, b))).exists(): continue
        t0 = time.time(); Y = np.stack([low(y) for y in ready(int(b))]); S = Low(Y); S.N = 1 << 20; f = open(W / ("offsets-%s-%s.tsv" % (a, b)), "w"); out = []
        for k in lead:
            r = torch.tensor(low(z["r" + k[1:]]), device=G); top = {}
            for back in (True, False):
                rr = r.flip(0) if back else r; T = [resample(rr, 2 ** (s / 12))[:int(.40 * S3)] for s in (ST[::4] if back else ST)]; T = [t / t.norm() for t in T]; best = []
                for g, C in S.corr(T, 32): v, p = C.abs().max(2); best.append(v.cpu().numpy())
                best = np.concatenate(best, 1).max(0); top[back] = best
            bk = np.array([top[True][max(0, i // 4 - 15):i // 4 + 16].max() for i in range(len(ST))]); q = top[False] / np.maximum(bk, .14); i = np.argsort(-q); keep = []
            for j in i:
                if q[j] < 1.5 or len(keep) >= 8: break
                if all(abs(ST[j] - ST[m]) > .3 for m in keep): keep.append(j)
            for j in keep: print(k, "%.3f" % ST[j], "%.3f" % top[False][j], "%.2f" % q[j], sep="\t", file=f); out.append("%s%+.2f(%.2f)" % (k, ST[j], top[False][j]))
        f.close(); print(a, "in", b, ":", " ".join(out) or "none", "| %.0f s" % (time.time() - t0), flush=True)
