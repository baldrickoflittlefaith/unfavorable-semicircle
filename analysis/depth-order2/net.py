"""Learn what follows what from cuts made inside the sounds (the answer is known there): two small networks, one for the end before the gap, one for the start after it.
python -B net.py SIDES.npz OUT.npz : 5 folds of 20 sounds; the net that scores a sound's inner cuts never saw that sound. Known joins are not used at all."""
import sys, numpy as np, torch, torch.nn as nn
torch.manual_seed(0); torch.set_num_threads(1); rng = np.random.default_rng(0)
z = np.load(sys.argv[1]); M = (z["L"].astype(float) + z["R"])/2; R = 44100; n = 99328; LEN = 17640; GAP = 2201; w = np.sin(np.pi/2*(np.arange(1024)+.5)/1024)
W = 2048; H = 882; win = np.hanning(W); f = np.fft.rfftfreq(W, 1/R); mel = np.geomspace(40, 3500, 27); B1 = [max(1, int(round(a*W/R))) for a in mel]
def fadeA(s): s = s.copy(); t = s[..., -1024:].copy(); s[..., -1024:] = w[::-1]*(w[::-1]*t + w*t[..., ::-1]); return s
def fadeB(s): s = s.copy(); t = s[..., :1024].copy(); s[..., :1024] = w*(w*t - w[::-1]*t[..., ::-1]); return s
def desc(s):          # s: (k, LEN), time running away from the cut
    F = np.stack([np.fft.rfft(s[:, 200+i*H:200+i*H+W]*win) for i in range(17)], 1); P = np.abs(F)**2
    lm = np.log10(np.stack([P[..., a:max(a+1, b)].sum(-1) for a, b in zip(B1[:-1], B1[1:])], -1) + 1e4) - 7
    c = F[:, :3, 2:44]; c = c/np.sqrt((np.abs(c)**2).mean((1, 2), keepdims=True)); fine = np.log10(np.abs(F[:, :5, 2:60])**2 + 1e4) - 7
    return np.concatenate([lm.reshape(len(s), -1), fine.reshape(len(s), -1), c.real.reshape(len(s), -1), c.imag.reshape(len(s), -1)], 1).astype(np.float32)
def inner(j, p): x = M[j]; return desc(fadeA(x[p-LEN:p][None])[:, ::-1])[0], desc(fadeB(x[p+GAP:p+GAP+LEN][None]))[0]
P0 = np.arange(LEN+1100, n-LEN-GAP-1100, 441); print("inner places per sound", len(P0)); DA = []; DB = []
for j in range(100): a, b = zip(*[inner(j, p) for p in P0]); DA.append(a); DB.append(b)
DA = np.array(DA); DB = np.array(DB); EA = desc(M[:, -LEN:][:, ::-1]); EB = desc(M[:, :LEN]); print("descriptions", DA.shape, flush=True)
def net(d): return nn.Sequential(nn.Dropout(.2), nn.Linear(d, 128), nn.GELU(), nn.Dropout(.4), nn.Linear(128, 48))
Snew = np.zeros((100, 100)); T = []; perm = rng.permutation(100)
for fold in range(5):
    te = perm[fold::5]; tr = np.setdiff1d(perm, te); m1, s1 = DA[tr].mean((0, 1)), DA[tr].std((0, 1)) + .05; m2, s2 = DB[tr].mean((0, 1)), DB[tr].std((0, 1)) + .05
    nA, nB = net(DA.shape[2]), net(DB.shape[2]); tau = nn.Parameter(torch.tensor(0.)); opt = torch.optim.AdamW([*nA.parameters(), *nB.parameters(), tau], 1e-3, weight_decay=.05); TA = torch.tensor((DA-m1)/s1); TB = torch.tensor((DB-m2)/s2)
    q = lambda a, b: nn.functional.normalize(nA(a), dim=1) @ nn.functional.normalize(nB(b), dim=1).T * torch.exp(tau) * 5
    def ev():
        nA.eval(); nB.eval(); r = []
        with torch.no_grad():
            for _ in range(30):
                k = rng.integers(0, len(P0), 100); S = q(TA[np.arange(100), k], TB[np.arange(100), k]).numpy(); r += [(1 + (S[j] > S[j, j]).sum(), k[j], j) for j in te]
        nA.train(); nB.train(); return np.array(r)
    for step in range(3001):
        js = rng.choice(tr, 80, replace=False); k = rng.integers(0, len(P0), 80); S = q(TA[js, k], TB[js, k]); y = torch.arange(80); loss = (nn.functional.cross_entropy(S, y) + nn.functional.cross_entropy(S.T, y))/2
        opt.zero_grad(); loss.backward(); opt.step()
        if step % 1000 == 0: r = ev(); print("fold", fold, "step", step, "loss %.2f" % loss.item(), "held-out sounds: first %.1f%%, top five %.1f%%, mean log rank %.2f" % (100*(r[:, 0] == 1).mean(), 100*(r[:, 0] <= 5).mean(), np.log(r[:, 0]).mean()), flush=True)
    T.append(r); nA.eval(); nB.eval()
    with torch.no_grad(): Snew += torch.log_softmax(q(torch.tensor((EA-m1)/s1), torch.tensor((EB-m2)/s2)), 1).numpy()/5
T = np.concatenate(T); lev = 10*np.log10((M[:, :n//441*441].reshape(100, -1, 441)**2).mean(2)); np.savez(sys.argv[2], S=Snew, T=T, P0=P0)
v = lambda j, a: 10*np.log10((M[j, a:a+4410]**2).mean()); st = np.array([(v(j, P0[k]-4410-600) > 72, v(j, P0[k]+GAP+600) > 72) for _, k, j in T])
for nm, k in (("all", np.ones(len(T), bool)), ("loud on both sides", st[:, 0] & st[:, 1]), ("loud before only", st[:, 0] & ~st[:, 1]), ("loud after only", ~st[:, 0] & st[:, 1]), ("quiet on both sides", ~st[:, 0] & ~st[:, 1])): r = T[k, 0]; print(f"inner cuts, {nm} ({100*k.mean():.0f}% of them): first {100*(r == 1).mean():.1f}%, top five {100*(r <= 5).mean():.1f}%, mean log rank {np.log(r).mean():.2f}   (luck: 1%, 5%, 3.64)")
