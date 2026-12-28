"""C18: numbers of the chain fitted on the first half of the clean list, tested on the second.   nice PYTHON -B analysis/breadth-steps/fine.py BP BS > analysis/breadth-steps/fine.txt   Leaves BS/fine.npz"""
import sys; sys.path[:0] = ["analysis/breadth-steps"]; from chain import *
HALF = 7782; nF = len(F); ends = 0
def cut(C, w):                                  # calculated edges of the first and second half: split where stretch 8 begins, by the number in the full list
    return np.searchsorted(w, SPLIT)
C, cp, w = chain(.17); m = common(F, C, len(C) - nF, 400); SPLIT = w[m[np.searchsorted(m[:, 0], HALF), 1]]; START = w[m[0, 1]]
def score(x, half, band=250):
    C, cp, w = chain(x[0], shr=x[1], box=np.array(x[2:]).reshape(-1, 4)); a, b = (np.searchsorted(w, START), np.searchsorted(w, SPLIT)) if half == 0 else (np.searchsorted(w, SPLIT), len(C)); O = F[:HALF] if half == 0 else F[HALF:]; D = C[a:b]; m = common(O, D, (len(D) - len(O)) // 2, band); return len(m) - .5 * (len(D) - len(m)), len(m), len(O), len(D), len(C)
x = np.r_[.17, .57, BOX.ravel()]; x[2 + 9] = 48.1; best = score(x, 0); print("start", best, flush=True); free = [0, 1, 2, 3, 4, 8, 9, 10, 11, 14, 15, 16, 17]
free = [0, 1] + [2 + i for i in (0, 1, 2, 6, 7, 8, 9, 14, 15)]
for scale in (4, 2, 1, .5):
    for i in free:
        d = {0: .001, 1: .001}.get(i, .03 if i < 14 else .2) * scale
        for s in (1, -1):
            while True:
                y = x.copy(); y[i] += s * d; c = score(y, 0)
                if c[0] > best[0]: x, best = y, c
                else: break
    print("steps", scale, "first half", best, flush=True)
print("clamp %.4f, shrinking factor %.4f, boxes" % (x[0], x[1]), np.round(x[2:].reshape(-1, 4), 2).tolist()); np.savez(BS + "/fine.npz", x=x)
t = score(x, 1); print(f"TEST second half: {t[1]} of {t[2]} sent edges in order = {t[1] / t[2]:.4f}; calculated there {t[3]}, surplus {(t[3] - t[1]) / t[3]:.4f}; EDGES OF THE WHOLE LIST {t[4]}")
for nm, k in (("seed 3 for 2", dict(s2=3)), ("seed 5 for 4", dict(s4=5)), ("no boxes", dict(box=[]))):
    a = dict(shr=x[1], box=x[2:].reshape(-1, 4)); a.update(k); C, cp, w = chain(x[0], **a); D = C[np.searchsorted(w, SPLIT):]; m = common(F[HALF:], D, (len(D) - (nF - HALF)) // 2, 400); print(f"CONTROL {nm}: {len(m) / (nF - HALF):.3f} of the second half; whole list {len(C)}", flush=True)
