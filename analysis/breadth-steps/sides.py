"""C20: sides of the boxes, one at a time, from the first half.   nice PYTHON -B analysis/breadth-steps/sides.py BP BS > analysis/breadth-steps/sides.txt   Leaves BS/sides.npz"""
import sys; sys.path[:0] = ["analysis/breadth-steps"]; from chain import *
HALF = 7782; x = np.load(BS + "/fine.npz")["x"]; nF = len(F); C, cp, w = chain(x[0], shr=x[1], box=x[2:].reshape(-1, 4)); m = common(F, C, len(C) - nF, 300); SPLIT = w[m[np.searchsorted(m[:, 0], HALF), 1]]; START = w[m[0, 1]]
def score(c, f, box, half): C, cp, w = chain(c, shr=f, box=box); a, b = (np.searchsorted(w, START), np.searchsorted(w, SPLIT)) if half == 0 else (np.searchsorted(w, SPLIT), len(C)); O = F[:HALF] if half == 0 else F[HALF:]; D = C[a:b]; m = common(O, D, (len(D) - len(O)) // 2, 200); return len(m) - .5 * (len(D) - len(m)), len(m), len(D), len(C)
box = x[2:].reshape(-1, 4); c, f = x[0], x[1]; best = score(c, f, box, 0); print("before", best)
for rnd in range(2):
    for i in range(len(box)):
        for s in range(4):
            if abs(box[i, s]) > 70: continue
            v = []
            for d in np.linspace(-1, 1, 31) * (2 if i == 3 else .6): b2 = box.copy(); b2[i, s] += d; v.append(score(c, f, b2, 0)); v[-1] += (b2[i, s],)
            top = max(z[0] for z in v)
            if top > best[0]: k = [z for z in v if z[0] == top]; box[i, s] = k[len(k) // 2][4]; best = k[len(k) // 2][:4]
    for i, d in ((0, .0005), (1, .0005), (0, -.0005), (1, -.0005)):
        while True:
            y = [c, f]; y[i] += d; s = score(*y, box, 0)
            if s[0] > best[0]: best = s; c, f = y
            else: break
    print("round", rnd + 1, "first half", best, "clamp %.4f factor %.4f" % (c, f), "boxes", np.round(box, 2).tolist(), flush=True)
np.savez(BS + "/sides.npz", c=c, f=f, box=box); t = score(c, f, box, 1); print(f"TEST second half: {t[1]} of {nF - HALF} sent edges in order = {t[1] / (nF - HALF):.4f}; surplus {t[2] - t[1]} of {t[2]}; EDGES OF THE WHOLE LIST {t[3]}")
C, cp, w = chain(c, shr=f, box=box); m = common(F, C, len(C) - nF, 300); print("clean part, both halves:", len(m), "of", nF, "; calculated edges before it", np.searchsorted(w, START), "sent 3053"); print("without box 4: whole list", len(chain(c, shr=f, box=box[:3])[0]), score(c, f, box[:3], 1)[1:3])
