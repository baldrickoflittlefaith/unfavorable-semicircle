"""held.py DIR LIST : pieces of BROAD and HULL against every place of the files in LIST. Prints file names only for likeness over 0.35. Run: PYTHON -B held.py DIR LIST"""
import sys, os; from solver import *
D = sys.argv[1]; n = 4096; N = 1 << 24; S = []; nm = []
for name, R, T in (("broad", 4419.19, np.arange(5, 3195, 30.)), ("hull", 1829.725, np.arange(.8, 9.8, .45))):
    x = np.load("%s/%s.npy" % (D, name), mmap_mode="r")
    for t in T:
        z = torch.stack([cuts(x, [t+q/4/R], R, n, 1)[0].clamp(0, 255) for q in range(4)])
        if z.std() > 8: z = z-z.mean(1, keepdim=True); S.append(z/z.norm(dim=1, keepdim=True)); nm += [(name, t, q) for q in range(4)]
S = torch.cat(S); print("pieces of sound:", len(S)//4); FS_ = torch.conj(torch.fft.rfft(S, N)) if False else None
top = {}; seen = set(); buf = []; size = 0; total = 0
def run(buf):
    global top
    b = torch.tensor(np.concatenate([np.frombuffer(q, "u1") for _, q in buf]), device=dev).float(); L = len(b); own = np.cumsum([0]+[len(q) for _, q in buf]); b = torch.nn.functional.pad(b, (0, N-L)); c = torch.cumsum(b.double(), 0); c2 = torch.cumsum(b.double()**2, 0); w = lambda c: torch.cat([c[n-1:n], c[n:]-c[:-n]]); sd = (w(c2)-w(c)**2/n).clamp(min=n*4.).sqrt().float(); F = torch.fft.rfft(b)
    for j in range(0, len(S), 8):
        r = torch.fft.irfft(F[None]*torch.conj(torch.fft.rfft(S[j:j+8], N)), N)[:, :N-n+1]/sd[None]; v, i = r.max(1)
        for k in range(len(v)):
            t = (v[k].item(), buf[max(0, np.searchsorted(own, i[k].item(), "right")-1) if i[k] < L else -1][0], i[k].item())
            if t[0] > top.get(j+k, (0,))[0]: top[j+k] = t
for f in open(sys.argv[2]).read().split("\n"):
    try: q = open(f, "rb").read()
    except OSError: continue
    h = hash(q)
    if h in seen or len(q) < n: continue
    seen.add(h); total += len(q)
    for i in range(0, len(q), N-n-1):
        p = q[i:i+N]
        if size+len(p) > N: run(buf); buf = []; size = 0
        buf.append((os.path.basename(f), p[:N])); size += len(p)
if buf: run(buf)
print("different files %d, %.0f million bytes" % (len(seen), total/1e6))
for name in ("broad", "hull"): r = sorted(((v[0], nm[k][1], v[1]) for k, v in top.items() if nm[k][0] == name), reverse=True); print(name, "highest likeness:", ["%.3f at %.1f s%s" % (a, t, " "+f if a > .35 else "") for a, t, f in r[:10]], "median %.3f" % np.median([a for a, *_ in r]))
