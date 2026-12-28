"""after.py BROAD.npy : public beginnings of file parts, laid right after the filler at the end of BROAD (424 values after the start of the manifest). None = a byte that is left free. Prints scores only."""
import sys, numpy as np
x = np.load(sys.argv[1], mmap_mode="r"); R = 4419.19; FS = 44100; g = np.random.default_rng(3); N = None
def rd(t0, n): s = (t0+np.arange(n)/R)*FS; h = np.floor(s).astype(int); q = s-h; f = lambda k: np.asarray(x[h+k], "f8"); a, b, c, d = f(-1), f(0), f(1), f(2); return np.clip((b+.5*q*(c-a+q*(2*a-5*b+4*c-d+q*(3*(b-c)+d-a))))/16384*128+128, 0, 255)
h = lambda s: [None if p == "--" else int(p, 16) for p in s.split()]
T = {"signature block": h("-- -- 00 00 00 02 02 00 30 82 -- -- 06 09 2A 86 48 86 F7 0D 01 07 02 A0 82 -- -- 30 82 -- -- 02 01 01 31 -- 30 -- 06"),
     "DOS header": h("4D 5A 90 00 03 00 00 00 04 00 00 00 FF FF 00 00 B8 00 00 00 00 00 00 00 40 00 00 00 00 00 00 00"),
     "relocations, 32 bit": h("00 10 00 00 -- -- 00 00")+[N, 55]*16, "relocations, 64 bit": h("00 -- -- 00 -- 00 00 00")+[N, 168]*8,
     "ZIP": h("50 4B 03 04 14 00 -- 00 08 00"), "7z": h("37 7A BC AF 27 1C 00 -- -- -- -- -- -- -- -- 00 00 00 00 00"), "CAB": h("4D 53 43 46 00 00 00 00 -- -- -- -- 00 00 00 00 2C 00 00 00 00 00 00 00 03 01"),
     "Nullsoft": h("-- 00 00 00 EF BE AD DE")+list(b"NullsoftInst"), "Inno": list(b"zlb\x1a"), "PNG": h("89 50 4E 47 0D 0A 1A 0A 00 00 00 0D 49 48 44 52 00 00"), "RIFF": list(b"RIFF")+[N]*4+list(b"WAVEfmt ")+[16, 0, 0, 0, 1, 0]}
for nm, t in T.items():
    i = np.array([k for k, v in enumerate(t) if v is not None]); v = np.array([q for q in t if q is not None], float); r = []; o = []
    P = [g.permutation(v) for _ in range(1000)]
    for d in np.arange(-3, 3.1, .25):
        y = rd(3197.9548+(424+d)/R, len(t))[i]; r.append((np.abs(y-v).mean(), d)); o.append(min(np.abs(y-p).mean() for p in P))
    m, d = min(r); print(f"{nm:22s} {len(v):3d} fixed bytes: miss {m:5.1f} at {d:+.2f}; best of 1,000 orders {min(o):5.1f}  {'FOUND' if m < 10 and m < min(o)/3 else 'no'}")
