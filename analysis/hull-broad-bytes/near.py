"""near.py DIR FILE [STEP] : every STEP seconds 1,024 values of BROAD against every place of one file; prints runs where place and time move together. Run: PYTHON -B near.py DIR FILE"""
import sys; from solver import *
D = sys.argv[1]; b = np.frombuffer(open(sys.argv[2], "rb").read(), "u1").astype("f4"); n = 1024; R = 4419.19; step = .1; x = np.load(D+"/broad.npy", mmap_mode="r"); N = 1 << int(np.ceil(np.log2(len(b)+n))); B = torch.tensor(b, device=dev); ker = kern(torch.arange(-30, 31, device=dev, dtype=torch.float32), .955, 60); B = torch.nn.functional.conv1d(B[None, None], ker[None, None], padding=30)[0, 0].clamp(0, 255); c = torch.cumsum(torch.nn.functional.pad(B.double(), (1, 0)), 0); c2 = torch.cumsum(torch.nn.functional.pad(B.double()**2, (1, 0)), 0); sd = ((c2[n:]-c2[:-n])-(c[n:]-c[:-n])**2/n).clamp(min=n*25.).sqrt().float(); F = torch.fft.rfft(B, N); T = np.arange(.01, 3198, step); out = []
for j in range(0, len(T), 64):
    z = torch.cat([cuts(x, T[j:j+64]+q/4/R, R, n, 1) for q in range(4)]).clamp(0, 255); z = z-z.mean(1, keepdim=True); g = z.norm(dim=1) > 5*n**.5; z = z/z.norm(dim=1, keepdim=True).clamp(min=1e-3); r = torch.fft.irfft(F[None]*torch.conj(torch.fft.rfft(z, N)), N)[:, :len(sd)]/sd; v, i = r.max(1); v = torch.where(g, v, 0*v); m = len(T[j:j+64])
    v = v.view(4, m); i = i.view(4, m); k = v.argmax(0); out += [(T[j+a], v[k[a], a].item(), i[k[a], a].item()) for a in range(m)]
o = np.array(out); off = o[:, 2]-o[:, 0]*R; run = [0]
print("file of %d bytes; likeness of 1,024 values: median %.2f, 99th hundredth %.2f, highest %.2f" % (len(b), np.median(o[:, 1]), np.percentile(o[:, 1], 99), o[:, 1].max())); s = 0
for k in range(1, len(o)+1):
    if k < len(o) and abs(off[k]-off[k-1]) < 3: continue
    if k-s >= 3: print("   %8.1f to %8.1f s: file place %8d to %8d, likeness %.2f (least %.2f)" % (o[s, 0], o[k-1, 0], o[s, 2], o[k-1, 2]+n, o[s:k, 1].mean(), o[s:k, 1].min()))
    s = k
print("highest single places:", "  ".join("%.1f s: %.2f at %d (content: mean %.0f, spread %.0f)" % (o[k, 0], o[k, 1], o[k, 2], b[int(o[k, 2]):int(o[k, 2])+n].mean(), b[int(o[k, 2]):int(o[k, 2])+n].std()) for k in np.argsort(-o[:, 1])[:25]))
