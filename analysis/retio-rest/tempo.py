"""tempo.py STRAIGHT.npz RECORD [window s] [n windows] [r0 r1] [1 or -1: one direction] : the straightened layer against a record at every tempo (r = how many times as long, steps of 1%), pitch (20 semitones up to 35 down) and place, forwards and backwards. TAPE=1: the tempo falls together with the pitch."""
import os, sys, numpy as np; from snd import *; import search; from straight import move; from scipy.fft import rfft, irfft, next_fast_len
def load(f, W=25, nw=7, clean=True):
    z = np.load(f); R = move(z["o"], z["p"]*8)[::2]; t = z["t"]
    if os.environ.get("TAPE"):                # the tempo falls with the pitch: columns laid out anew by the time of the source
        u = np.cumsum(2**(-z["p"]/12)); u = (u-u[0])/(u[-1]-u[0])*(len(u)-1); j = np.interp(np.arange(len(u)), u, np.arange(len(u))); R = R[:, np.round(j).astype(int)]; t = np.interp(j, np.arange(len(t)), t)
    m = int(W*20); st = np.linspace(0, R.shape[1]-m-1, nw).astype(int); return R, t, m, st, 100*2**(min(z["p"].min(), 0)/12)      # Hz of row 0 at p = 0
if __name__ == "__main__":
    W = float(sys.argv[3]) if len(sys.argv) > 3 else 25; nw = int(sys.argv[4]) if len(sys.argv) > 4 else 7; r0, r1 = [float(v) for v in sys.argv[5:7]] if len(sys.argv) > 6 else (.1, 10); R, t, m, st, f0 = load(sys.argv[1], W, nw); search.HOP = 20; n = R.shape[0]
    b = read(sys.argv[2]); B0 = search.cq(b, 40, 48*8, 8192); from scipy.ndimage import uniform_filter1d as uf; B0 = B0-uf(B0, 33, axis=0); B0 = np.clip(B0, 0, None); B0 -= B0.mean(1, keepdims=True); base = int(round(48*np.log2(f0/40))); Zs = []
    for s in st: Z = R[:, s:s+m]; M = np.isfinite(Z); Z = np.where(M, Z, 0); Z = Z-Z.sum(1, keepdims=True)/np.maximum(M.sum(1, keepdims=True), 1)*M; Zs.append(Z)
    Z = np.stack(Zs); e = (Z**2).sum((1, 2)); T = []
    for sg in ((1, -1) if len(sys.argv) < 8 else (int(sys.argv[7]),)):
        for r in np.exp(np.arange(np.log(r0), np.log(r1)+1e-9, .01)):
            L = int(B0.shape[1]*r); q = np.arange(L)/r; j = np.minimum(q.astype(int), B0.shape[1]-2); g = np.clip(q-j, 0, 1); B = B0[:, j]*(1-g)+B0[:, j+1]*g
            if r < .7: k = max(2, int(round(1/r))); B = uf(B0, k, axis=1)[:, np.minimum(q.astype(int), B0.shape[1]-1)]
            B = B[:, ::sg]; N = next_fast_len(L+m); FB = rfft(B, N, axis=1, workers=2).astype("c8"); FZ = np.conj(rfft(Z, N, axis=2, workers=2)).astype("c8")
            for sh in range(-80, 141, 1):
                a0 = base+sh; u0 = max(0, -a0); u1 = min(n, 384-a0)
                if u1-u0 < 60: continue
                x = irfft(np.einsum("srf,rf->sf", FZ[:, u0:u1], FB[a0+u0:a0+u1]), N, axis=1, workers=2)[:, :max(20, L-m//2)]; i = x.argmax(1); sd = x.std(1)
                for s in range(len(st)): T.append((sg, r, sh/4, s, x[s, i[s]]/np.sqrt(e[s]*(B0[a0+u0:a0+u1]**2).sum()/B0.shape[1]*m), x[s, i[s]]/sd[s], i[s]/20/r))
    T = np.array(T, "f4"); print(sys.argv[2].split("/")[-1], "| row 0 = %.1f Hz at the middle" % f0)
    for s in range(len(st)):
        q = T[T[:, 3] == s]; o = np.argsort(-q[:, 4])[:600]; u = []
        for i in o:
            if all(abs(q[i, 2]-q[j, 2]) > .6 or abs(np.log(q[i, 1]/q[j, 1])) > .05 or q[i, 0] != q[j, 0] for j in u): u.append(i)
        print("  from %5.1f s: " % t[st[s]]+"; ".join("%s x%.3f long %+.2f down like %.3f (%.1f) record at %.1f s" % ("fwd" if q[i, 0] > 0 else "BACK", *q[i, [1, 2, 4, 5, 6]]) for i in u[:4]), flush=True)
