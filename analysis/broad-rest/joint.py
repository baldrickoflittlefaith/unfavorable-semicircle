"""joint.py BROAD.npy FOLDER HP.tsv OUT.npz [step=2] : wave = clip(g A + B), A the known file, B any wave under 480 Hz. Windows of 0.5 s inside the lines of hp.py."""
import sys; from common import *
kw = dict(a.split("=") for a in sys.argv if "=" in a); x = np.load(sys.argv[1], mmap_mode="r"); F = load(sys.argv[2]); n = FS//2; d = 4; RR = 4419.1909; W = []; f = torch.fft.rfftfreq(n, 1/FS, device=dev); band = ((f > int(kw.get("cut", 480))+40) & (f < 2100)).float()
hp = lambda v: torch.fft.irfft(torch.fft.rfft(v-v.mean(-1, keepdim=True))*band, n)
for l in open(sys.argv[3]):
    t, name, o, v, on, snd = l.rstrip("\n").split("\t"); t = float(t)
    if on == "1" and snd == "1": W.append((t+.6, name, float(o)+.6*RR))
W = W[::int(kw.get("step", 1))]; T = torch.arange(0, n, d, device=dev, dtype=torch.float64)/FS; cut = int(kw.get("cut", 480)); k = torch.arange(1, cut, device=dev, dtype=torch.float64); C = torch.cat([torch.ones(len(T), 1, device=dev, dtype=torch.float64), torch.cos(np.pi*2*k[None]*T[:, None]), torch.sin(np.pi*2*k[None]*T[:, None])], 1); U, s, _ = torch.linalg.svd(C, full_matrices=False); s = s[s > s[0]*1e-3]; U = U[:, :len(s)].float(); print("free numbers of B in half a second:", len(s), "of", len(T), "samples")
H = lambda v: (v@U)@U.T
def solve2(y, A, it=2000):
    """level and B by accelerated descent: no error where the model is beyond a limit and the wave within 15 of it (first 500 rounds: cut-off samples chosen by the wave). -> level, B, model"""
    lo, hi = y < 1.5, y > 253.5; Ap = A-H(A); nA = Ap.norm(dim=1, keepdim=True).clamp(min=1.); e = Ap/nA; P = lambda r: (r*e).sum(1, keepdim=True)*e+H(r); m = P(y); u = m.clone(); T = torch.ones(len(y), 1, device=dev); keep = None
    for i in range(it):
        r = u-y; r = torch.where((u < 0) & (y < 15), 0*r, torch.where((u > 255) & (y > 240), 0*r, r)) if i > 500 else torch.where(lo, u.clamp(min=0.), torch.where(hi, (u-255).clamp(max=0.), r)); new = P(u-r); T2 = (1+(1+4*T*T).sqrt())/2; bad = ((u-new)*(new-m)).sum(1, keepdim=True) > 0; T2 = torch.where(bad, torch.ones_like(T2), T2); u = new+torch.where(bad, 0*T, (T-1)/T2)*(new-m); m, T = new, T2
        if i == it-201: keep = (m*e).sum(1, keepdim=True)/nA
    g = (m*e).sum(1, keepdim=True)/nA; REST.append((g-keep).abs()[:, 0]); return g[:, 0], m-g*A, m
REST = []
def score(y, A):
    g, B, m = solve2(y, A); c = m.clamp(0, 255); fd = torch.fft.rfftfreq(y.shape[1], d/FS, device=dev); b = ((fd > 520) & (fd < 2100)).float(); h = lambda v: torch.fft.irfft(torch.fft.rfft(v-v.mean(1, keepdim=True))*b, y.shape[1]); return g, B, like(c, y), 1-h(y-c).var(1)/h(y).var(1).clamp(min=.01), 1-(y-c).var(1)/y.var(1), like(h(c), h(y))
if "made" in sys.argv:      # sums made here: file, noise under 480 Hz, cut off
    gen = torch.Generator(device=dev).manual_seed(3)
    for c, sd in ((0, 40), (-40, 40), (-80, 40), (-110, 40), (30, 70), (-60, 70)):
        A = torch.stack([lay(F["coreDLL"], 1e5+i*2e5, n, RR)[0][::d]-128 for i in range(32)]); B = torch.randn(32, U.shape[1], device=dev, generator=gen)@U.T; B = B/B.std(1, keepdim=True)*sd+128+c; Y = (.75*A+B).clamp(0, 255)+torch.randn(A.shape, device=dev, generator=gen)*5; r = score(Y, A); print("made: B mean %4d spread %d, inside %.2f | g %.3f (quarter %.3f, three quarters %.3f) | B found, likeness %.3f, mean %.1f | wave %.3f, over 520 Hz %.3f | still moving %.4f" % (128+c, sd, ((Y > 1.5) & (Y < 253.5)).float().mean(), *np.quantile(r[0].cpu(), [.5, .25, .75]), like(r[1], B).median(), r[1].mean(), r[2].median(), r[3].median(), REST[-1].median()), flush=True)
    sys.exit()
R0 = []; BB = []; g0 = torch.arange(-1, 1.01, .1, dtype=torch.float64)
for i in range(0, len(W), 32):
    Y = []; A = []; A2 = []; q = []
    for t, name, o in W[i:i+32]:
        y, t1 = wave(x, t, n); o += (t1-t)*RR; v = like(hp(lay(F[name], o+g0, n, RR)), hp(y)); p = o+float(g0[int(v.argmax())]); q.append(p); y = y.clone(); a = lay(F[name], p, n, RR)[0]-128; a2 = lay(F[name], p+200, n, RR)[0]-128; Y.append(y[::d]); A.append(a[::d]); A2.append(a2[::d])
    Y, A, A2 = map(torch.stack, (Y, A, A2)); r = score(Y, A); r2 = score(Y, A2); R0.append(torch.stack([r[0], r[2], r[3], r[4], r2[0], r2[2], r2[3], r[5], r2[5], A.std(1), ((Y > 1.5) & (Y < 253.5)).float().mean(1), r[1].mean(1), r[1].std(1)], 1).cpu().numpy())
    BB.append(np.array(q))
M = np.concatenate(R0); np.savez(sys.argv[4], M=M, t=[w[0] for w in W], f=[w[1] for w in W], q=np.concatenate(BB)); ok = M[:, 9] > 20
def show(name, u): Q = np.quantile(u, [.1, .25, .5, .75, .9]); print("%-34s %6d windows | " % (name, len(u))+" ".join("%6.3f" % a for a in Q))
print("tenth, quarter, middle, three quarters, nine tenths; windows where the file varies (spread over 20): %d of %d" % (ok.sum(), len(ok)))
for j, s1 in ((1, "likeness of model and wave"), (2, "energy over 520 Hz explained"), (7, "likeness over 520 Hz"), (0, "level g"), (5, "CONTROL +200 bytes: likeness"), (6, "CONTROL: over 520 Hz explained"), (8, "CONTROL: likeness over 520 Hz"), (4, "CONTROL: level g"), (10, "part of the wave inside"), (11, "mean of B"), (12, "spread of B")): show(s1, M[ok, j])
f0 = np.array([w[1] for w in W])
for a in sorted(set(f0)): show("level g, "+a, M[ok & (f0 == a), 0])
print("g still moving over the last 200 rounds: median %.5f, 90%% %.4f" % tuple(np.quantile(torch.cat(REST[::2]).cpu().numpy(), [.5, .9])))
t0 = np.array([w[0] for w in W])
for a in range(0, 3200, 400): 
    s1 = ok & (t0 >= a) & (t0 < a+400)
    if s1.sum() > 3: show("level g, from %d s" % a, M[s1, 0]); show("  spread of B", M[s1, 12])
