"""Joined stretches of the recording: DEPTH's cuts on the exact grid, the 0.05 s gaps between them filled from cleaned BRINE.  python -B join.py CLEANDIR EDGES.npz FOLD.npz OUTDIR
Also prints, for the slots at the edges, the scores with the low hum left in (40 to 1,700 Hz); this was added after the grid had been read."""
import sys, pathlib, subprocess, numpy as np
from scipy.signal import resample_poly, butter, sosfiltfilt
R = 44100; STEP = 101529; n = 99328; m = np.load(sys.argv[2])["med"].astype(float); s0 = np.load(sys.argv[3])["S0"].copy(); s0[35] -= 798
C = np.stack([a[s:s+n] for a, s in zip(m, s0)]); O = sys.argv[4]
def brine(name, a, b): f = next(q for q in pathlib.Path(sys.argv[1]).glob("*.npy") if q.name.startswith(name + "-")); return resample_poly(np.load(f).astype(float)[int(a*22050):int(b*22050)], 2, 1)
lo = butter(3, [40, 1700], "band", fs=R, output="sos"); CL = np.stack([sosfiltfilt(lo, c) for c in C])
def save(nm, y, r=R):
    y = y*.8*32767/np.percentile(np.abs(y), 99.9); d = np.clip(y, -32768, 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(r), "-ac", "1", "-i", "-", "-b:a", "96k", f"{O}/{nm}.mp3"], input=d)
#        name, cuts in order, [(BRINE, on from, on to, index of the anchor cut, that cut's start in the file)]
J = [("18-82-30-97-13-68", [18, 82, 30, 97, 13, 68], [("BRINE 2", 104.70, 110.03, 1, 105.057), ("BRINE 7", 83.95, 89.34, 3, 83.556)]), ("76-54-39-34", [76, 54, 39, 34], [("BRINE 8", 98.76, 105.49, 2, 101.540)]),
     ("38-60-50", [38, 60, 50], [("BRINE 0", 105.26, 106.74, 0, 103.680), ("BRINE 0", 134.71, 137.23, 1, 133.915)]), ("11-47", [11, 47], [("BRINE 9", 174.68, 177.64, 0, 173.748)]), ("56-64", [56, 64], [("BRINE 3", 130.78, 133.94, 1, 131.593)]), ]
up = np.sin(np.pi/2*(np.arange(1024)+.5)/1024)**2
for nm, ks, bs in J:
    y = np.zeros(len(ks)*STEP); w = np.zeros(len(y)); W = np.ones(n); W[:1024] = 0; W[-1024:] = 0; W[1024:2048] = up; W[-2048:-1024] = up[::-1]
    for i, k in enumerate(ks): y[i*STEP:i*STEP+n] += C[k-1]*W; w[i*STEP:i*STEP+n] += W
    for bn, a, b, i0, t0 in bs:
        x = brine(bn, a, b); g0 = i0*STEP + int(round((a-t0)*R)); xl = sosfiltfilt(lo, x); best = None
        ref = CL[ks[i0]-1]; lo_, hi_ = max(0, g0 - i0*STEP) + 3000, min(n, g0 - i0*STEP + len(x)) - 3000
        for d in range(-260, 261):
            u = xl[lo_ - (g0 - i0*STEP) + d: hi_ - (g0 - i0*STEP) + d]; s = u @ ref[lo_:hi_] / np.linalg.norm(u) / np.linalg.norm(ref[lo_:hi_]); best = max(best or (-1,), (s, d, (u @ ref[lo_:hi_])/(u @ u)))
        s, d, g = best; pos = g0 - d; print(f"{nm}: {bn} against sound {ks[i0]}, 40 to 1,700 Hz: score {s:.3f}, shift {d} samples")
        for i in range(-1, len(ks)+1):
            p, q = max(pos, i*STEP) , min(pos+len(x), i*STEP+n)
            if q - p < .15*R: continue
            u = xl[p-pos+500:q-pos-500]; sc = sorted(((float(u @ c[p-i*STEP+500:q-i*STEP-500] / (np.linalg.norm(u)*np.linalg.norm(c[p-i*STEP+500:q-i*STEP-500]))), k+1) for k, c in enumerate(CL)), reverse=True)
            print(f"    slot {i} ({ks[i] if 0 <= i < len(ks) else '-'}), {(q-p)/R:.2f} s heard:", [(k, round(v, 3)) for v, k in sc[:3]])
        a0, b0 = max(0, pos), min(len(y), pos+len(x)); add = (1 - np.minimum(w[a0:b0], 1)); y[a0:b0] += sosfiltfilt(butter(4, 1200, "low", fs=R, output="sos"), x)[a0-pos:b0-pos]*g*add; w[a0:b0] += add      # the hiss that is left lies mostly above 1,200 Hz
    print(f"    {nm}: {len(y)/R:.1f} s, of which {100*(w < .5).mean():.1f}% has no sound from either"); save(nm + "-joined", y); np.save(f"{sys.argv[1]}/{nm}.joined", y.astype(np.float32))
for nm, a, b in (("BRINE 8", 98.6, 105.65), ("BRINE 2", 104.5, 110.2), ("BRINE 7", 83.8, 89.5), ("BRINE 0", 105.1, 106.9)): save(nm.replace(" ", "-") + f"-{a:.0f}s-hiss-removed", sosfiltfilt(butter(2, 40, "high", fs=R, output="sos"), brine(nm, a, b)))
