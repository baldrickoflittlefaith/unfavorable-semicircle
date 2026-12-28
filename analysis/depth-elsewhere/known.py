"""Known cases (2) and (3).  python -B known.py"""
from lib import *; import csv
pad = R//2; w4 = lambda x: band4k(torch.nn.functional.pad(x, (pad, pad)))[..., pad//2:-pad//2]
# (2) nine cuts of 574016 in the first 60 minutes of joined DEPTH
nine = [36, 45, 51, 52, 95, 26, 71, 48, 6]; t = dec(TW, 0, 25, 1)[0]; at = [.093 + 2.30225*i + .07 for i in range(9)]; Q = np.stack([t[int(a*R):int(a*R)+int(2.08*R)] for a in at])
A = w4(torch.tensor(Q, device=D)); T = unit(torch.cat([A, A.flip(-1)])); L = T.shape[-1]
f = "one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4"; hits = {}; back = 0
for p0 in range(0, 3600, 60):
    x = torch.tensor(dec(f, p0, 62.5, 1), device=D); x = x[:, :x.shape[1]//8*8]; y = band4k(x); n = y.shape[-1]; X = torch.fft.rfft(y, n); e = torch.cumsum(torch.nn.functional.pad(y.double()**2, (1, 0)), -1); e = torch.sqrt((e[:, L:]-e[:, :-L]).clamp(min=1e-9)).float()
    r = (torch.fft.irfft(X * torch.conj(torch.fft.rfft(T, n)), n)[:, :n-L+1].abs()/e).cpu().numpy(); back = max(back, r[9:].max())
    for k in range(9):
        q = r[k].copy()
        while q.max() >= .8:
            i = int(q.argmax())
            if i/4000 < 60: hits.setdefault(nine[k], []).append((p0 + i/4000, float(q[i])))
            q[max(0, i-4000):i+4000] = 0
rows = list(csv.DictReader(open(P/"analysis/depth/clips.tsv"), delimiter="\t")); key = [c for c in rows[0]]; print("clips.tsv columns:", key)
print("(2) 574016's nine cuts in DEPTH's first 60 minutes: places found at 0.8 or more:", {k: len(v) for k, v in hits.items()}, "| lowest", round(min(s for v in hits.values() for _, s in v), 3), "| best backwards %.3f" % back)
sc = next((c for c in key if "sound" in c), None); tc = next((c for c in key if "start" in c or "second" in c or "time" in c), None)
if sc and tc:
    want = {k: [float(r[tc]) for r in rows if r[sc] == str(k) and float(r[tc]) < 3597] for k in nine}; print("    clips with that sound:", {k: len(v) for k, v in want.items()}); print("    found within 0.5 s of such a clip:", sum(any(abs(h-w) < .5 for w in want[k]) for k, v in hits.items() for h, _ in v), "of", sum(len(v) for v in hits.values()))
# (3) DELOCK in REDLOC
a = dec("one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4", ch=1)[0]; t = np.linspace(40, 157.9, 100); Q = np.stack([a[int(s*R):int(s*R)+int(2.08*R)] for s in t]); both = np.concatenate([Q, Q[:, ::-1]])
G = feat(torch.tensor(dec("one-offs/second-channel/REDLOC-xYmtkMeqjxk.webm", ch=1), device=D)); best = np.zeros((200, 4))
for sem in SPEEDS:
    T, off = make_templates(both, sem); v, i = shape_scores(T, off, G, 8192); v = v[..., 0].cpu().numpy(); i = i[..., 0].cpu().numpy(); r = v.argmax(0); z = v.max(0); u = z > best[:, 0]; best[u] = np.stack([z, i[r, np.arange(200)]/20, np.full(200, 2**(sem/12)), r-12.+0*z], 1)[u]
fw = best[:100]; ln = [(q[1] - 1.52*s) for q, s in zip(fw, t)]; med = np.median([l for l in ln]); h = np.histogram(ln, np.arange(-60, 300, .25)); c = h[1][h[0].argmax()] + .125
ok = [abs(l - c) < .5 for l in ln]; print("(3) DELOCK's 100 cuts in REDLOC: on one line (within 0.5 s, 1.52 times as long, start %.1f s):" % c, sum(ok), "of 100 | their speed, middle %.3f (1/1.52 = 0.658)" % (np.median(fw[ok, 2]) if any(ok) else 0), "| scores of those: %.2f to %.2f" % (fw[ok, 0].min(), fw[ok, 0].max()), "| best backwards %.3f" % best[100:, 0].max(), "| forwards above every backwards:", int((fw[:, 0] > best[100:, 0].max()).sum()), "| also on the line:", sum(o and s > best[100:, 0].max() for o, s in zip(ok, fw[:, 0])))
