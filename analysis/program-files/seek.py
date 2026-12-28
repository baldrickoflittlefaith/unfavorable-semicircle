"""seek.py CORPUS PIECES.npz VOX.so OUT.tsv : lays every piece, forwards and backwards, on every place of every file (corpus.py). Correlation after a running mean of 41 values is taken off both.
Prints, for each piece and direction, its best place: likeness, next best place anywhere, 300 values or more away, how many of its 16 parts of 256 values reach 0.4 there."""
import sys, ctypes, numpy as np, torch
from collections import defaultdict
C, PF, VS, OUT = sys.argv[1:5]; n = 4096; N = 1 << 19; dev = "cuda" if torch.cuda.is_available() else "cpu"; W = 41
B = np.memmap(C+".bin", "u1", "r"); I = [l.rstrip("\n").split("\t") for l in open(C+".tsv")]; S0 = np.array([int(r[0]) for r in I]); SZ = np.array([int(r[1]) for r in I])
i = np.arange(256) ^ 0x55; m = (i & 15) << 4; e = (i & 0x70) >> 4; al = np.where(e == 0, m+8, (m+0x108) << np.maximum(e-1, 0)); al = np.where(i & 128, al, -al)/256.
u = ~np.arange(256) & 255; um = (((u & 15) << 3)+0x84 << ((u & 0x70) >> 4))-0x84; ul = np.where(u & 128, -um, um)/256.; b = np.arange(256)
TAB = {"u8": b-128., "s8": (b+128) % 256-128., "alaw": al, "ulaw": ul, "alawtop": al[b ^ 128]}; vx = ctypes.CDLL(VS).vox; vx.argtypes = [ctypes.c_void_p, ctypes.c_long, ctypes.c_void_p]
def hp(x):
    k = torch.ones(1, 1, W, device=x.device)/W; y = torch.nn.functional.pad(x[:, None], (W//2, W//2), mode="replicate"); return x-torch.nn.functional.conv1d(y, k)[:, 0]
def stream(f):
    """blocks (heights, first place in values, values a byte) covering the corpus with overlap n+W"""
    step = N-n-2*W
    if f in TAB:
        for k in range(0, len(B), step): yield TAB[f][B[k:k+step+n+W]].astype("f4"), k
    elif f.startswith("s16"):
        o = "ab".index(f[3]); L = (len(B)-o)//2
        # numbers begin at the even or odd byte OF THE FILE; files begin anywhere, so both forms together cover both cases
        for k in range(0, L, step): q = B[o+2*k:o+2*min(L, k+step+n+W)]; yield np.frombuffer(bytes(q), "<i2").astype("f4")/256, k
    else:
        buf = []; have = 0; k0 = 0
        for s, z in zip(S0, SZ):
            q = np.ascontiguousarray(B[s:s+z]); o = np.empty(2*z, "f4"); vx(q.ctypes.data, int(z), o.ctypes.data); buf.append(o); have += len(o)
            while have >= step+n+W:
                a = np.concatenate(buf); yield a[:step+n+W], k0; a = a[step:]; buf = [a]; have = len(a); k0 += step
        a = np.concatenate(buf); yield a, k0
def run(P, M, out):
    G = defaultdict(list)
    for j, s in enumerate(M): G[s.split("\t")[1]].append(j)
    for f, J in G.items():
        X = hp(torch.tensor(np.stack([P[j] for j in J]), device=dev)); X = torch.cat([X, X.flip(1)]); X = X/X.norm(dim=1, keepdim=True).clamp(min=1e-9); q = len(X); Q = 32
        best = torch.full((q,), -1., device=dev); nxt = best.clone(); parts = torch.zeros(q, device=dev); where = torch.full((q,), -10**6, dtype=torch.int64, device=dev); near = torch.arange(-300, 301, device=dev)
        S = [torch.conj(torch.fft.rfft(X[j:j+Q], N)) for j in range(0, q, Q)]
        for h, k0 in stream(f):
            F = hp(torch.tensor(h, device=dev)[None])[0]; L = len(F)
            if L < n: continue
            F = torch.nn.functional.pad(F, (0, N-L)); c = torch.cumsum(F.double()**2, 0); c = torch.cat([c.new_zeros(1), c]); sd = (c[n:L+1]-c[:L+1-n]).clamp(min=n*1.).sqrt().float() if f in ("u8", "s8", "s16a", "s16b") else (c[n:L+1]-c[:L+1-n]).clamp(min=n*.2).sqrt().float(); R = torch.fft.rfft(F); m = L-n+1
            for b, SQ in enumerate(S):
                j = slice(b*Q, b*Q+len(SQ)); r = torch.fft.irfft(R[None]*SQ, N)[:, :m]/sd; v, i = r.max(1); r.scatter_(1, (i[:, None]+near).clamp(0, m-1), -1.); w = r.max(1)[0]; away = (where[j]-(k0+i)).abs() > 300; up = v > best[j]
                nxt[j] = torch.where(up, torch.maximum(torch.maximum(nxt[j], w), torch.where(away, best[j], nxt[j])), torch.maximum(nxt[j], torch.where(away, v, w)))
                if up.any():
                    y = F[i[up][:, None]+torch.arange(n, device=dev)].view(-1, 16, 256); x = X[j][up].view(-1, 16, 256); y = y-y.mean(2, keepdim=True); x = x-x.mean(2, keepdim=True); l = (x*y).sum(2)/(x.norm(dim=2)*y.norm(dim=2)+1e-6)
                    t = torch.arange(q, device=dev)[j][up]; best[t] = v[up]; where[t] = k0+i[up]; parts[t] = (l >= .4).sum(1).float()
        for t in range(q):
            w = int(where[t]); by = w//2 if f == "vox" else 2*w+"ab".index(f[3]) if f.startswith("s16") else w; g = int(np.searchsorted(S0, by, "right"))-1; j = J[t % len(J)]; r = I[g]
            out.write(f"{M[j]}\t{'back' if t >= len(J) else 'fwd'}\t{best[t]:.3f}\t{nxt[t]:.3f}\t{int(parts[t])}\t{by-S0[g]+(int(r[6]) if len(r) > 6 else 0)}\t{r[4]}\t{r[5]}\n")
        out.flush(); print(f, len(J), "pieces done", flush=True)
if __name__ == "__main__":
    z = np.load(PF); run(z["P"], [str(x) for x in z["M"]], open(OUT, "w"))
