"""Is the quiet sound beside the flicker (0.53 s, RECOVER's left channel at 4.0147 s) in another soundtrack?   python3 sounds.py LIST OUT.tsv [PART PARTS]   (goes on where it stopped)"""
import subprocess, sys
from pathlib import Path
import numpy as np
from scipy.ndimage import maximum_filter1d
from scipy.signal import oaconvolve

RATE = 4410


def blocks(p, overlap, seconds=1200):
    """both channels, 4,410 values a second, in long pieces that overlap"""
    q = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-vn", "-ac", "2", "-ar", "44100", "-f", "s16le", "-"], stdout=subprocess.PIPE)
    old = np.zeros((2, 0)); at = 0
    while b := q.stdout.read(seconds * RATE * 40):
        x = np.frombuffer(b[:len(b) // 40 * 40], "<i2").reshape(-1, 10, 2).mean(1, dtype="f8").T / 32768
        x = np.concatenate([old, x], 1); yield at, x
        k = max(0, x.shape[1] - overlap); old = x[:, k:]; at += k
    q.wait()


def like(a, x):
    n = len(a)
    if len(x) < n: return np.zeros(1)
    t = np.arange(n) - (n - 1) / 2; t /= np.linalg.norm(t); z = a - a.mean() - (a @ t) * t; z /= np.linalg.norm(z)
    over = lambda k: oaconvolve(x, k[::-1], "valid")
    s = np.concatenate([[0], np.cumsum(x)]); s2 = np.concatenate([[0], np.cumsum(x * x)])
    e = s2[n:] - s2[:-n] - (s[n:] - s[:-n]) ** 2 / n - over(t) ** 2
    v = over(z) / np.sqrt(np.maximum(e, 1e-9)); v[e < n * 1e-8] = 0
    v[maximum_filter1d(np.abs(x), n, origin=-(n // 2))[:len(v)] > .12] = 0          # quiet places only
    return v


rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; out = Path(sys.argv[2]); part, parts = map(int, sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1)
r = next(blocks(next(x[4] for x in rows if x[1] == "recover"), 0))[1][0]; i = round(4.0147 * RATE); a = r[i:i + 2337]
pieces = {"forward": a, "backward": a[::-1], "upside down": -a}
done = {l.split("\t")[0] for l in out.read_text().splitlines()} if out.exists() else set()
rows.sort(key=lambda x: int(x[2]))
for x in rows[part::parts]:
    name = x[0] + "/" + x[1]
    if name in done: continue
    best = {}
    for at, s in blocks(x[4], 7700):
        for ch in (0, 1):
            if np.ptp(s[ch]) < 1e-3: continue
            if np.abs(s[ch]).reshape(-1)[:len(s[ch]) // 441 * 441].reshape(-1, 441).max(1).min(initial=1) > .12: continue
            for n, b in pieces.items():
                v = like(b, s[ch]); j = int(v.argmax()); best[n] = max(best.get(n, (0, 0, 0)), (round(float(v[j]), 3), round((at + j) / RATE, 3), ch))
    with open(out, "a") as f: f.write("\t".join([name] + [" ".join(map(str, best.get(n, (0, 0, 0)))) for n in pieces]) + "\n")
