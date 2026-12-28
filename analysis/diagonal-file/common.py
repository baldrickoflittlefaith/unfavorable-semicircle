"""Shared parts. Sides of DIAGONAL, and any list of values treated as DIAGONAL's sound was (slowed 55 times, overloaded to 13.5% high, Vorbis, read at the ticks)."""
import sys, collections, subprocess, numpy as np
from pathlib import Path
P = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(P / "analysis/sound-leads")); W = Path(sys.argv[1]); keep = sys.argv; sys.argv = ["x", str(W), "none"]
from diag_search import dec, sides, R
from scipy.signal import resample_poly
sys.argv = keep; N = 168449; HIGH = .13504
def diagonal():
    f = W / "sides.npy"
    if not f.exists():
        x = dec(next((P / "one-offs/second-channel").glob("*DIAGONAL*")), 44100, 1, "-t", "212")[0][441:int(210.02 * 44100)]; np.save(f, sides(x, 44100)[0])
    return np.load(f)
def treat(v, high=HIGH, name="t"):         # values -> sides, through the slowing, the overload and Vorbis
    v = np.asarray(v, "f8"); f = 8; n = int(len(v) * 44100 / R) - 200; u = resample_poly(np.pad(v, 60, mode="edge"), f, 1)[60 * f:]; y = np.interp(np.arange(n) * R / 44100 * f, np.arange(len(u)), u)
    y = np.clip((y - np.quantile(y, 1 - high)) / (y.std() + 1e-9) * 200, -1, 1).astype("<f4"); (W / (name + ".f32")).write_bytes(y.tobytes())
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", str(W / (name + ".f32")), "-c:a", "libvorbis", "-q:a", "3", str(W / (name + ".ogg"))], stdin=subprocess.DEVNULL)
    return sides(dec(W / (name + ".ogg"), 44100, 1)[0], 44100)[0]
def returns(b, least=20, L=48, skip=64):   # exact returns of rows without a period up to 12: (changes, length, first place, second place)
    b = np.asarray(b, bool); s = b.tobytes(); n = len(b); ch = np.r_[0, np.cumsum(b[1:] != b[:-1])]; ok = np.ones(n - L, bool); ok &= ch[L - 1:-1][:n - L] - ch[:n - L] >= 6
    for k in range(1, 13): e = np.r_[0, np.cumsum(b[k:] != b[:-k])]; i = np.arange(n - L); ok &= e[np.minimum(i + L - k, len(e) - 1)] - e[i] > 3
    d = collections.defaultdict(list); best = {}
    for i in np.flatnonzero(ok): d[s[i:i + L]].append(int(i))
    for v in d.values():
        for x in range(len(v)):
            for y in range(x + 1, min(len(v), x + 40)):
                i, j = v[x], v[y]
                if j - i < skip or (i > 0 and s[i - 1] == s[j - 1] and ok[i - 1]): continue
                while i > 0 and s[i - 1] == s[j - 1]: i -= 1; j -= 1
                m = L
                while j + m < n and s[i + m] == s[j + m]: m += 1
                c = int(ch[i + m - 1] - ch[i])
                if c >= least: best[(i, j)] = (c, m, i, j)
    return sorted(best.values(), reverse=True)
