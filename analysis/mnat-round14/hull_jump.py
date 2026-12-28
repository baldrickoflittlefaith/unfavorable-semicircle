"""Test 2: do HULL's picture and sound jump together at 12.0 s? Run: python3 -B hull_jump.py"""
import subprocess, tempfile, glob, os, numpy as np
RAR = glob.glob("archive-org/unfavorable-semicircle-archive/*.rar")[0]
def run(c, **k): return subprocess.run(c, capture_output=True, stdin=subprocess.DEVNULL, **k).stdout
with tempfile.TemporaryDirectory() as T:
    subprocess.run(["bsdtar", "-xf", RAR, "-C", T, "--include", "*Second YouTube/♐HULL.mp4"], stdin=subprocess.DEVNULL)
    F = {"WebM": glob.glob("one-offs/second-channel/♐HULL*.webm")[0]}; m = glob.glob(T + "/**/*.mp4", recursive=True); F.update({"MP4": m[0]} if m else {}); print("copies:", list(F))
    for n, f in F.items():
        x = np.frombuffer(run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-ac", "2", "-ar", "44100", "-f", "f32le", "-"]), "<f4").reshape(-1, 2)[:, 0].astype(float)
        v = np.frombuffer(run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-an", "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", "-"]), np.uint8).reshape(-1, 2500).astype(float)
        B = 220; k = len(x) // B; q = np.abs(np.diff(x[:k * B])); q = np.append(q, 0).reshape(k, B).mean(1); t = (np.arange(k) + .5) * B / 44100       # roughness in steps of 5 ms
        print(f"\n{n}: {len(v)} frames, {len(x)/44100:.3f} s"); w = (t > 11) & (t < 13.5); L, tt = np.log(q[w] + 1e-4), t[w]; rng = np.random.default_rng(2)
        def cut(z): c = np.cumsum(z); m = np.arange(1, len(z)); return int(np.argmax(np.where((m > 20) & (m < len(z) - 20), (c[-1] - c[:-1]) ** 2 / (len(z) - m) + c[:-1] ** 2 / m, -1)))
        c0 = cut(L - L.mean()); on = tt[c0 + 1]; A, Bb = L[:c0 + 1], L[c0 + 1:]; bl = lambda z: np.concatenate([z[a:a + 10] for a in rng.integers(0, len(z) - 10, len(z) // 10 + 1)])[:len(z)]
        e = []
        for _ in range(500): z = np.concatenate([bl(A), bl(Bb)]); e.append(tt[cut(z - z.mean()) + 1])
        print(f"  sound: level of roughness changes at {on:.3f} s (90% of the drawings {np.quantile(e,.05):.3f} to {np.quantile(e,.95):.3f}); {np.exp(A.mean()):.3f} before, {np.exp(Bb.mean()):.3f} after")
        for a in np.arange(11.6, 12.5, .1): print(f"    {a:.1f} s: {q[(t>=a)&(t<a+.1)].mean():.3f}", end="")
        d = np.abs(np.diff(v, axis=0)).mean(1); lit = (v > 76).sum(1); rows = np.array([(w.reshape(50, 50) > 76).any(1).sum() for w in v])
        big = np.flatnonzero(d > 4) + 1; print(f"\n  picture: {len(big)} changes over 4 levels, at seconds", np.round(big / 30, 2).tolist()); print("    strength", d[big - 1].round(1).tolist())
        print("    lit rows, one number for each picture of four frames from 11.0 to 13.2 s:", rows[330:397:4].tolist())
        for name, at in (("onset of the second piece", on), ("end of the first piece", 15.9)):
            i = np.argmin(np.abs(big / 30 - at)); dist = abs(big[i] / 30 - at); size = d[big[i] - 1]; peers = big[d[big - 1] >= size] / 30; g = np.arange(1, 19.5, .01); share = (np.abs(g[:, None] - peers).min(1) <= max(dist, 1/60)).mean()
            print(f"  {name}, {at:.3f} s: nearest change at {big[i]/30:.3f} s (frame {big[i]}), {dist:.3f} s away, {size:.1f} levels; share of all moments that lie as near to a change at least as large: {share:.3f}")
