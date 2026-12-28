"""lines.py : change 1 of CHECKS.txt. Is the sound on the right a loop of three pulses, or one pulse repeated, whose tone runs on by itself? Tones at (n+a)*b, a and b free, fitted to three pauses and laid on the fourth."""
from common import *
X = dec(LOCK, 2, 0, 62); D = 48; r = SR//D; y = bp(X[:, 1], 15, 330)[::D]; Q = [(p//D+5, q//D-5) for p, q in PAUSES]; print("samples a second", r)
def basis(t, f): w = 2*np.pi*f[None]*t[:, None]/r; return np.hstack([np.cos(w), np.sin(w)])
def solve(R, f, ridge=1e-2):
    t = np.concatenate([np.arange(p, q) for p, q in R]); A = basis(t, f); v = np.concatenate([y[p:q] for p, q in R]); G = A.T@A; return np.linalg.solve(G+ridge*len(t)*np.eye(len(G)), A.T@v), A, v
def expl(R, f): c, A, v = solve(R, f); return 1-((v-A@c)**2).sum()/(v@v)
def lines(b, a): n = np.arange(0, 90); f = (n+a)*b; return f[(f > 18) & (f < 325)]
def scan(R, B, A): return np.array([[expl(R, lines(b, a)) for a in A] for b in B])
def best(R):
    B = np.linspace(3.98, 4.14, 41); A = np.linspace(0, .98, 50); s = scan(R, B, A); i, j = np.unravel_index(s.argmax(), s.shape); B2 = np.linspace(B[i]-.004, B[i]+.004, 17); A2 = A[j]+np.linspace(-.04, .04, 33); s2 = scan(R, B2, A2); k, l = np.unravel_index(s2.argmax(), s2.shape); return B2[k], A2[l], s2.max(), s
b, a, e, s = best(Q); print(f"all pauses: b {b:.4f} Hz = {SR/b:.1f} samples, a {a:.4f}, explained {e:.4f}; loop of three (a = 1/3, b = 3/35,514): {expl(Q, lines(3*SR/35514, 1/3)):.4f}; a = 0: {s[:, 0].max():.3f}; a = 2/3 near: {s[:, 33].max():.3f}; middle of all a, b: {np.median(s):.3f}")
np.save(W+"lines.npy", [b, a])
full = np.arange(1, 260)*SR/35514; full = full[(full > 18) & (full < 325)]
for k in range(4):
    R = Q[:k]+Q[k+1:]; bb, aa, ee, _ = best(R); t = np.arange(*Q[k]); v = y[t]; c1 = solve(R, lines(bb, aa))[0]; c3 = solve(R, full)[0]; print(f"without pause {k+1}: b {bb:.4f}, a {aa:.4f}; laid on it: one family of lines {cor(v, basis(t, lines(bb, aa))@c1):.3f}, all lines of the loop {cor(v, basis(t, full)@c3):.3f}")
    print("      each pause alone:", *[round(float(z), 4) for z in best([Q[k]])[:3]])
# LOCK's own side as the known case: same lengths, 14 s earlier and 10 s later
for sh in (-14, 10):
    R = [(p+sh*r, q+sh*r) for p, q in Q]; bb, aa, ee, _ = best(R); print(f"LOCK's own right side, {sh:+} s: b {bb:.4f} = {SR/bb:.1f} samples, a {aa:.4f}, explained {ee:.3f}")
