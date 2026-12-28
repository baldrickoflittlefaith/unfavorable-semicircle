"""match.py DIR PROGRAM ...: step 4 of CHECKS.txt. The function table heard (table.npy; low and middle bytes of begin and end, low byte of unwind) against the table of each program, at every shift of rows. Whole table, and 26 pieces of 2,000 rows (so that a near version shows). The table itself is found by its shape (rows of 12, begin rising), so its place in the file does not matter."""
import sys, pathlib, struct, numpy as np, scipy.fft as sf
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import pe
D = sys.argv[1]; T = np.load(D+"/table.npy").astype(float); T = np.r_[T[325:43995], T[43995:43995+8817]]; C = (0, 1, 4, 5, 8); rng = np.random.default_rng(0)
def norm(x): c = np.cumsum(np.r_[0, np.pad(x, 15, mode='reflect')]); x = x-(c[31:]-c[:-31])/31; return (x-x.mean())/x.std()        # less its running mean: the middle byte climbs slowly in every program
def pdata(f):
    b = open(f, "rb").read(); m, t, s = pe.secs(b); p = struct.unpack_from("<I", b, 60)[0]
    if m != 0x8664: return None
    a, n = struct.unpack_from("<II", b, p+24+112+24)
    if not n: return None
    x = next((x for x in s if x[2] <= a < x[2]+max(x[1], x[3])), None); return np.frombuffer(b, "<u4", n//12*3, a-x[2]+x[4]).reshape(-1, 3), np.frombuffer(b, "u1", n//12*12, a-x[2]+x[4]).reshape(-1, 12).astype(float), len(b)
def scan(t, P):
    n = len(t); N = sf.next_fast_len(len(P)+n, real=True); c = np.zeros(N)
    for k in C:
        q = norm(P[:, k]); c += sf.irfft(sf.rfft(q, N)*np.conj(sf.rfft(norm(t[:, k]), N)), N)
    sh = np.arange(N); sh = np.where(sh > len(P), sh-N, sh); ov = np.minimum(len(P), sh+n)-np.maximum(sh, 0); c = np.where(ov >= min(1000, n//2), c/np.maximum(ov, 1)/len(C), 0); return sh, c
def top(t, P): sh, c = scan(t, P); k = int(np.argmax(c)); v = c[k]; c[max(0, k-3):k+4] = 0; return v, int(sh[k]), float(c.max())
for f in sys.argv[2:]:
    try: r = pdata(f)
    except Exception as e: print(pathlib.Path(f).name, "unreadable", e); continue
    if r is None: print(pathlib.Path(f).name, "no table"); continue
    q, P, size = r; v, sh, o = top(T, P); w = [top(T[a:a+2000], P) for a in range(0, len(T)-1999, 2000)]; good = [(x[1]-2000*i) for i, x in enumerate(w) if x[0] >= .3 and x[0] > 2*x[2]]; s = top(T, P[rng.permutation(len(P))])[0]
    print(f"{pathlib.Path(f).name:28s} size {size:9d} rows {len(q):6d} code to {q[:, 1].max():9d} | whole: {v:.3f} at row {sh}, second {o:.3f}, rows shuffled {s:.3f} | pieces found {len(good)} of {len(w)}, best {max(x[0] for x in w):.3f}", "shifts "+str(good[:26]) if good else "", "MATCH" if v >= .5 and v > 5*o else "", flush=True)
