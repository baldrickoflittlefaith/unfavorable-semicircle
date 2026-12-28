"""F and Q of CHECKS.txt: the recording in order, gaps filled from 574016 and BRINE where they play across, elsewhere by calculation.  PYTHON -B o_best.py > o_best.txt
Writes DEPTH-recording-continuous.mp3, the same with the calculated fillings silent (-original-only.mp3), o_sources.tsv; WORK/best.npy, best_mark.npy (0 silence, 1 DEPTH, 2 574016, 3 BRINE, 4 calculated), one channel."""
from o_lib import *
C = pieces(); N0 = 560; X = 140; n = 101*STEP; Y = np.zeros(n); K = np.zeros(n, np.int8)
def lay(x, at, mark, only=None):
    """x joins Y at sample `at`; where Y is already filled it stays; 140 samples of soft passage"""
    a, b = max(at, 0), min(at+len(x), n); z = x[a-at:b-at]; free = K[a:b] == 0; d = np.diff(np.r_[0, free.astype(int), 0]); out = []
    for u, v in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)):
        u0, v0 = max(0, u-X), min(b-a, v+X); w = np.ones(v0-u0); 
        if u > u0: w[:X] = np.sin(np.pi/2*(np.arange(X)+.5)/X)**2
        if v0 > v: w[-X:] = np.cos(np.pi/2*(np.arange(X)+.5)/X)**2
        Y[a+u0:a+v0] = Y[a+u0:a+v0]*(1-w)+z[u0:v0]*w; K[a+u:a+v] = mark; out.append((a+u, a+v))
    return out
TRUE = {}
for i in range(101):
    if SEQ[i] < 0: continue
    s, e = (0 if i in (0, 12) else N0), (LEN if i in (10, 100) else LEN-N0); Y[i*STEP+s:i*STEP+e] = C[SEQ[i]][s:e]; K[i*STEP+s:i*STEP+e] = 1
def slide(y, s):
    a, b = bp(y, 40, 1700), bp(s, 40, 1700); m = sf.next_fast_len(len(a)+len(b)); c = sf.irfft(sf.rfft(a, m)*np.conj(sf.rfft(b, m)), m)[:max(1, len(a)-len(b)+1)]; e = np.r_[0, np.cumsum(a**2)]; c = c/np.sqrt((e[len(b):]-e[:-len(b)])*(b@b)+1e-20); i = int(np.argmax(c)); return i, float(c[i])
t5 = load(P/"archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4").mean(0)
on = {}
print("574016 on the time line of the files"); S0 = []
for i in range(9): a, l = slide(t5, C[SEQ[i]][1500:-1500]); S0.append(a-1500-i*STEP); print(f"   file {i}, piece {SEQ[i]+1}: likeness {l:.4f}, begins at sample {a-1500} of 574016, less {i} steps: {S0[-1]}")
o5 = int(np.median(S0)); y5 = t5[o5:]; quiet = np.flatnonzero(np.abs(t5) > .003); print("   sound in 574016 from", quiet[0]-o5, "to", quiet[-1]-o5, "samples of the time line =", round((quiet[0]-o5)/R, 4), "to", round((quiet[-1]-o5)/R, 3), "s"); end5 = quiet[-1]-o5-1200
def gain(y, at): k = np.flatnonzero(K[at:at+len(y)] == 1); a, b = bp(y, 40, 1700)[k], bp(Y[at:at+len(y)], 40, 1700)[k]; return (a@b)/(a@a), like(a, b)
g, l = gain(y5[:end5], 0); print(f"   loudness factor {g:.3f}, likeness over all shared samples {l:.4f}")
def fill(at, u, v):
    """the best samples between u and v if both sides follow one linear prediction (order 400 at 8,820 a second), learnt on 0.6 s each side"""
    q = 5; m = (int(.7*R)//q)*q; a = u-m; seg = Y[a:v+m].copy(); seg[m:m+v-u] = 0; edge = np.zeros(len(seg), bool); edge[m:m+v-u] = True
    # each side alone is reduced, so the hole does not leak
    z = resample_poly(np.where(edge, 0, seg), 1, q); h0, h1 = (m-60)//q, (m+v-u+60)//q+1; p = 400; L_, Rr = z[:h0], z[h1:]; ac = sum(np.correlate(s*np.hanning(len(s)), s*np.hanning(len(s)), "full")[len(s)-1:len(s)+p] for s in (L_, Rr)); ac[0] *= 1.0005
    from scipy.linalg import solve_toeplitz, toeplitz
    c = np.r_[1, -solve_toeplitz(ac[:p], ac[1:p+1])]; b = np.array([c[:p+1-k]@c[k:] for k in range(p+1)])
    h = h1-h0; col = np.r_[b, np.zeros(max(0, h-p-1))][:h]; rhs = np.array([-sum(b[abs(t-s)]*z[s] for s in range(max(0, t-p), min(len(z), t+p+1)) if s < h0 or s >= h1) for t in range(h0, h1)])
    z2 = z.copy(); z2[h0:h1] = np.linalg.solve(toeplitz(col), rhs); return resample_poly(z2, q, 1)[m-X:m+v-u+X] if len(z2)*q >= m+v-u else None
# the filling on trial, where 574016 tells the truth
print("filling on trial: gap after file | likeness 40-3,000 Hz, error in dB (0 = as bad as silence) | the filling of another gap"); res = []; fl = {}
for i in range(8): u, v = i*STEP+LEN-N0, (i+1)*STEP+N0; fl[i] = fill(0, u, v)[X:-X]
for i in range(8):
    u, v = i*STEP+LEN-N0, (i+1)*STEP+N0; tr = g*y5[u:v]; f2 = lambda x: bp(np.pad(x, 4000), 40, 3000)[4000:-4000]; e = lambda a: (like(f2(a), f2(tr)), db(((a-tr)**2).sum()/(tr**2).sum())); r1, r2 = e(fl[i]), e(fl[(i+3)%8]); r3 = like(bp(fl[i], 250, 3000), bp(tr, 250, 3000)); res.append((*r1, *r2, r3)); print(f"   {i}: {r1[0]:.3f} {r1[1]:+.1f} | {r2[0]:.3f} {r2[1]:+.1f} | above 250 Hz {r3:.3f}")
print("   middle:", np.round(np.median(res, 0), 2).tolist())
src = [(a, b, 2, "574016") for a, b in lay(g*y5[max(0, 0):end5], 0, 2)]
clips = sorted((P/"analysis/mnat-repo/files/clips").glob("BRINE-*.mp3")); SL = {"BRINE-3-": (89, 90, 91), "BRINE-0-at-0m33": (91,), "BRINE-0-at-1m45": (91, 92), "BRINE-0-at-2m14": (92, 93), "BRINE-2-": (51, 52, 53, 54), "BRINE-7-": (54, 55, 56), "BRINE-8-": (30, 31, 32, 33), "BRINE-9-": (75, 76)}
print("BRINE on the time line of the files: from, to in s; files; likeness with DEPTH; loudness factor; part outside every file and its gaps")
for f in clips:
    b = load(f, ch=1)[0]; b = b[int(.255*R):-int(.255*R)]; fs = next(v for k, v in SL.items() if f.name.startswith(k)); u = fs[0]*STEP-len(b); v = (fs[-1]+1)*STEP+len(b); at, l = slide(Y[u:v]*(K[u:v] == 1), b); at += u; g2, l2 = gain(b, at); ends = [at, at+len(b)]; out = sum(max(0, min(ends[1], q)-max(ends[0], p)) for p, q in ((-10**9, 0), (10*STEP+LEN, 12*STEP), (100*STEP+LEN, 10**9)))/R
    print(f"   {f.stem}: {at/R:.3f} to {(at+len(b))/R:.3f}; files {at/STEP:.2f} to {(at+len(b))/STEP:.2f}; {l2:.3f}; {g2:.3f}; {out:.3f}"); src += [(a, c, 3, "-".join(f.stem.split("-")[:2])) for a, c in lay(g2*b, at, 3) if c-a > 20]
have = [i for i in JOINS if (K[i*STEP+LEN-N0:(i+1)*STEP+N0] >= 2).all()]; print("gaps filled wholly from 574016 or BRINE:", len(have), have)
keep = Y.copy(); done = 0
for i in JOINS:
    u, v = i*STEP+LEN-N0, (i+1)*STEP+N0; k = np.flatnonzero(K[u:v] == 0)
    if len(k): a, b = u+k[0], u+k[-1]+1; K[a:b] = 0; src += [(p, q, 4, "calculated") for p, q in lay(fill(0, a, b), a-X, 4)]; done += 1
print("gaps with a calculated part:", done, "| samples by source, s:", {n_: round(float((K == j).sum()/R), 2) for j, n_ in enumerate(("silence", "DEPTH", "574016", "BRINE", "calculated"))})
np.save(W/"best.npy", Y.astype("f4")); np.save(W/"best_mark.npy", K); save(H/"DEPTH-recording-continuous.mp3", Y); save(H/"DEPTH-recording-original-only.mp3", np.where(K == 4, 0, Y))
nm = ("silence", "DEPTH", "574016", "BRINE", "calculated")
with open(H/"o_sources.tsv", "w") as o:
    o.write("from_s\tto_s\tsource\tfile\tpiece\n"); d = np.flatnonzero(np.diff(K))+1; E = np.r_[0, d, n]
    for a, b in zip(E, E[1:]):
        i = min(100, (a+b)//2//STEP); s = nm[K[a]]; w = next((x for u, v, m_, x in src if u <= (a+b)//2 < v), s) if K[a] in (2, 3) else s; o.write(f"{a/R:.4f}\t{b/R:.4f}\t{w}\t{i if K[a] == 1 else '-'}\t{SEQ[i]+1 if K[a] == 1 else '-'}\n")
