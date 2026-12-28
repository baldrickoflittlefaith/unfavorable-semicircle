"""seek512.py BROAD.npy OUT.tsv FOLDER... : short pieces of BROAD (512 values) on every byte of every different file of the folders. SEEK_BACK=1: pieces backwards (control). Files are only read."""
import sys, os, hashlib, numpy as np, torch
sys.path.insert(0, __file__.rsplit("/", 2)[0]+"/hull-broad-bytes"); from solver import kern, cuts, dev
x = np.load(sys.argv[1], mmap_mode="r"); R = 4419.19; n = 512; T = []
for a in np.arange(0, 3196, 26.):
    t = a+np.arange(0, 26, .06); y = cuts(x, t, R, n, 1).clamp(0, 255); s = y.std(1); q = y-y.mean(1, keepdim=True); F = torch.fft.rfft(q, 2*n).abs()**2; c = torch.fft.irfft(F, 2*n); c = c[:, 1:200].abs().max(1)[0]/c[:, 0].clamp(min=1); k = int(torch.where(s > 35, c, c+9).argmin())   # the window least like itself at any distance: such a piece fits nowhere by luck
    if s[k] > 35 and c[k] < .5: T.append(t[k])
T = [.0190, 3198.055]+T; P = torch.cat([cuts(x, np.array(T)+q/2/R, R, n, 1).clamp(0, 255) for q in (0, 1)])
if os.environ.get("SEEK_BACK"): P = P.flip(1)
P = P-P.mean(1, keepdim=True); P = P/P.norm(dim=1, keepdim=True); N = 1 << 20; FP = torch.fft.rfft(P, N).conj(); h = kern(torch.arange(-40, 41, device=dev, dtype=torch.float32), .955, 60); FH = torch.fft.rfft(h, N); m = len(T); best = [[] for _ in T]; print(m, "pieces", flush=True)
def flush(buf, idx):
    b = np.frombuffer(bytes(buf), "u1"); st = N-n-100
    for a in range(0, len(b), st):
        c = torch.from_numpy(b[a:a+N-100].astype("f4")).to(dev); L = len(c); w = torch.fft.irfft(torch.fft.rfft(c, N)*FH, N).roll(-40)[:L].clamp(0, 255)
        if L < n+1: continue
        z = w.double(); S = torch.cat([z.new_zeros(1), z.cumsum(0)]); Q = torch.cat([z.new_zeros(1), (z*z).cumsum(0)]); v = (Q[n:]-Q[:-n]-(S[n:]-S[:-n])**2/n).clamp(min=512*9.).sqrt().float(); F = torch.fft.rfft(w-w.mean(), N)
        for i in range(0, 2*m, 16):
            r = torch.fft.irfft(F[None]*FP[i:i+16], N)[:, :L-n+1]/v; q, p = r.max(1)
            for j, (u, g) in enumerate(zip(q.tolist(), p.tolist())):
                if u > .5: best[(i+j) % m].append((round(u, 3), a+g+idx[0]))
rows = []; buf = bytearray(); pos0 = pos = 0; seen = set(); SK = (b"MSCF", b"PK\3\4", b"7z\xbc\xaf", b"\x1f\x8b", b"\xd0\xcf\x11\xe0", b"MSWI")
for t in sys.argv[3:]:
    for d, _, fs in os.walk(t):
        for f in sorted(fs):
            p = os.path.join(d, f)
            if os.path.islink(p) or (z := os.path.getsize(p)) < 2048 or z > 9e8: continue
            b = open(p, "rb").read()
            if b[:4] in SK: continue
            k = hashlib.sha1(b).digest()
            if k in seen: continue
            seen.add(k); rows.append((pos, z, p)); buf += b; pos += z
            if len(buf) > 1.5e8: flush(buf, [pos0]); pos0 = pos; buf = bytearray()
flush(buf, [pos0]); print(len(rows), "different files,", pos, "bytes", flush=True); st = np.array([r[0] for r in rows])
with open(sys.argv[2], "w") as o:
    for t, b in zip(T, best):
        b = sorted(set(b), reverse=True)[:8]; o.write("%.4f\t" % t+"\t".join("%.3f %d %s" % (u, g-rows[i][0], rows[i][2]) for u, g in b for i in [int(np.searchsorted(st, g, "right"))-1])+"\n"); u = b[0] if b else (0, 0)
        i = int(np.searchsorted(st, u[1], "right"))-1
        if u[0] > .7: print("%8.2f s  %.3f byte %d of %s" % (t, u[0], u[1]-rows[i][0], rows[i][2][-100:]))
print("highest of the rest:", sorted((b and max(b)[0] or 0 for b in best), reverse=True)[:30])
