"""chunk.py FOLDER : two more tests of the event log, on the values of analysis/golden-source/final.py. Prints counts only, no text of the log.
An event log is built of blocks. Each begins with the letters ElfChnk, and its first record stands exactly 512 bytes on. Written down before the run:
(a) ElfChnk against its own letters in all other orders, one byte a letter and a zero at the end: how low does each come;
(b) at every place where ElfChnk fits (error under 6), is there a head of a record exactly 512 values on; control: the same question for every other distance from 40 to 3,000.
The first run used only the rule of (c) for the heads; the rule of heads.py was added afterwards.
Also: (c) the record numbers and distances of heads.py, counted here with another rule (mark 42 42 0 0 and zeros only, without the bytes of the time)."""
import glob, itertools, sys, numpy as np
V = [np.nan_to_num(np.load(f)["v"].astype("f8"), nan=300.) for f in sorted(glob.glob(sys.argv[1]+"/f_*.npz"))]; print(len(V), "runs,", sum(map(len, V)), "values")
def low(p):
    b = 1e9; at = []
    for i, v in enumerate(V):
        if len(v) < len(p)+1: continue
        W = np.lib.stride_tricks.sliding_window_view(v, len(p)); e = np.sqrt(((W-p)**2).mean(1)); b = min(b, e.min()); k = np.flatnonzero(e < 6); at += [(i, int(q)) for q in k]
    return b, at
code = lambda w: np.array([ord(c) for c in w]+[0], "f8"); own, at = low(code("ElfChnk")); g = np.random.default_rng(1); o = []
for _ in range(300): q = list("ElfChnk"); g.shuffle(q); w = "".join(q); o += [low(code(w))[0]] if w != "ElfChnk" else []
o = np.array(o); print("(a) ElfChnk: error %.2f, %d places under 6 | 300 other orders of its letters: lowest %.2f, middle %.2f, share as low as the right one %.3f" % (own, len(at), o.min(), np.median(o), (o <= own).mean()))
def heads(v):   # another rule than heads.py: no time bytes
    n = len(v)-24; i = np.arange(n); c = [(0, 42), (1, 42), (2, 0), (3, 0), (6, 0), (7, 0), (10, 0), (11, 0), (12, 0), (13, 0), (14, 0), (15, 0)]; e = np.sqrt(np.mean([(v[i+a]-b)**2 for a, b in c], 0)); k = []
    for q in np.argsort(e):
        if e[q] > 3.5: break
        if all(abs(q-z) > 20 for z in k): k.append(int(q))
    return np.array(sorted(k), int)
H = [heads(v) for v in V]; D = np.arange(40, 3001); n = np.zeros(len(D), int); full = np.zeros(len(D), int)
for i, k in at:
    s = set((H[i]-k).tolist()); n += [d in s for d in D]; full += D+24+k < len(V[i])
for name, HH in (("the rule of heads.py", None), ("the other rule", H)):
    if HH is None:
        sys.path.insert(0, __file__.rsplit("/", 1)[0]+"/../golden-source" if "/" in __file__ else "../golden-source"); from records import heads as strict; HH = [np.array([q for q, _ in strict(v, 4.5)], int) for v in V]
    n[:] = 0
    for i, k in at: s = set((HH[i]-k).tolist()); n += [d in s for d in D]
    j = int(np.flatnonzero(D == 512)[0]); b = np.delete(np.arange(len(D)), j); t = b[n[b].argmax()]; print("(b) heads by %s: exactly 512 on at %d of %d places | best other distance %d: %d; any one distance, on average %.3f" % (name, n[j], full[j], D[t], n[t], n[b].mean()))
d = np.concatenate([np.diff(h) for h in H]); s = np.concatenate([V[i][h[1:]+8]-V[i][h[:-1]+8] for i, h in enumerate(H) if len(h) > 1]); c = d <= 1400
print("(c) heads by the other rule %d; distances %d, multiples of 8: %d; next number larger by 1, within 2.5: %d of %d, middle step %.2f" % (sum(map(len, H)), len(d), (d % 8 == 0).sum(), (abs(s[c]-1) < 2.5).sum(), c.sum(), np.median(s[c])))
