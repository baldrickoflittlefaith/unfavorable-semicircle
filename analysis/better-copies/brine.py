"""python -B brine.py PACKEDFOLDER OUTFOLDER > brine.txt: mark S8. How far does the recording stand above the hiss when one side is taken from the other, in the WebM in use and in the packed MP4?"""
import re, sys, wave
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from lib import *
H = Path(__file__).resolve().parent; P = H.parents[1]; pack = Path(sys.argv[1]); out = Path(sys.argv[2]); B = R // 20; db = lambda v: 10 * np.log10(v + 1e-20)
def apart(x):
    L, Q = x.T; s = range(R, len(L) - R, R); g = np.array([L[i:i+R] @ Q[i:i+R] / max(Q[i:i+R] @ Q[i:i+R], 1e-9) for i in s]); m = float(np.median(g)); D = Q - L / m; k = len(D) // B; e = (D[:k * B].reshape(k, B) ** 2).mean(1)
    return m, int((abs(g - m) < .001).sum()), len(g), D, e
def stretches(e, level):
    on = np.flatnonzero(db(e) > level); return [] if not len(on) else [(s[0], s[-1] + 1) for s in np.split(on, np.flatnonzero(np.diff(on) > 6) + 1) if len(s) >= 7]
known = {0: [(33.85, 35.4), (105.2, 106.75), (134.65, 137.25)], 2: [(104.5, 110.2)], 3: [(130.6, 134.1)], 7: [(83.7, 89.5)], 8: [(99., 101.)], 14: [(99., 101.)], 9: [(175., 177.)]}   # published places; 8, 9 and 14 by the wiki's table
for n in range(16):
    web = next((P / "brine").glob(f"BRINE {n}-*.webm")); mp4 = pack / f"Second YouTube/BRINE series/♐BRINE {n}.mp4"; F = [("WebM", web), ("MP4", mp4)] + ([("WAV", P / "sources/web-finds/tomasf.se/20250820222836_BRINE0.wav")] if n == 0 else [])
    for kind, f in F:
        x = sound_(str(f), 0, 180, 2); g, near, of, D, e = apart(x); base = float(np.median(e)); S = [f"{a / 20:.2f}-{b / 20:.2f} s +{db(e[a:b].mean() / base):.0f} dB" for a, b in stretches(e, db(base) + 20)]
        rec = [f"{a}-{b}: +{db(np.sort(e[int(a * 20):int(b * 20)])[-max(1, int((b - a) * 10)):].mean() / base):.1f}" for a, b in known.get(n, [])]
        print(f"BRINE {n:2d} {kind:4s} left/right {g:.4f} (1/g {1 / g:.3f}), {near} of {of} s within 0.001; hiss {db((x ** 2).mean()):.1f} dB, left over {db(base):.1f} dB; recording above it, louder half: {rec}; stretches 20 dB over: {S}", flush=True)
        if n in known and kind != "WAV": D.astype("<f4").tofile(out / f"brine{n}-{kind}.f32")
f = P / "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4"; x = sound_(str(f), 0, 25, 2); g, near, of, D, e = apart(x)
print(f"574016 left/right {g:.4f} (1/g {1 / g:.3f}), {near} of {of} s within 0.001; sound {db((x ** 2).mean()):.1f} dB, left over {db(np.median(e)):.1f} dB")
