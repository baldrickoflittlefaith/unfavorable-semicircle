"""Step 5, AAC blocks, second part: on which grid of 1,024 samples do the residue's marks cover the fewest block-bands? And how near is the WAV to the MP4? PYTHON -B phases.py > phases.txt"""
from blocks import *
w = wav(); m = mp4(0); n = min(w.shape[1], m.shape[1]); d = (w-m[:, :w.shape[1]])[:, R:n]*32768 if m.shape[1] >= w.shape[1] else (w[:, :n]-m[:, :n])[:, R:]*32768; print(f"BRINE 0, WAV less MP4: middle {np.median(np.abs(d)):.2f}, 99% under {np.quantile(np.abs(d), .99):.2f}, root mean square {np.sqrt((d**2).mean()):.2f} steps of 16 bits; the sound itself {np.sqrt((w[:, R:n]**2).mean())*32768:.0f}")
z = w[1]-G3*w[0]; print("   WAV, right less left x 2^(-3/4), plain hiss 40-100 s: root mean square", round(float(np.sqrt((z[40*R:100*R]**2).mean())*32768), 2), "steps, middle", round(float(np.median(np.abs(z[40*R:100*R]))*32768), 2))
def scan(nm, x, t0, want, thr, nb=1500):
    a = int(t0*R)//N*N; f = lambda p: float((lambda k, e, lv: (e > thr*lv).mean())(*(lambda A, B: (0, np.add.reduceat((B-G3*A)[:, :SFB[HI]]**2, SFB[:HI], 1), np.median(np.add.reduceat(A[:, :SFB[HI]]**2, SFB[:HI], 1), 0)))(*[mdct(x[c, a+p:a+p+N*nb]) for c in (0, 1)])))
    v = {p: f(p) for p in range(0, 1024, 32)}; c = min(v, key=v.get); v.update({p % 1024: f(p % 1024) for p in range(c-32, c+33, 4)}); c = min(v, key=v.get); v.update({p % 1024: f(p % 1024) for p in range(c-4, c+5)}); c = min(v, key=v.get)
    print(f"{nm}: marks cover {v[c]:.3%} of block-bands at phase {c} (the coder's grid would be {want}); at phases 128 or more off {min(v[p] for p in v if min(abs(p-c), 1024-abs(p-c)) >= 128):.3%} to {max(v.values()):.3%}", flush=True)
for n_, st in ((8, 10), (0, 40), (1, 5), (4, 40), (5, 5), (6, 40), (10, 40), (11, 40), (12, 5), (13, 40), (15, 5)): scan(f"BRINE {n_} MP4", load(M4/f"♐BRINE {n_}.mp4"), st, 0, 1e-6)
scan("BRINE 0 WAV", load(WAVF), 40, (1024-2112) % 1024, 1e-6)
