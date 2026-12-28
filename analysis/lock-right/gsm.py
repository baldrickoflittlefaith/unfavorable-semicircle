"""A and B of CHECKS.txt: decodes a file as GSM 06.10 the way Audacity's raw import does (libsndfile), cuts the result into slices of 100 frames,
looks for each slice anywhere in LOCK's right channel, forwards and backwards, and asks how many lie on one straight line.
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32
  nice python3 -I -B analysis/lock-right/gsm.py LOCK.f32 PROGRAM.exe OTHER.exe > analysis/lock-right/gsm.txt
Files are only read. Needs numpy and soundfile."""
import sys, io, numpy as np, scipy.fft as sfft, soundfile as sf
from scipy.signal import lfilter
R = 48000; P = 11815.4 / 160; F = 160; L = 100 * F; OFFS = 2
def right(path):
    x = np.fromfile(path, "<f4").reshape(-1, 2)[:, 1].astype(float); c = np.concatenate([[0], np.cumsum(x)]); out = []
    for o in range(OFFS):                                                      # one value per old sample, at four starting points
        e = np.arange(o * P / OFFS, len(x), P); out.append(np.diff(np.interp(e, np.arange(len(c)), c)) / P)
    n = min(map(len, out)); return [v[:n] for v in out], len(x) / R
def decode(b):
    b = b[:len(b) // 33 * 33]; return sf.read(io.BytesIO(b), format="RAW", subtype="GSM610", samplerate=8000, channels=1, dtype="float64")[0]
def slow(q): return lfilter([1, -1], [1, -.9535], q)                        # the slow filter measured in decay.py, always forwards in time
class Finder:
    def __init__(s, path):
        s.v, s.T = right(path); n = len(s.v[0]); s.m = sfft.next_fast_len(n + L, real=True); s.n = n; s.f = [sfft.rfft(v.astype("f4"), s.m) for v in s.v]; s.e = []
        for v in s.v: k = np.concatenate([[0], np.cumsum(v * v)]); s.e.append(np.sqrt(np.maximum(k[L:] - k[:-L], L * 1e-6)))
    def find(s, q):
        q = q - q.mean(); w = np.conj(sfft.rfft((q / np.sqrt((q * q).sum())).astype("f4"), s.m)); best = (0, 0)
        for o in range(OFFS):
            r = sfft.irfft(s.f[o] * w, s.m)[:s.n - L + 1] / s.e[o]; i = int(abs(r).argmax())
            if abs(r[i]) > abs(best[0]): best = (float(r[i]), (i + o / OFFS) * P / R)
        return best
def run(F_, name, b, back, step=1):
    d = decode(b); good = np.frombuffer(b[:len(b) // 33 * 33], np.uint8)[::33] >> 4 == 13; n = len(good); d = d[:n * F]; rows = []; skipped = 0
    for a in range(0, n - 99, 100 * step):
        q = d[a * F:(a + 100) * F]
        if good[a:a + 100].sum() < 2 or q.std() < 1e-3: skipped += 1; continue
        l, t = F_.find(slow(q[::-1] if back else q)); u = t + (a + 100 if back else -a) * F * P / R; rows.append((a, l, t, u))      # u: where the file starts, by this slice
    if not rows: print(name, "nothing to look for"); return []
    u = np.array([r[3] for r in rows]); w = np.array([abs(r[1]) for r in rows]); D = F * P / R; line = max(u, key=lambda c: w[abs(u - c) < D / 2].sum()); line = float(np.median(u[abs(u - line) < D / 2]))
    at = lambda a: line - (a + 100) * D if back else line + a * D
    ins = [r for r in rows if 0 <= at(r[0]) <= F_.T - 100 * D]; hit = [r for r in ins if abs(r[3] - line) < D / 2]; near = [r for r in ins if D / 2 <= abs(r[3] - line) < 5 * D]
    print(f"{name:34s} {'backwards' if back else 'forwards ':9s} good frames {good.sum()} of {n}; slices {len(rows)} (left out {skipped}); inside LOCK by the best line {len(ins)}, found on it {len(hit)}"
          f" ({len(hit) / max(1, len(ins)):.0%}), up to five blocks off {len(near)}; median likeness of all inside {np.median([abs(r[1]) for r in ins]) if ins else 0:.3f}; file start {line:.3f} s; every {step}th slice", flush=True)
    return rows, line, ins, hit
if __name__ == "__main__":
    f = Finder(sys.argv[1]); g = np.random.default_rng(0); print("two starting points; controls use every 8th slice"); print(f"LOCK's right channel: {f.T:.2f} s, {f.n} samples at {R / P:.3f} a second, {f.n / F:.0f} blocks", flush=True); keep = []
    for p in sys.argv[2:]:
        b = open(p, "rb").read(); nm = p.split("/")[-1]
        for back in (0, 1): keep.append((nm, back, run(f, nm, b, back)))
        if p == sys.argv[2]:
            fr = np.frombuffer(b[:len(b) // 33 * 33], np.uint8)
            for back in (0, 1): run(f, nm + ", frames shuffled", fr.reshape(-1, 33)[g.permutation(len(fr) // 33)].tobytes(), back, 8); run(f, nm + ", bytes shuffled", fr[g.permutation(len(fr))].tobytes(), back, 8)
    for nm, back, r in keep:
        if r and len(r[3]) >= 10 and len(r[3]) > .3 * len(r[2]):
            print(f"\n{nm}, {'backwards' if back else 'forwards'}: first frame of slice, likeness, second found, distance from the line in blocks")
            for a, l, t, u in r[2]: print(a, round(l, 3), round(t, 2), round((u - r[1]) * R / 11815.4, 2))
