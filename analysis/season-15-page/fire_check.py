"""How sure is the match between the noise in 917263 and Unreal's fire effect? Two checks that fire_match.py and fire_control.py lack.
1. The file's own serial number: 16 random bytes that Unreal writes anew each time a file is saved. Do they match too?
2. Files that have nothing to do with the fire effect, put through the same comparison.
Run from the project folder: nice python3 -I analysis/season-15-page/fire_check.py [FOLDER of other Unreal files] > analysis/season-15-page/fire_check.txt"""
import sys, os, glob, pickle, struct, numpy as np
S = "analysis/season15/"; F = S + "ue4/genuine/Blueprint_Effect_Fire.uasset"
x = next(v for m, v in pickle.load(open(S + "inputs/noise.pkl", "rb")).items() if m.startswith("0ab8597b"))["a"].astype(float)[:42000] * 128
X = np.fft.rfft(x, axis=0); X[np.fft.rfftfreq(len(x), 1 / 44100) >= 2500] = 0; x = np.fft.irfft(X, len(x), axis=0); K = 24
t = np.arange(1606, 38130, 8.82); i = np.floor(t).astype(int); y = 0
for j in range(-K, K + 1): u = t - (i + j); y = y + (np.sinc(u) * np.cos(np.pi * u / (2 * K + 2)) ** 2)[:, None] * x[i + j]
y = y.reshape(-1); b = np.fromfile(F, "u1"); z = b[48:].astype(float); n = min(len(y), len(z)); y, z = y[:n], z[:n]
g = np.polyfit(y, z, 1); h = y * g[0] + g[1]; e = h - z
print("the noise read as numbers 0 to 255, against the file: %d bytes, likeness %.4f, typical error %.1f, within 20 of the right number: %.1f%%" % (n, np.corrcoef(h, z)[0, 1], np.abs(e).mean(), 100 * (np.abs(e) < 20).mean()))
np.save(sys.argv[2], h) if len(sys.argv) > 2 else None

# where the serial number is: in this version it follows the thumbnail offset, or 'searchable names' in later ones
at = 84 + 1 - 4; ver = struct.unpack_from("<i", b.tobytes(), 12)[0]; print("file version", ver)
for lo, hi, what in ((81, 97, "serial number, 16 bytes"),):
    q = h[lo - 48:hi - 48]; w = z[lo - 48:hi - 48]; r = np.corrcoef(q, w)[0, 1]; rng = np.random.default_rng(1)
    luck = np.array([np.sqrt(np.mean((q - rng.integers(0, 256, 16)) ** 2)) for _ in range(200000)])
    print(what, "in the file ", w.astype(int).tolist()); print(what, "in the noise", q.round().astype(int).tolist())
    print("   likeness %.3f, typical error %.1f; best of 200,000 random serial numbers: typical error %.1f" % (r, np.sqrt(np.mean((q - w) ** 2)), luck.min()))
if len(sys.argv) > 1 and sys.argv[1] != "-":
    R = []
    for f in sorted(glob.glob(sys.argv[1] + "/*")):
        try: c = np.fromfile(f, "u1")
        except OSError: continue
        if len(c) < 5000 or c[:4].tolist() != [0xC1, 0x83, 0x2A, 0x9E]: continue
        c = c.astype(float); m = min(len(h), len(c) - 64); best = max(np.corrcoef(h[:m], c[o:o + m])[0, 1] for o in range(40, 57)); fire = b"Blueprint_Effect_Fire" in np.fromfile(f, "u1").tobytes()[:6000]
        R.append((best, len(c), fire, len(c) == len(b) and bool((np.fromfile(f, "u1") == b).all())))
    r = np.array([q[0] for q in R]); same = np.array([q[3] for q in R]); fire = np.array([q[2] for q in R]) & ~same
    print("other Unreal files compared at 17 places each:", len(R)); print("   the same file again:", int(same.sum()), "scores", r[same].round(3).tolist()[:5])
    print("   other versions of the fire effect, or files that name it:", int(fire.sum()), "highest", r[fire].max().round(3) if fire.any() else None)
    o = ~same & ~fire; print("   unrelated files:", int(o.sum()), "| middle score %.3f, highest %.3f" % (np.median(r[o]), r[o].max())); np.savetxt(sys.argv[3], r[o], fmt="%.4f") if len(sys.argv) > 3 else None
