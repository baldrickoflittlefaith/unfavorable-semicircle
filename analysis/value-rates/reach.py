"""reach.py TEMPFOLDER : OUR OWN sounds of 90 s (labelled ours), 4 rates, held or joined, normal or too loud, through Vorbis. Is the line at R (or 2R, R/2) there under the mark LINE?"""
import sys, numpy as np, torch; from rates import *; from mirror import vorbis
g = np.random.default_rng(5); sr = 44100; m = sr*90; t = np.arange(m)/sr; prog = np.frombuffer(open(sys.executable, "rb").read(), np.uint8).astype(float)-128; tot = {}
for R in (180., 1829.76, 4419.2, 9669.33):
    n = int(R*90)+40; w = np.convolve(g.normal(size=n+200), np.hanning(12), "valid")[:n]; sharp = np.convolve(g.normal(size=n+200), np.hanning(4), "valid")[:n]; o = 200000
    for k, v in {"random bytes": g.integers(-128, 128, n).astype(float), "program": prog[o:o+n] if len(prog) > o+n else np.resize(prog, n), "sound, bright": sharp*50/sharp.std(), "sound, dull": w*50/w.std()}.items():
        u = t*R; i = u.astype(int)
        for how in ("held", "joined"):
            y = v[i] if how == "held" else sum(v[np.clip(i+d, 0, n-1)]*np.sinc(.9545*(u-i-d))*np.cos(np.pi*np.clip((u-i-d)/34, -.5, .5))**2 for d in range(-15, 17))
            for gain in (.4, 3.):
                x = vorbis(np.clip(y*gain/128, -1, 1))[:sr*90//2*2]; x = x[:len(x)//3*3].reshape(3, -1)[:, :len(x)//3//2*2]; best = 0
                for c, q in curves(torch.tensor(x.astype(np.float32), device=dev), sr).items():
                    S, k0, r = score(q, sr); s = S.clamp(max=CAP).mean(0).cpu().numpy()
                    for e in (.5, 1, 2):
                        j = round(R*e/r)-k0
                        if 1 <= j < len(s)-1: best = max(best, -np.log10(max(gammaincc(3, 3*s[j-1:j+2].max()), 1e-300)))
                T = tot.setdefault((k, how, gain), []); T.append(best)
for q, b in tot.items(): print("OURS %s, %s, gain %g: -log10 chance at 180, 1,829.76, 4,419.2, 9,669.33:" % q, " ".join("%.0f" % v for v in b), "| found", sum(v >= 12 for v in b), "of 4")
