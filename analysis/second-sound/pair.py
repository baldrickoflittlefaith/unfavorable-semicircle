"""pair.py > pair.txt : the seven soundtracks laid on each other at 47 tempos and every pitch shift, forwards and backwards (step 1 of CHECKS.txt)."""
import sys, numpy as np, torch; from feat import *
torch.cuda.set_per_process_memory_fraction(.15); dev = "cuda"; L = 60; Q = np.exp(np.linspace(-np.log(4), np.log(4), 47)); SH = 36
X = {k: seven(k)[:, 0] for k in SEV}; T = {k: even(picture(x)) for k, x in X.items()}
def lay(A, B):
    """A: pieces x L x NB, B: rows x NB (or batch). Likeness at every place and pitch shift -SH..SH, over the pitches both have. Local mean of each pitch removed in A and in the same stretch of B."""
    A = torch.tensor(A, device=dev); B = torch.tensor(B, device=dev); A = A-A.mean(1, keepdim=True); m = len(B)-A.shape[1]+1; best = []
    W = B.unfold(0, A.shape[1], 1).permute(0, 2, 1); W = W-W.mean(1, keepdim=True)     # places x L x NB
    r = torch.zeros(len(A), m, 2*SH+1, device=dev)
    for s in range(-SH, SH+1):
        a = A[:, :, max(0, -s):NB-max(0, s)]; b = W[:, :, max(0, s):NB-max(0, -s)]; r[:, :, s+SH] = torch.einsum("ilk,plk->ip", a, b)/(a.square().sum((1, 2))[:, None]*b.square().sum((1, 2))[None]+1e-6).sqrt()
    return r.cpu().numpy()
if __name__ == "__main__":
    ks = list(X); print("pieces of 12 s; for each pair: best forwards, best backwards, and the leads of single pieces")
    for a in ks:
        for b in ks:
            res = []
            for q in Q:
                E = even(picture(X[a], q)); n = len(E)
                if n < L or len(T[b]) < L: continue
                st = np.arange(0, n-L+1, max(1, int(round(6*RS/q)))); A = np.stack([E[s:s+L] for s in st])
                for d, G in ((1, A), (-1, A[:, ::-1].copy())):
                    r = lay(G, T[b])
                    if a == b:      # not on itself
                        for i, s in enumerate(st): c = np.arange(r.shape[1]); r[i][np.abs(c/RS-s/RS*q) < 3] = -1
                    for i, s in enumerate(st): j = int(r[i].argmax()); p, h = divmod(j, 2*SH+1); res.append((float(r[i].max()), d, float(q), h-SH, s/RS*q, p/RS))
            f = sorted([x for x in res if x[1] > 0], reverse=True); w = max(x[0] for x in res if x[1] < 0)
            print(f"{a} on {b}: forwards {f[0][0]:.2f}, backwards {w:.2f}"+(" <<" if f[0][0] > w+.1 else "")+" | "+"; ".join("%.2f tempo %.3f shift %+d from %.1f to %.1f" % (x[0], *x[2:]) for x in f[:5]), flush=True)
